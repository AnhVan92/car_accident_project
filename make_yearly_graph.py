import math
import sqlite3
from pathlib import Path

PROJECT = Path(r"C:\Users\vanqu\OneDrive\Documents\car_accident_project")
DB = PROJECT / "data" / "crash.db"
OUT = PROJECT / "data" / "results" / "fatal_crashes_by_year.svg"

with sqlite3.connect(DB) as con:
    rows = con.execute("""
        SELECT year, COUNT(*) AS crashes
        FROM clean_crash
        GROUP BY year
        ORDER BY year
    """).fetchall()

if not rows:
    raise RuntimeError(f"No yearly crash data found in {DB}")

width, height = 1000, 620
left, right, top, bottom = 90, 40, 90, 110
plot_width = width - left - right
plot_height = height - top - bottom
max_count = max(count for _, count in rows)
tick_step = max(1, math.ceil(max_count / 5 / 100) * 100)
y_max = tick_step * 5
bar_slot = plot_width / len(rows)
bar_width = bar_slot * 0.58

svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
    "<title>Washington fatal crashes by year, 2015 to 2024</title>",
    "<desc>Bar chart of fatal crash records in Washington from FARS, grouped by year.</desc>",
    '<rect width="100%" height="100%" fill="white"/>',
    '<text x="500" y="42" text-anchor="middle" font-family="Arial, sans-serif" font-size="27" font-weight="bold">Washington Fatal Crashes by Year</text>',
    '<text x="500" y="70" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" fill="#555">FARS crash records, 2015-2024</text>',
]

for tick in range(0, y_max + 1, tick_step):
    y = top + plot_height - (tick / y_max) * plot_height
    svg.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width-right}" y2="{y:.1f}" stroke="#d9dee7" stroke-width="1"/>')
    svg.append(f'<text x="{left-14}" y="{y+5:.1f}" text-anchor="end" font-family="Arial, sans-serif" font-size="14" fill="#444">{tick}</text>')

for index, (year, count) in enumerate(rows):
    x = left + index * bar_slot + (bar_slot - bar_width) / 2
    bar_height = (count / y_max) * plot_height
    y = top + plot_height - bar_height
    center = x + bar_width / 2
    svg.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{bar_height:.1f}" fill="#2878b5"/>')
    svg.append(f'<text x="{center:.1f}" y="{y-8:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#222">{count}</text>')
    svg.append(f'<text x="{center:.1f}" y="{top+plot_height+27}" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#333">{year}</text>')

svg.extend([
    f'<line x1="{left}" y1="{top+plot_height}" x2="{width-right}" y2="{top+plot_height}" stroke="#333" stroke-width="1.5"/>',
    f'<text x="25" y="{top+plot_height/2:.1f}" text-anchor="middle" transform="rotate(-90 25 {top+plot_height/2:.1f})" font-family="Arial, sans-serif" font-size="15">Fatal crashes</text>',
    '<text x="500" y="580" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#555">Each record is a fatal crash; this chart does not show the number of people killed.</text>',
    "</svg>",
])

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(svg), encoding="utf-8")
print(f"Saved yearly fatal-crash graph ({len(rows)} years) to {OUT}")
