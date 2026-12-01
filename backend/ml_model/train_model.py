import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import FeatureUnion
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "tests" / "datasets"
MODEL_DIR = BASE_DIR / "ml_model"

TRAIN_FILE = DATASET_DIR / "train-00000-of-00001.parquet"
VALIDATION_FILE = DATASET_DIR / "validation-00000-of-00001.parquet"
TEST_FILE = DATASET_DIR / "test-00000-of-00001.parquet"

print("DeflectEdge ML Training")
print("=======================")
print("Dataset directory:", DATASET_DIR)
print("Model directory:", MODEL_DIR)


# Load datasets
print("\nLoading datasets...")

train_df = pd.read_parquet(TRAIN_FILE)
validation_df = pd.read_parquet(VALIDATION_FILE)
test_df = pd.read_parquet(TEST_FILE)

# Validate required columns
required_columns = {"text", "label"}

for name, df in [
    ("Training", train_df),
    ("Validation", validation_df),
    ("Testing", test_df)
]:
    if not required_columns.issubset(df.columns):
        raise ValueError(f"{name} dataset is missing required columns.")

    if df["text"].isna().any() or df["label"].isna().any():
        raise ValueError(f"{name} dataset contains missing values.")

    if not set(df["label"].unique()).issubset({0, 1}):
        raise ValueError(f"{name} dataset has invalid labels.")

    print(f"{name}: {len(df)} records loaded successfully.")

# Prepare features and labels
X_train = train_df["text"].astype(str)
y_train = train_df["label"].astype(int)

X_val = validation_df["text"].astype(str)
y_val = validation_df["label"].astype(int)

X_test = test_df["text"].astype(str)
y_test = test_df["label"].astype(int)

print("\nDataset loading completed.")

# Build combined word and character feature extractor
feature_extractor = FeatureUnion(
    transformer_list=[
        (
            "word_features",
            TfidfVectorizer(
                analyzer="word",
                ngram_range=(1, 2),
                max_features=30000,
                min_df=2,
                sublinear_tf=True
            )
        ),
        (
            "char_features",
            TfidfVectorizer(
                analyzer="char_wb",
                ngram_range=(3, 5),
                max_features=30000,
                min_df=2,
                sublinear_tf=True
            )
        )
    ]
)

print("\nWord and character feature extractors configured.")


# Build the complete ML pipeline
ml_pipeline = Pipeline([
    ("features", feature_extractor),
    ("classifier", LogisticRegression(
        C=1.0,
        max_iter=2000,
        class_weight="balanced",
        solver="liblinear",
        random_state=42
    ))
])

print("\nDeflectEdge ML pipeline configured successfully.")

# Train the machine learning model
print("\nStarting ML model training...")
print("This may take a few minutes.")

ml_pipeline.fit(X_train, y_train)

print("\nML model training completed successfully!")
print("Training records:", len(X_train))
print("Model classes:", ml_pipeline.classes_)

# Validate the trained model
print("\nEvaluating model on validation dataset...")

y_val_pred = ml_pipeline.predict(X_val)

# Calculate evaluation metrics
accuracy = accuracy_score(y_val, y_val_pred)
precision = precision_score(y_val, y_val_pred, zero_division=0)
recall = recall_score(y_val, y_val_pred, zero_division=0)
f1 = f1_score(y_val, y_val_pred, zero_division=0)

print("\n========== VALIDATION RESULTS ==========")
print(f"Accuracy : {accuracy * 100:.2f}%")
print(f"Precision: {precision * 100:.2f}%")
print(f"Recall   : {recall * 100:.2f}%")
print(f"F1 Score : {f1 * 100:.2f}%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_val, y_val_pred))

print("\nClassification Report:")
print(classification_report(
    y_val,
    y_val_pred,
    target_names=["Benign", "Malicious"],
    zero_division=0
))

# Save trained model
MODEL_DIR.mkdir(parents=True, exist_ok=True)

model_path = MODEL_DIR / "deflectedge_ml_model.joblib"

joblib.dump(ml_pipeline, model_path)

print("\nML model saved successfully!")
print("Model location:", model_path)