# 015 — yt-dlp/yt-dlp

> **★ 216,174 stars** · `Python` · `Unlicense` · Official Repo: [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp)

Feature-rich command-line audio/video downloader supporting thousands of sites

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Command-line downloader for video and audio from many sites

## ⚙️ Requirements & Notes

- **Verified upstream:** [Official README](https://raw.githubusercontent.com/yt-dlp/yt-dlp/master/README.md) — checked 2026-12-17.
- **Check first:** Review the upstream installation and dependencies sections for the current platform before choosing a release binary or Python package.
- **Before production use:** Follow the upstream compatibility and deployment guidance; the quick command above is a starting point, not a full production configuration.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->
## ⚡ Quick Install Commands

```bash
python -m pip install -U "yt-dlp[default]"
yt-dlp -F <URL> && yt-dlp -f "bv*+ba/b" <URL>
```

**Flag & Command Breakdown:**
- `ffmpeg` — Strongly recommended for merging streams
- `--sponsorblock` — Skip or mark segments via SponsorBlock

## ✅ Key Highlights

- Standalone binaries for Windows, macOS & Linux/BSD
- Keep ffmpeg installed for remuxing & audio extraction
- Use only for content you own or have permission to download

---
Curated by **[MeowRepoLab](http://www.youtube.com/@MeowRepoLab)** ([GitHub](https://github.com/MeowRepoLab)) · Original project by [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp)
