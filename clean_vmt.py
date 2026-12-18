
import pandas as pd
from pathlib import Path

PROJECT = Path(r"C:\Users\vanqu\OneDrive\Documents\car_accident_project")

# Read original FHWA data
file_path = PROJECT / "data" / "external" / "fhwa_vmt_raw.csv"
df = pd.read_csv(file_path)

# Filter Washington and years 2015-2024
wa = df[
    (df["State"] == "Washington") &
    (df["Year"].between(2015, 2024))
].copy()

# Convert VMT from text to numeric
wa["VMT"] = pd.to_numeric(
    wa["VMT"].astype(str).str.replace(",", "", regex=False),
    errors="raise"
)

# Calculate statewide annual VMT
annual_vmt = (
    wa.groupby("Year", as_index=False)
    .agg(
        Total_VMT=("VMT", "sum"),
        Record_Count=("VMT", "size")
    )
)

# Validate: 7 road classifications x 2 areas = 14 records
if not (annual_vmt["Record_Count"] == 14).all():
    raise ValueError("Unexpected number of records for one or more years.")

# Add source and units
annual_vmt["State"] = "Washington"
annual_vmt["Unit"] = "Vehicle-miles"
annual_vmt["Source"] = "FHWA Highway Statistics, Table VM-2"

# Select final columns
annual_vmt = annual_vmt[
    ["Year", "State", "Total_VMT", "Unit", "Source"]
]

# Save cleaned data
out = PROJECT / "data" / "processed" / "washington_vmt_2015_2024.csv"
out.parent.mkdir(parents=True, exist_ok=True)

annual_vmt.to_csv(out, index=False)

print("\nAnnual Washington VMT:")
print(annual_vmt.to_string(index=False))

print("\nSaved to:", out)
