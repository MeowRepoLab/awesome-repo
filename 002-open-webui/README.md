# Episode 002 — open-webui/open-webui

> **★ 161,209 stars** · `Svelte / Python` · `Open Source` · Official Repo: [open-webui/open-webui](https://github.com/open-webui/open-webui)

Self-hosted ChatGPT-style web UI for local Ollama models and OpenAI-compatible APIs

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Self-hosted chat interface for Ollama, local models, and compatible APIs

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/open-webui/open-webui/main/README.md) — checked 2026-12-17.
- **Check first:** gpus all Enable Nvidia GPU access for :cuda or :ollama; requires the Nvidia Container Toolkit
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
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
