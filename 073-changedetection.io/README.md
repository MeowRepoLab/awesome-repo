# 073 — dgtlmoon/changedetection.io

> **★ 36,474 stars** · `Python` · `Apache-2.0` · Official Repo: [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io)

Best and simplest tool for website change detection, web page monitoring, and website change alerts. Perfect for tracking content changes, price drops, restock alerts, and website defacement monitoring— MCP included! all for free or enjoy our SaaS plan!

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Self-hosted website change monitoring and alerting tool

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/dgtlmoon/changedetection.io/master/README.md) — checked 2026-12-17.
- **Check first:** With Docker composer, just clone this repository and
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
docker compose up -d
docker run -d --restart always -p "127.0.0.1:5000:5000" -v datastore-volume:/datastore --name changedetection.io docker.io/dgtlmoon/changedetection.io
pip3 install changedetection.io
docker pull dgtlmoon/changedetection.io
```

**Command & Flag Notes:**
- `-d` — Runs containers in detached background mode
- `-p <host>:<container>` — Maps container ports to localhost
- `-v` — Mounts a persistent volume/directory so data survives restarts

## ✅ Key Highlights

- Core focus areas: `back-in-stock, change-alert, change-detection, change-monitoring, monitoring`
- Primary stack: `Python` · License: `Apache-2.0` (verify license terms before commercial/team adoption)
- Official documentation & releases: https://changedetection.io

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io)
