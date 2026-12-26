"""
Independent Verification Tests for Classification & Regression Inference
========================================================================
AI Smart Agriculture Prediction System

Tests:
1. Feature list & column order in `src/predict.py` EXACTLY match
   `src/classification.py` and `src/regression.py`.
2. Classification input validation (valid, missing, NaN, out-of-range, negative).
3. Regression input validation (valid, missing, zero area, Coconut unit block,
   leakage guard blocking `Production`, exact per-hectare intensity ratios).
4. Missing-model behavior raises clear errors (never returns fake predictions).
5. Live end-to-end Joblib model inference tests (executed ONLY when real `.pkl`
   models and `joblib`/`scikit-learn` exist; otherwise clearly reported as SKIPPED).

Run from inside `Smart_Agriculture_AI/`:
    python src/test_predictions.py
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import predict  # noqa: E402


def _extract_constant(py_file: Path, name: str):
    """Safely read a module-level list constant via AST without importing sklearn."""
    tree = ast.parse(py_file.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == name:
                    return ast.literal_eval(node.value)
    raise KeyError(f"Constant {name!r} not found in {py_file.name}")


def test_feature_alignment() -> None:
    cls_cols = _extract_constant(SRC_DIR / "classification.py", "FEATURE_COLS")
    assert predict.CLASSIFIER_FEATURES == cls_cols, (
        f"Classifier mismatch: {predict.CLASSIFIER_FEATURES} vs {cls_cols}"
    )

    reg_cat = _extract_constant(SRC_DIR / "regression.py", "CATEGORICAL_FEATURES")
    reg_raw = _extract_constant(SRC_DIR / "regression.py", "RAW_NUMERIC_FEATURES")
    reg_eng = _extract_constant(SRC_DIR / "regression.py", "ENGINEERED_FEATURES")
    expected_reg = reg_cat + reg_raw + reg_eng
    assert predict.REGRESSOR_FEATURES == expected_reg, (
        f"Regressor mismatch: {predict.REGRESSOR_FEATURES} vs {expected_reg}"
    )
    print("[PASS] Feature names & column order match training scripts exactly.")


def test_classification_validation() -> None:
    valid = {
        "N": 90, "P": 42, "K": 43,
        "temperature": 20.9, "humidity": 82.0, "ph": 6.5, "rainfall": 202.9,
    }
    df, errs = predict.validate_classification_input(valid)
    assert errs == [] and df is not None
    assert list(df.columns) == predict.CLASSIFIER_FEATURES

    # Missing field
    bad_missing = dict(valid)
    del bad_missing["rainfall"]
    df, errs = predict.validate_classification_input(bad_missing)
    assert df is None and any("Rainfall" in e for e in errs)

    # NaN / out-of-range / negative
    bad_values = {
        "N": -5, "P": float("nan"), "K": 40,
        "temperature": 25.0, "humidity": 120.0, "ph": 16.0, "rainfall": 100.0,
    }
    df, errs = predict.validate_classification_input(bad_values)
    assert df is None and len(errs) == 4
    print("[PASS] Classification input validation catches missing, NaN, negative & out-of-range values.")


def test_regression_validation() -> None:
    valid = {
        "Crop": "Rice", "Season": "Kharif", "State": "Punjab",
        "Crop_Year": 2020, "Area": 1000.0, "Annual_Rainfall": 1200.0,
        "Fertilizer": 120000.0, "Pesticide": 250.0,
    }
    df, errs = predict.validate_regression_input(valid)
    assert errs == [] and df is not None
    assert list(df.columns) == predict.REGRESSOR_FEATURES
    assert abs(df.loc[0, "Fertilizer_per_ha"] - 120.0) < 1e-9
    assert abs(df.loc[0, "Pesticide_per_ha"] - 0.25) < 1e-9

    # Zero area & Coconut unit block & leakage guard
    bad = dict(valid, Area=0, Crop="Coconut", Production=5000)
    df, errs = predict.validate_regression_input(bad)
    assert df is None
    assert any("Production" in e for e in errs)
    assert any("Coconut" in e for e in errs)
    assert any("greater than 0" in e for e in errs)

    # Missing categorical field
    bad_cat = dict(valid, Season="   ")
    df, errs = predict.validate_regression_input(bad_cat)
    assert df is None and any("Season" in e for e in errs)
    print("[PASS] Regression input validation enforces ratios, unit checks & leakage guard.")


def test_missing_model_safety() -> None:
    missing_path = predict.MODELS_DIR / "__nonexistent_model__.pkl"
    try:
        predict.load_model_joblib(missing_path)
        raise AssertionError("Expected FileNotFoundError for missing model.")
    except FileNotFoundError:
        pass
    print("[PASS] Missing model raises FileNotFoundError (no fake predictions).")


def test_live_models() -> None:
    # Classification live test
    if predict.CLASSIFIER_PATH.exists():
        sample_cls = {
            "N": 90, "P": 42, "K": 43,
            "temperature": 20.9, "humidity": 82.0, "ph": 6.5, "rainfall": 202.9,
        }
        res_cls = predict.predict_crop(sample_cls)
        assert isinstance(res_cls["predicted_crop"], str) and res_cls["predicted_crop"]
        print(f"[PASS] Live crop_classifier.pkl -> predicted '{res_cls['predicted_crop']}' ({res_cls['model_type']})")
    else:
        print(f"[SKIP] Live crop_classifier.pkl test (file not found yet: {predict.CLASSIFIER_PATH})")

    # Regression live test
    if predict.REGRESSOR_PATH.exists():
        sample_reg = {
            "Crop": "Rice", "Season": "Kharif", "State": "Assam",
            "Crop_Year": 2019, "Area": 1000.0, "Annual_Rainfall": 1800.0,
            "Fertilizer": 120000.0, "Pesticide": 250.0,
        }
        res_reg = predict.predict_yield(sample_reg)
        assert isinstance(res_reg["predicted_yield_per_ha"], float)
        print(
            f"[PASS] Live yield_regressor.pkl -> {res_reg['predicted_yield_per_ha']:.3f} "
            f"{res_reg['unit_label']} ({res_reg['model_type']})"
        )
    else:
        print(f"[SKIP] Live yield_regressor.pkl test (file not found yet: {predict.REGRESSOR_PATH})")


if __name__ == "__main__":
    print("=" * 72)
    print("Smart Agriculture AI — Independent Inference Module Tests")
    print("=" * 72)
    test_feature_alignment()
    test_classification_validation()
    test_regression_validation()
    test_missing_model_safety()
    test_live_models()
    print("=" * 72)
