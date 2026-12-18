#!/usr/bin/env python3
"""Render source-backed requirements notes into every numbered setup guide.

The generated block carries an upstream README link, the retrieval date, and
one short prerequisite signal taken verbatim from that README.  It avoids
inventing compatibility claims when a project changes its install process.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


BLOCK_START = "<!-- MEOWREPOLAB_REQUIREMENTS_START -->"
BLOCK_END = "<!-- MEOWREPOLAB_REQUIREMENTS_END -->"
STRONG_SIGNAL = re.compile(
    r"\b(you need|requires?|must|prerequisites?|at least|minimum|install .+ first|"
    r"supported (?:on|platform)|node\.js|python \d|docker|docker compose|cuda|gpu|"
    r"memory|ram|postgres|redis|kubernetes)\b",
    re.IGNORECASE,
)
SUMMARY_ROW = re.compile(r"^\| `(?P<episode>\d{3})` \| .*? \| (?P<summary>.*?) \| \[📂", re.MULTILINE)


def plain_text(text: str) -> str:
    text = re.sub(r"!?(?:\[([^\]]*)\])\([^)]*\)", r"\1", text)
    text = re.sub(r"^\s*>\s?", "", text)
    text = re.sub(r"[`*_#|]", "", text)
    return re.sub(r"\s+", " ", text).strip(" -:.")


def choose_signal(evidence: list[str]) -> str:
    clean = [plain_text(line) for line in evidence if not re.match(r"^\s*(?:!\[|[-*]\s*\[)", line)]
    clean = [
        line for line in clean
        if "<" not in line and "badge" not in line.lower()
        and not re.search(r"\b(?:type|run|install|use|see|following|below)\s*:?$", line, re.IGNORECASE)
        and not line.startswith("!")
    ]
    candidates = [line for line in clean if STRONG_SIGNAL.search(line) and 18 <= len(line) <= 230]
    if candidates:
        def score(line: str) -> int:
            lower = line.lower()
            return (
                100 * int(bool(re.search(r"\byou (?:need|must)|requires?|at least|minimum|prerequisites?\b", lower)))
                + 10 * int(bool(re.search(r"node\.js|python \d|docker compose|cuda|gpu|memory|ram", lower)))
                - 20 * int(lower.startswith(("self-host", "run with", "install")))
            )
        return max(candidates, key=score)
    for line in clean:
        if 18 <= len(line) <= 180:
            return line
    return "Review the upstream installation guide for the current platform and runtime requirements."


def make_block(best_for: str, source: str, checked_at: str, evidence: list[str]) -> str:
    signal = choose_signal(evidence)
    return "\n".join(
        [
            BLOCK_START,
            "## ✅ Best For",
            "",
            best_for,
            "",
            "## ⚙️ Requirements & Notes",
            "",
            f"- **Verified upstream:** [Official README]({source}) — checked {checked_at}.",
            f"- **Check first:** {signal}",
            "- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.",
            BLOCK_END,
        ]
    )


def replace_block(path: Path, block: str) -> None:
    content = path.read_text(encoding="utf-8")
    if BLOCK_START in content or BLOCK_END in content:
        if BLOCK_START not in content or BLOCK_END not in content:
            raise ValueError(f"Incomplete requirements anchors in {path}")
        before, rest = content.split(BLOCK_START, 1)
        _, after = rest.split(BLOCK_END, 1)
        path.write_text(before.rstrip() + "\n\n" + block + "\n" + after.lstrip(), encoding="utf-8")
        return
    marker = "## ⚡ Quick Install Commands"
    if marker not in content:
        raise ValueError(f"Missing Quick Install Commands section in {path}")
    before, after = content.split(marker, 1)
    path.write_text(before.rstrip() + "\n\n" + block + "\n\n" + marker + after, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Add source-backed requirements notes to setup guides.")
    parser.add_argument("--hub-dir", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--evidence", type=Path, action="append", required=True, help="JSON produced by audit_requirements.py; may be supplied more than once")
    parser.add_argument("--episodes", help="Comma-separated episode numbers to update; defaults to episodes present in evidence")
    parser.add_argument("--allow-incomplete", action="store_true", help="Skip guides without an upstream evidence record")
    args = parser.parse_args()

    evidence_docs = [json.loads(path.read_text(encoding="utf-8")) for path in args.evidence]
    records = {
        str(item["episode"]).zfill(3): (item, document["checkedAt"][:10])
        for document in evidence_docs
        for item in document["repositories"]
    }
    selected = {part.strip().zfill(3) for part in args.episodes.split(",")} if args.episodes else set(records)
    master_readme = (args.hub_dir / "README.md").read_text(encoding="utf-8")
    summaries = {match.group("episode"): plain_text(match.group("summary")) for match in SUMMARY_ROW.finditer(master_readme)}
    missing: list[str] = []
    updated = 0
    for guide in sorted(args.hub_dir.glob("[0-9][0-9][0-9]-*/README.md")):
        episode = guide.parent.name[:3]
        if episode not in selected:
            continue
        record_data = records.get(episode)
        if not record_data or record_data[0].get("error"):
            missing.append(episode)
            continue
        record, checked_at = record_data
        best_for = summaries.get(episode, "Users who need the capability described in the upstream project documentation.")
        replace_block(guide, make_block(best_for, record["source"], checked_at, record.get("evidence", [])))
        updated += 1
    if missing and not args.allow_incomplete:
        print("[FAIL] Missing verified upstream evidence for episodes: " + ", ".join(missing))
        return 1
    print(f"[OK] Updated {updated} guides with source-backed requirements notes.")
    if missing:
        print("[WARN] Skipped unverified episodes: " + ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
