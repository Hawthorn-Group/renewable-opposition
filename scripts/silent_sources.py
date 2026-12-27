"""
silent_sources.py
-----------------
Which live intake sources have stopped answering.

fetch.py records a failed request and carries on, so that one refused source
never costs the others their run. The run then reports success even when a
source refused every request: Legistar answered 403 to all 33 of ours from
2026-12-08 to 2026-12-22 and nothing said so. This check reads
data/raw/manifest.csv after the fetch and names each source that got nothing
in its last RUNS runs. One bad run is not enough, because GDELT's searches
are refused now and then and answer the week after.

Nothing is removed when a source goes silent. Its earlier copies stay in
data/raw/ and its leads stay in the queue.

intake.yml keeps one open issue (label silent-source) while any source is
silent, and closes it when all of them answer again.

Usage:
    python scripts/silent_sources.py
    python scripts/silent_sources.py --report body.md --github-output "$GITHUB_OUTPUT"

The practice is data-centers' (its meeting feed, #952), restated for this
repository's manifest.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import fetch

RUNS = 2


def silent(manifest: list[dict], source_ids: list[str], runs: int = RUNS) -> list[dict]:
    """The sources whose last `runs` runs (days with a request) all got
    nothing: {source_id, runs, requests, since, last_answer, error}."""
    out = []
    for sid in source_ids:
        days: dict[str, list[dict]] = {}
        for r in manifest:
            if r["source_id"] == sid:
                days.setdefault(r["fetch_date"][:10], []).append(r)
        quiet = []
        for day in sorted(days, reverse=True):
            if any(not r.get("error") for r in days[day]):
                break
            quiet.append(day)
        if len(quiet) < runs:
            continue
        rows = [r for day in quiet for r in days[day]]
        out.append({"source_id": sid, "runs": len(quiet), "requests": len(rows), "since": quiet[-1],
                    "last_answer": max((d for d in days if d not in quiet), default=""),
                    "error": reason(days[quiet[0]][-1]["error"])})
    return out


def reason(error: str) -> str:
    """The error on one line, without the address it repeats."""
    return " ".join(re.sub(r"\s*(?:for url:|\burl:)\s*\S+", "", error or "").split())[:160]


def report(found: list[dict]) -> str:
    if not found:
        return "Every live intake source answered in its last two runs.\n"
    lines = ["The live intake got nothing from these sources. Their earlier copies and leads are kept, "
             "but nothing new from them reaches the review queue.", "",
             "| Source | Silent since | Runs | Requests refused | Last answer | Reason given |",
             "|---|---|---|---|---|---|"]
    for s in found:
        cells = (s["source_id"], s["since"], s["runs"], s["requests"], s["last_answer"] or "never",
                 s["error"].replace("|", "/"))
        lines.append("| " + " | ".join(str(c) for c in cells) + " |")
    lines += ["", "Each source's entry in `config/sources.yaml` says what it reads. If a source has closed for good, "
              "set `active: false` there and name what replaces it. Never work around a block."]
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--report", type=Path, help="Also write the report here.")
    ap.add_argument("--github-output", type=Path, help="Append status and count here.")
    args = ap.parse_args()
    ids = [s["source_id"] for s in fetch.active_sources(fetch.load_sources(fetch.CONFIG_PATH), intake=True)]
    found = silent(fetch.load_manifest(fetch.MANIFEST_PATH), ids)
    text = report(found)
    print(text, end="")
    if args.report:
        args.report.write_text(text, encoding="utf-8")
    if args.github_output:
        with args.github_output.open("a", encoding="utf-8") as f:
            f.write(f"status={'silent' if found else 'ok'}\ncount={len(found)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
