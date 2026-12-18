
import sqlite3
from pathlib import Path

import folium
from folium.plugins import HeatMap

PROJECT = Path(r"C:\Users\vanqu\OneDrive\Documents\car_accident_project")

con = sqlite3.connect(PROJECT / "data" / "crash.db")

points = con.execute("""
    SELECT latitude, longitude
    FROM clean_crash
    WHERE latitude IS NOT NULL
      AND longitude IS NOT NULL
""").fetchall()

con.close()

crash_map = folium.Map(
    location=[47.4, -120.5],
    zoom_start=7,
    tiles="OpenStreetMap"
)

HeatMap(points, radius=10, blur=12).add_to(crash_map)

out = PROJECT / "data" / "results" / "crash_map.html"
crash_map.save(str(out))

print(len(points), "crashes mapped to", out)
