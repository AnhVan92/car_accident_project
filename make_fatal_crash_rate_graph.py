from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

PROJECT = Path(r"C:\Users\vanqu\OneDrive\Documents\car_accident_project")
DB = PROJECT / "data" / "crash.db"
VMT_FILE = PROJECT / "data" / "processed" / "washington_vmt_2015_2024.csv"

with sqlite3.connect(DB) as con:
    counts = pd.read_sql_query(
        "SELECT year, COUNT(*) AS crash_count "
        "FROM clean_crash GROUP BY year ORDER BY year",
        con,
    )

vmt = pd.read_csv(VMT_FILE).rename(
    columns={"Year": "year", "Total_VMT": "vmt"}
)

df = counts.merge(vmt[["year", "vmt"]], on="year", how="inner")
df["fatal_crashes_per_100M_vmt"] = (
    df["crash_count"] * 100_000_000 / df["vmt"]
)

OUTPUT = PROJECT / "data" / "results"
OUTPUT.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT / "crash_vmt_rate.csv", index=False)

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(df["year"], df["fatal_crashes_per_100M_vmt"], marker="o")
ax.set_xlabel("Year")
ax.set_ylabel("Fatal crashes per 100 million VMT")
ax.set_title("Washington Fatal Crash Rate")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(OUTPUT / "fatal_crash_rate.png", dpi=200)