import pandas as pd

file_path = "tests/datasets/validation-00000-of-00001.parquet"

df = pd.read_parquet(file_path)

print("\nTotal records:", len(df))

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 records:")
print(df.head().to_string())

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nCategories:")
print(df["category"].value_counts())

print("\nLabel 0 examples:")
print(df[df["label"] == 0][["text", "category"]].head(5))

print("\nLabel 1 examples:")
print(df[df["label"] == 1][["text", "category"]].head(5))