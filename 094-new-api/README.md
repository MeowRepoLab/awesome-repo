# 094 — QuantumNous/new-api

> **★ 53,637 stars** · `Go` · `AGPL-3.0` · Official Repo: [QuantumNous/new-api](https://github.com/QuantumNous/new-api)

Open-source AI gateway. Self-hosted LLM gateway with OpenAI-, Claude- and Gemini-compatible APIs, model routing, access control, usage tracking and cost accounting.

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Self-hosted LLM gateway for routing, access control, and usage tracking

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/QuantumNous/new-api/main/README.md) — checked 2026-12-17.
- **Check first:** docker compose up -d
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
docker run --name new-api -d --restart unless-stopped -p 127.0.0.1:3000:3000 -e TZ=Asia/Shanghai -v "$(pwd)/data:/data" calciumion/new-api:latest
curl --fail-with-body http://localhost:3000/v1/models -H "Authorization: Bearer ${NEW_API_KEY}"
git clone https://github.com/QuantumNous/new-api.git
docker compose up -d
```

**Command & Flag Notes:**
- `-d` — Runs containers in detached background mode
- `-p <host>:<container>` — Maps container ports to localhost
- `-v` — Mounts a persistent volume/directory so data survives restarts

## ✅ Key Highlights

- Core focus areas: `ai-gateway, api-management, claude, deepseek, gemini`
- Primary stack: `Go` · License: `AGPL-3.0` (verify license terms before commercial/team adoption)
- Official documentation & releases: https://www.newapi.ai

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [QuantumNous/new-api](https://github.com/QuantumNous/new-api)
