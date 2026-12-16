# Episode 002 — open-webui/open-webui

> **★ 161,209 stars** · `Svelte / Python` · `Open Source` · Official Repo: [open-webui/open-webui](https://github.com/open-webui/open-webui)

Self-hosted ChatGPT-style web UI for local Ollama models and OpenAI-compatible APIs

## 📺 Video Tutorials

- **YouTube Short (Quick Overview):** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)
- **Full Setup Walkthrough:** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)

## ⚡ Quick Install Commands

```bash
pip install open-webui && open-webui serve
docker run -d -p 3000:8080 -v open-webui:/app/backend/data \
  ghcr.io/open-webui/open-webui:ollama
```

**Flag & Command Breakdown:**
- `:ollama` — Docker tag includes Ollama server
- `-v open-webui` — Saves chats & uploaded docs

## ✅ Key Highlights

- Offline only after pulling an Ollama model locally
- Use :cuda Docker tag if you have an NVIDIA GPU
- Also connects to OpenAI or OpenRouter API keys

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [open-webui/open-webui](https://github.com/open-webui/open-webui)
