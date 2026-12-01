
from pathlib import Path
import pandas as pd

DATA_DIR = Path("tests/datasets")

files = [
    "train-00000-of-00001.parquet",
    "validation-00000-of-00001.parquet",
    "test-00000-of-00001.parquet",
]

for filename in files:
    path = DATA_DIR / filename

    print("\n" + "=" * 60)
    print(f"DATASET: {filename}")
    print("=" * 60)

    if not path.exists():
        print("FILE NOT FOUND:", path)
        continue

    df = pd.read_parquet(path)

    print("Total rows:", len(df))
    print("Columns:", list(df.columns))
    print("\nLabel distribution:")
    print(df["label"].value_counts(dropna=False))

    if "category" in df.columns:
        print("\nCategory distribution:")
        print(df["category"].value_counts(dropna=False))

    print("\nMissing text:", df["text"].isna().sum())
    print("Duplicate text:", df["text"].duplicated().sum())

    print("\nSample records:")
    print(df[["text", "label"]].head(3).to_string(index=False))

print("\nDATASET INSPECTION COMPLETE")