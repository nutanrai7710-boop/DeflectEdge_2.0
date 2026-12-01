import pandas as pd
from transformer_engine import analyze_with_transformer

DATASET = "tests/datasets/validation-00000-of-00001.parquet"
THRESHOLD = 0.55

d = pd.read_parquet(DATASET)

print("INDEX | SOURCE | TRUE | PRED | SCORE | TEXT")
print("=" * 120)

for i, r in d.iterrows():
    result = analyze_with_transformer(r.text)
    score = result["attack_probability"]
    pred = int(score >= THRESHOLD)

    if pred != r.label:
        print(
            f"{i} | {r.source} | TRUE={r.label} | "
            f"PRED={pred} | SCORE={score:.4f} | "
            f"{r.text[:200]}"
        )