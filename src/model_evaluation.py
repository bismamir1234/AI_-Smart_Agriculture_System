"""
Model Performance Comparison & Evaluation Module
================================================
AI Smart Agriculture Prediction System

Reusable module that loads ONLY **actual saved evaluation results** produced by
`src/classification.py` and `src/regression.py`:
- `models/classification_metrics.json`
- `models/regression_metrics.json`

Never uses manually entered or fabricated metrics. Designed to be imported
directly by the Streamlit web application in the next phase, or run from the
terminal to inspect the comparison tables, chart paths, and explanations.

Run from inside `Smart_Agriculture_AI/`:
    python src/model_evaluation.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = PROJECT_ROOT / "models"
ASSETS_DIR = PROJECT_ROOT / "assets"

CLS_METRICS_PATH = MODELS_DIR / "classification_metrics.json"
REG_METRICS_PATH = MODELS_DIR / "regression_metrics.json"

# Algorithm-specific intuition used only to explain whichever model actually wins
CLASSIFICATION_REASONS = {
    "Decision Tree": (
        "Simple threshold rules aligned well with distinct soil and climate boundaries across the 22 crops."
    ),
    "KNN": (
        "Scaled soil NPK and weather readings form tight clusters, so nearest neighbors captured crop similarity effectively."
    ),
    "Random Forest": (
        "Combining 200 diverse trees reduced overfitting compared to a single tree and modeled non-linear soil–weather interactions robustly."
    ),
    "SVM": (
        "With StandardScaler applied, the RBF kernel found clean non-linear maximum-margin boundaries across all 7 continuous features."
    ),
}

REGRESSION_REASONS = {
    "Linear Regression": (
        "Simple additive relationships generalized best across future years without overfitting historical noise."
    ),
    "Decision Tree Regressor": (
        "Rule-based splits captured strong crop- and state-specific yield regimes accurately."
    ),
    "Random Forest Regressor": (
        "Averaging 200 trees lowered variance and captured complex crop × state × rainfall × input interactions while avoiding single-tree overfitting."
    ),
    "Gradient Boosting Regressor": (
        "Sequential residual-correcting trees learned subtle crop- and input-intensity patterns that reduced prediction errors on unseen future years."
    ),
}


def _load_json(path: Path) -> dict[str, Any] | None:
    """Return parsed JSON dictionary if `path` exists, otherwise None."""
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _resolve_asset(rel_or_abs: str | None) -> Path | None:
    """Resolve an artifact path relative to PROJECT_ROOT and return it if present."""
    if not rel_or_abs:
        return None
    candidate = Path(rel_or_abs)
    if not candidate.is_absolute():
        candidate = PROJECT_ROOT / candidate
    return candidate if candidate.exists() else None


def explain_best_classification_model(payload: dict[str, Any]) -> str:
    """Build a data-driven explanation of the winning classifier from actual metrics."""
    df = pd.DataFrame(payload["models"]).sort_values(
        by=["Accuracy", "F1-Score (Macro)"], ascending=False
    ).reset_index(drop=True)

    best = df.iloc[0]
    name = str(best["Model"])
    reason = CLASSIFICATION_REASONS.get(name, "Achieved the strongest overall test-set generalization.")

    lines = [
        f"Best classification model: {name} "
        f"(Accuracy = {best['Accuracy']:.4f}, Macro Precision = {best['Precision (Macro)']:.4f}, "
        f"Macro Recall = {best['Recall (Macro)']:.4f}, Macro F1 = {best['F1-Score (Macro)']:.4f})."
    ]
    if len(df) > 1:
        runner = df.iloc[1]
        acc_gap = float(best["Accuracy"] - runner["Accuracy"])
        f1_gap = float(best["F1-Score (Macro)"] - runner["F1-Score (Macro)"])
        if abs(acc_gap) < 1e-6:
            lines.append(
                f"It tied {runner['Model']} on Accuracy and led by {f1_gap:+.4f} on Macro F1-Score."
            )
        else:
            lines.append(
                f"It outperformed the runner-up ({runner['Model']}) by {acc_gap:+.4f} Accuracy "
                f"and {f1_gap:+.4f} Macro F1-Score on the stratified test set."
            )
    lines.append(f"Why it performed best: {reason}")
    return " ".join(lines)


def explain_best_regression_model(payload: dict[str, Any]) -> str:
    """Build a data-driven explanation of the winning regressor from actual metrics."""
    df = pd.DataFrame(payload["models"]).sort_values(
        by=["RMSE", "R2 Score", "MAE"], ascending=[True, False, True]
    ).reset_index(drop=True)

    best = df.iloc[0]
    name = str(best["Model"])
    reason = REGRESSION_REASONS.get(name, "Achieved the lowest test-set error across unseen data.")

    lines = [
        f"Best regression model: {name} "
        f"(MAE = {best['MAE']:.4f}, RMSE = {best['RMSE']:.4f}, R² = {best['R2 Score']:.4f})."
    ]
    if len(df) > 1:
        runner = df.iloc[1]
        rmse_diff = float(runner["RMSE"] - best["RMSE"])
        r2_diff = float(best["R2 Score"] - runner["R2 Score"])
        lines.append(
            f"It achieved a lower RMSE than the runner-up ({runner['Model']}) by {rmse_diff:.4f} "
            f"yield units/ha (R² delta: {r2_diff:+.4f}) on the {payload.get('split_mode', 'test')} split."
        )
    lines.append(f"Why it performed best: {reason}")
    if payload.get("unit_note"):
        lines.append(f"Unit note: {payload['unit_note']}")
    return " ".join(lines)


def plot_classification_comparison_from_saved(payload: dict[str, Any], out_path: Path | None = None) -> Path:
    """Regenerate the classification metric comparison bar chart from saved JSON metrics."""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    target_path = out_path or (ASSETS_DIR / "classification_model_comparison.png")
    df = pd.DataFrame(payload["models"]).sort_values(
        by=["Accuracy", "F1-Score (Macro)"], ascending=False
    ).reset_index(drop=True)

    metrics = ["Accuracy", "Precision (Macro)", "Recall (Macro)", "F1-Score (Macro)"]
    x = np.arange(len(df))
    width = 0.19
    colors = ["#2563EB", "#16A34A", "#D97706", "#7C3AED"]

    fig, ax = plt.subplots(figsize=(11, 5.5))
    for i, (metric, col_hex) in enumerate(zip(metrics, colors)):
        bars = ax.bar(x + (i - 1.5) * width, df[metric].values, width, label=metric, color=col_hex, edgecolor="#0F172A", linewidth=0.5)
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.004,
                    f"{b.get_height():.3f}", ha="center", va="bottom", fontsize=7.5, rotation=90)

    ax.set_title("Crop Recommendation: Saved Model Comparison (Test Set)", fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(df["Model"].values, fontweight="bold")
    ax.set_ylabel("Score")
    ax.set_ylim(max(0.0, float(df[metrics].values.min()) - 0.05), 1.07)
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="lower right", ncol=2)
    plt.tight_layout()
    fig.savefig(target_path, dpi=150)
    plt.close(fig)
    return target_path


def plot_regression_comparison_from_saved(payload: dict[str, Any], out_path: Path | None = None) -> Path:
    """Regenerate the regression metric comparison bar chart from saved JSON metrics."""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    target_path = out_path or (ASSETS_DIR / "regression_model_comparison.png")
    df = pd.DataFrame(payload["models"]).sort_values(
        by=["RMSE", "R2 Score", "MAE"], ascending=[True, False, True]
    ).reset_index(drop=True)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    specs = [
        ("MAE", "MAE (Lower is Better)", "#2563EB", True),
        ("RMSE", "RMSE (Lower is Better)", "#DC2626", True),
        ("R2 Score", "R² Score (Higher is Better)", "#16A34A", False),
    ]
    names = df["Model"].tolist()[::-1]

    for ax, (col, title, color, positive_only) in zip(axes, specs):
        vals = df[col].values[::-1]
        bars = ax.barh(names, vals, color=color, alpha=0.82, edgecolor="#0F172A", linewidth=0.5)
        ax.set_title(title, fontweight="bold")
        ax.set_xlabel(col)
        for b in bars:
            w = b.get_width()
            offset = (abs(float(vals.max() - vals.min())) * 0.04 or 0.01) * (1 if w >= 0 else -1)
            ax.text(w + offset, b.get_y() + b.get_height() / 2, f"{w:.3f}",
                    va="center", ha=("left" if w >= 0 else "right"), fontsize=8.5)
        if positive_only:
            ax.set_xlim(0, float(vals.max()) * 1.28)
        else:
            ax.axvline(0.0, color="#0F172A", linewidth=0.9)
            ax.set_xlim(min(0.0, float(vals.min()) - 0.15), max(1.0, float(vals.max()) + 0.15))
        ax.grid(axis="x", linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

    fig.suptitle("Crop Yield Regression: Saved Model Comparison (Test Set)", fontsize=13.5, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(target_path, dpi=150)
    plt.close(fig)
    return target_path


def load_classification_results(rebuild_chart_if_missing: bool = True) -> dict[str, Any] | None:
    """Return structured classification comparison results for CLI or Streamlit."""
    payload = _load_json(CLS_METRICS_PATH)
    if payload is None:
        return None

    metrics_df = pd.DataFrame(payload["models"]).sort_values(
        by=["Accuracy", "F1-Score (Macro)"], ascending=False
    ).reset_index(drop=True)

    artifacts = payload.get("artifacts", {})
    cmp_path = _resolve_asset(artifacts.get("comparison_chart"))
    if cmp_path is None and rebuild_chart_if_missing:
        cmp_path = plot_classification_comparison_from_saved(payload)
    cm_path = _resolve_asset(artifacts.get("confusion_matrices"))

    return {
        "available": True,
        "metrics_df": metrics_df,
        "best_model": payload["best_model"],
        "selection_criterion": payload.get("selection_criterion", ""),
        "num_train_rows": payload.get("num_train_rows"),
        "num_test_rows": payload.get("num_test_rows"),
        "num_classes": payload.get("num_classes"),
        "split_strategy": payload.get("split_strategy"),
        "model_path": _resolve_asset(payload.get("model_path")),
        "comparison_chart_path": cmp_path,
        "confusion_matrix_path": cm_path,
        "classification_report": payload.get("best_model_classification_report"),
        "explanation": explain_best_classification_model(payload),
    }


def load_regression_results(rebuild_chart_if_missing: bool = True) -> dict[str, Any] | None:
    """Return structured regression comparison results for CLI or Streamlit."""
    payload = _load_json(REG_METRICS_PATH)
    if payload is None:
        return None

    metrics_df = pd.DataFrame(payload["models"]).sort_values(
        by=["RMSE", "R2 Score", "MAE"], ascending=[True, False, True]
    ).reset_index(drop=True)

    artifacts = payload.get("artifacts", {})
    cmp_path = _resolve_asset(artifacts.get("comparison_chart"))
    if cmp_path is None and rebuild_chart_if_missing:
        cmp_path = plot_regression_comparison_from_saved(payload)
    avp_path = _resolve_asset(artifacts.get("actual_vs_predicted"))

    return {
        "available": True,
        "metrics_df": metrics_df,
        "best_model": payload["best_model"],
        "selection_criterion": payload.get("selection_criterion", ""),
        "unit_note": payload.get("unit_note", ""),
        "split_mode": payload.get("split_mode"),
        "train_years": payload.get("train_years"),
        "test_years": payload.get("test_years"),
        "num_train_rows": payload.get("num_train_rows"),
        "num_test_rows": payload.get("num_test_rows"),
        "excluded_leakage_features": payload.get("excluded_leakage_features", []),
        "excluded_incompatible_crops": payload.get("excluded_incompatible_crops", []),
        "model_path": _resolve_asset(payload.get("model_path")),
        "comparison_chart_path": cmp_path,
        "actual_vs_predicted_path": avp_path,
        "explanation": explain_best_regression_model(payload),
    }


def get_comparison_summary() -> dict[str, Any]:
    """Single entry point for Streamlit to fetch both comparison sections cleanly."""
    return {
        "classification": load_classification_results(),
        "regression": load_regression_results(),
    }


def print_report() -> None:
    """Print an honest, terminal-friendly report using ONLY saved real results."""
    summary = get_comparison_summary()

    print("=" * 80)
    print("AI Smart Agriculture Prediction System — Model Performance Comparison")
    print("=" * 80)

    # --- Classification ---
    cls_res = summary["classification"]
    print("\n[1] CLASSIFICATION — Crop Recommendation")
    if cls_res is None:
        print(f"  No saved results found at: {CLS_METRICS_PATH}")
        print("  Run `python src/classification.py` first to generate actual metrics & confusion matrices.")
    else:
        cols = ["Model", "Accuracy", "Precision (Macro)", "Recall (Macro)", "F1-Score (Macro)"]
        print(cls_res["metrics_df"][cols].to_string(index=False, float_format=lambda v: f"{v:.4f}"))
        print(f"\n  {cls_res['explanation']}")
        print(f"  Comparison chart  : {cls_res['comparison_chart_path']}")
        print(f"  Confusion matrices: {cls_res['confusion_matrix_path']}")
        print(f"  Saved model       : {cls_res['model_path']}")

    # --- Regression ---
    reg_res = summary["regression"]
    print("\n[2] REGRESSION — Crop Yield Prediction")
    if reg_res is None:
        print(f"  No saved results found at: {REG_METRICS_PATH}")
        print("  Run `python src/regression.py` first to generate actual metrics & Actual-vs-Predicted plots.")
    else:
        cols = ["Model", "MAE", "RMSE", "R2 Score"]
        print(reg_res["metrics_df"][cols].to_string(index=False, float_format=lambda v: f"{v:.4f}"))
        print(f"\n  {reg_res['explanation']}")
        print(f"  Comparison chart    : {reg_res['comparison_chart_path']}")
        print(f"  Actual vs Predicted : {reg_res['actual_vs_predicted_path']}")
        print(f"  Saved model         : {reg_res['model_path']}")

    print("\n" + "=" * 80)


if __name__ == "__main__":
    print_report()
