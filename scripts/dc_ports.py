"""What changed in the data-centers repository, and what of it belongs here
(docs/DATA_CENTER_PORTS.md).

config/data_center_ports.json is the ledger: the data-centers commit the last
scan read up to, and one item per change that renewables could use, with what
was decided about it. Three agents work it: dc-change-scanner finds,
dc-change-translator restates one item in renewables terms, and
dc-change-integrator builds it.

  python scripts/dc_ports.py changes --dc ../data-centers [--since SHA]
      one JSON line per change merged on data-centers' main since the ledger's
      commit: pull request, title, date, files, and the first lines of each
      new script. Scheduled refreshes, pin bumps and research batches are left
      out, and the last line counts them.
  python scripts/dc_ports.py formats --dc ../data-centers
      compares every file both repositories hold byte for byte
      ("shared_files" in the ledger). Exits 1 when one has moved.
  python scripts/dc_ports.py next [--limit N]
      the queued items, highest priority first.
  python scripts/dc_ports.py check
      checks the ledger's shape. tests/test_dc_ports.py runs it.
  python scripts/dc_ports.py scanned --through SHA --on YYYY-MM-DD
      moves the ledger's commit after a scan's items are in it.

It reads git and files only, never the network.
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "config" / "data_center_ports.json"

GOALS = {"R1", "R2", "R3", "R4", "R5", "R6"}
STATUSES = {
    "queued",        # renewables should have it; nothing built yet
    "ported",        # built here; ported_in names the pull request or file
    "covered",       # this repository already does it; target names where
    "shared_first",  # touches a pinned shared file: changes in data-centers first
    "needs_price",   # waits on a decision only Price can make
    "not_ported",    # looked at and left out; reason says why
}
FIELDS = {"id", "from", "idea", "goals", "status", "priority", "target", "reason", "decided_on"}
ITEM_ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PR_REF = re.compile(r"^#\d+$")
SHA = re.compile(r"^[0-9a-f]{40}$")


def load(path: Path = LEDGER) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def errors(ledger: dict) -> list[str]:
    out = []
    if not SHA.match(ledger.get("scanned_through", "")):
        out.append("scanned_through is not a full commit id")
    try:
        date.fromisoformat(ledger.get("scanned_on", ""))
    except ValueError:
        out.append("scanned_on is not a date")
    seen = set()
    for item in ledger.get("items", []):
        name = item.get("id", "?")
        missing = FIELDS - set(item)
        if missing:
            out.append(f"{name}: missing {sorted(missing)}")
            continue
        if not ITEM_ID.match(name):
            out.append(f"{name}: the id is not lower case words joined by hyphens")
        if name in seen:
            out.append(f"{name}: listed twice")
        seen.add(name)
        if item["status"] not in STATUSES:
            out.append(f"{name}: unknown status {item['status']}")
        if not item["from"] or not all(PR_REF.match(r) for r in item["from"]):
            out.append(f"{name}: from lists data-centers pull requests as #123")
        if not item["goals"] or not set(item["goals"]) <= GOALS:
            out.append(f"{name}: goals are R1 to R6")
        if item["priority"] not in (1, 2, 3):
            out.append(f"{name}: priority is 1, 2 or 3")
        if not item["idea"].strip() or not item["reason"].strip():
            out.append(f"{name}: idea and reason are both needed")
        if item["status"] in ("ported", "covered") and not item["target"]:
            out.append(f"{name}: target names the files here that do it")
        if item["status"] == "ported" and not item.get("ported_in"):
            out.append(f"{name}: ported_in names the pull request")
        try:
            date.fromisoformat(item["decided_on"])
        except ValueError:
            out.append(f"{name}: decided_on is not a date")
    return out


def queued(ledger: dict) -> list[dict]:
    """Highest priority first, then the order they were found in."""
    return sorted((i for i in ledger["items"] if i["status"] == "queued"), key=lambda i: i["priority"])


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def first_lines(source: str, limit: int = 400) -> str:
    try:
        doc = ast.get_docstring(ast.parse(source)) or ""
    except SyntaxError:
        return ""
    return " ".join(doc.split())[:limit]


def changes(repo: Path, since: str, head: str, ledger: dict) -> tuple[list[dict], int]:
    """Changes on the first-parent line of head after since, oldest first, and
    how many were left out as routine."""
    noise = [re.compile(p, re.I) for p in ledger["routine_titles"]]
    skip = tuple(ledger["routine_paths"])
    out, left_out = [], 0
    # One git call for the whole range: a merge is compared with its first parent.
    log = git(repo, "log", "--first-parent", "-m", "--reverse", "--name-status", "--no-renames",
              "--format=%x1e%H%x1f%cs%x1f%s%x1f%b%x1f", f"{since}..{head}")
    for record in log.split("\x1e")[1:]:
        sha, day, subject, body, names = record.split("\x1f", 4)
        merge = re.match(r"Merge pull request #(\d+)", subject)
        squash = re.search(r"\(#(\d+)\)$", subject)
        number = (merge or squash).group(1) if (merge or squash) else ""
        title = (body.strip().split("\n")[0] if merge and body.strip() else subject)
        rows = [r.split("\t") for r in names.strip().splitlines()]
        files = [(r[0], r[1]) for r in rows if not r[1].startswith(skip)]
        if any(p.search(title) for p in noise) or not files:
            left_out += 1
            continue
        new = {path: first_lines(git(repo, "show", f"{sha}:{path}"))
               for state, path in files if state == "A" and path.endswith(".py") and "/tests/" not in f"/{path}"}
        out.append({"pr": f"#{number}" if number else "", "commit": sha[:10], "date": day, "title": title,
                    "files": [f"{state} {path}" for state, path in files][:25], "n_files": len(files),
                    "new_scripts": new})
    return out, left_out


def format_drift(repo: Path, head: str, ledger: dict, root: Path = ROOT) -> list[str]:
    out = []
    for pair in ledger["shared_files"]:
        here = (root / pair["here"]).read_bytes()
        got = subprocess.run(["git", "-C", str(repo), "show", f"{head}:{pair['data_centers']}"], capture_output=True)
        if got.returncode:
            out.append(f"{pair['here']}: data-centers has no {pair['data_centers']}")
        elif got.stdout != here:
            out.append(f"{pair['here']}: differs from data-centers {pair['data_centers']}; move the pin ({pair['lock']})")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Data-centers changes to bring into renewables.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("changes", "formats"):
        p = sub.add_parser(name)
        p.add_argument("--dc", type=Path, required=True, help="a data-centers checkout with its history")
        p.add_argument("--head", default="origin/main")
        if name == "changes":
            p.add_argument("--since", default="")
    p = sub.add_parser("next")
    p.add_argument("--limit", type=int, default=0)
    sub.add_parser("check")
    p = sub.add_parser("scanned")
    p.add_argument("--through", required=True)
    p.add_argument("--on", required=True)
    a = ap.parse_args(argv)
    ledger = load()

    if a.cmd == "changes":
        found, left_out = changes(a.dc, a.since or ledger["scanned_through"], a.head, ledger)
        for c in found:
            print(json.dumps(c, ensure_ascii=False))
        through = git(a.dc, "rev-parse", a.head).strip()
        print(json.dumps({"through": through, "changes": len(found), "left_out_as_routine": left_out}))
        return 0
    if a.cmd == "formats":
        drift = format_drift(a.dc, a.head, ledger)
        print("\n".join(drift) or f"{len(ledger['shared_files'])} shared files match")
        return 1 if drift else 0
    if a.cmd == "next":
        items = queued(ledger)
        for item in items[: a.limit or None]:
            print(json.dumps(item, ensure_ascii=False))
        return 0
    if a.cmd == "scanned":
        ledger["scanned_through"], ledger["scanned_on"] = a.through, a.on
    bad = errors(ledger)
    if bad:
        print("\n".join(bad))
        return 1
    if a.cmd == "scanned":
        LEDGER.write_text(json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(ledger['items'])} items, {len(queued(ledger))} queued, scanned through {ledger['scanned_through'][:10]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
