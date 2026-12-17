# Episode 004 — n8n-io/n8n

> **★ 214,308 stars** · `TypeScript` · `Sustainable Use` · Official Repo: [n8n-io/n8n](https://github.com/n8n-io/n8n)

Fair-code workflow automation platform with native AI agents and 1,500+ integrations

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Self-hosted workflow automation with integrations, AI nodes, and custom code

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/n8n-io/n8n/master/README.md) — checked 2026-12-17.
- **Check first:** Code When You Need It: Combine visual building with JavaScript, Python, and npm packages for advanced AI workflows
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  docker.n8n.io/n8nio/n8n
```

**Flag & Command Breakdown:**
- `-p 5678:5678` — Opens n8n visual editor port
- `-v n8n_data` — Prevents losing API keys on exit

## ✅ Key Highlights

- No per-execution SaaS markup when self-hosted
- You still pay for your own VPS or server hosting
- Connect OpenAI, Claude, Google, or local models

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [n8n-io/n8n](https://github.com/n8n-io/n8n)
