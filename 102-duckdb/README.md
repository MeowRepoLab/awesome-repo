# 102 — duckdb/duckdb

[Project](https://github.com/duckdb/duckdb) · [Python package](https://pypi.org/project/duckdb/) · MIT

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Query CSV files directly with SQL inside a local Python process.

## ⚙️ Requirements & Notes

- This example was run with Python 3.11 on Windows. See the [project README](https://github.com/duckdb/duckdb#readme) for other environments.
- If your amounts contain currency symbols, check the inferred type before adding them up.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->

## ⚡ Quick Install Commands

Open a terminal in [season/data](../season/data/) in a local copy of this repository with your Python environment active. The second command runs our sample, which needs the files in that directory.

```powershell
python -m pip install duckdb
python -X utf8 examples.py duckdb
```

**What to check** — Four CSV rows → East 20 • West 15.
