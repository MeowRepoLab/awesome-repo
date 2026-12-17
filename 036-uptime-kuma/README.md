# 036 — louislam/uptime-kuma

> **★ 95,643 stars** · `JavaScript` · `MIT` · Official Repo: [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma)

A fancy self-hosted monitoring tool

## ⚡ Quick Install Commands

```bash
curl -o compose.yaml https://raw.githubusercontent.com/louislam/uptime-kuma/master/compose.yaml
docker compose up -d
docker run -d --restart=always -p 3001:3001 -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:2
docker run ... -p 127.0.0.1:3001:3001 ...
```

**Command & Flag Notes:**
- `-d` — Runs containers in detached background mode
- `-p <host>:<container>` — Maps container ports to localhost
- `-v` — Mounts a persistent volume/directory so data survives restarts

## ✅ Key Highlights

- Core focus areas: `docker, monitor, monitoring, responsive, self-hosted`
- Primary stack: `JavaScript` · License: `MIT` (verify license terms before commercial/team adoption)
- Official documentation & releases: https://uptime.kuma.pet

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma)
