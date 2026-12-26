"""
Inference & Input Validation Module
===================================
AI Smart Agriculture Prediction System

Loads the ALREADY-TRAINED models strictly in read-only mode using Joblib:
- `models/crop_classifier.pkl`
- `models/yield_regressor.pkl`

Responsibilities:
- Enforce the EXACT feature names and column order used during training.
- Validate user inputs (missing values, NaN/inf, negative/out-of-range values,
  zero area, incompatible units like Coconut nuts/ha).
- Compute safe pre-harvest ratios (`Fertilizer_per_ha`, `Pesticide_per_ha`)
  for regression inference (never uses `Production`).
- Never retrain models and never return hardcoded/fake predictions.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = PROJECT_ROOT / "models"
CLASSIFIER_PATH = MODELS_DIR / "crop_classifier.pkl"
REGRESSOR_PATH = MODELS_DIR / "yield_regressor.pkl"

# MUST match `FEATURE_COLS` in src/classification.py exactly
CLASSIFIER_FEATURES = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

# MUST match `ALL_FEATURES` in src/regression.py exactly
REGRESSOR_CATEGORICAL_FEATURES = ["Crop", "Season", "State"]
REGRESSOR_RAW_NUMERIC_FEATURES = ["Crop_Year", "Area", "Annual_Rainfall", "Fertilizer", "Pesticide"]
REGRESSOR_ENGINEERED_FEATURES = ["Fertilizer_per_ha", "Pesticide_per_ha"]
REGRESSOR_FEATURES = (
    REGRESSOR_CATEGORICAL_FEATURES
    + REGRESSOR_RAW_NUMERIC_FEATURES
    + REGRESSOR_ENGINEERED_FEATURES
)

INCOMPATIBLE_UNIT_CROPS = {"Coconut"}  # Source unit is nuts/ha, NOT tonnes/ha
BALE_UNIT_REVIEW_CROPS = {"Cotton(lint)", "Jute", "Mesta"}

# Reasonable physical validation bounds for user-facing input checks
CLASSIFICATION_BOUNDS: dict[str, tuple[float, float, str]] = {
    "N": (0.0, 300.0, "Nitrogen (N)"),
    "P": (0.0, 300.0, "Phosphorus (P)"),
    "K": (0.0, 400.0, "Potassium (K)"),
    "temperature": (-10.0, 60.0, "Temperature (°C)"),
    "humidity": (0.0, 100.0, "Humidity (%)"),
    "ph": (0.0, 14.0, "Soil pH"),
    "rainfall": (0.0, 1000.0, "Rainfall (mm)"),
}


def load_model_joblib(model_path: Path) -> Any:
    """Load a trained `.pkl` pipeline with joblib (read-only)."""
    if not model_path.exists():
        raise FileNotFoundError(
            f"Trained model file not found: {model_path}. "
            f"Train it first before running predictions."
        )
    try:
        import joblib
    except ImportError as exc:
        raise ImportError(
            "The `joblib` package is not installed in this Python environment. "
            "Install dependencies with `pip install -r requirements.txt`."
        ) from exc

    return joblib.load(model_path)


def _to_finite_float(value: Any, label: str) -> tuple[float | None, str | None]:
    """Safely convert a user value to a finite float, returning (val, error_msg)."""
    if value is None or (isinstance(value, str) and value.strip() == ""):
        return None, f"{label} is required."
    try:
        num = float(value)
    except (TypeError, ValueError):
        return None, f"{label} must be a valid number."
    if not math.isfinite(num):
        return None, f"{label} cannot be NaN or infinite."
    return num, None


def _verify_model_feature_order(model: Any, input_df: pd.DataFrame, model_label: str) -> None:
    """Verify input DataFrame columns and order match fitted sklearn estimator."""
    expected = getattr(model, "feature_names_in_", None)
    if expected is None:
        return
    expected_list = [str(c) for c in expected]
    actual_list = list(input_df.columns)
    if actual_list != expected_list:
        raise ValueError(
            f"Feature mismatch for {model_label}: expected {expected_list}, got {actual_list}."
        )


def validate_classification_input(payload: dict[str, Any]) -> tuple[pd.DataFrame | None, list[str]]:
    """
    Validate raw user inputs for crop recommendation and return a single-row
    DataFrame with the exact column order expected by `crop_classifier.pkl`.
    """
    errors: list[str] = []
    cleaned: dict[str, float] = {}

    for col in CLASSIFIER_FEATURES:
        low, high, label = CLASSIFICATION_BOUNDS[col]
        raw_val = payload.get(col)
        num, err = _to_finite_float(raw_val, label)
        if err:
            errors.append(err)
            continue
        assert num is not None
        if num < low or num > high:
            errors.append(f"{label} must be between {low:g} and {high:g} (got {num:g}).")
            continue
        cleaned[col] = num

    if errors:
        return None, errors

    df = pd.DataFrame([cleaned], columns=CLASSIFIER_FEATURES)
    return df, []


def validate_regression_input(payload: dict[str, Any]) -> tuple[pd.DataFrame | None, list[str]]:
    """
    Validate raw user inputs for crop yield prediction, compute safe pre-harvest
    intensity ratios, and return a single-row DataFrame in the exact column order
    expected by `yield_regressor.pkl`.
    """
    errors: list[str] = []
    cleaned: dict[str, Any] = {}

    # Guard against accidental leakage fields
    if "Production" in payload:
        errors.append("'Production' must not be passed as an input feature (target leakage).")

    # Text categorical features
    for col in REGRESSOR_CATEGORICAL_FEATURES:
        raw_txt = payload.get(col)
        if raw_txt is None or not str(raw_txt).strip():
            errors.append(f"{col} is required.")
        else:
            cleaned[col] = str(raw_txt).strip()

    # Unit compatibility check for Coconut
    if cleaned.get("Crop") in INCOMPATIBLE_UNIT_CROPS:
        errors.append(
            "Coconut is excluded from this combined regressor because its source dataset unit is "
            "nuts/hectare rather than tonnes/hectare."
        )

    # Numeric raw features
    year, err = _to_finite_float(payload.get("Crop_Year"), "Crop Year")
    if err:
        errors.append(err)
    elif year is not None and (year < 1997 or year > 2050):
        errors.append(f"Crop Year must be between 1997 and 2050 (got {year:g}).")
    else:
        cleaned["Crop_Year"] = int(round(year))  # type: ignore[arg-type]

    area, err = _to_finite_float(payload.get("Area"), "Cultivated Area (ha)")
    if err:
        errors.append(err)
    elif area is not None and area <= 0:
        errors.append("Cultivated Area (ha) must be greater than 0.")
    else:
        cleaned["Area"] = float(area)  # type: ignore[arg-type]

    rainfall, err = _to_finite_float(payload.get("Annual_Rainfall"), "Annual Rainfall (mm)")
    if err:
        errors.append(err)
    elif rainfall is not None and (rainfall < 0 or rainfall > 10000):
        errors.append(f"Annual Rainfall (mm) must be between 0 and 10,000 (got {rainfall:g}).")
    else:
        cleaned["Annual_Rainfall"] = float(rainfall)  # type: ignore[arg-type]

    fert, err = _to_finite_float(payload.get("Fertilizer"), "Total Fertilizer (kg)")
    if err:
        errors.append(err)
    elif fert is not None and fert < 0:
        errors.append("Total Fertilizer (kg) cannot be negative.")
    else:
        cleaned["Fertilizer"] = float(fert)  # type: ignore[arg-type]

    pest, err = _to_finite_float(payload.get("Pesticide"), "Total Pesticide (kg)")
    if err:
        errors.append(err)
    elif pest is not None and pest < 0:
        errors.append("Total Pesticide (kg) cannot be negative.")
    else:
        cleaned["Pesticide"] = float(pest)  # type: ignore[arg-type]

    if errors:
        return None, errors

    # Safe pre-harvest intensity ratios matching src/regression.py exactly
    cleaned["Fertilizer_per_ha"] = cleaned["Fertilizer"] / cleaned["Area"]
    cleaned["Pesticide_per_ha"] = cleaned["Pesticide"] / cleaned["Area"]

    df = pd.DataFrame([cleaned], columns=REGRESSOR_FEATURES)
    return df, []


def _get_estimator_name(model: Any) -> str:
    """Return a clean human-readable name for a fitted sklearn estimator or Pipeline."""
    if hasattr(model, "named_steps") and "model" in model.named_steps:
        return type(model.named_steps["model"]).__name__
    return type(model).__name__


def predict_crop(payload: dict[str, Any], model: Any | None = None) -> dict[str, Any]:
    """Validate input and predict the recommended crop using `crop_classifier.pkl`."""
    input_df, errors = validate_classification_input(payload)
    if errors or input_df is None:
        raise ValueError("Invalid crop recommendation input:\n- " + "\n- ".join(errors))

    clf = model if model is not None else load_model_joblib(CLASSIFIER_PATH)
    _verify_model_feature_order(clf, input_df, "crop_classifier.pkl")

    pred_crop = str(clf.predict(input_df)[0])
    top_probs: list[dict[str, Any]] = []
    if hasattr(clf, "predict_proba") and hasattr(clf, "classes_"):
        probs = clf.predict_proba(input_df)[0]
        pairs = sorted(zip(clf.classes_, probs), key=lambda x: float(x[1]), reverse=True)[:5]
        top_probs = [{"crop": str(c), "probability": float(p)} for c, p in pairs]

    return {
        "predicted_crop": pred_crop,
        "top_probabilities": top_probs,
        "model_type": _get_estimator_name(clf),
        "input_df": input_df,
    }


def predict_yield(payload: dict[str, Any], model: Any | None = None) -> dict[str, Any]:
    """Validate input and estimate yield per hectare using `yield_regressor.pkl`."""
    input_df, errors = validate_regression_input(payload)
    if errors or input_df is None:
        raise ValueError("Invalid crop yield input:\n- " + "\n- ".join(errors))

    reg = model if model is not None else load_model_joblib(REGRESSOR_PATH)
    _verify_model_feature_order(reg, input_df, "yield_regressor.pkl")

    raw_pred = float(np.asarray(reg.predict(input_df))[0])
    crop = str(input_df.loc[0, "Crop"])
    area = float(input_df.loc[0, "Area"])
    is_bale_crop = crop in BALE_UNIT_REVIEW_CROPS

    return {
        "predicted_yield_per_ha": raw_pred,
        "estimated_total_output": raw_pred * area,
        "unit_label": "reported units/ha (check bale unit)" if is_bale_crop else "tonnes/ha (reported)",
        "total_unit_label": "reported units" if is_bale_crop else "tonnes (approx.)",
        "bale_unit_warning": is_bale_crop,
        "model_type": _get_estimator_name(reg),
        "input_df": input_df,
    }


if __name__ == "__main__":
    print("Smart Agriculture AI — Inference Readiness Check")
    print(f"  Classifier path : {CLASSIFIER_PATH} ({'FOUND' if CLASSIFIER_PATH.exists() else 'MISSING'})")
    print(f"  Regressor path  : {REGRESSOR_PATH} ({'FOUND' if REGRESSOR_PATH.exists() else 'MISSING'})")
    print(f"  Classifier cols : {CLASSIFIER_FEATURES}")
    print(f"  Regressor cols  : {REGRESSOR_FEATURES}")
