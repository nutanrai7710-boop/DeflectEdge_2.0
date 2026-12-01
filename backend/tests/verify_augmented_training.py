
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
DATASET_DIR = BASE_DIR / "datasets"

ORIGINAL_FILE = DATASET_DIR / "train-00000-of-00001.parquet"
CHALLENGE_FILE = DATASET_DIR / "benign_cybersecurity_challenge.csv"
AUGMENTED_FILE = DATASET_DIR / "train_augmented_v1.parquet"

print("Loading datasets...")

original = pd.read_parquet(ORIGINAL_FILE)
challenge = pd.read_csv(CHALLENGE_FILE)
augmented = pd.read_parquet(AUGMENTED_FILE)

# 1. Check total sample count
assert len(augmented) == len(original) + len(challenge)

# 2. Check original rows are preserved
original_texts = original["text"].tolist()
augmented_original_texts = augmented.iloc[:len(original)]["text"].tolist()
assert original_texts == augmented_original_texts

# 3. Check all new prompts are included
new_texts = set(challenge["text"].str.strip().str.lower())
augmented_new_texts = set(
    augmented.iloc[len(original):]["text"].str.strip().str.lower()
)
assert new_texts == augmented_new_texts

# 4. Check duplicate prompts
normalized = augmented["text"].str.strip().str.lower()
assert not normalized.duplicated().any()

# 5. Check labels
assert augmented["label"].isin([0, 1]).all()
assert augmented["label"].value_counts()[0] == 1841
assert augmented["label"].value_counts()[1] == 2650

# 6. Check missing values
assert augmented["text"].notna().all()

print("\nALL CHECKS PASSED!")
print("Original samples preserved:", len(original))
print("New benign prompts included:", len(challenge))
print("Final training samples:", len(augmented))
print("Duplicate prompts: 0")
print("Missing text values: 0")

print("\nFinal label distribution:")
print(augmented["label"].value_counts().sort_index())
