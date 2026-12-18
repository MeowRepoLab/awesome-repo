"""Run from any folder with Python, duckdb and matplotlib."""
from pathlib import Path
import duckdb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
sales = duckdb.read_csv(str(folder / "sales.csv"))
print("versions", duckdb.__version__, matplotlib.__version__)
rows = duckdb.sql("""
    SELECT region, sum(amount) AS revenue, count(*) AS orders, count(amount) AS priced
    FROM sales GROUP BY region ORDER BY region
""").fetchall()
print(rows)
if not rows or any(n != priced for _, _, n, priced in rows):
    raise ValueError("Missing amounts or empty input. Check the CSV.")
fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
bars = ax.bar([r[0] for r in rows], [r[1] for r in rows], color="#117877")
ax.bar_label(bars, padding=5)
ax.set_ylim(0, max(r[1] for r in rows) * 1.2 or 1)
ax.set(title="Sales by region", ylabel="Revenue (USD)")
fig.savefig(folder / "sales.png", dpi=160)
plt.close(fig)
