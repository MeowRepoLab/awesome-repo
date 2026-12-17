# 057 — BaaRai/ARTEX

> **★ 44,169 stars** · `Go` · `AGPL-3.0` · Official Repo: [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX)

ARTEX: AI autonomous penetration testing system. Self-hosted, model-agnostic, evidence-backed findings. Community continuation of Autumn-27/ARTEX, AGPL-3.0.

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Self-hosted AI penetration testing system with evidence-backed findings

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/BaaRai/ARTEX/main/README.md) — checked 2026-12-17.
- **Check first:** chain once, then dispatches the next step only when its prerequisites are satisfied by facts
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
git clone https://github.com/BaaRai/ARTEX.git
docker compose build artex artex-runner
docker compose --profile build-only build artex-worker artex-egress-proxy
docker compose up -d
```

**Command & Flag Notes:**
- `-d` — Runs containers in detached background mode
- `git clone` — Clones source locally; check the official README for runtime dependencies

## ✅ Key Highlights

- Core focus areas: `ai, ai-agents, artex, autonomous-agents, bug-bounty`
- Primary stack: `Go` · License: `AGPL-3.0` (verify license terms before commercial/team adoption)
- Source & issue tracker: https://github.com/BaaRai/ARTEX

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX)
