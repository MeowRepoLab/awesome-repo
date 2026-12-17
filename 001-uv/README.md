# Episode 001 — astral-sh/uv

> **★ 93,307 stars** · `Rust` · `Apache-2.0` · Official Repo: [astral-sh/uv](https://github.com/astral-sh/uv)

Extremely fast Python package & project manager written in Rust by Astral (10–100x faster than pip with warm cache)

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Fast Python package, environment, and project manager with universal lockfiles

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/astral-sh/uv/main/README.md) — checked 2026-12-17.
- **Check first:** $ uv venv --python 3.12.0
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv init my-app && uv add ruff
```

**Flag & Command Breakdown:**
- `uv.lock` — Universal cross-platform lockfile
- `uv run` — Auto-syncs env before execution

## ✅ Key Highlights

- Replaces pip, pip-tools, pipx, poetry & pyenv
- Note: Migrating teams adopt uv.lock & pyproject.toml
- macOS, Linux & Windows (Apache-2.0)

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [astral-sh/uv](https://github.com/astral-sh/uv)
