# Episode 005 — firecrawl/firecrawl

> **★ 220,887 stars** · `TypeScript` · `AGPL-3.0` · Official Repo: [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)

Turn any dynamic website into clean LLM-ready Markdown, JSON, and MCP data

## 📺 Video Tutorials

- **YouTube Short (Quick Overview):** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)
- **Full Setup Walkthrough:** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)

## 🧭 Setup Flow

```mermaid
flowchart LR
    S1["1. Fetch & Render JS"]
    S2["2. Strip Noise"]
    S1 --> S2
    S3["3. Output Markdown / MCP"]
    S2 --> S3
```

### Step 1: Fetch & Render JS
Handles dynamic SPAs cleanly

```bash
firecrawl scrape <url>
```

### Step 2: Strip Noise
Drops ads, menus & scripts

```bash
--only-main-content
```

### Step 3: Output Markdown / MCP
Saves tokens in your LLM context

```bash
Python / JS / CLI / MCP
```

## ⚡ Quick Install Commands

```bash
npx -y firecrawl-cli@latest scrape https://firecrawl.dev
firecrawl search "open source ai" --limit 5
```

**Flag & Command Breakdown:**
- `npx -y` — Try instantly with no API key
- `--only-main-content` — Strips navbars & boilerplate

## ✅ Key Highlights

- 1,000 free keyless credits via CLI & MCP
- Python, Node.js, cURL & CLI SDKs
- Self-hostable server inside the repo

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
