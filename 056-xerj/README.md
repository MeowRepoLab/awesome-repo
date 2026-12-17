# 056 — xerj-org/xerj

> **★ 27,504 stars** · `Rust` · `Apache-2.0` · Official Repo: [xerj-org/xerj](https://github.com/xerj-org/xerj)

AI search engine and MCP server for bots and agents. One Rust binary indexes code, docs, logs, JSONL/CSV and PDFs for BM25 full-text, vector and hybrid search, code search without grep, agent memory and RAG. Elasticsearch-compatible API; Corpus Hub serves hundreds of reference memory corpora.

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Rust search and MCP server for code, documents, logs, and agent memory

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/xerj-org/xerj/main/README.md) — checked 2026-12-17.
- **Check first:** ![Agent memory](https://xerj.org/docs/recipes/agentic-memory.html)
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
curl -fsSL https://xerj.org/get | sh -s -- --with-model
curl -s localhost:9200/_facts | grep -o '"state":"loaded"'
```

**Command & Flag Notes:**
- `curl ... | sh` — Official standalone installer script (inspect script before piping)

## ✅ Key Highlights

- Core focus areas: `agent-memory, ai-agents, bm25, claude-code, cli`
- Primary stack: `Rust` · License: `Apache-2.0` (verify license terms before commercial/team adoption)
- Official documentation & releases: https://xerj.org

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [xerj-org/xerj](https://github.com/xerj-org/xerj)
