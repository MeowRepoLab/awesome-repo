# 028 — meilisearch/meilisearch

> **★ 60,233 stars** · `Rust` · `NOASSERTION` · Official Repo: [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch)

A lightning-fast search engine API bringing AI-powered hybrid search to your sites and applications.

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Fast search engine with hybrid and AI-powered search

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/meilisearch/meilisearch/main/README.md) — checked 2026-12-17.
- **Check first:** Option B: Self-host. Run the open-source engine locally with Docker
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
docker run -it --rm -p 7700:7700 -v $(pwd)/meili_data:/meili_data getmeili/meilisearch:latest
curl -L https://install.meilisearch.com | sh
```

**Command & Flag Notes:**
- `-p <host>:<container>` — Maps container ports to localhost
- `-v` — Mounts a persistent volume/directory so data survives restarts
- `--rm` — Automatically removes the temporary container on exit

## ✅ Key Highlights

- Core focus areas: `ai, api, app-search, database, enterprise-search`
- Primary stack: `Rust` · License: `NOASSERTION` (verify license terms before commercial/team adoption)
- Official documentation & releases: https://www.meilisearch.com

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch)
