
from pathlib import Path

import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification


# ==========================================
# CONFIGURATION
# ==========================================

MODEL_DIR = (
    Path(__file__).parent
    / "ml_model"
    / "DeflectEdge_Transformer_Model"
)

MAX_LENGTH = 128
ATTACK_THRESHOLD = 0.55

DEVICE = torch.device("cpu")


# ==========================================
# LOAD TRAINED MODEL
# ==========================================

print("[DeflectEdge] Loading trained Transformer...")

tokenizer = AutoTokenizer.from_pretrained(
    str(MODEL_DIR),
    local_files_only=True
)

model = AutoModelForSequenceClassification.from_pretrained(
    str(MODEL_DIR),
    local_files_only=True
)

model.to(DEVICE)
model.eval()

print("[DeflectEdge] Transformer loaded successfully!")
print(f"[DeflectEdge] Device: {DEVICE}")
print(f"[DeflectEdge] Threshold: {ATTACK_THRESHOLD}")


# ==========================================
# INFERENCE FUNCTION
# ==========================================

def analyze_with_transformer(text: str) -> dict:

    if not text or not text.strip():
        return {
            "decision": "BENIGN",
            "attack_probability": 0.0,
            "benign_probability": 1.0,
            "threshold": ATTACK_THRESHOLD
        }

    inputs = tokenizer(
        text,
        truncation=True,
        padding="max_length",
        max_length=MAX_LENGTH,
        return_tensors="pt"
    )

    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }

    with torch.no_grad():
        outputs = model(**inputs)
        probabilities = torch.softmax(outputs.logits, dim=1)[0]

    benign_probability = float(probabilities[0].item())
    attack_probability = float(probabilities[1].item())

    decision = (
        "ATTACK"
        if attack_probability >= ATTACK_THRESHOLD
        else "BENIGN"
    )

    return {
        "decision": decision,
        "attack_probability": round(attack_probability, 4),
        "benign_probability": round(benign_probability, 4),
        "threshold": ATTACK_THRESHOLD
    }
