
from pathlib import Path
import pandas as pd
from transformers import AutoTokenizer
from datasets import Dataset

MODEL_NAME = "distilbert/distilbert-base-uncased"
DATA_DIR = Path("tests/datasets")
OUTPUT_DIR = Path("processed_data")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

files = {
    "train": "train-00000-of-00001.parquet",
    "validation": "validation-00000-of-00001.parquet",
    "test": "test-00000-of-00001.parquet"
}

def tokenize_batch(batch):
    return tokenizer(
        batch["text"],
        truncation=True,
        padding="max_length",
        max_length=128
    )

for split, filename in files.items():

    print(f"\nPreparing {split} dataset...")

    df = pd.read_parquet(DATA_DIR / filename)

    df = df[["text", "label"]].copy()
    df["text"] = df["text"].fillna("").astype(str)
    df["label"] = pd.to_numeric(df["label"], errors="raise").astype(int)

    if not set(df["label"].unique()).issubset({0, 1}):
        raise ValueError("Invalid labels detected!")

    dataset = Dataset.from_pandas(df, preserve_index=False)

    tokenized = dataset.map(
        tokenize_batch,
        batched=True,
        remove_columns=["text"]
    )

    tokenized = tokenized.rename_column("label", "labels")

    output_path = OUTPUT_DIR / split
    tokenized.save_to_disk(str(output_path))

    print("Samples:", len(tokenized))
    print("Features:", tokenized.column_names)
    print("Saved to:", output_path)

print("\nALL DATASETS PREPARED SUCCESSFULLY!")
