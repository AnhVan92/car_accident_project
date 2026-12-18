import sqlite3

con = sqlite3.connect(r"C:\Users\vanqu\OneDrive\Documents\car_accident_project\data\crash.db")
query = """
SELECT SOURCE_YEAR, COUNT(*)
FROM raw_accident
GROUP BY SOURCE_YEAR
ORDER BY SOURCE_YEAR
"""
for year, crashes in con.execute(query):
    print(year, crashes)
con.close()