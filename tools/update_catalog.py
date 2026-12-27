#!/usr/bin/env python3
"""Validate category metadata and render the collapsible README topic index.

The master episode table remains the only source for repository text.  This
tool stores exactly one category per episode in ``catalog/repositories.json``
and generates the separate, collapsible browse block from that metadata.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path


TABLE_START = "<!-- MEOWREPOLAB_TABLE_START -->"
TABLE_END = "<!-- MEOWREPOLAB_TABLE_END -->"
CATEGORIES_START = "<!-- MEOWREPOLAB_CATEGORIES_START -->"
CATEGORIES_END = "<!-- MEOWREPOLAB_CATEGORIES_END -->"
FOOTER_START = "<!-- MEOWREPOLAB_FOOTER_START -->"
FOOTER_END = "<!-- MEOWREPOLAB_FOOTER_END -->"
ROW_RE = re.compile(
    r"^\| `(?P<episode>\d{3})` \| \[(?P<repo>[^\]]+)\].*? \| "
    r"(?P<summary>.*?) \| (?P<setup>\[📂 .*?\]\(\./.*?/README\.md\)) \|$"
)
TABLE_HEADER = "| # | Repository | What It Does | Setup Folder |\n| :--- | :--- | :--- | :--- |"
MAX_SUMMARY_WORDS = 15
MIN_SUMMARY_WORDS = 7
LEGACY_SUMMARIES = {
    "001": "Fast Python package, environment, and project manager with universal lockfiles.",
    "002": "Self-hosted chat interface for Ollama, local models, and compatible APIs.",
    "003": "Visual platform for AI apps, RAG pipelines, and workflow APIs.",
    "004": "Self-hosted workflow automation with integrations, AI nodes, and custom code.",
    "005": "Extract dynamic websites into clean Markdown, JSON, and LLM-ready data.",
    "006": "Reverse-engineering toolkit for analyzing applications, behavior, and native binaries.",
    "007": "Fast directory jumper that learns your most-used paths.",
    "008": "Production container orchestration platform for deploying and managing distributed applications.",
    "009": "AI agent platform for research, content, sales, and operations workflows.",
    "010": "Local AI job-search agent for finding roles and tailoring applications.",
    "011": "WiFi-based spatial sensing for presence detection and vital-sign monitoring.",
    "012": "TypeScript framework for building scalable Node.js APIs and backend services.",
    "013": "Converts office files and documents into clean Markdown.",
    "014": "Real-time intelligence dashboard for geopolitics, markets, risks, and global events.",
    "015": "Command-line downloader for video and audio from many sites.",
    "016": "Modern Windows terminal emulator and console host.",
    "017": "Tool-using AI agent with memory designed to improve through long-running work.",
    "018": "In-memory data platform for caching, real-time data, search, and vectors.",
    "019": "AI-powered penetration tester for finding and fixing application vulnerabilities.",
    "020": "Browser UI for running Stable Diffusion image generation locally.",
    "021": "Cross-browser end-to-end testing and browser automation framework.",
    "022": "Workflow orchestration platform for scheduling, authoring, and monitoring data pipelines.",
    "023": "Configurable Zsh framework with plugins, themes, and updates.",
    "024": "Command-line client for managing Google Workspace APIs and resources.",
    "025": "Cloud-native reverse proxy and load balancer for containerized applications.",
    "026": "API and AI gateway for routing, security, and observability.",
    "027": "Self-hosted PDF editing, conversion, and document-processing toolkit.",
    "028": "Fast search engine with hybrid and AI-powered search.",
    "029": "Web server with automatic HTTPS and modern protocol support.",
    "030": "Visual builder for AI agents, RAG pipelines, and deployments.",
    "031": "Monitoring system and time-series database for infrastructure metrics.",
    "032": "Browser testing framework for reliable end-to-end tests.",
    "033": "Command-line benchmark tool for measuring program speed.",
    "034": "Self-hosted private notes and personal knowledge timeline.",
    "035": "Visual platform for building internal tools, dashboards, apps, and workflows.",
    "036": "Self-hosted uptime monitoring, alerts, and public status dashboard.",
    "037": "Run and manage local language models on your machine.",
    "038": "Self-hosted personal AI assistant and multi-agent task harness.",
    "039": "Persistent code intelligence graph for AI agents and developers.",
    "040": "AI web and API pentester that validates exploit paths.",
    "041": "Cross-platform asynchronous I/O library for high-performance networking.",
    "042": "Toolkit for specification-driven development, planning, and implementation workflows.",
    "043": "Self-hosted agents for monitoring, automation, and event-driven actions.",
    "044": "JavaScript testing framework with snapshots and mocking.",
    "045": "Multi-agent orchestration toolkit for Claude Code teams.",
    "046": "Computer-use command-line interface for AI agents across desktop workflows.",
    "047": "Faster local training and inference for LLMs and diffusion models.",
    "048": "Machine-learning library for transformer models across text, vision, audio, and multimodal tasks.",
    "049": "Document indexing system for vectorless, reasoning-based RAG.",
    "050": "Git-friendly API client for testing and exploring APIs.",
    "051": "Commerce platform for headless stores, services, and developer workflows.",
    "052": "Node-based interface for building Stable Diffusion workflows locally.",
    "053": "Test, red-team, and evaluate prompts, agents, and RAG systems.",
    "054": "Automates faceless video creation workflows for online content.",
    "055": "Terminal-based Gemini AI agent for developer workflows.",
    "056": "Rust search and MCP server for code, documents, logs, and agent memory.",
    "057": "Self-hosted AI penetration testing system with evidence-backed findings.",
    "058": "Self-hosted PaaS for deploying applications, databases, and services.",
    "059": "Builds queryable knowledge graphs from codebases, docs, schemas, and PDFs.",
    "060": "Type-safe ORM and database toolkit for TypeScript applications.",
    "061": "Vector database and search engine for AI applications.",
    "062": "Fast port scanner for network reconnaissance and host discovery.",
    "063": "Node.js process manager with clustering and load balancing.",
    "064": "Autonomous research agent that gathers and synthesizes web information.",
    "065": "AI development platform for autonomous coding agents.",
    "066": "Python library for rich terminal formatting and output.",
    "067": "Rust library for building terminal user interfaces.",
    "068": "Distributed storage system for files, objects, and large-scale data.",
    "069": "Framework for building applications with LLMs and agents.",
    "070": "Personal AI assistant supporting multiple chat channels.",
    "071": "Agent memory SDK for persistent knowledge and retrieval.",
    "072": "Python framework for data apps and interactive dashboards.",
    "073": "Self-hosted website change monitoring and alerting tool.",
    "074": "CLI proxy that reduces LLM token use in developer commands.",
    "075": "Command-line cheat sheets for common tools and languages.",
    "076": "Rust coding-agent harness for high-throughput multi-agent workflows.",
    "077": "Engine for continuous ingestion, hybrid search, alerts, and monitoring.",
    "078": "Interactive terminal UI for managing Kubernetes clusters and workloads.",
    "079": "Local proxy and skill for reducing coding-agent token use.",
    "080": "Open-source computer-use drivers, sandboxes, and evaluation benchmarks.",
    "081": "All-in-one website analysis and OSINT toolkit for security checks.",
    "082": "Visual platform for background AI agents and business workflows.",
    "083": "Command-line fuzzy finder for files, history, and lists.",
    "084": "Coding agent with IDE integration and configurable tools.",
    "085": "Lightweight Kubernetes distribution for edge and small environments.",
    "086": "No-code RAG server that keeps answers synchronized with documents.",
    "087": "Multi-agent framework for finance research and market analysis.",
    "088": "Browser-based database diagram editor and SQL generator.",
    "089": "High-performance web server and reverse proxy for production traffic.",
    "090": "Rust coding agent for terminal, web, desktop, and multi-agent teams.",
    "091": "Record, share, and replay terminal sessions in the browser.",
    "092": "Developer platform for source control, CI/CD, environments, and artifacts.",
    "093": "Secrets management platform for applications, certificates, and AI agents.",
    "094": "Self-hosted LLM gateway for routing, access control, and usage tracking.",
    "095": "Self-hosted coding agent configurable across models, tools, and execution environments.",
    "096": "Static analysis tool for shell scripts and portability errors.",
    "097": "Vulnerability scanner for infrastructure and applications using YAML templates.",
    "098": "SDK for building conversational chatbots and RPA automations.",
    "099": "High-performance time-series database for industrial IoT data.",
    "100": "Minimal Node.js test runner for fast test suites."
}


def load_catalog(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"Missing catalog metadata: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path}: {exc}") from exc


def master_rows(readme_path: Path) -> dict[str, dict[str, str]]:
    content = readme_path.read_text(encoding="utf-8")
    if TABLE_START not in content or TABLE_END not in content:
        raise ValueError("README is missing the master-table anchor comments.")
    body = content.split(TABLE_START, 1)[1].split(TABLE_END, 1)[0]
    rows: dict[str, dict[str, str]] = {}
    for line in body.splitlines():
        match = ROW_RE.match(line.strip())
        if not match:
            continue
        episode = match.group("episode")
        if episode in rows:
            raise ValueError(f"Duplicate episode {episode} in the master table.")
        rows[episode] = {
            "repo": match.group("repo"),
            "summary": match.group("summary"),
            "prefix": line[: match.start("summary")].rstrip(),
            "suffix": line[match.end("summary") :].lstrip(),
            "guide": match.group("setup").rsplit("](", 1)[1][:-1],
        }
    if not rows:
        raise ValueError("The master table has no episode rows.")
    return rows


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9]+(?:[’'-][A-Za-z0-9]+)*", text))


def clean_summary(episode: str, text: str) -> str:
    """Make legacy table text compact without treating URLs as repository summaries."""
    if episode in LEGACY_SUMMARIES:
        return LEGACY_SUMMARIES[episode]
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"(?:Join our )?Discord:?.*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s+", " ", text).strip(" .,:;-–—")
    words = list(re.finditer(r"[A-Za-z0-9]+(?:[’'-][A-Za-z0-9]+)*", text))
    if len(words) <= MAX_SUMMARY_WORDS:
        return text
    return text[: words[MAX_SUMMARY_WORDS - 1].end()].rstrip(" ,;:-–—") + "."


def entry_summary(entry: dict, row: dict[str, str]) -> str:
    return str(entry.get("summary") or clean_summary(str(entry["episode"]).zfill(3), row["summary"])).strip()


def validate_summary(episode: str, summary: str) -> str | None:
    if not summary:
        return f"Episode {episode} needs a concise summary."
    if word_count(summary) < MIN_SUMMARY_WORDS:
        return f"Episode {episode} summary has {word_count(summary)} words; use {MIN_SUMMARY_WORDS}–{MAX_SUMMARY_WORDS} clear words."
    if word_count(summary) > MAX_SUMMARY_WORDS:
        return f"Episode {episode} summary has {word_count(summary)} words; maximum is {MAX_SUMMARY_WORDS}."
    if re.search(r"https?://|discord", summary, flags=re.IGNORECASE):
        return f"Episode {episode} summary must not contain a URL or Discord invite."
    return None


def validate(hub_dir: Path, catalog: dict, rows: dict[str, dict[str, str]]) -> list[str]:
    issues: list[str] = []
    categories = catalog.get("categories")
    entries = catalog.get("repositories")
    if not isinstance(categories, list) or not 5 <= len(categories) <= 6:
        return ["catalog.categories must contain 5 or 6 broad categories."]
    if not isinstance(entries, list):
        return ["catalog.repositories must be a list."]

    category_ids: set[str] = set()
    for category in categories:
        category_id = str(category.get("id", ""))
        if not re.fullmatch(r"[a-z0-9-]+", category_id):
            issues.append(f"Invalid category id: {category_id!r}")
        elif category_id in category_ids:
            issues.append(f"Duplicate category id: {category_id}")
        else:
            category_ids.add(category_id)
        if not str(category.get("title", "")).strip() or not str(category.get("description", "")).strip():
            issues.append(f"Category {category_id!r} needs a title and description.")

    by_episode: dict[str, dict] = {}
    community_issues: set[int] = set()
    for entry in entries:
        episode = str(entry.get("episode", "")).zfill(3)
        if "community_issue" in entry:
            number = entry["community_issue"]
            if type(number) is not int or number <= 0 or number in community_issues:
                issues.append(f"Episode {episode} needs a unique positive community issue number.")
            else:
                community_issues.add(number)
        category = str(entry.get("category", ""))
        repo = str(entry.get("repo", ""))
        if episode in by_episode:
            issues.append(f"Episode {episode} appears more than once in catalog.repositories.")
            continue
        by_episode[episode] = entry
        if category not in category_ids:
            issues.append(f"Episode {episode} uses unknown category {category!r}.")
        if episode not in rows:
            issues.append(f"Episode {episode} exists in the catalog but not in the master table.")
        elif repo != rows[episode]["repo"]:
            issues.append(f"Episode {episode} repo mismatch: catalog={repo!r}, table={rows[episode]['repo']!r}.")
        elif (summary_issue := validate_summary(episode, entry_summary(entry, rows[episode]))):
            issues.append(summary_issue)

    missing = sorted(set(rows) - set(by_episode))
    if missing:
        issues.append("Episodes missing a category: " + ", ".join(missing))

    for episode in rows:
        folders = list(hub_dir.glob(f"{episode}-*"))
        if len(folders) != 1 or not (folders[0] / "README.md").exists():
            issues.append(f"Episode {episode} must have exactly one numbered guide folder with README.md.")
    return issues


def render_row(episode: str, entry: dict, row: dict[str, str]) -> str:
    return f"{row['prefix']} {entry_summary(entry, row)} {row['suffix']}"


def render_master_block(catalog: dict, rows: dict[str, dict[str, str]]) -> str:
    entries = {str(item["episode"]).zfill(3): item for item in catalog["repositories"]}
    rendered_rows = [render_row(episode, entries[episode], rows[episode]) for episode in sorted(rows)]
    return f"{TABLE_START}\n{TABLE_HEADER}\n" + "\n".join(rendered_rows) + f"\n{TABLE_END}"


def render_block(catalog: dict, rows: dict[str, dict[str, str]]) -> str:
    entries_by_episode = {str(item["episode"]).zfill(3): item for item in catalog["repositories"]}
    category_entries: dict[str, list[tuple[str, str]]] = {item["id"]: [] for item in catalog["categories"]}
    for entry in catalog["repositories"]:
        episode = str(entry["episode"]).zfill(3)
        category_entries[entry["category"]].append((episode, render_row(episode, entry, rows[episode])))

    lines = [
        "## 🧭 Browse by Topic",
        "",
        "Use the compact topic lists to find a tool by job. Every repository remains in the master index below, ordered by episode number.",
        "",
        CATEGORIES_START,
    ]
    for category in catalog["categories"]:
        category_id = category["id"]
        entries = sorted(category_entries[category_id])
        lines.extend(
            [
                f'<a id="category-{category_id}"></a>',
                "<details>",
                f"<summary><strong>{category['title']}</strong> — {category['description']} ({len(entries)} repos)</summary>",
                "",
                "| # | Repository | What It Does | Setup Folder |",
                "| :--- | :--- | :--- | :--- |",
            ]
        )
        lines.extend(row for _, row in entries)
        lines.extend(["", "</details>", ""])
    lines.append(CATEGORIES_END)
    return "\n".join(lines)


def replace_category_block(readme_path: Path, rendered: str) -> None:
    content = readme_path.read_text(encoding="utf-8")
    if CATEGORIES_START in content or CATEGORIES_END in content:
        if CATEGORIES_START not in content or CATEGORIES_END not in content:
            raise ValueError("README has an incomplete category-anchor pair.")
        before, rest = content.split(CATEGORIES_START, 1)
        _, after = rest.split(CATEGORIES_END, 1)
        heading = "## 🧭 Browse by Topic"
        heading_pos = before.find(heading)
        if heading_pos >= 0:
            before = before[:heading_pos]
        readme_path.write_text(before.rstrip() + "\n\n" + rendered + "\n\n" + after.lstrip(), encoding="utf-8")
        return
    index_heading = "## 📚 Featured Repositories Index"
    if index_heading not in content:
        raise ValueError("README is missing the Featured Repositories Index heading.")
    before, after = content.split(index_heading, 1)
    readme_path.write_text(before.rstrip() + "\n\n" + rendered + "\n\n" + index_heading + after, encoding="utf-8")


def replace_master_block(readme_path: Path, rendered: str) -> None:
    content = readme_path.read_text(encoding="utf-8")
    before, rest = content.split(TABLE_START, 1)
    _, after = rest.split(TABLE_END, 1)
    readme_path.write_text(before + rendered + after, encoding="utf-8")


def render_footer(catalog: dict, rows: dict) -> str:
    picks = []
    for entry in catalog["repositories"]:
        if "community_issue" not in entry:
            continue
        episode = str(entry["episode"]).zfill(3)
        issue = entry["community_issue"]
        row = rows[episode]
        link = row["guide"]
        picks.append(f"- [#{episode} · {entry['repo']}]({link}) — {entry_summary(entry, row).rstrip('.')}. [Suggestion #{issue}](https://github.com/MeowRepoLab/awesome-repo/issues/{issue})")
    footer = "\n".join(
        [
            FOOTER_START,
            "---",
            "",
            "## Community Picks",
            "",
            "Readers and maintainers suggested these tools. We reproduced the examples in each guide before listing them.",
            "",
            *picks,
            "",
            "## Suggest a Repository",
            "",
            "[Suggest a tool](https://github.com/MeowRepoLab/awesome-repo/issues/new?template=community-pick.md) with a small example and its expected result. [How we review submissions](catalog/README.md#community-picks).",
            "",
            "If a guide helped, a star or a note about what to improve is always welcome. Thanks for visiting MeowRepoLab.",
            FOOTER_END,
        ]
    )
    return footer


def ensure_footer(readme_path: Path, footer: str, counts: str) -> None:
    content = readme_path.read_text(encoding="utf-8").rstrip()
    content = re.sub(r"(?m)^Explore [\d,]+ repositories across [\d,]+ numbered setup guides and [\d,]+ additional", counts, content)
    if FOOTER_START in content or FOOTER_END in content:
        if FOOTER_START not in content or FOOTER_END not in content:
            raise ValueError("README has an incomplete footer-anchor pair.")
        before, rest = content.split(FOOTER_START, 1)
        _, after = rest.split(FOOTER_END, 1)
        content = before.rstrip() + "\n\n" + footer + after
    else:
        content = content.rstrip("- \n") + "\n\n" + footer
    readme_path.write_text(content.rstrip() + "\n", encoding="utf-8")


def add_entry(catalog: dict, rows: dict[str, dict[str, str]], episode: str, category: str, summary: str) -> None:
    episode = episode.zfill(3)
    category_ids = {item["id"] for item in catalog["categories"]}
    if episode not in rows:
        raise ValueError(f"Episode {episode} is not present in the master table.")
    if category not in category_ids:
        raise ValueError(f"Unknown category {category!r}. Choose one of: {', '.join(sorted(category_ids))}")
    entries = catalog["repositories"]
    if any(str(item.get("episode", "")).zfill(3) == episode for item in entries):
        raise ValueError(f"Episode {episode} already has a category; edit catalog/repositories.json instead.")
    if summary_issue := validate_summary(episode, summary):
        raise ValueError(summary_issue)
    entries.append({"episode": episode, "repo": rows[episode]["repo"], "category": category, "summary": summary})
    entries.sort(key=lambda item: int(str(item["episode"])))


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and render awesome-repo's category navigation.")
    parser.add_argument("--hub-dir", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--add", metavar="EPISODE", help="Add a newly indexed episode to the category catalog")
    parser.add_argument("--category", help="Category id used with --add")
    parser.add_argument("--summary", help="Concise 7–15 word index summary used with --add")
    parser.add_argument("--write", action="store_true", help="Write metadata changes and regenerate the README category block")
    args = parser.parse_args()
    if bool(args.add) != bool(args.category) or bool(args.add) != bool(args.summary):
        parser.error("--add, --category, and --summary must be used together.")

    hub_dir = args.hub_dir.resolve()
    readme_path = hub_dir / "README.md"
    catalog_path = hub_dir / "catalog" / "repositories.json"
    try:
        catalog = load_catalog(catalog_path)
        rows = master_rows(readme_path)
        if args.add:
            add_entry(catalog, rows, args.add, args.category, args.summary)
        issues = validate(hub_dir, catalog, rows)
        discovery = hub_dir / "catalog" / "discover"
        names = {item["repo"].casefold() for item in catalog["repositories"]}
        if discovery.is_dir():
            for category in catalog["categories"]:
                topic_path = discovery / (category["id"] + ".md")
                if not topic_path.is_file():
                    issues.append(f"Missing {topic_path}")
                    continue
                for line in topic_path.read_text(encoding="utf-8").splitlines():
                    if not line.startswith("| ["):
                        continue
                    item = re.fullmatch(r"\| \[([\w.-]+/[\w.-]+)\]\(https://github.com/\1\) \| [\w-]+ \| (.+) \|", line)
                    if not item or not 7 <= word_count(html.unescape(item[2])) <= 15:
                        issues.append(f"Invalid discovery row in {topic_path.name}: {line[:70]}")
                        continue
                    name = item[1].casefold()
                    if name in names:
                        issues.append(f"Duplicate {name}. Remove the discovery row when adding a guide.")
                    names.add(name)
            print(f"Directory: {len(names)} unique repositories including {len(rows)} guides.")
        counts = f"Explore {len(names):,} repositories across {len(rows):,} numbered setup guides and {len(names)-len(rows):,} additional"
        if not issues and not args.write:
            content = readme_path.read_text(encoding="utf-8")
            if render_block(catalog, rows) not in content:
                issues.append("Category section is stale. Run update_catalog.py --write.")
            if render_footer(catalog, rows) not in content or counts not in content:
                issues.append("Community Picks or repository counts are stale. Run update_catalog.py --write.")
        if issues:
            for issue in issues:
                print(f"[FAIL] {issue}")
            return 1
        if args.write:
            catalog_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            replace_master_block(readme_path, render_master_block(catalog, rows))
            replace_category_block(readme_path, render_block(catalog, rows))
            ensure_footer(readme_path, render_footer(catalog, rows), counts)
            print(f"[OK] Updated {catalog_path.relative_to(hub_dir)} and README.md")
        else:
            print(f"[OK] {len(rows)} episodes each have exactly one valid category.")
        return 0
    except ValueError as exc:
        print(f"[FAIL] {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
