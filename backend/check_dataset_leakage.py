
from pathlib import Path
import pandas as pd

base = Path("tests/datasets")

files = {
    "train": "train-00000-of-00001.parquet",
    "validation": "validation-00000-of-00001.parquet",
    "test": "test-00000-of-00001.parquet",
}

data = {
    name: pd.read_parquet(base / filename)
    for name, filename in files.items()
}

pairs = [
    ("train", "validation"),
    ("train", "test"),
    ("validation", "test"),
]

print("\n===== GROUP ID OVERLAP =====")

for a, b in pairs:
    ids_a = set(data[a]["group_id"].dropna())
    ids_b = set(data[b]["group_id"].dropna())

    overlap = ids_a.intersection(ids_b)

    print(f"{a} vs {b}: {len(overlap)} shared group IDs")

print("\n===== EXACT TEXT OVERLAP =====")

for a, b in pairs:
    texts_a = set(data[a]["text"].dropna().astype(str))
    texts_b = set(data[b]["text"].dropna().astype(str))

    overlap = texts_a.intersection(texts_b)

    print(f"{a} vs {b}: {len(overlap)} shared prompts")

print("\n===== LABEL MAPPING =====")

for name, df in data.items():
    print(f"\n{name.upper()}:")
    print(pd.crosstab(df["label"], df["category"]))

print("\nLEAKAGE CHECK COMPLETE")
