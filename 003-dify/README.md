# Episode 003 — langgenius/dify

> **★ 163,146 stars** · `Python` · `Open Source` · Official Repo: [langgenius/dify](https://github.com/langgenius/dify)

Visual builder for production AI agents, RAG pipelines, and workflow APIs

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Visual platform for AI apps, RAG pipelines, and workflow APIs

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/langgenius/dify/main/README.md) — checked 2026-12-17.
- **Check first:** You need at least 2 CPU cores and 4 GiB of RAM, a running Docker daemon, Docker Compose v2.35.0 or later, and OpenSSL
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
cd dify/docker && cp .env.example .env \
  && openssl rand -hex 32
# Paste generated hex output into DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN in .env
docker compose up -d \
  && docker compose ps --all
```

**Flag & Command Breakdown:**
- `openssl rand -hex 32` — Required sandbox auth token in .env
- `init_permissions` — Verify exit code 0 before install

## ✅ Key Highlights

- Multi-container stack (API, web, worker, Redis & DB)
- Review .env diff cleanly before every upgrade
- Publish as web app, widget, or REST API

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [langgenius/dify](https://github.com/langgenius/dify)
