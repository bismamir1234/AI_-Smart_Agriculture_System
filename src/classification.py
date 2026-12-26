"""
Step 4A: Crop Recommendation Classification Module
==================================================
AI Smart Agriculture Prediction System

Trains, evaluates, and compares four classification algorithms on
`datasets/crop_recommendation.csv`:
1. Decision Tree Classifier
2. K-Nearest Neighbors (KNN) Classifier
3. Random Forest Classifier
4. Support Vector Machine (SVM) Classifier

Key ML best practices applied:
- Stratified train/test split (80% train / 20% test, same class balance in both)
- sklearn Pipeline with SimpleImputer (+ StandardScaler where appropriate)
  so preprocessing is fit ONLY on the training set (prevents data leakage)
- Evaluates Accuracy, Macro/Weighted Precision, Recall, and F1-Score
- Saves confusion matrices and a comparison chart in `assets/`
- Selects the best model based on actual test set performance and saves
  the fitted Pipeline to `models/crop_classifier.pkl` using joblib

Run from inside `Smart_Agriculture_AI/`:
    python src/classification.py
"""

import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.calibration import CalibratedClassifierCV
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)

# Project paths (resolved relative to this script so it works from any directory)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "datasets" / "crop_recommendation.csv"
MODELS_DIR = PROJECT_ROOT / "models"
ASSETS_DIR = PROJECT_ROOT / "assets"
MODEL_OUT_PATH = MODELS_DIR / "crop_classifier.pkl"

FEATURE_COLS = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
TARGET_COL = "label"
RANDOM_STATE = 42


def load_data(data_path: Path = DATA_PATH) -> tuple[pd.DataFrame, pd.Series]:
    """Load and clean the Crop Recommendation dataset."""
    if not data_path.exists():
        raise FileNotFoundError(f"Dataset not found: {data_path}")

    df = pd.read_csv(data_path).drop_duplicates().reset_index(drop=True)
    missing_cols = set(FEATURE_COLS + [TARGET_COL]) - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing expected columns: {sorted(missing_cols)}")

    X = df[FEATURE_COLS].copy()
    y = df[TARGET_COL].copy()
    return X, y


def build_pipelines() -> dict[str, Pipeline]:
    """
    Build leakage-free sklearn Pipelines for all four classifiers.

    - StandardScaler is essential for distance/margin-based models (KNN, SVM).
    - Tree-based models (Decision Tree, Random Forest) are invariant to
      monotonic feature scaling, so they only need median imputation.
    """
    return {
        "Decision Tree": Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("model", DecisionTreeClassifier(random_state=RANDOM_STATE)),
        ]),
        "KNN": Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("model", KNeighborsClassifier(n_neighbors=5)),
        ]),
        "Random Forest": Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("model", RandomForestClassifier(n_estimators=200, random_state=RANDOM_STATE)),
        ]),
        "SVM": Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("model", CalibratedClassifierCV(SVC(kernel="rbf", random_state=RANDOM_STATE), ensemble=False)),
        ]),
    }


