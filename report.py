import sys
from pathlib import Path
import polars as pl

if len(sys.argv) != 2:
    sys.exit("Usage: python report.py sales.csv")

file_name = sys.argv[1]
if not Path(file_name).is_file():
    sys.exit(f"File not found: {file_name}")

summary = (
    pl.scan_csv(file_name)
    .filter(pl.col("status") == "completed")
    .group_by("city")
    .agg(
        (pl.col("price") * pl.col("quantity")).sum().alias("total_sales"),
        pl.len().alias("orders"),
    )
    .sort("city")
    .collect()
)

summary.write_json("summary.json")
print(summary)
