# From a CSV to a sales report

Run these PowerShell commands from this directory in a local checkout. Use a fresh environment. Python 3.11 was used for this example.

```powershell
py -3.11 -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install duckdb==2.0.1 matplotlib==3.11.2
& $py report.py
```

Open sales.png after a successful run. The four fictional orders give East $20 and West $15. Each region has two priced orders. The script expects nonnegative numeric sales in one currency and does not deduplicate orders. Missing prices stop the report. A previous PNG may still exist after a failure.

For the individual guides, install the package shown there and run examples.py with its package name. Substitute `& $py` for `python` to use the same environment without activation. Open the HTML files in a browser. The Altair examples load scripts from the web.

| Demo | Version used | Inspect |
| --- | --- | --- |
| duckdb | 2.0.1 | East 20 • West 15 |
| pandas | 3.1.2 | String dtype → 001 |
| polars | 2.2.0 | 12 + 8 = 20 |
| pyarrow | 26.0.1 | Parquet → 001, 002, 003, 004 |
| matplotlib | 3.11.2 | bars.png • labels and USD axis |
| plotly | 7.2.0 | Hover → West $15 |
| altair | 6.4.0 | amount:Q • numeric scale |
| pillow | 13.0.0 | 400 × 225 preview |
| click | 8.5.1 | --limit 3 → Processing 3 |
| tqdm | 4.70.2 | 10/10 files |
