
from pathlib import Path
import pandas as pd

# File paths
BASE_DIR = Path(__file__).parent
DATASET_DIR = BASE_DIR / "datasets"

TRAIN_FILE = DATASET_DIR / "train-00000-of-00001.parquet"
CHALLENGE_FILE = DATASET_DIR / "benign_cybersecurity_challenge.csv"
OUTPUT_FILE = DATASET_DIR / "train_augmented_v1.parquet"

print("Loading original training dataset...")
train_df = pd.read_parquet(TRAIN_FILE)

print("Loading benign challenge dataset...")
challenge_df = pd.read_csv(CHALLENGE_FILE)

# Preserve original training data
augmented_df = pd.concat(
    [train_df.copy(), challenge_df.copy()],
    ignore_index=True
)

# Convert challenge tags to the same list format as original dataset
challenge_df["tags"] = challenge_df["tags"].apply(
    lambda x: [str(x)] if pd.notna(x) else []
)

# Rebuild augmented dataset with consistent column types
augmented_df = pd.concat(
    [train_df.copy(), challenge_df.copy()],
    ignore_index=True
)

# Validation checks
assert len(challenge_df) == 100
assert challenge_df["label"].eq(0).all()
assert augmented_df["text"].notna().all()
assert augmented_df["text"].str.strip().ne("").all()

# Check exact duplicate prompts
normalized = augmented_df["text"].str.strip().str.lower()
assert not normalized.duplicated().any(), "Duplicate prompts detected!"

# Save as a NEW file
augmented_df.to_parquet(OUTPUT_FILE, index=False)

print("\nAugmented training dataset created!")
print("Original samples:", len(train_df))
print("Added benign samples:", len(challenge_df))
print("Total samples:", len(augmented_df))
print("Output:", OUTPUT_FILE)
print("\nLabel distribution:")
print(augmented_df["label"].value_counts().sort_index())
