# Episode 003 — langgenius/dify

> **★ 163,143 stars** · `Python / TypeScript` · `Open Source` · Official Repo: [langgenius/dify](https://github.com/langgenius/dify)

Visual builder for production AI agents, RAG pipelines, and LLM workflows

## 📺 Video Tutorials

- **YouTube Short (Quick Overview):** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)
- **Full Setup Walkthrough:** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)

## 🧭 Setup Flow

```mermaid
flowchart LR
    S1["1. Clone & Enter Docker"]
    S2["2. Configure .env Token"]
    S1 --> S2
    S3["3. Start Containers"]
    S2 --> S3
    S4["4. Open Setup Wizard"]
    S3 --> S4
```

### Step 1: Clone & Enter Docker
Fetch official compose stack

```bash
cd dify/docker
```

### Step 2: Configure .env Token
Set DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN

```bash
openssl rand -hex 32
```

### Step 3: Start Containers
Wait for init_permissions exit 0

```bash
docker compose up -d
```

### Step 4: Open Setup Wizard
Create admin & connect models

```bash
http://localhost/install
```

## ⚡ Quick Install Commands

```bash
cd dify/docker && cp .env.example .env
docker compose up -d
```

**Flag & Command Breakdown:**
- `openssl rand -hex 32` — Set sandbox auth token in .env
- `-d` — Run full stack in background

## ✅ Key Highlights

- Drag-and-drop Agent & Chatflow builder
- Built-in document chunking & RAG
- One-click REST API & MCP tool support

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [langgenius/dify](https://github.com/langgenius/dify)
