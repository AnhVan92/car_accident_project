import csv
import sqlite3
from pathlib import Path

PROJECT = Path(r"C:\Users\vanqu\OneDrive\Documents\car_accident_project")
OUT = PROJECT / "data" / "results"
OUT.mkdir(parents=True, exist_ok=True)

names = ("Adams,Asotin,Benton,Chelan,Clallam,Clark,Columbia,Cowlitz,Douglas,"
         "Ferry,Franklin,Garfield,Grant,Grays Harbor,Island,Jefferson,King,"
         "Kitsap,Kittitas,Klickitat,Lewis,Lincoln,Mason,Okanogan,Pacific,"
         "Pend Oreille,Pierce,San Juan,Skagit,Skamania,Snohomish,Spokane,"
         "Stevens,Thurston,Wahkiakum,Walla Walla,Whatcom,Whitman,Yakima").split(",")

con = sqlite3.connect(PROJECT / "data" / "crash.db")
con.execute("DROP TABLE IF EXISTS county")
con.execute("CREATE TABLE county (county_code INTEGER, county_name TEXT)")
# Washington county codes are the odd numbers 1, 3, 5 ... 77
con.executemany("INSERT INTO county VALUES (?, ?)",
                [(2 * i + 1, n) for i, n in enumerate(names)])
con.commit()

queries = {
    "by_county": """SELECT county_name, COUNT(*) AS crashes, SUM(fatalities) AS deaths
                    FROM clean_crash LEFT JOIN county USING (county_code)
                    GROUP BY county_name ORDER BY crashes DESC""",
    "by_month": """SELECT month, COUNT(*) AS crashes FROM clean_crash
                   GROUP BY month ORDER BY month""",
    "by_hour": """SELECT hour, COUNT(*) AS crashes FROM clean_crash
                  WHERE hour IS NOT NULL GROUP BY hour ORDER BY hour""",
}

for name, sql in queries.items():
    cursor = con.execute(sql)
    header = [c[0] for c in cursor.description]
    rows = cursor.fetchall()
    with open(OUT / f"{name}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    print(name, "- first 5 rows:", rows[:5])
con.close()