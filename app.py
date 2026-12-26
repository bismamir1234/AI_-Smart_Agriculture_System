"""
AI Smart Agriculture Prediction System — Fully Scrollable SaaS Web App
======================================================================
A modern, exhibition-ready, fully vertically scrollable Smart Agriculture
interface integrating:
- Sticky glassmorphic top navigation with smooth anchor scrolling
- Full-bleed aerial farmland hero (auto-loads `field.webp` when present)
- 6-card Agriculture Dashboard + 8-crop realistic photography gallery
- Live Crop Recommendation (read-only `models/crop_classifier.pkl`)
- Live Crop Yield Prediction (read-only `models/yield_regressor.pkl`)
- Real Model Performance, Soil Analysis, Weather Insights & Analytics
- Floating Back-to-Top button, scroll-reveal animations & responsive layout

IMPORTANT:
- Uses ONLY real datasets from `datasets/` and real trained models from `models/`.
- Never modifies, retrains, or overwrites saved model files.
- Never displays fabricated predictions or fake performance statistics.

Run from inside `Smart_Agriculture_AI/`:
    streamlit run app.py
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

# Resolve project directories relative to this file
PROJECT_ROOT = Path(__file__).resolve().parent
SRC_DIR = PROJECT_ROOT / "src"
DATASETS_DIR = PROJECT_ROOT / "datasets"
MODELS_DIR = PROJECT_ROOT / "models"
ASSETS_DIR = PROJECT_ROOT / "assets"

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

# pyrefly: ignore[missing-import]
from model_evaluation import get_comparison_summary  # noqa: E402
# pyrefly: ignore[missing-import]
from predict import (  # noqa: E402
    BALE_UNIT_REVIEW_CROPS,
    CLASSIFIER_FEATURES,
    CLASSIFIER_PATH,
    INCOMPATIBLE_UNIT_CROPS,
    REGRESSOR_PATH,
    load_model_joblib,
    predict_crop,
    predict_yield,
    validate_classification_input,
    validate_regression_input,
)
from ui.charts import (  # noqa: E402
    BLUE,
    GREEN_MID,
    GREEN_PRIMARY,
    RED,
    chart_bar_series,
    chart_cls_model_comparison,
    chart_cls_per_class_f1,
    chart_histogram,
    chart_npk_comparison,
    chart_reg_metric_bar,
    chart_scatter,
    chart_top_probabilities,
    chart_trend_line,
    chart_yield_benchmark_bars,
    chart_yield_vs_history,
)
from ui.components import (  # noqa: E402
    render_anchor,
    render_back_to_top,
    render_crop_gallery,
    render_crop_preview_card,
    render_dashboard_module_grid,
    render_divider,
    render_footer,
    render_hero_banner,
    render_kpi_card,
    render_page_header,
    render_result_card,
    render_section_heading,
    render_sidebar_brand,
    render_sidebar_status,
    render_soil_tiles,
    render_sticky_navbar,
    render_surface_card,
)
from ui.media import (  # noqa: E402
    get_crop_description,
    get_crop_image_uri,
    get_dashboard_modules_with_uris,
    get_featured_crops_with_uris,
    get_hero_image_info,
)
from ui.theme import get_custom_css  # noqa: E402

CROP_REC_CSV = DATASETS_DIR / "crop_recommendation.csv"
CROP_YIELD_CSV = DATASETS_DIR / "crop_yield.csv"

TOP_NAV_LINKS: list[tuple[str, str]] = [
    ("Home", "#home"),
    ("Dashboard", "#dashboard"),
    ("Crop Classification", "#crop-classification"),
    ("Crop Recommendation", "#crop-recommendation"),
    ("Yield Prediction", "#yield-prediction"),
    ("Analytics", "#analytics"),
]

NAV_ITEMS: list[tuple[str, str]] = [
    ("Home Dashboard", ":material/space_dashboard:"),
    ("Crop Recommendation", ":material/eco:"),
    ("Crop Yield Prediction", ":material/trending_up:"),
    ("Model Performance", ":material/leaderboard:"),
    ("Agriculture Analytics", ":material/query_stats:"),
    ("About Project", ":material/info:"),
]
NAV_PAGES = [name for name, _ in NAV_ITEMS]

# Quick demo presets for live exhibition demos (still run LIVE through crop_classifier.pkl)
SAMPLE_SOIL_PROFILES: dict[str, dict[str, float]] = {
    "Paddy Field (High Rain)": {
        "N": 90.0, "P": 42.0, "K": 43.0,
        "temperature": 20.9, "humidity": 82.0, "ph": 6.5, "rainfall": 202.9,
    },
    "Cotton Belt (Warm)": {
        "N": 118.0, "P": 46.0, "K": 20.0,
        "temperature": 24.0, "humidity": 80.0, "ph": 6.9, "rainfall": 80.0,
    },
    "Mango Orchard (Sunny)": {
        "N": 20.0, "P": 27.0, "K": 30.0,
        "temperature": 31.2, "humidity": 50.0, "ph": 5.8, "rainfall": 94.0,
    },
}

# ------------------------------------------------------------------------------
# Page Configuration & Full-Scrollable Custom CSS
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="Smart Agriculture AI — Smarter Decisions",
    page_icon=":material/eco:",
    layout="wide",
    initial_sidebar_state="collapsed",
)
st.markdown(get_custom_css(), unsafe_allow_html=True)


# ------------------------------------------------------------------------------
# Cached Read-Only Data & Model Loaders
# ------------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_crop_recommendation_data() -> pd.DataFrame | None:
    """Load real Crop Recommendation CSV (read-only)."""
    if not CROP_REC_CSV.exists():
        return None
    return pd.read_csv(CROP_REC_CSV).drop_duplicates().reset_index(drop=True)


@st.cache_data(show_spinner=False)
def load_crop_yield_data() -> pd.DataFrame | None:
    """Load and clean real Crop Yield CSV (read-only)."""
    if not CROP_YIELD_CSV.exists():
        return None
    df = pd.read_csv(CROP_YIELD_CSV)
    for col in ("Crop", "Season", "State"):
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
    return df


@st.cache_resource(show_spinner=False)
def load_trained_model(model_path_str: str) -> tuple[Any | None, str | None]:
    """Load a saved joblib model in read-only mode without modifying it."""
    path = Path(model_path_str)
    try:
        model = load_model_joblib(path)
        return model, None
    except (FileNotFoundError, ImportError) as exc:
        return None, str(exc)
    except Exception as exc:  # pragma: no cover
        return None, f"Failed to load `{path.name}`: {exc}"


def navigate_to(page_name: str) -> None:
    """Switch active sidebar view cleanly."""
    if page_name in NAV_PAGES:
        st.session_state["active_page"] = page_name


def apply_soil_preset(preset_name: str) -> None:
    """Populate recommendation inputs with an example profile (still predicted live)."""
    for k, v in SAMPLE_SOIL_PROFILES[preset_name].items():
        st.session_state[f"rec_input_{k}"] = float(v)


if "active_page" not in st.session_state or st.session_state["active_page"] not in NAV_PAGES:
    st.session_state["active_page"] = NAV_PAGES[0]

selected_page = st.session_state["active_page"]

# ------------------------------------------------------------------------------
# Sidebar (Collapsible quick access to focused views + live readiness)
# ------------------------------------------------------------------------------
with st.sidebar:
    render_sidebar_brand()
    for page_name, icon_name in NAV_ITEMS:
        is_active = selected_page == page_name
        st.button(
            page_name,
            key=f"sidebar_nav_{page_name}",
            icon=icon_name,
            type=("primary" if is_active else "secondary"),
            width="stretch",
            on_click=navigate_to,
            args=(page_name,),
        )

    render_sidebar_status([
        ("Recommendation Data", CROP_REC_CSV.exists(), "Ready" if CROP_REC_CSV.exists() else "Missing"),
        ("Crop Yield Data", CROP_YIELD_CSV.exists(), "Ready" if CROP_YIELD_CSV.exists() else "Missing"),
        ("Crop Classifier", CLASSIFIER_PATH.exists(), "Active" if CLASSIFIER_PATH.exists() else "Pending"),
        ("Yield Regressor", REGRESSOR_PATH.exists(), "Active" if REGRESSOR_PATH.exists() else "Pending"),
    ])


# ------------------------------------------------------------------------------
# Reusable Section Builders (used in both Full Scrollable Home & Focused Views)
# ------------------------------------------------------------------------------
def section_kpis(
    df_rec: pd.DataFrame | None,
    df_yield_raw: pd.DataFrame | None,
    df_yield: pd.DataFrame | None,
    summary: dict[str, Any],
) -> None:
    rec_rows = len(df_rec) if df_rec is not None else 0
    yield_rows = len(df_yield_raw) if df_yield_raw is not None else 0
    total_records = rec_rows + yield_rows
    rec_classes = int(df_rec["label"].nunique()) if df_rec is not None else 0
    yield_crops = int(df_yield["Crop"].nunique()) if df_yield is not None else 0
    cls_res = summary["classification"]
    reg_res = summary["regression"]

    render_section_heading(
        "Live System Metrics",
        "Platform Performance at a Glance",
        "Every statistic is calculated live from real CSV datasets and saved evaluation JSON reports.",
    )
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        val = f"{rec_classes}" if rec_classes > 0 else "—"
        sub = f"{yield_crops} modeled yield crops (excl. Coconut)" if yield_crops > 0 else "Unique crop categories"
        render_kpi_card("Total Crop Categories", val, sub, icon_key="sprout", delay_ms=0)
    with k2:
        if cls_res is not None:
            best_cls = cls_res["metrics_df"].iloc[0]
            render_kpi_card(
                "Classification Accuracy",
                f"{best_cls['Accuracy'] * 100:.2f}%",
                f"{cls_res['best_model']} • {cls_res['num_test_rows']} test rows",
                icon_key="target",
                delay_ms=60,
            )
        else:
            render_kpi_card("Classification Accuracy", "Pending", "Run src/classification.py", icon_key="target", delay_ms=60)
    with k3:
        if reg_res is not None:
            best_reg = reg_res["metrics_df"].iloc[0]
            yr_range = reg_res.get("test_years")
            yr_txt = f"{yr_range[0]}–{yr_range[1]} test split" if yr_range else "Chronological split"
            render_kpi_card(
                "Regression R² Score",
                f"{best_reg['R2 Score']:.4f}",
                f"{reg_res['best_model']} • {yr_txt}",
                icon_key="trending",
                delay_ms=120,
            )
        else:
            render_kpi_card("Regression R² Score", "Pending", "Run src/regression.py", icon_key="trending", delay_ms=120)
    with k4:
        val = f"{total_records:,}" if total_records > 0 else "—"
        sub = f"{rec_rows:,} soil + {yield_rows:,} yield records" if total_records > 0 else "Combined CSV datasets"
        render_kpi_card("Total Dataset Records", val, sub, icon_key="database", delay_ms=180)


def section_crop_classification(summary: dict[str, Any], compact: bool = False) -> None:
    render_anchor("crop-classification")
    render_page_header(
        "Crop Classification Benchmarks",
        "Real evaluation metrics across Decision Tree, KNN, Random Forest, and SVM on the stratified 80/20 test set.",
        icon_key="award",
        tag="Verified Metrics",
    )
    cls_res = summary["classification"]
    if cls_res is None:
        st.warning(
            "No saved classification evaluation results found. Run `python src/classification.py` "
            "to train all four classifiers and generate real metrics."
        )
        return

    best_row = cls_res["metrics_df"].iloc[0]
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Best Classifier", str(cls_res["best_model"]), "Selected by test Accuracy", icon_key="award")
    with k2:
        render_kpi_card("Test Accuracy", f"{best_row['Accuracy'] * 100:.2f}%", f"{cls_res['num_test_rows']} unseen rows", icon_key="target")
    with k3:
        render_kpi_card("Macro F1-Score", f"{best_row['F1-Score (Macro)']:.4f}", f"Across {cls_res['num_classes']} balanced crops", icon_key="activity")
    with k4:
        render_kpi_card(
            "Precision / Recall",
            f"{best_row['Precision (Macro)']:.3f} / {best_row['Recall (Macro)']:.3f}",
            "Macro avg • Stratified 80/20",
            icon_key="shield",
        )

    st.success(cls_res["explanation"])
    chart_cls_model_comparison(cls_res["metrics_df"])

    if not compact and cls_res.get("classification_report"):
        chart_cls_per_class_f1(cls_res["classification_report"])

    st.subheader("Classification Metrics Table")
    st.dataframe(cls_res["metrics_df"].round(4), width="stretch", hide_index=True)

    if cls_res["confusion_matrix_path"]:
        with st.expander("View Confusion Matrices (All Four Classifiers)", expanded=(not compact)):
            st.image(str(cls_res["confusion_matrix_path"]), width="stretch")


def section_regression_performance(summary: dict[str, Any]) -> None:
    render_page_header(
        "Regression Model Performance",
        "Chronological future-year evaluation (1997–2015 train, 2016–2019 test) excluding Production to prevent leakage.",
        icon_key="trending",
        tag="Yield Regressor",
    )
    reg_res = summary["regression"]
    if reg_res is None:
        st.warning(
            "No saved regression evaluation results found. Run `python src/regression.py` "
            "to train all four regressors and generate real metrics."
        )
        return

    best_row = reg_res["metrics_df"].iloc[0]
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Best Regressor", str(reg_res["best_model"]), "Lowest test RMSE", icon_key="award")
    with k2:
        render_kpi_card("RMSE", f"{best_row['RMSE']:.4f}", "Lower is better", icon_key="activity")
    with k3:
        render_kpi_card("MAE", f"{best_row['MAE']:.4f}", "Mean absolute error", icon_key="target")
    with k4:
        yr_test = reg_res.get("test_years")
        yr_lbl = f"Test years {yr_test[0]}–{yr_test[1]}" if yr_test else f"Split: {reg_res['split_mode']}"
        render_kpi_card("R² Score", f"{best_row['R2 Score']:.4f}", yr_lbl, icon_key="trending")

    st.success(reg_res["explanation"])
    rc1, rc2, rc3 = st.columns(3)
    with rc1:
        chart_reg_metric_bar(reg_res["metrics_df"], "MAE", "MAE (Lower is Better)", BLUE, higher_better=False)
    with rc2:
        chart_reg_metric_bar(reg_res["metrics_df"], "RMSE", "RMSE (Lower is Better)", RED, higher_better=False)
    with rc3:
        chart_reg_metric_bar(reg_res["metrics_df"], "R2 Score", "R² Score (Higher is Better)", GREEN_MID, higher_better=True)

    st.subheader("Regression Metrics Table")
    st.dataframe(reg_res["metrics_df"].round(4), width="stretch", hide_index=True)

    if reg_res["actual_vs_predicted_path"]:
        st.subheader("Actual vs Predicted Yield (Test Set)")
        st.image(str(reg_res["actual_vs_predicted_path"]), width="stretch")


def section_crop_recommendation(df_rec: pd.DataFrame | None) -> None:
    render_anchor("crop-recommendation")
    render_page_header(
        "Crop Recommendation",
        "Enter your soil nutrients and local climate readings to predict the most suitable crop live using crop_classifier.pkl.",
        icon_key="leaf",
        tag="Random Forest Classifier",
    )

    model, err = load_trained_model(str(CLASSIFIER_PATH))
    if err:
        st.warning(
            f"**Trained classifier is not ready yet:** {err}\n\n"
            "Run `python src/classification.py` to generate `models/crop_classifier.pkl` before running live predictions."
        )

    def bounds(col: str, fallback: tuple[float, float, float]) -> tuple[float, float, float]:
        if df_rec is not None and col in df_rec.columns:
            return float(df_rec[col].min()), float(df_rec[col].max()), float(df_rec[col].median())
        return fallback

    n_min, n_max, n_med = bounds("N", (0.0, 140.0, 37.0))
    p_min, p_max, p_med = bounds("P", (5.0, 145.0, 51.0))
    k_min, k_max, k_med = bounds("K", (5.0, 205.0, 32.0))
    t_min, t_max, t_med = bounds("temperature", (8.0, 44.0, 25.6))
    h_min, h_max, h_med = bounds("humidity", (14.0, 100.0, 80.5))
    ph_min, ph_max, ph_med = bounds("ph", (3.5, 9.9, 6.4))
    r_min, r_max, r_med = bounds("rainfall", (20.0, 300.0, 95.0))

    defaults = {
        "N": round(n_med, 1), "P": round(p_med, 1), "K": round(k_med, 1),
        "temperature": round(t_med, 1), "humidity": round(h_med, 1),
        "ph": round(ph_med, 2), "rainfall": round(r_med, 1),
    }
    for k, v in defaults.items():
        st.session_state.setdefault(f"rec_input_{k}", v)

    st.markdown(
        "<div style='font-size:0.78rem;font-weight:700;color:#9BB3A2;text-transform:uppercase;"
        "letter-spacing:0.06em;margin-bottom:0.35rem;'>Quick Demo Profiles (Still Predicted Live by ML Model)</div>",
        unsafe_allow_html=True,
    )
    pr_cols = st.columns(3)
    for col_obj, preset_name in zip(pr_cols, SAMPLE_SOIL_PROFILES.keys()):
        with col_obj:
            st.button(
                preset_name,
                key=f"preset_{preset_name}",
                icon=":material/bolt:",
                type="secondary",
                width="stretch",
                on_click=apply_soil_preset,
                args=(preset_name,),
            )

    st.markdown("<div style='height:0.45rem;'></div>", unsafe_allow_html=True)

    with st.form("crop_rec_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.html('<div class="ag-form-group-title">Soil Macronutrients (NPK)</div>')
            n_val = st.number_input("Nitrogen (N)", min_value=0.0, max_value=max(200.0, n_max), step=1.0, key="rec_input_N")
            st.html(f'<div class="ag-field-hint">Leafy growth • Range: {n_min:.0f}–{n_max:.0f} mg/kg</div>')
            p_val = st.number_input("Phosphorus (P)", min_value=0.0, max_value=max(200.0, p_max), step=1.0, key="rec_input_P")
            st.html(f'<div class="ag-field-hint">Root &amp; flower strength • Range: {p_min:.0f}–{p_max:.0f}</div>')
            k_val = st.number_input("Potassium (K)", min_value=0.0, max_value=max(250.0, k_max), step=1.0, key="rec_input_K")
            st.html(f'<div class="ag-field-hint">Immunity &amp; grain quality • Range: {k_min:.0f}–{k_max:.0f}</div>')
        with col2:
            st.html('<div class="ag-form-group-title">Atmospheric Conditions</div>')
            temp_val = st.number_input("Temperature (°C)", min_value=-5.0, max_value=55.0, step=0.5, key="rec_input_temperature")
            st.html(f'<div class="ag-field-hint">Ambient air temperature • Range: {t_min:.1f}–{t_max:.1f} °C</div>')
            hum_val = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, step=0.5, key="rec_input_humidity")
            st.html(f'<div class="ag-field-hint">Relative humidity • Range: {h_min:.1f}–{h_max:.1f}%</div>')
        with col3:
            st.html('<div class="ag-form-group-title">Soil Chemistry &amp; Water</div>')
            ph_val = st.number_input("Soil pH", min_value=0.0, max_value=14.0, step=0.1, key="rec_input_ph")
            st.html(f'<div class="ag-field-hint">7.0 = neutral • Range: {ph_min:.1f}–{ph_max:.1f}</div>')
            rain_val = st.number_input("Rainfall (mm)", min_value=0.0, max_value=max(400.0, r_max), step=1.0, key="rec_input_rainfall")
            st.html(f'<div class="ag-field-hint">Seasonal precipitation • Range: {r_min:.1f}–{r_max:.1f} mm</div>')

        submitted = st.form_submit_button(
            "Predict Recommended Crop",
            type="primary",
            icon=":material/eco:",
            width="stretch",
        )

    raw_payload = {
        "N": float(n_val), "P": float(p_val), "K": float(k_val),
        "temperature": float(temp_val), "humidity": float(hum_val),
        "ph": float(ph_val), "rainfall": float(rain_val),
    }
    input_df, val_errors = validate_classification_input(raw_payload)

    if submitted:
        if val_errors or input_df is None:
            for msg in val_errors:
                st.error(msg)
        elif model is None:
            st.error("Cannot generate a prediction until `models/crop_classifier.pkl` is available.")
        else:
            try:
                result = predict_crop(raw_payload, model=model)
                st.session_state["last_cls_result"] = result
                st.session_state["last_cls_payload"] = raw_payload
            except Exception as exc:
                st.error(f"Prediction failed: {exc}")

    last_result = st.session_state.get("last_cls_result")
    last_payload = st.session_state.get("last_cls_payload")
    if last_result is not None and last_payload is not None:
        pred_crop = str(last_result["predicted_crop"])
        crop_uri, _ = get_crop_image_uri(pred_crop)
        top_probs = last_result.get("top_probabilities", [])
        badges = [f"Model: {last_result['model_type']}", "22-Class Pipeline"]
        if top_probs:
            badges.insert(0, f"Confidence: {top_probs[0]['probability'] * 100:.1f}%")

        render_result_card(
            kicker="AI Crop Recommendation Result",
            title=pred_crop.title(),
            subtitle=get_crop_description(pred_crop),
            image_uri=crop_uri,
            image_alt=pred_crop.title(),
            badges=badges,
        )
        st.caption("Experimental ML estimate based on historical soil and climate records — consult local agronomists before planting.")
        render_soil_tiles([
            ("Nitrogen (N)", f"{last_payload['N']:.0f}", "mg/kg"),
            ("Phosphorus (P)", f"{last_payload['P']:.0f}", "mg/kg"),
            ("Potassium (K)", f"{last_payload['K']:.0f}", "mg/kg"),
            ("Temperature", f"{last_payload['temperature']:.1f}", "°C"),
            ("Humidity", f"{last_payload['humidity']:.1f}", "%"),
            ("Soil pH", f"{last_payload['ph']:.2f}", "pH"),
            ("Rainfall", f"{last_payload['rainfall']:.1f}", "mm"),
        ])

        ch1, ch2 = st.columns(2)
        with ch1:
            if top_probs:
                chart_top_probabilities(top_probs)
        with ch2:
            if df_rec is not None:
                crop_rows = df_rec[df_rec["label"].str.lower() == pred_crop.lower()]
                ref_means = crop_rows[["N", "P", "K"]].mean().to_dict() if len(crop_rows) > 0 else df_rec[["N", "P", "K"]].mean().to_dict()
                ref_label = f"{pred_crop.title()} Mean" if len(crop_rows) > 0 else "Dataset Mean"
                chart_npk_comparison(pred_crop, last_payload, ref_means, "Your Soil", ref_label)

    with st.expander("View Feature Summary vs Dataset Statistics", expanded=False):
        summary_rows = []
        unit_map = {"N": "mg/kg", "P": "mg/kg", "K": "mg/kg", "temperature": "°C", "humidity": "%", "ph": "pH scale", "rainfall": "mm"}
        for col in CLASSIFIER_FEATURES:
            row: dict[str, Any] = {"Feature": col, "Your Input": round(float(raw_payload[col]), 2), "Unit": unit_map[col]}
            if df_rec is not None:
                row["Dataset Mean"] = round(float(df_rec[col].mean()), 2)
                row["Dataset Range"] = f"{df_rec[col].min():.1f} – {df_rec[col].max():.1f}"
            summary_rows.append(row)
        st.dataframe(pd.DataFrame(summary_rows), width="stretch", hide_index=True)


def section_yield_prediction(df_raw: pd.DataFrame | None) -> None:
    render_anchor("yield-prediction")
    render_page_header(
        "Crop Yield Prediction",
        "Estimate expected yield per hectare from pre-harvest crop, season, region, weather, and input data using yield_regressor.pkl.",
        icon_key="trending",
        tag="Random Forest Regressor",
    )

    if df_raw is None:
        st.error("Dataset `datasets/crop_yield.csv` is missing.")
        return

    df_compat = df_raw[~df_raw["Crop"].isin(INCOMPATIBLE_UNIT_CROPS)].copy()
    model, err = load_trained_model(str(REGRESSOR_PATH))
    if err:
        st.warning(
            f"**Trained yield regressor is not ready yet:** {err}\n\n"
            "Run `python src/regression.py` to generate `models/yield_regressor.pkl` before running live estimates."
        )

    crops = sorted(df_compat["Crop"].unique().tolist())
    seasons = sorted(df_compat["Season"].unique().tolist())
    states = sorted(df_compat["State"].unique().tolist())

    top_left, top_right = st.columns([2.15, 1.0], gap="large")
    with top_left:
        st.markdown(
            "<div style='font-size:0.78rem;font-weight:700;color:#9BB3A2;text-transform:uppercase;"
            "letter-spacing:0.06em;margin-bottom:0.25rem;'>Select Crop for Yield Forecast</div>",
            unsafe_allow_html=True,
        )
        crop = st.selectbox(
            "Crop Type (excl. Coconut nuts/ha unit mismatch)",
            crops,
            index=crops.index("Rice") if "Rice" in crops else 0,
            label_visibility="collapsed",
        )
        if crop in BALE_UNIT_REVIEW_CROPS:
            st.info(
                f"**Unit Note for {crop}:** Official DES records frequently report fiber crops "
                "(`Cotton(lint)`, `Jute`, `Mesta`) in **bales (170–180 kg)** per hectare rather than metric tonnes."
            )

        with st.form("yield_pred_form"):
            c1, c2 = st.columns(2)
            with c1:
                st.html('<div class="ag-form-group-title">Location &amp; Season</div>')
                season = st.selectbox("Season", seasons, index=seasons.index("Kharif") if "Kharif" in seasons else 0)
                st.html('<div class="ag-field-hint">Cultivation season from historical data</div>')
                state = st.selectbox("State / Region", states)
                st.html('<div class="ag-field-hint">Regional growing environment</div>')
                crop_year = st.number_input("Crop Year", min_value=1997, max_value=2035, value=2020, step=1)
                st.html('<div class="ag-field-hint">Train: 1997–2015 • Test: 2016–2019</div>')
            with c2:
                st.html('<div class="ag-form-group-title">Area, Weather &amp; Inputs</div>')
                area = st.number_input("Cultivated Area (hectares)", min_value=0.5, max_value=60_000_000.0, value=1000.0, step=50.0)
                st.html('<div class="ag-field-hint">Total land area planted (&gt; 0 ha)</div>')
                rainfall = st.number_input("Annual Rainfall (mm)", min_value=50.0, max_value=7000.0, value=1200.0, step=25.0)
                st.html('<div class="ag-field-hint">Expected annual precipitation</div>')
                fertilizer = st.number_input("Total Fertilizer (kg)", min_value=0.0, max_value=5_000_000_000.0, value=120_000.0, step=1000.0)
                pesticide = st.number_input("Total Pesticide (kg)", min_value=0.0, max_value=20_000_000.0, value=250.0, step=10.0)

            submitted = st.form_submit_button(
                "Predict Crop Yield",
                type="primary",
                icon=":material/trending_up:",
                width="stretch",
            )

    with top_right:
        crop_hist_preview = df_compat[df_compat["Crop"] == crop]
        preview_uri, is_exact = get_crop_image_uri(crop)
        note_txt = f"{len(crop_hist_preview):,} historical records • Median {crop_hist_preview['Yield'].median():.2f}/ha"
        render_crop_preview_card(crop, preview_uri, get_crop_description(crop), note_txt, is_exact)

    raw_payload = {
        "Crop": crop, "Season": season, "State": state,
        "Crop_Year": int(crop_year), "Area": float(area),
        "Annual_Rainfall": float(rainfall), "Fertilizer": float(fertilizer),
        "Pesticide": float(pesticide),
    }
    input_df, val_errors = validate_regression_input(raw_payload)

    if submitted:
        if val_errors or input_df is None:
            for msg in val_errors:
                st.error(msg)
        elif model is None:
            st.error("Cannot generate an estimate until `models/yield_regressor.pkl` is available.")
        else:
            try:
                result = predict_yield(raw_payload, model=model)
                st.session_state["last_reg_result"] = result
                st.session_state["last_reg_payload"] = raw_payload
            except Exception as exc:
                st.error(f"Yield prediction failed: {exc}")

    last_reg = st.session_state.get("last_reg_result")
    last_reg_in = st.session_state.get("last_reg_payload")
    if last_reg is not None and last_reg_in is not None:
        r_crop = str(last_reg_in["Crop"])
        pred_yield = float(last_reg["predicted_yield_per_ha"])
        est_total = float(last_reg["estimated_total_output"])
        unit_label = str(last_reg["unit_label"])
        total_label = str(last_reg["total_unit_label"])
        r_uri, _ = get_crop_image_uri(r_crop)
        fert_per_ha = last_reg_in["Fertilizer"] / last_reg_in["Area"] if last_reg_in["Area"] > 0 else 0.0
        pest_per_ha = last_reg_in["Pesticide"] / last_reg_in["Area"] if last_reg_in["Area"] > 0 else 0.0

        render_result_card(
            kicker=f"Predicted Yield — {r_crop} ({last_reg_in['Season']}, {last_reg_in['State']})",
            title=f"{pred_yield:,.3f} {unit_label}",
            subtitle=(
                f"Estimated total output across {last_reg_in['Area']:,.1f} ha: {est_total:,.1f} {total_label}. "
                "Production is excluded from inputs to prevent target leakage."
            ),
            image_uri=r_uri,
            image_alt=r_crop,
            badges=[f"Model: {last_reg['model_type']}", f"Year: {last_reg_in['Crop_Year']}", f"Fertilizer: {fert_per_ha:.1f} kg/ha"],
        )
        st.caption("Experimental ML estimate derived from historical regional records — actual yield varies with weather, soil, and management.")
        render_soil_tiles([
            ("Crop", r_crop, "Category"),
            ("Season", str(last_reg_in["Season"]), "Growing period"),
            ("Area", f"{last_reg_in['Area']:,.0f}", "hectares"),
            ("Rainfall", f"{last_reg_in['Annual_Rainfall']:,.0f}", "mm / year"),
            ("Fertilizer/ha", f"{fert_per_ha:,.1f}", "kg/ha"),
            ("Pesticide/ha", f"{pest_per_ha:,.2f}", "kg/ha"),
        ])

        crop_hist = df_compat[df_compat["Crop"] == r_crop]
        if len(crop_hist) > 0:
            v1, v2 = st.columns([1.35, 1.0])
            with v1:
                chart_yield_vs_history(r_crop, crop_hist, int(last_reg_in["Crop_Year"]), pred_yield, unit_label)
            with v2:
                y_ser = crop_hist["Yield"]
                chart_yield_benchmark_bars(
                    r_crop, float(y_ser.quantile(0.25)), float(y_ser.median()),
                    float(y_ser.mean()), float(y_ser.quantile(0.75)), pred_yield, unit_label,
                )

    with st.expander("Prepared Model Input Summary (Exact Regressor Features)", expanded=False):
        if input_df is not None:
            st.dataframe(input_df, width="stretch", hide_index=True)
        else:
            st.error("Please fix the following input issues:\n- " + "\n- ".join(val_errors))


def section_soil_analysis(df_rec: pd.DataFrame | None) -> None:
    render_anchor("soil-analysis")
    render_page_header(
        "Soil Analysis & Nutrient Profiles",
        "Compare average Nitrogen, Phosphorus, Potassium, and soil pH across all 22 balanced crops in the recommendation dataset.",
        icon_key="flask",
        tag="NPK & pH Insights",
    )
    if df_rec is None:
        st.warning("`crop_recommendation.csv` not found.")
        return

    chosen_crop = st.selectbox(
        "Select a crop to inspect its average soil profile:",
        sorted(df_rec["label"].unique().tolist()),
        format_func=lambda s: s.title(),
        key="soil_section_crop",
    )
    crop_means = df_rec[df_rec["label"] == chosen_crop][["N", "P", "K"]].mean().to_dict()
    overall_means = df_rec[["N", "P", "K"]].mean().to_dict()
    sa, sb = st.columns(2)
    with sa:
        chart_npk_comparison(chosen_crop, crop_means, overall_means, chosen_crop.title(), "Dataset Mean")
    with sb:
        crop_ph = float(df_rec[df_rec["label"] == chosen_crop]["ph"].mean())
        chart_histogram(df_rec["ph"], "Soil pH", "Soil pH Distribution Across All Crops", crop_ph, f"{chosen_crop.title()} Mean pH")

    corr_path = ASSETS_DIR / "classification_correlation_heatmap.png"
    if corr_path.exists():
        with st.expander("View Numerical Feature Correlation Heatmap", expanded=False):
            st.image(str(corr_path), width="stretch")


def section_weather_insights(df_rec: pd.DataFrame | None, df_yield: pd.DataFrame | None) -> None:
    render_anchor("weather-insights")
    render_page_header(
        "Weather & Rainfall Insights",
        "Explore mean crop rainfall requirements alongside historical annual rainfall versus yield observations.",
        icon_key="cloud_rain",
        tag="Climate Analytics",
    )
    ra, rb = st.columns(2)
    with ra:
        if df_rec is not None:
            rain_df = df_rec.groupby("label", as_index=False)["rainfall"].mean()
            rain_df.columns = ["Crop", "Average Rainfall (mm)"]
            rain_df["Crop"] = rain_df["Crop"].str.title()
            chart_bar_series(
                rain_df, "Crop", "Average Rainfall (mm)",
                "Mean Rainfall Requirement by Crop",
                horizontal=True, color=BLUE, height=480, sort_val="-x",
            )
    with rb:
        if df_yield is not None:
            crop_opts = sorted(df_yield["Crop"].unique().tolist())
            sel_crop = st.selectbox(
                "Choose a crop (excl. Coconut):",
                crop_opts,
                index=crop_opts.index("Rice") if "Rice" in crop_opts else 0,
                key="weather_rain_crop_sel",
            )
            sub = df_yield[df_yield["Crop"] == sel_crop]
            chart_scatter(
                sub, "Annual_Rainfall", "Yield",
                f"{sel_crop}: Annual Rainfall vs Reported Yield (n={len(sub):,})",
                color=GREEN_MID,
            )


def section_analytics(df_rec: pd.DataFrame | None, df_yield_raw: pd.DataFrame | None, df_yield: pd.DataFrame | None) -> None:
    render_anchor("analytics")
    render_page_header(
        "Agriculture Analytics",
        "Explore crop distributions, multi-year median yield trajectories, and seasonal dataset insights.",
        icon_key="bar_chart",
        tag="Interactive EDA",
    )
    t1, t2 = st.columns(2)
    with t1:
        if df_rec is not None:
            counts_df = df_rec["label"].value_counts().sort_index().reset_index()
            counts_df.columns = ["Crop", "Samples"]
            counts_df["Crop"] = counts_df["Crop"].str.title()
            chart_bar_series(
                counts_df, "Crop", "Samples",
                "Recommendation Dataset — 22 Balanced Crop Classes",
                horizontal=False, color=GREEN_MID, height=340,
            )
    with t2:
        if df_yield_raw is not None:
            top15 = df_yield_raw["Crop"].value_counts().head(15).reset_index()
            top15.columns = ["Crop", "Records"]
            chart_bar_series(
                top15, "Crop", "Records",
                "Yield Dataset — Top 15 Most Recorded Crops (1997–2020)",
                horizontal=True, color=GREEN_PRIMARY, height=360, sort_val="-x",
            )

    if df_yield is not None:
        crop_opts = sorted(df_yield["Crop"].unique().tolist())
        sel_trend = st.selectbox(
            "Select a crop to inspect its year-by-year median yield trend:",
            crop_opts,
            index=crop_opts.index("Wheat") if "Wheat" in crop_opts else 0,
            key="analytics_trend_crop",
        )
        yr_med = df_yield[df_yield["Crop"] == sel_trend].groupby("Crop_Year", as_index=False)["Yield"].median()
        chart_trend_line(
            yr_med, "Crop_Year", "Yield",
            f"{sel_trend}: Median Yield Trend ({int(yr_med['Crop_Year'].min())}–{int(yr_med['Crop_Year'].max())})",
            "Median Reported Yield (units/ha)",
        )

    season_img = ASSETS_DIR / "regression_yield_by_season_and_crops.png"
    unit_img = ASSETS_DIR / "regression_yield_distributions.png"
    if season_img.exists() or unit_img.exists():
        s1, s2 = st.columns(2)
        with s1:
            if season_img.exists():
                st.image(str(season_img), width="stretch")
        with s2:
            if unit_img.exists():
                st.image(str(unit_img), width="stretch")


def section_about() -> None:
    render_anchor("about")
    render_section_heading(
        "Architecture & Integrity",
        "Built for Real-World Agricultural Transparency",
        "Leakage-free pipelines, authentic historical datasets, and read-only deployed ML models.",
    )
    st.html(
        '<div class="ag-flow-grid ag-reveal">'
        '<div class="ag-flow-step"><span class="ag-flow-num">STEP 01</span><h4>Real Datasets</h4>'
        '<p>Soil NPK (2,200 rows) and historical Indian yield records (19,689 rows).</p></div>'
        '<div class="ag-flow-step"><span class="ag-flow-num">STEP 02</span><h4>Leakage-Free Prep</h4>'
        '<p>Scalers &amp; encoders fit only on train data. Production &amp; Coconut nuts/ha excluded.</p></div>'
        '<div class="ag-flow-step"><span class="ag-flow-num">STEP 03</span><h4>Model Benchmarks</h4>'
        '<p>4 classifiers (stratified 80/20) and 4 regressors (chronological 1997–2015 vs 2016–2019).</p></div>'
        '<div class="ag-flow-step"><span class="ag-flow-num">STEP 04</span><h4>Live Predictions</h4>'
        '<p>Read-only joblib inference, strict validation, and zero fabricated metrics.</p></div>'
        '</div>'
    )
    a1, a2 = st.columns(2)
    with a1:
        render_surface_card(
            "Dataset 01 & 02",
            "Verified Agricultural Sources",
            "Combines <strong>crop_recommendation.csv</strong> (2,200 × 8, zero missing, 22 balanced crops) with "
            "<strong>crop_yield.csv</strong> (19,689 × 10 across 1997–2020). Fiber crops carry bale-unit awareness notes.",
            chips=["21,889 Total Rows", "Zero Missing", "Chronological Split", "Unit Checked"],
        )
    with a2:
        render_surface_card(
            "Responsible AI",
            "Exhibition Prototype Disclaimer",
            "All predictions are generated live by saved trained models — never hardcoded. Outputs are "
            "<strong>experimental ML estimates</strong> for academic demonstration, not guaranteed agronomic advice.",
            chips=["Python 3.12", "scikit-learn", "Streamlit", "Read-Only Models"],
        )


# ------------------------------------------------------------------------------
# MAIN VIEW: FULLY SCROLLABLE HOME PAGE (ALL SECTIONS TOP TO BOTTOM)
# ------------------------------------------------------------------------------
def render_home() -> None:
    df_rec = load_crop_recommendation_data()
    df_yield_raw = load_crop_yield_data()
    df_yield = (
        df_yield_raw[~df_yield_raw["Crop"].isin(INCOMPATIBLE_UNIT_CROPS)].copy()
        if df_yield_raw is not None
        else None
    )
    summary = get_comparison_summary()

    # Smooth-scroll Home anchor & sticky glass navbar
    render_anchor("home")
    render_sticky_navbar(TOP_NAV_LINKS)

    # Hero Section (auto-picks `field.webp` if placed in project root or assets/images/)
    hero_uri, _ = get_hero_image_info()
    rec_rows = len(df_rec) if df_rec is not None else 0
    yield_rows = len(df_yield_raw) if df_yield_raw is not None else 0
    total_records = rec_rows + yield_rows
    rec_classes = int(df_rec["label"].nunique()) if df_rec is not None else 0
    yield_crops = int(df_yield["Crop"].nunique()) if df_yield is not None else 0
    hero_pills = [
        f"{total_records:,} Real Dataset Records" if total_records > 0 else "Real Datasets",
        f"{rec_classes} Classification Crops" if rec_classes > 0 else "Crop Classification",
        f"{yield_crops} Yield-Modeled Crops" if yield_crops > 0 else "Yield Prediction",
    ]
    render_hero_banner(hero_uri, hero_pills, primary_href="#dashboard", secondary_href="#crop-recommendation")

    # Live KPI Strip
    section_kpis(df_rec, df_yield_raw, df_yield, summary)

    # 6-Card Agriculture Dashboard Section
    render_anchor("dashboard")
    render_section_heading(
        "Agriculture Dashboard",
        "Explore Smart Farming Modules",
        "Jump directly to any machine learning prediction tool, soil diagnostic, or analytics section below.",
    )
    render_dashboard_module_grid(get_dashboard_modules_with_uris())

    # 8 Realistic Crop & Vegetable Photography Cards
    render_section_heading(
        "Crop & Vegetable Showcase",
        "Key Crops Featured Across Our Platform",
        "Real field photography with smooth hover elevation across vegetables, cereals, fiber crops, and fruits.",
    )
    render_crop_gallery(get_featured_crops_with_uris())

    # Full Vertically Scrollable Interactive ML & Analytics Sections
    render_divider()
    section_crop_classification(summary, compact=True)

    render_divider()
    section_crop_recommendation(df_rec)

    render_divider()
    section_yield_prediction(df_yield_raw)

    render_divider()
    section_soil_analysis(df_rec)

    render_divider()
    section_weather_insights(df_rec, df_yield)

    render_divider()
    section_analytics(df_rec, df_yield_raw, df_yield)

    render_divider()
    section_regression_performance(summary)

    render_divider()
    section_about()


# ------------------------------------------------------------------------------
# Standalone Focused Sidebar Views (preserve classic direct page access)
# ------------------------------------------------------------------------------
def render_focused_rec() -> None:
    render_anchor("home")
    section_crop_recommendation(load_crop_recommendation_data())


def render_focused_yield() -> None:
    render_anchor("home")
    section_yield_prediction(load_crop_yield_data())


def render_focused_performance() -> None:
    render_anchor("home")
    summary = get_comparison_summary()
    tab_cls, tab_reg = st.tabs(["Classification Models", "Regression Models"])
    with tab_cls:
        section_crop_classification(summary, compact=False)
    with tab_reg:
        section_regression_performance(summary)


def render_focused_analytics() -> None:
    render_anchor("home")
    df_rec = load_crop_recommendation_data()
    df_yield_raw = load_crop_yield_data()
    df_yield = (
        df_yield_raw[~df_yield_raw["Crop"].isin(INCOMPATIBLE_UNIT_CROPS)].copy()
        if df_yield_raw is not None
        else None
    )
    tab1, tab2, tab3 = st.tabs(["Crop & Yield Trends", "Soil Nutrient Analysis", "Weather & Rainfall"])
    with tab1:
        section_analytics(df_rec, df_yield_raw, df_yield)
    with tab2:
        section_soil_analysis(df_rec)
    with tab3:
        section_weather_insights(df_rec, df_yield)


def render_focused_about() -> None:
    render_anchor("home")
    render_page_header(
        "About Project",
        "AI Smart Agriculture Prediction System — developed by BS Artificial Intelligence students for a university technology exhibition.",
        icon_key="info",
        tag="Architecture & Ethics",
    )
    section_about()


PAGE_HANDLERS = {
    "Home Dashboard": render_home,
    "Crop Recommendation": render_focused_rec,
    "Crop Yield Prediction": render_focused_yield,
    "Model Performance": render_focused_performance,
    "Agriculture Analytics": render_focused_analytics,
    "About Project": render_focused_about,
}

PAGE_HANDLERS[selected_page]()
render_footer()
render_back_to_top()
