
import pandas as pd
from pathlib import Path

PROJECT = Path(r"C:\Users\vanqu\OneDrive\Documents\car_accident_project")

file_path = PROJECT / "data" / "external" / "fhwa_vmt_raw.csv"

df = pd.read_csv(file_path)

# 1. Check available years
print("\nAvailable years:")
print(sorted(df["Year"].unique()))

# 2. Check Area categories
print("\nArea categories:")
print(df["Area"].unique())

# 3. Check FClass categories
print("\nFunctional classification categories:")
print(df["FClass"].unique())

# 4. Inspect Washington records
wa = df[df["State"] == "Washington"]

print("\nWashington dataset shape:")
print(wa.shape)

print("\nWashington records from 2015-2024:")
print(
    wa[wa["Year"].between(2015, 2024)]
    .to_string(index=False)
)
