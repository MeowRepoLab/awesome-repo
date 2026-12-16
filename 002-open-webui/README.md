# Episode 002 — open-webui/open-webui

> **★ 161,206 stars** · `Svelte / Python` · `Open Source` · Official Repo: [open-webui/open-webui](https://github.com/open-webui/open-webui)

Self-hosted ChatGPT-style web interface for Ollama, OpenAI APIs, and local AI models

## 📺 Video Tutorials

- **YouTube Short (Quick Overview):** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)
- **Full Setup Walkthrough:** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)

## 🧭 Setup Flow

```mermaid
flowchart LR
    S1["1. Install Package or Docker"]
    S2["2. Start Local Server"]
    S1 --> S2
    S3["3. Connect Models & Docs"]
    S2 --> S3
```

### Step 1: Install Package or Docker
Or use Docker with persistent volume

```bash
pip install open-webui
```

### Step 2: Start Local Server
Launches backend & web interface

```bash
open-webui serve
```

### Step 3: Connect Models & Docs
Link Ollama, OpenAI keys & RAG files

```bash
http://localhost:8080
```

## ⚡ Quick Install Commands

```bash
pip install open-webui
open-webui serve
```

**Flag & Command Breakdown:**
- `open-webui serve` — Starts web UI on port 8080
- `:ollama` — Docker tag bundles Ollama

## ✅ Key Highlights

- Runs completely offline with Ollama
- Built-in RAG document & repo search
- Supports Docker, GPU & desktop apps

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [open-webui/open-webui](https://github.com/open-webui/open-webui)
