#!/usr/bin/env python3
"""
swarm.py

The swarm harness: one sourcing job split into many small tasks, one per
jurisdiction or record (a state, a county, a project, a bill), worked in
parallel by scripts or by helper agents, each task checked by the job's own
validator before it counts as done, with a progress board anyone can read.
docs/swarm_method.md explains the method (adapted from how the SAGE election
dataset is collected) and which agent jobs move onto it.

A job is one entry in configs/swarm_jobs.json:

  {"id": "lsage-county-coverage",          also its pause-switch name
   "title": "...",
   "units": {"kind": "list", "values": ["AK", ...]}
          | {"kind": "csv", "path": "data/x.csv", "key": "fips"}
          | {"kind": "command", "cmd": ["python3", "scripts/x.py", "--units"]},
   "worker": {"mode": "script", "cmd": [..., "{unit}", "{out}"], "timeout_minutes": 30}
             ({unit} the unit id, {out} its own output path, {outdir} the job's
             output folder, {root} the repository)
           | {"mode": "agent", "agent": "lead-scout", "brief": "..."},
   "validate": {"cmd": [..., "{unit}", "{out}"]},        optional
   "verify": {"cmd": [..., "{unit}", "{out}"]},          optional
   "merge": {"cmd": [...]},                              optional
   "max_workers": 4, "max_attempts": 2, "lease_minutes": 60}

Each unit moves through these states, the same words on every job:

  queued         not started
  claimed        a worker holds it (a lease; an expired lease returns it)
  done           worked and passed the validator
  unverified     worked from a fast source (exit 3) and passed the validator,
                 not yet checked against the primary source: kept, labelled
  partial        worked, the validator passed part (exit 2): kept, flagged
  failed         the worker or the validator failed; retried up to max_attempts
  blocked        the source refused us (exit 4): a person reads it, never forced
  not_published  the source does not publish it (exit 5): nothing to fetch

Script workers and validators report through their exit code (0 ok, 1 failed,
2 partial, 3 unverified, 4 blocked, 5 not published) and their last line of
output (the note). Agent workers call `claim` and `report` themselves.

Fast source first, verified later (Price, 2026-12-15): a worker may fill a
unit from a quick secondary source (a research dataset such as (L)SAGE) and
report it unverified, so the result is usable at once with its label. The
job's optional verify step later checks each unverified unit against the
primary source: exit 0 makes it done, 1 failed (it did not match), 2 partial;
any other exit leaves it unverified with the new note. Agent workers verify
by reporting the unit again as done or failed.

State lives in work/swarm/<job>/ (git-ignored): units/<unit>.json, a
.lock per claimed unit (created with O_EXCL, so two workers never hold the
same unit), out/ for each unit's output, log.jsonl and board.json/board.html.
The pause switch (scripts/agent_pause.py) is checked before every claim, so
pausing a job stops it at the next unit.

Usage
  python3 scripts/swarm.py plan  JOB                    queue every unit not yet queued
  python3 scripts/swarm.py run   JOB [--workers N] [--limit N]   script workers
  python3 scripts/swarm.py claim JOB --worker NAME      agent workers: next unit (JSON)
  python3 scripts/swarm.py report JOB UNIT --status S [--note TEXT]
  python3 scripts/swarm.py reset JOB UNIT|--failed      back to queued
  python3 scripts/swarm.py board JOB                    progress board (json, html, text)
  python3 scripts/swarm.py verify JOB                   check unverified units against the primary source
  python3 scripts/swarm.py merge JOB                    the job's merge step
  python3 scripts/swarm.py --selftest
Stdlib only; Python 3.11.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOBS = os.path.join(ROOT, "configs", "swarm_jobs.json")
WORK = os.path.join(ROOT, "work", "swarm")
STATES = ("queued", "claimed", "done", "unverified", "partial", "failed", "blocked",
          "not_published")
EXIT_STATUS = {0: "done", 1: "failed", 2: "partial", 3: "unverified", 4: "blocked",
               5: "not_published"}
UNIT_RE = re.compile(r"^[A-Za-z0-9_.:-]{1,80}$")
_lock = threading.Lock()


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_job(job_id: str, jobs_path: str = JOBS) -> dict:
    if not os.path.exists(jobs_path):
        # renewable-opposition runs this same file (pinned by its swarm format
        # lock) and keeps its configuration in config/, not configs/.
        jobs_path = os.path.join(ROOT, "config", "swarm_jobs.json")
    with open(jobs_path, encoding="utf-8") as fh:
        jobs = json.load(fh)["jobs"]
    for j in jobs:
        if j["id"] == job_id:
            return j
    raise SystemExit(f"swarm: no job {job_id!r} in {os.path.relpath(jobs_path, ROOT)}")


class Swarm:
    def __init__(self, job: dict, work: str = WORK, root: str = ROOT):
        self.job, self.root = job, root
        self.dir = os.path.join(work, job["id"])
        self.units_dir = os.path.join(self.dir, "units")
        self.out_dir = os.path.join(self.dir, "out")
        os.makedirs(self.units_dir, exist_ok=True)
        os.makedirs(self.out_dir, exist_ok=True)

    # -- records -----------------------------------------------------------
    def path(self, unit: str) -> str:
        if not UNIT_RE.match(unit):
            raise ValueError(f"unit id {unit!r} is not a plain id")
        return os.path.join(self.units_dir, f"{unit}.json")

    def read(self, unit: str) -> dict | None:
        try:
            with open(self.path(unit), encoding="utf-8") as fh:
                return json.load(fh)
        except FileNotFoundError:
            return None

    def write(self, rec: dict) -> None:
        rec["updated"] = now()
        tmp = self.path(rec["unit"]) + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(rec, fh, indent=1)
        os.replace(tmp, self.path(rec["unit"]))

    def records(self) -> list[dict]:
        out = []
        for name in sorted(os.listdir(self.units_dir)):
            if name.endswith(".json"):
                with open(os.path.join(self.units_dir, name), encoding="utf-8") as fh:
                    out.append(json.load(fh))
        return out

    def log(self, unit: str, step: str, msg: str) -> None:
        with _lock, open(os.path.join(self.dir, "log.jsonl"), "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"t": now(), "unit": unit, "step": step, "msg": msg[:500]}) + "\n")

    # -- units -------------------------------------------------------------
    def unit_ids(self) -> list[str]:
        spec = self.job["units"]
        if spec["kind"] == "list":
            ids = list(spec["values"])
        elif spec["kind"] == "csv":
            import csv
            with open(os.path.join(self.root, spec["path"]), encoding="utf-8") as fh:
                ids = [r[spec["key"]] for r in csv.DictReader(fh) if r.get(spec["key"])]
        elif spec["kind"] == "command":
            out = subprocess.run(spec["cmd"], cwd=self.root, capture_output=True, text=True,
                                 timeout=600, check=True)
            ids = [ln.strip() for ln in out.stdout.splitlines() if ln.strip()]
        else:
            raise SystemExit(f"swarm: unknown units kind {spec['kind']!r}")
        return list(dict.fromkeys(ids))

    def plan(self) -> int:
        added = 0
        for u in self.unit_ids():
            if self.read(u) is None:
                self.write({"unit": u, "status": "queued", "attempts": 0, "note": ""})
                added += 1
        self.log("-", "plan", f"{added} units queued")
        return added

    # -- claiming ------------------------------------------------------------
    def _lease_over(self, rec: dict) -> bool:
        until = rec.get("lease_until")
        return bool(until) and until < now()

    def claim(self, worker: str) -> dict | None:
        max_attempts = int(self.job.get("max_attempts", 2))
        lease = int(self.job.get("lease_minutes", 60))
        for rec in self.records():
            st = rec["status"]
            ok = st == "queued" or (st == "failed" and rec.get("attempts", 0) < max_attempts) \
                or (st == "claimed" and self._lease_over(rec))
            if not ok:
                continue
            lock = self.path(rec["unit"])[:-5] + ".lock"
            if st == "claimed":  # an expired lease: take the stale lock away first
                try:
                    os.remove(lock)
                except FileNotFoundError:
                    pass
            try:
                fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            except FileExistsError:
                continue
            with os.fdopen(fd, "w") as fh:
                fh.write(worker)
            rec.update(status="claimed", worker=worker, claimed_at=now(),
                       attempts=rec.get("attempts", 0) + 1,
                       lease_until=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=lease))
                       .strftime("%Y-%m-%dT%H:%M:%SZ"))
            self.write(rec)
            self.log(rec["unit"], "claim", worker)
            return {"unit": rec["unit"], "out": self.out_path(rec["unit"]),
                    "attempt": rec["attempts"], "brief": self.job.get("worker", {}).get("brief", "")}
        return None

    def out_path(self, unit: str) -> str:
        return os.path.join(self.out_dir, unit)

    def report(self, unit: str, status: str, note: str = "", step: str = "report") -> dict:
        if status not in STATES or status in ("queued", "claimed"):
            raise SystemExit(f"swarm: report status must be one of done, unverified, partial, "
                             f"failed, blocked, not_published (got {status!r})")
        rec = self.read(unit) or {"unit": unit, "attempts": 0}
        if status in ("done", "unverified", "partial") and self.job.get("validate"):
            vs, vnote = self.run_cmd(self.job["validate"]["cmd"], unit, 10)
            if vs not in ("done", "partial"):
                status, note = "failed", f"validator: {vnote}"
            elif vs == "partial":
                status, note = "partial", f"{note}; validator: {vnote}".strip("; ")
        rec.update(status=status, note=note, finished_at=now(), lease_until=None)
        self.write(rec)
        try:
            os.remove(self.path(unit)[:-5] + ".lock")
        except FileNotFoundError:
            pass
        self.log(unit, step, f"{status}: {note}")
        return rec

    def reset(self, unit: str | None = None, failed: bool = False) -> int:
        n = 0
        for rec in self.records():
            if (unit and rec["unit"] == unit) or (failed and rec["status"] == "failed"):
                rec.update(status="queued", attempts=0, note="", lease_until=None)
                self.write(rec)
                try:
                    os.remove(self.path(rec["unit"])[:-5] + ".lock")
                except FileNotFoundError:
                    pass
                n += 1
        return n

    # -- script workers ------------------------------------------------------
    def run_cmd(self, cmd: list[str], unit: str, minutes: float) -> tuple[str, str]:
        args = [a.replace("{unit}", unit).replace("{outdir}", self.out_dir)
                .replace("{out}", self.out_path(unit)).replace("{root}", self.root) for a in cmd]
        try:
            p = subprocess.run(args, cwd=self.root, capture_output=True, text=True,
                               timeout=minutes * 60)
        except subprocess.TimeoutExpired:
            return "failed", f"timed out after {minutes:g} min"
        lines = [ln for ln in (p.stdout + "\n" + p.stderr).splitlines() if ln.strip()]
        return EXIT_STATUS.get(p.returncode, "failed"), (lines[-1] if lines else f"exit {p.returncode}")

    def paused(self) -> bool:
        script = os.path.join(self.root, "scripts", "agent_pause.py")
        if not os.path.exists(script):
            return False
        p = subprocess.run([sys.executable, script, "check", self.job["id"]], cwd=self.root,
                           capture_output=True, text=True, timeout=60)
        return p.returncode == 3

    def run(self, workers: int | None = None, limit: int | None = None) -> dict:
        w = self.job.get("worker", {})
        if w.get("mode") != "script":
            raise SystemExit("swarm: run works script jobs; agent jobs use claim and report")
        workers = max(1, min(workers or int(self.job.get("max_workers", 4)),
                             int(self.job.get("max_workers", 4))))
        budget = [limit if limit is not None else 10 ** 9]

        def one(i: int) -> int:
            done = 0
            while True:
                with _lock:
                    if budget[0] <= 0:
                        return done
                    budget[0] -= 1
                if self.paused():
                    self.log("-", "pause", f"{self.job['id']} is paused; worker {i} stops")
                    return done
                c = self.claim(f"script-{i}")
                if c is None:
                    return done
                status, note = self.run_cmd(w["cmd"], c["unit"], float(w.get("timeout_minutes", 30)))
                self.report(c["unit"], status, note, step="work")
                done += 1

        with cf.ThreadPoolExecutor(workers) as ex:
            list(ex.map(one, range(workers)))
        return self.board()

    # -- board -------------------------------------------------------------
    def board(self) -> dict:
        recs = self.records()
        counts = {s: sum(r["status"] == s for r in recs) for s in STATES}
        log = []
        lp = os.path.join(self.dir, "log.jsonl")
        if os.path.exists(lp):
            with open(lp, encoding="utf-8") as fh:
                log = [json.loads(x) for x in fh.readlines()[-40:]][::-1]
        b = {"job": self.job["id"], "title": self.job.get("title", ""), "updated": now(),
             "counts": counts, "units": [{k: r.get(k) for k in ("unit", "status", "note", "attempts",
                                                                 "worker", "updated")} for r in recs],
             "log": log}
        with open(os.path.join(self.dir, "board.json"), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(b, fh, indent=1)
        with open(os.path.join(self.dir, "board.html"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(board_html(b))
        return b

    def verify(self) -> dict:
        """Check every unverified unit against the primary source (the job's verify step)."""
        v = self.job.get("verify")
        if not v:
            raise SystemExit(f"swarm: {self.job['id']} has no verify step")
        for rec in self.records():
            if rec["status"] != "unverified":
                continue
            status, note = self.run_cmd(v["cmd"], rec["unit"], float(v.get("timeout_minutes", 30)))
            if status == "done":
                rec.update(status="done", note=f"verified: {note}")
            elif status in ("failed", "partial"):
                rec.update(status=status, note=f"verify: {note}")
            else:
                rec.update(note=f"still unverified: {note}")
            rec["finished_at"] = now()
            self.write(rec)
            self.log(rec["unit"], "verify", f"{rec['status']}: {rec['note']}")
        return self.board()

    def merge(self) -> tuple[str, str]:
        m = self.job.get("merge")
        if not m:
            return "done", "no merge step"
        return self.run_cmd(m["cmd"], "-", float(m.get("timeout_minutes", 30)))


COLORS = {"queued": "#e7e5df", "claimed": "#f2c14e", "done": "#2f6d4f", "unverified": "#5f8f9e",
          "partial": "#9cc5a1",
          "failed": "#b5432f", "blocked": "#7a3b69", "not_published": "#9a9a9a"}


def board_html(b: dict) -> str:
    e = html.escape
    tiles = "".join(
        f'<span class="t" style="background:{COLORS[u["status"]]}" title="{e(u["unit"])}: '
        f'{e(u["status"])} {e(u.get("note") or "")}">{e(u["unit"])}</span>' for u in b["units"])
    legend = " ".join(f'<span class="t" style="background:{c}">{s} {b["counts"][s]}</span>'
                      for s, c in COLORS.items())
    rows = "".join(f"<tr><td>{e(x['t'])}</td><td>{e(x['unit'])}</td><td>{e(x['step'])}</td>"
                   f"<td>{e(x['msg'])}</td></tr>" for x in b["log"])
    return ("<!doctype html><meta charset=utf-8><title>" + e(b["job"]) + "</title>"
            "<style>body{font:14px Inter,system-ui,sans-serif;margin:24px;color:#1f2a24}"
            "h1{font:600 20px Georgia,serif}.t{display:inline-block;margin:2px;padding:4px 6px;"
            "color:#fff;border-radius:3px;font-size:12px}td{padding:2px 8px;vertical-align:top}"
            "</style><h1>" + e(b["title"] or b["job"]) + "</h1><p>Updated " + e(b["updated"]) +
            "</p><p>" + legend + "</p><div>" + tiles + "</div><h2>Latest activity</h2><table>" +
            rows + "</table>")


def board_text(b: dict) -> str:
    c = b["counts"]
    head = ", ".join(f"{s} {c[s]}" for s in STATES if c[s])
    lines = [f"{b['job']}: {head or 'no units'}"]
    lines += [f"  {u['unit']}: {u['status']} {u.get('note') or ''}".rstrip()
              for u in b["units"] if u["status"] not in ("done", "queued")]
    return "\n".join(lines)


def selftest() -> int:
    checks = []
    with tempfile.TemporaryDirectory() as tmp:
        worker = ("import sys,os;u=sys.argv[1];o=sys.argv[2];"
                  "codes={'B':4,'N':5,'F':1,'U':3,'W':3};c=codes.get(u,0);"
                  "c in (0,3) and open(o,'w').write(u);print('note for '+u);sys.exit(c)")
        checker = ("import sys;u=sys.argv[1];print('primary says '+u);sys.exit(0 if u=='U' else 1)")
        validator = ("import sys,os;o=sys.argv[2];"
                     "sys.exit(1 if not os.path.exists(o) else 2 if open(o).read()=='P' else 0)")
        job = {"id": "selftest-job", "title": "Selftest", "units": {"kind": "list",
               "values": ["A", "B", "N", "F", "P", "U", "W", "A"]},
               "worker": {"mode": "script", "cmd": [sys.executable, "-c", worker, "{unit}", "{out}"],
                          "timeout_minutes": 1},
               "validate": {"cmd": [sys.executable, "-c", validator, "{unit}", "{out}"]},
               "verify": {"cmd": [sys.executable, "-c", checker, "{unit}", "{out}"]},
               "max_workers": 3, "max_attempts": 2, "lease_minutes": 1}
        s = Swarm(job, work=tmp, root=tmp)
        checks.append(("plan queues each unit once", s.plan() == 7 and s.plan() == 0))
        b = s.run()
        st = {u["unit"]: u["status"] for u in b["units"]}
        checks.append(("exit codes map to states", st == {"A": "done", "B": "blocked",
                       "N": "not_published", "F": "failed", "P": "partial",
                       "U": "unverified", "W": "unverified"}))
        rec_f = s.read("F")
        checks.append(("a failed unit is retried up to max_attempts", rec_f["attempts"] == 2))
        checks.append(("the worker's last line is the note", s.read("A")["note"] == "note for A"))
        checks.append(("no lock is left behind", not any(n.endswith(".lock")
                                                         for n in os.listdir(s.units_dir))))
        checks.append(("the board counts every state", b["counts"]["done"] == 1
                       and b["counts"]["unverified"] == 2 and sum(b["counts"].values()) == 7))
        checks.append(("the board writes html", os.path.exists(os.path.join(s.dir, "board.html"))))
        bv = {u["unit"]: (u["status"], u["note"]) for u in s.verify()["units"]}
        checks.append(("verify makes a matching unit done", bv["U"] == ("done", "verified: primary says U")))
        checks.append(("verify fails a unit the primary source contradicts", bv["W"][0] == "failed"))
        checks.append(("verify leaves checked units alone", bv["A"][0] == "done" and bv["P"][0] == "partial"))
        rw = s.read("W")
        rw["status"] = "blocked"  # out of the way of the lease checks below
        s.write(rw)
        s.reset(failed=True)
        c1 = s.claim("agent-1")
        c2 = s.claim("agent-2")
        checks.append(("two agents never get the same unit", c1 and c1["unit"] == "F" and c2 is None))
        rec = s.read("F")
        rec["lease_until"] = "2000-01-01T00:00:00Z"
        s.write(rec)
        c3 = s.claim("agent-3")
        checks.append(("an expired lease returns the unit", c3 and c3["unit"] == "F"))
        r = s.report("F", "done", "typed by hand")
        checks.append(("a report still passes the validator", r["status"] == "failed"
                       and r["note"].startswith("validator")))
        try:
            s.path("../x")
            checks.append(("unit ids cannot leave the job folder", False))
        except ValueError:
            checks.append(("unit ids cannot leave the job folder", True))
    bad = 0
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
        bad += not ok
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="The swarm harness (docs/swarm_method.md).")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("cmd", nargs="?", choices=["plan", "run", "claim", "report", "reset", "board",
                                               "verify", "merge"])
    ap.add_argument("job", nargs="?")
    ap.add_argument("unit", nargs="?")
    ap.add_argument("--workers", type=int)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--worker", default="agent")
    ap.add_argument("--status")
    ap.add_argument("--note", default="")
    ap.add_argument("--failed", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.cmd or not a.job:
        ap.print_help()
        return 2
    s = Swarm(load_job(a.job))
    if a.cmd == "plan":
        print(f"{s.plan()} units queued")
    elif a.cmd == "run":
        print(board_text(s.run(a.workers, a.limit)))
    elif a.cmd == "claim":
        if s.paused():
            print(json.dumps({"paused": True}))
            return 3
        c = s.claim(a.worker)
        print(json.dumps(c or {"unit": None}))
        return 0 if c else 1
    elif a.cmd == "report":
        if not a.unit or not a.status:
            ap.error("report needs UNIT and --status")
        print(json.dumps(s.report(a.unit, a.status, a.note)))
    elif a.cmd == "reset":
        print(f"{s.reset(a.unit, a.failed)} units back in the queue")
    elif a.cmd == "board":
        b = s.board()
        print(board_text(b))
        print(f"board: {os.path.relpath(os.path.join(s.dir, 'board.html'), ROOT)}")
    elif a.cmd == "verify":
        print(board_text(s.verify()))
    elif a.cmd == "merge":
        status, note = s.merge()
        print(f"merge {status}: {note}")
        return 0 if status == "done" else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
