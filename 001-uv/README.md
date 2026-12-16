# Episode 001 — astral-sh/uv

> **★ 93,307 stars** · `Rust` · `Apache-2.0` · Official Repo: [astral-sh/uv](https://github.com/astral-sh/uv)

Extremely fast Python package & project manager written in Rust by Astral (10–100x faster than pip)

## 📺 Video Tutorials

- **YouTube Short (Quick Overview):** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)
- **Full Setup Walkthrough:** [Pending Link] — [MeowRepoLab](http://www.youtube.com/@MeowRepoLab)

## 🧭 Setup Flow

```mermaid
flowchart LR
    S1["1. Init Project"]
    S2["2. Add Packages"]
    S1 --> S2
    S3["3. Run Script"]
    S2 --> S3
```

### Step 1: Init Project
Generates pyproject.toml & lockfile

```bash
uv init example
```

### Step 2: Add Packages
Resolves & pins exact versions

```bash
uv add ruff
```

### Step 3: Run Script
Auto-syncs env before running

```bash
uv run ruff check
```

## ⚡ Quick Install Commands

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv init my-app && uv add ruff
```

**Flag & Command Breakdown:**
- `curl ... install.sh` — Official standalone installer
- `uv.lock` — Universal cross-platform lockfile

## ✅ Key Highlights

- Replaces pip, pip-tools, pipx, poetry & pyenv
- Universal uv.lock + global disk cache
- macOS, Linux & Windows support (Apache-2.0)

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [astral-sh/uv](https://github.com/astral-sh/uv)