def plot_confusion_matrices(
    cms: dict[str, np.ndarray],
    class_labels: list[str],
    out_path: Path,
) -> None:
    """Save a 2x2 grid of confusion matrices for all four classifiers."""
    fig, axes = plt.subplots(2, 2, figsize=(16, 14))
    axes = axes.ravel()

    for ax, (name, cm) in zip(axes, cms.items()):
        im = ax.imshow(cm, cmap="Greens", aspect="auto")
        ax.set_title(f"{name} — Confusion Matrix", fontsize=12, fontweight="bold", pad=8)
        ax.set_xticks(range(len(class_labels)))
        ax.set_yticks(range(len(class_labels)))
        ax.set_xticklabels(class_labels, rotation=90, fontsize=7.5)
        ax.set_yticklabels(class_labels, fontsize=7.5)
        ax.set_xlabel("Predicted Crop")
        ax.set_ylabel("Actual Crop")

        max_val = cm.max() if cm.size else 1
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                val = cm[i, j]
                if val > 0:
                    color = "white" if val > max_val * 0.55 else "#0F172A"
                    ax.text(j, i, str(val), ha="center", va="center", fontsize=6.8, color=color)

        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)

    fig.suptitle("Crop Recommendation: Test-Set Confusion Matrices (22 Crops)", fontsize=15, fontweight="bold", y=0.99)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def plot_model_comparison(results_df: pd.DataFrame, out_path: Path) -> None:
    """Save a grouped bar chart comparing Accuracy, Macro Precision, Recall & F1."""
    metrics = ["Accuracy", "Precision (Macro)", "Recall (Macro)", "F1-Score (Macro)"]
    x = np.arange(len(results_df))
    width = 0.19
    colors = ["#2563EB", "#16A34A", "#D97706", "#7C3AED"]

    fig, ax = plt.subplots(figsize=(11, 5.5))
    for i, (metric, col_hex) in enumerate(zip(metrics, colors)):
        vals = results_df[metric].values
        bars = ax.bar(x + (i - 1.5) * width, vals, width, label=metric, color=col_hex, edgecolor="#0F172A", linewidth=0.5)
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.004,
                    f"{b.get_height():.3f}", ha="center", va="bottom", fontsize=7.5, rotation=90)

    ax.set_title("Crop Recommendation: Model Performance Comparison (Test Set)", fontsize=13, fontweight="bold", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(results_df["Model"].values, fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Score")
    min_score = max(0.0, float(results_df[metrics].values.min()) - 0.05)
    ax.set_ylim(min_score, 1.07)
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="lower right", ncol=2)
    plt.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def train_and_evaluate() -> tuple[pd.DataFrame, str, Pipeline]:
    """Train all four models, compare metrics, save plots and best model."""
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    X, y = load_data()
    print(f"Loaded dataset: {X.shape[0]:,} rows, {X.shape[1]} features, {y.nunique()} crop classes")

    # Stratified split keeps exact class balance (80 train / 20 test per crop)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.20,
        random_state=RANDOM_STATE,
        stratify=y,
    )
    print(f"Train shape: {X_train.shape} | Test shape: {X_test.shape}\n")

    pipelines = build_pipelines()
    class_labels = sorted(y.unique().tolist())

    rows = []
    trained_models: dict[str, Pipeline] = {}
    cms: dict[str, np.ndarray] = {}

    for name, pipe in pipelines.items():
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)

        acc = accuracy_score(y_test, y_pred)
        prec_macro = precision_score(y_test, y_pred, average="macro", zero_division=0)
        rec_macro = recall_score(y_test, y_pred, average="macro", zero_division=0)
        f1_macro = f1_score(y_test, y_pred, average="macro", zero_division=0)
        f1_weighted = f1_score(y_test, y_pred, average="weighted", zero_division=0)

        rows.append({
            "Model": name,
            "Accuracy": acc,
            "Precision (Macro)": prec_macro,
            "Recall (Macro)": rec_macro,
            "F1-Score (Macro)": f1_macro,
            "F1-Score (Weighted)": f1_weighted,
        })
        trained_models[name] = pipe
        cms[name] = confusion_matrix(y_test, y_pred, labels=class_labels)

    results_df = (
        pd.DataFrame(rows)
        .sort_values(by=["Accuracy", "F1-Score (Macro)"], ascending=False)
        .reset_index(drop=True)
    )

    print("=== Model Performance Comparison (Actual Test Set Results) ===")
    print(results_df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

    best_model_name = str(results_df.loc[0, "Model"])
    best_model = trained_models[best_model_name]
    best_pred = best_model.predict(X_test)

    print(f"\nSelected Best Model: {best_model_name}")
    print(f"  Test Accuracy      : {results_df.loc[0, 'Accuracy']:.4f}")
    print(f"  Test F1 (Macro)    : {results_df.loc[0, 'F1-Score (Macro)']:.4f}")

    print(f"\n=== Classification Report: {best_model_name} ===")
    print(classification_report(y_test, best_pred, zero_division=0))

    # Save visual diagnostics
    cm_path = ASSETS_DIR / "classification_confusion_matrices.png"
    cmp_path = ASSETS_DIR / "classification_model_comparison.png"
    plot_confusion_matrices(cms, class_labels, cm_path)
    plot_model_comparison(results_df, cmp_path)
    print(f"Saved confusion matrices : {cm_path}")
    print(f"Saved comparison chart   : {cmp_path}")

    # Save best fitted Pipeline (includes imputer + scaler if applicable + classifier)
    joblib.dump(best_model, MODEL_OUT_PATH, compress=3)
    print(f"Saved best model         : {MODEL_OUT_PATH} ({MODEL_OUT_PATH.stat().st_size:,} bytes)")

    # Save actual evaluation metrics so src/model_evaluation.py and Streamlit can load them
    metrics_payload = {
        "task": "classification",
        "dataset": "datasets/crop_recommendation.csv",
        "target": TARGET_COL,
        "features": FEATURE_COLS,
        "num_train_rows": int(len(X_train)),
        "num_test_rows": int(len(X_test)),
        "num_classes": int(len(class_labels)),
        "class_labels": class_labels,
        "split_strategy": "stratified_80_20",
        "best_model": best_model_name,
        "selection_criterion": "Highest test Accuracy (tie-break: highest Macro F1-Score)",
        "model_path": "models/crop_classifier.pkl",
        "artifacts": {
            "confusion_matrices": "assets/classification_confusion_matrices.png",
            "comparison_chart": "assets/classification_model_comparison.png",
        },
        "models": results_df.to_dict(orient="records"),
        "best_model_classification_report": classification_report(
            y_test, best_pred, output_dict=True, zero_division=0
        ),
    }
    metrics_path = MODELS_DIR / "classification_metrics.json"
    metrics_path.write_text(json.dumps(metrics_payload, indent=2), encoding="utf-8")
    print(f"Saved evaluation metrics : {metrics_path}")

    return results_df, best_model_name, best_model


if __name__ == "__main__":
    train_and_evaluate()
