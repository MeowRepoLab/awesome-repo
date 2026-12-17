# 092 — harness/harness

> **★ 39,114 stars** · `Go` · `Apache-2.0` · Official Repo: [harness/harness](https://github.com/harness/harness)

Harness Open Source is an end-to-end developer platform with Source Control Management, CI/CD Pipelines, Hosted Developer Environments, and Artifact Registries.

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Developer platform for source control, CI/CD, environments, and artifacts

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/harness/harness/main/README.md) — checked 2026-12-17.
- **Check first:** This project supports all operating systems and architectures supported by Go. This means you can build and run the system on your machine; docker containers are not required for local development and testing
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
docker run -d -p 3000:3000 -p 3022:3022 -v /var/run/docker.sock:/var/run/docker.sock -v /tmp/harness:/data --name harness --restart always harness/harness
```

**Command & Flag Notes:**
- `-d` — Runs containers in detached background mode
- `-p <host>:<container>` — Maps container ports to localhost
- `-v` — Mounts a persistent volume/directory so data survives restarts

## ✅ Key Highlights

- Core focus areas: `build-automation, build-pipelines, ci, ci-cd, code-repository`
- Primary stack: `Go` · License: `Apache-2.0` (verify license terms before commercial/team adoption)
- Official documentation & releases: https://www.harness.io/open-source

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [harness/harness](https://github.com/harness/harness)
