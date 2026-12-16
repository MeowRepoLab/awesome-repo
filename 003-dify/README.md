# Episode 003 — langgenius/dify

> **★ 163,146 stars** · `Python` · `Open Source` · Official Repo: [langgenius/dify](https://github.com/langgenius/dify)

Visual builder for production AI agents, RAG pipelines, and workflow APIs

## 📺 Video Tutorials

- **YouTube Short (Quick Overview):** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)
- **Full Setup Walkthrough:** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)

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
