# Episode 001 — astral-sh/uv

> **★ 34,500 stars** · `Rust` · `MIT` · Official Repo: [astral-sh/uv](https://github.com/astral-sh/uv)

Ultra-fast Python package & project manager written in Rust (10x–100x faster than pip)

## 📺 Video Tutorials

- **YouTube Short (Quick Overview):** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)
- **Full Setup Walkthrough:** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)

## 🧭 Setup Flow

```mermaid
flowchart LR
    S1["1. Init Project"]
    S2["2. Add Packages"]
    S1 --> S2
    S3["3. Run Code"]
    S2 --> S3
```

### Step 1: Init Project
Generates pyproject.toml & lockfile

```bash
uv init my-app
```

### Step 2: Add Packages
Resolves & pins exact versions

```bash
uv add httpx
```

### Step 3: Run Code
Auto-syncs env before running

```bash
uv run main.py
```

## ⚡ Quick Install Commands

```bash
pip install uv && uv venv
uv pip install fastapi uvicorn --system
```

**Flag & Command Breakdown:**
- `uv venv` — Instant isolated environment
- `--system` — Optional global install

## ✅ Key Highlights

- Replaces pip, venv, and pip-tools
- Deterministic uv.lock across machines
- Full Windows, macOS & Linux support

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [astral-sh/uv](https://github.com/astral-sh/uv)
