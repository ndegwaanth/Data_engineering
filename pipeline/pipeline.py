import sys
import pandas as pd
from pathlib import Path

if len(sys.argv) < 2:
    print("Error: Please provide a day number. Example: python pipeline.py 1")
    sys.exit(1)

day = int(sys.argv[1])
print(f"Running pipeline for day {day}")

path = Path("data") / "DATEWISE-AUG-NOV-CRATES.xlsx"
df = pd.read_excel(path)

print(df.head())

df.to_parquet(f"output_day_{day}.parquet")

