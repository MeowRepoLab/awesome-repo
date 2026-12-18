# 105 — apache/arrow

[Project](https://github.com/apache/arrow) · [Python package](https://pypi.org/project/pyarrow/) · Apache-2.0

<!-- MEOWREPOLAB_REQUIREMENTS_START -->
## ✅ Best For

Store typed tables in Parquet and read only selected columns back.

## ⚙️ Requirements & Notes

- This example was run with Python 3.11 on Windows. See the [project README](https://github.com/apache/arrow#readme) for other environments.
- Check your schema before exporting a whole folder.
<!-- MEOWREPOLAB_REQUIREMENTS_END -->

## ⚡ Quick Install Commands

Open a terminal in [season/data](../season/data/) in a local copy of this repository with your Python environment active. The second command runs our sample, which needs the files in that directory.

```powershell
python -m pip install pyarrow
python -X utf8 examples.py pyarrow
```

**What to check** — CSV • id as string → Parquet → 001, 002, 003, 004.
