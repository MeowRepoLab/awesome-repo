# Episode 004 — n8n-io/n8n

> **★ 214,296 stars** · `TypeScript` · `Sustainable Use` · Official Repo: [n8n-io/n8n](https://github.com/n8n-io/n8n)

Fair-code AI workflow automation platform with 1,500+ integrations and custom code nodes

## 📺 Video Tutorials

- **YouTube Short (Quick Overview):** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)
- **Full Setup Walkthrough:** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)

## 🧭 Setup Flow

```mermaid
flowchart LR
    S1["1. Create Data Volume"]
    S2["2. Run n8n Container"]
    S1 --> S2
    S3["3. Wire AI & Webhooks"]
    S2 --> S3
```

### Step 1: Create Data Volume
Persists credentials & workflows

```bash
docker volume create n8n_data
```

### Step 2: Run n8n Container
Boots local workflow server

```bash
docker run ... -p 5678:5678
```

### Step 3: Wire AI & Webhooks
Mix visual nodes with JS or Python

```bash
http://localhost:5678
```

## ⚡ Quick Install Commands

```bash
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

**Flag & Command Breakdown:**
- `-p 5678:5678` — Opens n8n visual editor port
- `-v n8n_data` — Keeps workflows safe across restarts

## ✅ Key Highlights

- 1,500+ ready-to-use app integrations
- Drop into JS or Python anytime
- Connect OpenAI, Claude, or local Ollama

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [n8n-io/n8n](https://github.com/n8n-io/n8n)
