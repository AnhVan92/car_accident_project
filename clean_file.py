import sqlite3
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
DB_PATH = PROJECT / "data" / "crash.db"

con = sqlite3.connect(DB_PATH)
con.executescript("""
DROP TABLE IF EXISTS clean_crash;

CREATE TABLE clean_crash AS
SELECT
    CAST(SOURCE_YEAR AS INTEGER) AS year,
    CAST(ST_CASE AS INTEGER) AS case_id,
    CAST(MONTH AS INTEGER) AS month,
    CASE WHEN CAST(HOUR AS INTEGER) BETWEEN 0 AND 23
         THEN CAST(HOUR AS INTEGER) END AS hour,
    CAST(COUNTY AS INTEGER) AS county_code,
    CASE WHEN CAST(LATITUDE AS REAL) BETWEEN 45 AND 50
         THEN CAST(LATITUDE AS REAL) END AS latitude,
    CASE WHEN CAST(LONGITUD AS REAL) BETWEEN -125 AND -116
         THEN CAST(LONGITUD AS REAL) END AS longitude,
    CASE CAST(LGT_COND AS INTEGER)
         WHEN 1 THEN 'Daylight'
         WHEN 2 THEN 'Dark'
         WHEN 3 THEN 'Dark'
         WHEN 6 THEN 'Dark'
         WHEN 4 THEN 'Dawn/Dusk'
         WHEN 5 THEN 'Dawn/Dusk'
    END AS light,
    CAST(FATALS AS INTEGER) AS fatalities
FROM raw_accident;
""")

row = con.execute("""
SELECT COUNT(*), SUM(fatalities),
       SUM(hour IS NULL), SUM(latitude IS NULL), SUM(light IS NULL)
FROM clean_crash
""").fetchone()
print("crashes, deaths, missing hour, missing location, missing light:", row)
con.close()