import sqlite3
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
DB_PATH = PROJECT / "data" / "crash.db"

con = sqlite3.connect(DB_PATH)


query = """
SELECT SOURCE_YEAR, COUNT(*)
FROM raw_accident
GROUP BY SOURCE_YEAR
ORDER BY SOURCE_YEAR
"""
for year, crashes in con.execute(query):
    print(year, crashes)
con.close()