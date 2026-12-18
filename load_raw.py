"""Load Washington FARS records from the yearly zips into raw SQLite tables."""
import csv
import io
import sqlite3
import zipfile
from pathlib import Path

PROJECT = Path(r"C:\Users\vanqu\OneDrive\Documents\car_accident_project")
FARS = PROJECT / "data" / "raw" / "fars"
DB = PROJECT / "data" / "crash.db"
TABLES = ("accident", "vehicle", "person")


def read_wa_rows(zip_path, table):
    """Yield Washington rows from one CSV inside a zip."""
    with zipfile.ZipFile(zip_path) as z:
        name = next(n for n in z.namelist()
                    if n.lower().split("/")[-1] == f"{table}.csv")
        with z.open(name) as f:
            text = io.TextIOWrapper(f, encoding="utf-8-sig", errors="replace")
            for row in csv.DictReader(text):
                if row["STATE"] == "53":
                    yield {k.upper(): v for k, v in row.items()}


def load(con, table):
    """Rebuild one raw table. Columns that appear in later years are added."""
    con.execute(f"DROP TABLE IF EXISTS raw_{table}")
    con.execute(f'CREATE TABLE raw_{table} ("SOURCE_YEAR" TEXT)')
    columns = {"SOURCE_YEAR"}
    for zip_path in sorted(FARS.glob("*/*.zip")):
        year = zip_path.parent.name
        for row in read_wa_rows(zip_path, table):
            row["SOURCE_YEAR"] = year
            for col in row:
                if col not in columns:
                    con.execute(f'ALTER TABLE raw_{table} ADD COLUMN "{col}" TEXT')
                    columns.add(col)
            names = ", ".join(f'"{c}"' for c in row)
            marks = ", ".join("?" for _ in row)
            con.execute(f"INSERT INTO raw_{table} ({names}) VALUES ({marks})",
                        list(row.values()))
    total = con.execute(f"SELECT COUNT(*) FROM raw_{table}").fetchone()[0]
    print(f"raw_{table}: {total:,} rows")


def main():
    if not list(FARS.glob("*/*.zip")):
        raise SystemExit(f"No zip files found in {FARS}")
    con = sqlite3.connect(DB)
    with con:
        for table in TABLES:
            load(con, table)
    con.close()
    print(f"Database saved to {DB}")


if __name__ == "__main__":
    main()