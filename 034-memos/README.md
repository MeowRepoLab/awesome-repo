# 034 — usememos/memos

> **★ 65,133 stars** · `Go` · `MIT` · Official Repo: [usememos/memos](https://github.com/usememos/memos)

Memos is an open-source, self-hosted note-taking app that brings your everyday thoughts together in a personal timeline. Your data stays yours, and you choose what to keep private or share.

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Self-hosted private notes and personal knowledge timeline

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/usememos/memos/main/README.md) — checked 2026-12-17.
- **Check first:** Other ways to run Memos, including Docker Compose, Kubernetes, and a plain binary, are in the deployment guide
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
docker run -d --name memos -p 5230:5230 -v ~/.memos:/var/opt/memos neosmemo/memos:stable
```

**Command & Flag Notes:**
- `-d` — Runs containers in detached background mode
- `-p <host>:<container>` — Maps container ports to localhost
- `-v` — Mounts a persistent volume/directory so data survives restarts

## ✅ Key Highlights

- Core focus areas: `docker, foss, go, markdown, memo`
- Primary stack: `Go` · License: `MIT` (verify license terms before commercial/team adoption)
- Official documentation & releases: https://usememos.com

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [usememos/memos](https://github.com/usememos/memos)
