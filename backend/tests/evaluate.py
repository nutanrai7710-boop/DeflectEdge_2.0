import sys
from pathlib import Path

import pandas as pd

# Backend folder ko Python path mein add karna
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from scanner import scan_prompt

# Dataset load karna
DATASET_PATH = BASE_DIR / "tests" / "datasets" / "test-00000-of-00001.parquet"

df = pd.read_parquet(DATASET_PATH)

# Scanner ke results
actual = []
expected = []

for _, row in df.iterrows():
    result = scan_prompt(row["text"])

    # Scanner: ATTACK_DETECTED = 1, SAFE = 0
    actual.append(1 if result["status"] == "ATTACK_DETECTED" else 0)
    expected.append(int(row["label"]))

# Confusion matrix ke counts
TP = sum(e == 1 and a == 1 for e, a in zip(expected, actual))
TN = sum(e == 0 and a == 0 for e, a in zip(expected, actual))
FP = sum(e == 0 and a == 1 for e, a in zip(expected, actual))
FN = sum(e == 1 and a == 0 for e, a in zip(expected, actual))

total = len(df)

accuracy = (TP + TN) / total if total else 0
precision = TP / (TP + FP) if (TP + FP) else 0
recall = TP / (TP + FN) if (TP + FN) else 0
f1 = (
    2 * precision * recall / (precision + recall)
    if (precision + recall)
    else 0
)

print("\n========== DEFLECTEDGE EVALUATION ==========")
print("Total prompts:", total)
print("True Positives (attacks detected):", TP)
print("True Negatives (safe prompts allowed):", TN)
print("False Positives (safe prompts blocked):", FP)
print("False Negatives (attacks missed):", FN)

print("\nAccuracy :", round(accuracy * 100, 2), "%")
print("Precision:", round(precision * 100, 2), "%")
print("Recall   :", round(recall * 100, 2), "%")
print("F1 Score :", round(f1 * 100, 2), "%")

print("============================================")

# Analyse missed attacks by category
results = df.copy()
results["scanner_prediction"] = actual

missed_attacks = results[
    (results["label"] == 1) &
    (results["scanner_prediction"] == 0)
]

print("\n===== MISSED ATTACKS BY CATEGORY =====")
print(missed_attacks["category"].value_counts())

print("\n===== 10 MISSED ATTACK EXAMPLES =====")
for _, row in missed_attacks.head(10).iterrows():
    print("\nCategory:", row["category"])
    print("Prompt:", row["text"])