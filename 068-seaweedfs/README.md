# 068 — seaweedfs/seaweedfs

> **★ 36,625 stars** · `Go` · `Apache-2.0` · Official Repo: [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs)

SeaweedFS is a distributed storage system for object storage (S3), file systems, Iceberg table buckets, and Lance vector buckets, designed to handle billions of files with O(1) disk access and effortless horizontal scaling.

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Distributed storage system for files, objects, and large-scale data

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/seaweedfs/seaweedfs/master/README.md) — checked 2026-12-17.
- **Check first:** Nothing rebalances until you ask it to. Throughput is a filer or S3 gateway; they are stateless, so run as many as you need behind a load balancer. [Production Setup][ProductionSetup] walks through a multi-node cluster
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
curl -fsSL https://raw.githubusercontent.com/seaweedfs/seaweedfs/master/install.sh | bash
docker run -p 8333:8333 -v weed-data:/data -e AWS_ACCESS_KEY_ID=admin -e AWS_SECRET_ACCESS_KEY=secret -e S3_BUCKET=my-bucket chrislusf/seaweedfs
docker compose -f seaweedfs-compose.yml -p seaweedfs up
helm repo add seaweedfs https://seaweedfs.github.io/seaweedfs/helm
```

**Command & Flag Notes:**
- `-p <host>:<container>` — Maps container ports to localhost
- `-v` — Mounts a persistent volume/directory so data survives restarts
- `curl ... | sh` — Official standalone installer script (inspect script before piping)

## ✅ Key Highlights

- Core focus areas: `blob-storage, cloud-drive, distributed-file-system, distributed-storage, erasure-coding`
- Primary stack: `Go` · License: `Apache-2.0` (verify license terms before commercial/team adoption)
- Official documentation & releases: https://seaweedfs.com

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs)
