"""
Step 4B: Crop Yield Prediction Regression Module
================================================
AI Smart Agriculture Prediction System

Trains, evaluates, and compares four regression algorithms on
`datasets/crop_yield.csv`:
1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor

Unit & Data Quality Notes:
- Target column: `Yield` (reported yield per hectare; tonnes/ha for most crops)
- `Coconut` rows (172 records) are EXCLUDED from this combined model because
  their source unit is **nuts per hectare**, NOT tonnes per hectare.
- Note: In official Indian DES records, fiber crops (`Cotton(lint)`, `Jute`,
  `Mesta`) are often reported in **bales** (170–180 kg) rather than tonnes.
  Keep this in mind when interpreting crop-level errors.
- Partial year `2020` (37 rows, all from `Uttarakhand`) is held out from the
  chronological test window (`2016–2019`) so the test period is representative.

Data Leakage Prevention:
- `Production` is strictly EXCLUDED from input features `X` because harvest
  output directly determines `Yield` and is unknown before harvest.
- Default split is **chronological** (`1997–2015` train, `2016–2019` test)
  so future data never leaks into training historical predictions.
- All imputers, scalers, and one-hot encoders live inside `sklearn` Pipelines
  so they are fit ONLY on training data.

Run from inside `Smart_Agriculture_AI/`:
    python src/regression.py
    python src/regression.py --split-mode random   # optional comparison mode
"""

import argparse
import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "datasets" / "crop_yield.csv"
MODELS_DIR = PROJECT_ROOT / "models"
ASSETS_DIR = PROJECT_ROOT / "assets"
MODEL_OUT_PATH = MODELS_DIR / "yield_regressor.pkl"

# Genuine pre-harvest raw columns (NO `Production` — prevents target leakage!)
CATEGORICAL_FEATURES = ["Crop", "Season", "State"]
RAW_NUMERIC_FEATURES = ["Crop_Year", "Area", "Annual_Rainfall", "Fertilizer", "Pesticide"]
ENGINEERED_FEATURES = ["Fertilizer_per_ha", "Pesticide_per_ha"]
NUMERIC_FEATURES = RAW_NUMERIC_FEATURES + ENGINEERED_FEATURES
ALL_FEATURES = CATEGORICAL_FEATURES + NUMERIC_FEATURES
TARGET_COL = "Yield"

# Flagged crops whose official units differ from metric tonnes
INCOMPATIBLE_UNIT_CROPS = {"Coconut"}          # nuts/ha — excluded from modeling
BALE_UNIT_REVIEW_CROPS = {"Cotton(lint)", "Jute", "Mesta"}  # noted for error review

RANDOM_STATE = 42
TRAIN_END_YEAR = 2015
TEST_END_YEAR = 2019


