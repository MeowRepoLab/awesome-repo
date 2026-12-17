#!/usr/bin/env python3
"""Fetch upstream READMEs and extract auditable prerequisite evidence.

This intentionally does not invent requirements.  It saves the exact lines
that mention installation prerequisites so a guide can cite them before a
human-readable note is published.
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import UTC, datetime
from pathlib import Path


KEYWORDS = re.compile(
    r"\b(requirements?|prerequisites?|dependencies|supported|docker|compose|node(?:\.js)?|python|"
    r"rust|cargo|golang|\bgo\b|java|gpu|cuda|memory|ram|postgres|redis|mysql|sqlite|"
    r"kubernetes|linux|macos|windows)\b",
    re.IGNORECASE,
)


def fetch_readme(repo: str) -> tuple[str, str]:
    for branch in ("main", "master"):
        url = f"https://raw.githubusercontent.com/{repo}/{branch}/README.md"
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                return url, response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            if exc.code != 404:
                raise
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/readme",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "MeowRepoLab-catalog-audit"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
        if data.get("encoding") == "base64" and data.get("content"):
            return str(data.get("download_url") or data.get("html_url")), base64.b64decode(data["content"]).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"README lookup failed: HTTP {exc.code}") from exc
    raise RuntimeError("README content was not available from the repository API")


def evidence_lines(readme: str) -> list[str]:
    lines: list[str] = []
    for raw in readme.splitlines():
        clean = re.sub(r"\s+", " ", raw).strip()
        if 20 <= len(clean) <= 220 and KEYWORDS.search(clean):
            lines.append(clean)
        if len(lines) == 24:
            break
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect upstream README evidence for guide requirements.")
    parser.add_argument("--hub-dir", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--episodes", help="Optional comma-separated episode numbers to audit")
    args = parser.parse_args()

    catalog = json.loads((args.hub_dir / "catalog" / "repositories.json").read_text(encoding="utf-8"))
    report = {"checkedAt": datetime.now(UTC).isoformat(), "repositories": []}
    selected = {part.strip().zfill(3) for part in args.episodes.split(",")} if args.episodes else None
    entries = [item for item in catalog["repositories"] if selected is None or str(item["episode"]).zfill(3) in selected]
    for index, entry in enumerate(entries, start=1):
        repo = entry["repo"]
        try:
            url, readme = fetch_readme(repo)
            report["repositories"].append(
                {
                    "episode": entry["episode"],
                    "repo": repo,
                    "source": url,
                    "evidence": evidence_lines(readme),
                }
            )
            print(f"[{index:03d}/{len(entries):03d}] OK   {repo}")
        except (OSError, urllib.error.URLError, RuntimeError) as exc:
            report["repositories"].append({"episode": entry["episode"], "repo": repo, "error": str(exc)})
            print(f"[{index:03d}/{len(entries):03d}] FAIL {repo}: {exc}", file=sys.stderr)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if all("error" not in item for item in report["repositories"]) else 1


if __name__ == "__main__":
    sys.exit(main())
