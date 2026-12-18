"""Run one demo, for example python examples.py pandas."""
import sys
from pathlib import Path
from importlib.metadata import version
from time import sleep

folder = Path(__file__).resolve().parent
csv = folder / "sales.csv"
tool = sys.argv[1]
print(tool, version(tool))
if tool == "duckdb":
    import duckdb
    sales = duckdb.read_csv(str(csv))
    print(duckdb.sql("SELECT region, sum(amount) FROM sales GROUP BY region ORDER BY region").fetchall())
elif tool == "pandas":
    import pandas as pd
    print(pd.read_csv(csv).id.tolist())
    orders = pd.read_csv(csv, dtype={"id": "string"})
    print(orders.id.tolist())
    print(orders.id.is_unique)
elif tool == "polars":
    import polars as pl
    query = pl.scan_csv(csv).filter(pl.col("region") == "East").select("amount")
    print(query.explain())
    print(query.collect().sum())
elif tool == "pyarrow":
    import pyarrow as pa
    import pyarrow.csv as pc
    import pyarrow.parquet as pq
    table = pc.read_csv(str(csv), convert_options=pc.ConvertOptions(column_types={"id": pa.string()}))
    file = folder / "orders.parquet"
    pq.write_table(table, file)
    print(pq.read_table(file, columns=["id"]).to_pydict())
elif tool == "matplotlib":
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(layout="constrained")
    ax.bar_label(ax.bar(["East", "West"], [20, 15]))
    ax.set(ylabel="Sales (USD)", ylim=(0, 24))
    fig.savefig(folder / "bars.png")
elif tool == "plotly":
    import plotly.graph_objects as go
    fig = go.Figure(go.Bar(x=["East","West"], y=[20,15], hovertemplate="%{x} $%{y}<extra></extra>"))
    fig.write_html(folder / "hover.html", include_plotlyjs=True)
elif tool == "altair":
    import altair as alt
    data = alt.Data(values=[{"region":"East","amount":20},{"region":"West","amount":15}])
    for kind in ("N","Q"):
        chart = alt.Chart(data).mark_bar().encode(x="region:N",y="amount:"+kind)
        chart.save(str(folder / f"axis-{kind}.html"))
elif tool == "pillow":
    from PIL import Image
    im = Image.new("RGB",(1600,900),"teal")
    small = im.copy()
    small.thumbnail((400,400))
    print(im.size, small.size)
    small.save(folder / "preview.png")
elif tool == "click":
    import click
    @click.command()
    @click.option("--limit", type=click.IntRange(1, 10), default=3, show_default=True)
    def run(limit):
        print("Processing", limit)
    run(args=sys.argv[2:], prog_name="orders")
elif tool == "tqdm":
    from tqdm import tqdm
    for item in tqdm(range(10), unit="file"):
        sleep(0.15)
else:
    raise SystemExit("Unknown demo")