def add_preharvest_ratios(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute safe pre-harvest input intensity ratios (per hectare).
    Uses ONLY `Fertilizer`, `Pesticide`, and `Area` — never `Production` or `Yield`.
    """
    out = df.copy()
    safe_area = out["Area"].replace(0, np.nan)
    out["Fertilizer_per_ha"] = out["Fertilizer"] / safe_area
    out["Pesticide_per_ha"] = out["Pesticide"] / safe_area
    return out


def load_and_clean_data(data_path: Path = DATA_PATH) -> pd.DataFrame:
    """Load `crop_yield.csv`, trim text whitespace, check units, and clean rows."""
    if not data_path.exists():
        raise FileNotFoundError(f"Dataset not found: {data_path}")

    df = pd.read_csv(data_path)
    required = set(CATEGORICAL_FEATURES + RAW_NUMERIC_FEATURES + [TARGET_COL])
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing expected columns: {sorted(missing)}")

    # Strip trailing whitespace discovered during EDA (e.g., 'Kharif     ', 'Coconut ')
    for col in CATEGORICAL_FEATURES:
        df[col] = df[col].astype(str).str.strip()

    # Drop missing targets/area and exact duplicates (defensive cleanup)
    df = df.dropna(subset=[TARGET_COL, "Area", "Crop_Year"]).drop_duplicates().copy()

    # Remove rows with non-positive area (cannot compute meaningful per-ha ratios)
    df = df[df["Area"] > 0].copy()

    # Separate Coconut (recorded in nuts/ha, NOT tonnes/ha)
    removed_coconut = int(df["Crop"].isin(INCOMPATIBLE_UNIT_CROPS).sum())
    df = df[~df["Crop"].isin(INCOMPATIBLE_UNIT_CROPS)].reset_index(drop=True)
    print(f"Excluded {removed_coconut} incompatible-unit rows ({sorted(INCOMPATIBLE_UNIT_CROPS)} = nuts/ha).")
    print(f"Note: Review errors carefully for fiber crops possibly reported in bales: {sorted(BALE_UNIT_REVIEW_CROPS)}")

    # Add safe pre-harvest input intensity ratios
    df = add_preharvest_ratios(df)
    return df


def split_data(
    df: pd.DataFrame,
    split_mode: str = "chronological",
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """
    Split dataset into training and testing sets.
    - 'chronological' (default, recommended): Train on 1997–2015, test on 2016–2019
      (partial year 2020 held out). Prevents future-to-past leakage.
    - 'random': Standard 80/20 train_test_split (for classroom comparison only).
    """
    if split_mode == "chronological":
        train_df = df[df["Crop_Year"] <= TRAIN_END_YEAR].copy()
        test_df = df[(df["Crop_Year"] > TRAIN_END_YEAR) & (df["Crop_Year"] <= TEST_END_YEAR)].copy()
        partial_2020 = int((df["Crop_Year"] > TEST_END_YEAR).sum())
        print(
            f"Chronological Split -> Train (1997–{TRAIN_END_YEAR}): {len(train_df):,} rows | "
            f"Test ({TRAIN_END_YEAR + 1}–{TEST_END_YEAR}): {len(test_df):,} rows | "
            f"Held-out partial 2020: {partial_2020} rows"
        )
        X_train = train_df[ALL_FEATURES].copy()
        y_train = train_df[TARGET_COL].copy()
        X_test = test_df[ALL_FEATURES].copy()
        y_test = test_df[TARGET_COL].copy()
    elif split_mode == "random":
        df_window = df[df["Crop_Year"] <= TEST_END_YEAR].copy()
        X_train, X_test, y_train, y_test = train_test_split(
            df_window[ALL_FEATURES].copy(),
            df_window[TARGET_COL].copy(),
            test_size=0.20,
            random_state=RANDOM_STATE,
        )
        print(f"Random 80/20 Split (comparison only) -> Train: {len(X_train):,} rows | Test: {len(X_test):,} rows")
    else:
        raise ValueError("split_mode must be 'chronological' or 'random'")

    # Explicit leakage safeguard
    assert "Production" not in X_train.columns, "Leakage detected: Production must not be in X!"
    return X_train, X_test, y_train, y_test


def build_preprocessor() -> ColumnTransformer:
    """Create a leakage-free ColumnTransformer for numeric & categorical features."""
    numeric_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    return ColumnTransformer(transformers=[
        ("num", numeric_transformer, NUMERIC_FEATURES),
        ("cat", categorical_transformer, CATEGORICAL_FEATURES),
    ])


def build_pipelines() -> dict[str, Pipeline]:
    """Build complete preprocessing + regressor Pipelines for all four algorithms."""
    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree Regressor": DecisionTreeRegressor(random_state=RANDOM_STATE),
        "Random Forest Regressor": RandomForestRegressor(
            n_estimators=200,
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
        "Gradient Boosting Regressor": GradientBoostingRegressor(random_state=RANDOM_STATE),
    }
    return {
        name: Pipeline(steps=[
            ("preprocessor", build_preprocessor()),
            ("model", reg),
        ])
        for name, reg in models.items()
    }


def plot_actual_vs_predicted(
    y_test: pd.Series,
    predictions: dict[str, np.ndarray],
    metrics_lookup: dict[str, dict[str, float]],
    out_path: Path,
) -> None:
    """Save a 2x2 grid of Actual vs Predicted yield scatter plots."""
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 11))
    axes = axes.ravel()
    palette = ["#2563EB", "#D97706", "#16A34A", "#7C3AED"]

    y_arr = np.asarray(y_test)
    p_max = float(max(y_arr.max(), max(np.max(p) for p in predictions.values())))

    for ax, (name, y_pred), col_hex in zip(axes, predictions.items(), palette):
        m = metrics_lookup[name]
        ax.scatter(y_arr, y_pred, s=12, alpha=0.40, color=col_hex, edgecolors="none")
        ax.plot([0, p_max], [0, p_max], color="#DC2626", linestyle="--", linewidth=1.4, label="Ideal (Actual = Predicted)")
        ax.set_title(
            f"{name}\nRMSE: {m['RMSE']:.2f} | MAE: {m['MAE']:.2f} | R²: {m['R2 Score']:.3f}",
            fontsize=10.5,
            fontweight="bold",
        )
        ax.set_xlabel("Actual Yield (reported units/ha, excl. Coconut)")
        ax.set_ylabel("Predicted Yield (reported units/ha, excl. Coconut)")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend(loc="upper left", fontsize=8.5)

    fig.suptitle(
        "Crop Yield Prediction: Actual vs Predicted (Test Set, Excl. Coconut nuts/ha)",
        fontsize=14,
        fontweight="bold",
        y=0.98,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def plot_model_comparison(results_df: pd.DataFrame, out_path: Path) -> None:
    """Save side-by-side RMSE (lower is better) and R² Score (higher is better) charts."""
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.2))
    names = results_df["Model"].tolist()

    # RMSE chart
    bars1 = axes[0].barh(names[::-1], results_df["RMSE"].values[::-1], color="#DC2626", alpha=0.82, edgecolor="#0F172A")
    axes[0].set_title("RMSE by Model (Lower is Better)", fontweight="bold")
    axes[0].set_xlabel("RMSE (reported yield units/ha, excl. Coconut)")
    for b in bars1:
        axes[0].text(b.get_width() + 0.1, b.get_y() + b.get_height() / 2,
                     f"{b.get_width():.3f}", va="center", fontsize=9)
    axes[0].set_xlim(right=float(results_df["RMSE"].max()) * 1.22)
    axes[0].grid(axis="x", linestyle="--", alpha=0.5)
    axes[0].set_axisbelow(True)

    # R² Score chart
    bars2 = axes[1].barh(names[::-1], results_df["R2 Score"].values[::-1], color="#16A34A", alpha=0.82, edgecolor="#0F172A")
    axes[1].set_title("R² Score by Model (Higher is Better)", fontweight="bold")
    axes[1].set_xlabel("R² Score")
    axes[1].axvline(0.0, color="#0F172A", linewidth=0.9)
    for b in bars2:
        w = b.get_width()
        offset = 0.01 if w >= 0 else -0.01
        ha = "left" if w >= 0 else "right"
        axes[1].text(w + offset, b.get_y() + b.get_height() / 2, f"{w:.3f}", va="center", ha=ha, fontsize=9)
    min_r2 = min(0.0, float(results_df["R2 Score"].min()) - 0.15)
    max_r2 = max(1.0, float(results_df["R2 Score"].max()) + 0.15)
    axes[1].set_xlim(min_r2, max_r2)
    axes[1].grid(axis="x", linestyle="--", alpha=0.5)
    axes[1].set_axisbelow(True)

    fig.suptitle("Crop Yield Regression: Test-Set Performance Comparison", fontsize=14, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def train_and_evaluate(split_mode: str = "chronological") -> tuple[pd.DataFrame, str, Pipeline]:
    """Train all four regressors, evaluate, plot, and save the best model."""
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    df = load_and_clean_data()
    X_train, X_test, y_train, y_test = split_data(df, split_mode=split_mode)

    pipelines = build_pipelines()
    rows = []
    trained_models: dict[str, Pipeline] = {}
    predictions: dict[str, np.ndarray] = {}
    metrics_lookup: dict[str, dict[str, float]] = {}

    for name, pipe in pipelines.items():
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)

        mae = float(mean_absolute_error(y_test, y_pred))
        mse = float(mean_squared_error(y_test, y_pred))
        rmse = float(np.sqrt(mse))
        r2 = float(r2_score(y_test, y_pred))

        m = {"Model": name, "MAE": mae, "MSE": mse, "RMSE": rmse, "R2 Score": r2}
        rows.append(m)
        trained_models[name] = pipe
        predictions[name] = y_pred
        metrics_lookup[name] = m

    # Select best model by lowest RMSE (tie-break: highest R², lowest MAE)
    results_df = (
        pd.DataFrame(rows)
        .sort_values(by=["RMSE", "R2 Score", "MAE"], ascending=[True, False, True])
        .reset_index(drop=True)
    )

    print("\n=== Regression Model Comparison (Actual Test Set Results) ===")
    print("Target Unit Note: reported yield per hectare (tonnes/ha for most crops; Coconut nuts/ha excluded)")
    print(results_df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

    best_model_name = str(results_df.loc[0, "Model"])
    best_model = trained_models[best_model_name]

    print(f"\nSelected Best Model: {best_model_name}")
    print(f"  MAE      : {results_df.loc[0, 'MAE']:.4f}")
    print(f"  MSE      : {results_df.loc[0, 'MSE']:.4f}")
    print(f"  RMSE     : {results_df.loc[0, 'RMSE']:.4f}")
    print(f"  R2 Score : {results_df.loc[0, 'R2 Score']:.4f}")

    # Save diagnostic plots
    avp_path = ASSETS_DIR / "regression_actual_vs_predicted.png"
    cmp_path = ASSETS_DIR / "regression_model_comparison.png"
    plot_actual_vs_predicted(y_test, predictions, metrics_lookup, avp_path)
    plot_model_comparison(results_df, cmp_path)
    print(f"\nSaved Actual vs Predicted plot : {avp_path}")
    print(f"Saved model comparison chart   : {cmp_path}")

    # Save full fitted Pipeline (preprocessor + regressor) with joblib compression
    joblib.dump(best_model, MODEL_OUT_PATH, compress=3)
    print(f"Saved best model               : {MODEL_OUT_PATH} ({MODEL_OUT_PATH.stat().st_size:,} bytes)")
    print(f"Expected input columns for inference: {ALL_FEATURES}")

    # Save actual evaluation metrics so src/model_evaluation.py and Streamlit can load them
    metrics_payload = {
        "task": "regression",
        "dataset": "datasets/crop_yield.csv",
        "target": TARGET_COL,
        "unit_note": "Reported yield per hectare (tonnes/ha for most crops; Coconut nuts/ha excluded; review Cotton(lint)/Jute/Mesta bales).",
        "features": ALL_FEATURES,
        "excluded_leakage_features": ["Production"],
        "excluded_incompatible_crops": sorted(INCOMPATIBLE_UNIT_CROPS),
        "num_train_rows": int(len(X_train)),
        "num_test_rows": int(len(X_test)),
        "split_mode": split_mode,
        "train_years": [int(X_train["Crop_Year"].min()), int(X_train["Crop_Year"].max())],
        "test_years": [int(X_test["Crop_Year"].min()), int(X_test["Crop_Year"].max())],
        "best_model": best_model_name,
        "selection_criterion": "Lowest test RMSE (tie-break: highest R2 Score, lowest MAE)",
        "model_path": "models/yield_regressor.pkl",
        "artifacts": {
            "actual_vs_predicted": "assets/regression_actual_vs_predicted.png",
            "comparison_chart": "assets/regression_model_comparison.png",
        },
        "models": results_df.to_dict(orient="records"),
    }
    metrics_path = MODELS_DIR / "regression_metrics.json"
    metrics_path.write_text(json.dumps(metrics_payload, indent=2), encoding="utf-8")
    print(f"Saved evaluation metrics       : {metrics_path}")

    return results_df, best_model_name, best_model


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train and compare crop yield regressors.")
    parser.add_argument(
        "--split-mode",
        choices=["chronological", "random"],
        default="chronological",
        help="Use 'chronological' (default, leak-free) or 'random' (80/20 comparison).",
    )
    args = parser.parse_args()
    train_and_evaluate(split_mode=args.split_mode)
