"""
Interactive Chart Builders for Smart Agriculture AI.

Uses Plotly whenever it is installed in the active Python environment, and
seamlessly falls back to sleek interactive Altair (Vega-Lite) charts bundled
with Streamlit when Plotly is not installed (e.g., low-disk environments).
All charts consume ONLY real datasets and real saved evaluation outputs.
"""

from __future__ import annotations

import importlib.util
from typing import Any

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

HAS_PLOTLY = importlib.util.find_spec("plotly") is not None

if HAS_PLOTLY:  # pragma: no cover - active whenever plotly is installed
    import plotly.express as px
    import plotly.graph_objects as go

GREEN_PRIMARY = "#22C55E"
GREEN_MID = "#16A34A"
GREEN_FRESH = "#4ADE80"
LIME_ACCENT = "#BEF264"
SLATE_MUTED = "#94A3B8"
AMBER = "#FBBF24"
TEAL = "#2DD4BF"
BLUE = "#38BDF8"
RED = "#F87171"

FONT_FAMILY = "Inter, Plus Jakarta Sans, sans-serif"


def _style_altair(chart: alt.Chart, title: str = "", height: int = 320) -> alt.Chart:
    """Apply consistent deep-forest dark theme styling to an Altair chart."""
    c = chart.properties(height=height, width="container")
    if title:
        c = c.properties(title=alt.TitleParams(text=title, font=FONT_FAMILY, fontSize=14, fontWeight=700, color="#F0FDF4", anchor="start", offset=10))
    return (
        c.configure(background="#172B21")
        .configure_view(strokeWidth=0, fill="#13241B")
        .configure_axis(
            labelColor="#C7DCD0",
            titleColor="#86EFAC",
            labelFont=FONT_FAMILY,
            titleFont=FONT_FAMILY,
            titleFontWeight=700,
            titleFontSize=12,
            labelFontSize=11,
            gridColor="#233D30",
            domainColor="#315241",
            tickColor="#315241",
        )
        .configure_legend(
            labelFont=FONT_FAMILY,
            titleFont=FONT_FAMILY,
            labelColor="#D6E6DA",
            titleColor="#86EFAC",
            orient="top",
        )
    )


def _style_plotly(fig: Any, title: str = "", height: int = 340) -> Any:  # pragma: no cover
    fig.update_layout(
        title=dict(text=title, font=dict(family=FONT_FAMILY, size=15, color="#F0FDF4"), x=0.01) if title else None,
        height=height,
        paper_bgcolor="#172B21",
        plot_bgcolor="#13241B",
        font=dict(family=FONT_FAMILY, color="#D6E6DA", size=12),
        margin=dict(l=20, r=20, t=48 if title else 24, b=24),
        hoverlabel=dict(bgcolor="#14532D", font_color="#F0FDF4", font_family=FONT_FAMILY),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_xaxes(gridcolor="#233D30", linecolor="#315241")
    fig.update_yaxes(gridcolor="#233D30", linecolor="#315241")
    return fig


def chart_top_probabilities(prob_rows: list[dict[str, Any]]) -> None:
    """Horizontal bar chart showing Top-5 class probabilities from the real classifier."""
    df = pd.DataFrame([
        {"Crop": item["crop"].title(), "Confidence (%)": round(item["probability"] * 100, 2)}
        for item in prob_rows
    ])
    if HAS_PLOTLY:  # pragma: no cover
        fig = px.bar(
            df.iloc[::-1],
            x="Confidence (%)",
            y="Crop",
            orientation="h",
            text=df.iloc[::-1]["Confidence (%)"].map(lambda v: f"{v:.1f}%"),
            color="Confidence (%)",
            color_continuous_scale=["#86EFAC", "#22C55E", "#14532D"],
        )
        fig.update_layout(coloraxis_showscale=False)
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_xaxes(range=[0, max(108, df["Confidence (%)"].max() * 1.15)])
        st.plotly_chart(_style_plotly(fig, "Top 5 Predicted Crops (Model Confidence)", height=290), width="stretch")
        return

    chart = (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopRight=7, cornerRadiusBottomRight=7, size=26)
        .encode(
            x=alt.X("Confidence (%):Q", scale=alt.Scale(domain=[0, 108]), title="Model Confidence (%)"),
            y=alt.Y("Crop:N", sort="-x", title=None),
            color=alt.Color("Confidence (%):Q", scale=alt.Scale(range=["#86EFAC", "#16A34A", "#14532D"]), legend=None),
            tooltip=[alt.Tooltip("Crop:N"), alt.Tooltip("Confidence (%):Q", format=".2f")],
        )
    )
    text = chart.mark_text(align="left", baseline="middle", dx=6, fontWeight=700, color="#ECFCCB").encode(
        text=alt.Text("Confidence (%):Q", format=".1f")
    )
    st.altair_chart(_style_altair(chart + text, "Top 5 Predicted Crops (Model Confidence %)", height=265), width="stretch")


def chart_npk_comparison(crop_name: str, input_vals: dict[str, float], avg_vals: dict[str, float], label_a: str = "Your Input", label_b: str = "Dataset Mean") -> None:
    """Grouped bar chart comparing N, P, K values against dataset or crop averages."""
    rows = []
    for k, lbl in [("N", "Nitrogen (N)"), ("P", "Phosphorus (P)"), ("K", "Potassium (K)")]:
        rows.append({"Nutrient": lbl, "Series": label_a, "Value": round(float(input_vals[k]), 2)})
        rows.append({"Nutrient": lbl, "Series": label_b, "Value": round(float(avg_vals[k]), 2)})
    df = pd.DataFrame(rows)

    if HAS_PLOTLY:  # pragma: no cover
        fig = px.bar(
            df,
            x="Nutrient",
            y="Value",
            color="Series",
            barmode="group",
            color_discrete_map={label_a: GREEN_MID, label_b: "#94A3B8"},
            text_auto=".1f",
        )
        st.plotly_chart(_style_plotly(fig, f"Soil NPK Comparison — {crop_name.title()}", height=300), width="stretch")
        return

    chart = (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
        .encode(
            x=alt.X("Nutrient:N", title=None, axis=alt.Axis(labelAngle=0)),
            xOffset="Series:N",
            y=alt.Y("Value:Q", title="Nutrient Value (mg/kg ratio)"),
            color=alt.Color(
                "Series:N",
                scale=alt.Scale(domain=[label_a, label_b], range=[GREEN_FRESH, "#94A3B8"]),
                title=None,
            ),
            tooltip=["Nutrient:N", "Series:N", alt.Tooltip("Value:Q", format=".2f")],
        )
    )
    st.altair_chart(_style_altair(chart, f"Soil NPK Comparison — {crop_name.title()}", height=280), width="stretch")


def chart_yield_vs_history(crop: str, hist_df: pd.DataFrame, pred_year: int, pred_yield: float, unit_label: str) -> None:
    """Line chart of historical median yield by year with the predicted point highlighted."""
    yr_med = hist_df.groupby("Crop_Year", as_index=False)["Yield"].median().rename(columns={"Yield": "Yield"})
    yr_med["Type"] = "Historical Median"
    pred_row = pd.DataFrame([{"Crop_Year": int(pred_year), "Yield": float(pred_yield), "Type": "Predicted Yield"}])
    combined = pd.concat([yr_med, pred_row], ignore_index=True)

    if HAS_PLOTLY:  # pragma: no cover
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=yr_med["Crop_Year"], y=yr_med["Yield"],
            mode="lines+markers", name="Historical Median",
            line=dict(color=GREEN_MID, width=2.8),
            fill="tozeroy", fillcolor="rgba(34,197,94,0.12)",
        ))
        fig.add_trace(go.Scatter(
            x=[pred_year], y=[pred_yield],
            mode="markers", name="Your Predicted Yield",
            marker=dict(color=LIME_ACCENT, size=14, line=dict(color=GREEN_PRIMARY, width=2.5), symbol="diamond"),
        ))
        fig.update_yaxes(title=unit_label)
        fig.update_xaxes(title="Crop Year")
        st.plotly_chart(_style_plotly(fig, f"{crop}: Predicted Yield vs Historical Median Trend", height=320), width="stretch")
        return

    base = alt.Chart(yr_med).encode(x=alt.X("Crop_Year:Q", axis=alt.Axis(format="d"), title="Crop Year"))
    area = base.mark_area(opacity=0.14, color=GREEN_FRESH).encode(y=alt.Y("Yield:Q", title=unit_label))
    line = base.mark_line(color="#4ADE80", strokeWidth=2.6).encode(y="Yield:Q")
    pts = base.mark_circle(color="#BEF264", size=55).encode(
        y="Yield:Q",
        tooltip=[alt.Tooltip("Crop_Year:Q", format="d", title="Year"), alt.Tooltip("Yield:Q", format=".3f", title="Median Yield")],
    )
    pred_pt = alt.Chart(pred_row).mark_point(shape="diamond", size=220, filled=True, color=LIME_ACCENT, stroke=GREEN_PRIMARY, strokeWidth=2.2).encode(
        x=alt.X("Crop_Year:Q"),
        y=alt.Y("Yield:Q"),
        tooltip=[alt.Tooltip("Type:N"), alt.Tooltip("Crop_Year:Q", format="d", title="Year"), alt.Tooltip("Yield:Q", format=".3f", title="Predicted Yield")],
    )
    st.altair_chart(_style_altair(area + line + pts + pred_pt, f"{crop}: Predicted Yield vs Historical Median ({int(yr_med['Crop_Year'].min())}–{int(yr_med['Crop_Year'].max())})", height=310), width="stretch")


def chart_yield_benchmark_bars(crop: str, p25: float, median: float, mean: float, p75: float, predicted: float, unit_label: str) -> None:
    """Bar chart comparing predicted yield against real historical quartiles."""
    df = pd.DataFrame([
        {"Benchmark": "25th Pct", "Yield": round(p25, 3), "Highlight": "Historical"},
        {"Benchmark": "Median", "Yield": round(median, 3), "Highlight": "Historical"},
        {"Benchmark": "Mean", "Yield": round(mean, 3), "Highlight": "Historical"},
        {"Benchmark": "75th Pct", "Yield": round(p75, 3), "Highlight": "Historical"},
        {"Benchmark": "Predicted", "Yield": round(predicted, 3), "Highlight": "Prediction"},
    ])
    order = ["25th Pct", "Median", "Mean", "75th Pct", "Predicted"]

    if HAS_PLOTLY:  # pragma: no cover
        fig = px.bar(
            df, x="Benchmark", y="Yield", color="Highlight",
            category_orders={"Benchmark": order},
            color_discrete_map={"Historical": "#86EFAC", "Prediction": GREEN_PRIMARY},
            text_auto=".2f",
        )
        fig.update_yaxes(title=unit_label)
        st.plotly_chart(_style_plotly(fig, f"{crop}: Yield Benchmark Comparison", height=310), width="stretch")
        return

    chart = (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopLeft=7, cornerRadiusTopRight=7, size=38)
        .encode(
            x=alt.X("Benchmark:N", sort=order, title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Yield:Q", title=unit_label),
            color=alt.Color("Highlight:N", scale=alt.Scale(domain=["Historical", "Prediction"], range=["#86EFAC", GREEN_PRIMARY]), title=None),
            tooltip=["Benchmark:N", alt.Tooltip("Yield:Q", format=".3f")],
        )
    )
    txt = chart.mark_text(dy=-8, fontWeight=700, color="#ECFCCB").encode(text=alt.Text("Yield:Q", format=".2f"))
    st.altair_chart(_style_altair(chart + txt, f"{crop}: Yield Benchmark vs Real History", height=310), width="stretch")


def chart_cls_model_comparison(metrics_df: pd.DataFrame) -> None:
    """Grouped bar chart comparing all classification models across 4 real metrics."""
    metric_cols = ["Accuracy", "Precision (Macro)", "Recall (Macro)", "F1-Score (Macro)"]
    long_df = metrics_df.melt(id_vars="Model", value_vars=metric_cols, var_name="Metric", value_name="Score")
    long_df["Score %"] = long_df["Score"] * 100
    min_score = max(0.0, float(long_df["Score %"].min()) - 2.0)

    if HAS_PLOTLY:  # pragma: no cover
        fig = px.bar(
            long_df, x="Model", y="Score %", color="Metric", barmode="group",
            color_discrete_sequence=[GREEN_PRIMARY, GREEN_FRESH, LIME_ACCENT, TEAL],
            text=long_df["Score %"].map(lambda v: f"{v:.2f}%"),
        )
        fig.update_yaxes(range=[min_score, 101.2], title="Score (%)")
        fig.update_traces(textposition="outside")
        st.plotly_chart(_style_plotly(fig, "Classification Models: Accuracy, Precision, Recall & F1-Score", height=370), width="stretch")
        return

    chart = (
        alt.Chart(long_df)
        .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
        .encode(
            x=alt.X("Model:N", sort=metrics_df["Model"].tolist(), title=None, axis=alt.Axis(labelAngle=0, labelFontWeight=700)),
            xOffset="Metric:N",
            y=alt.Y("Score %:Q", scale=alt.Scale(domain=[round(min_score, 1), 100.8]), title="Score (%)"),
            color=alt.Color(
                "Metric:N",
                scale=alt.Scale(domain=metric_cols, range=[GREEN_PRIMARY, GREEN_FRESH, LIME_ACCENT, TEAL]),
                title=None,
            ),
            tooltip=["Model:N", "Metric:N", alt.Tooltip("Score %:Q", format=".2f", title="Score (%)")],
        )
    )
    st.altair_chart(_style_altair(chart, "Classification Models: Accuracy, Precision, Recall & F1-Score (%)", height=355), width="stretch")


def chart_cls_per_class_f1(report: dict[str, Any]) -> None:
    """Interactive chart of per-crop Precision, Recall, and F1 from saved report."""
    skip = {"accuracy", "macro avg", "weighted avg"}
    rows = []
    for crop, vals in report.items():
        if crop in skip or not isinstance(vals, dict):
            continue
        rows.append({
            "Crop": crop.title(),
            "Precision": vals.get("precision", 0.0) * 100,
            "Recall": vals.get("recall", 0.0) * 100,
            "F1-Score": vals.get("f1-score", 0.0) * 100,
        })
    df = pd.DataFrame(rows)
    if df.empty:
        return
    long_df = df.melt(id_vars="Crop", value_vars=["Precision", "Recall", "F1-Score"], var_name="Metric", value_name="Score (%)")
    min_y = max(0.0, float(long_df["Score (%)"].min()) - 4.0)

    if HAS_PLOTLY:  # pragma: no cover
        fig = px.bar(
            long_df, x="Crop", y="Score (%)", color="Metric", barmode="group",
            color_discrete_sequence=[GREEN_PRIMARY, GREEN_FRESH, LIME_ACCENT],
        )
        fig.update_yaxes(range=[min_y, 101.5])
        fig.update_xaxes(tickangle=-38)
        st.plotly_chart(_style_plotly(fig, "Best Classifier Per-Crop Precision, Recall & F1-Score", height=360), width="stretch")
        return

    chart = (
        alt.Chart(long_df)
        .mark_bar(cornerRadiusTopLeft=3, cornerRadiusTopRight=3)
        .encode(
            x=alt.X("Crop:N", title=None, axis=alt.Axis(labelAngle=-42)),
            xOffset="Metric:N",
            y=alt.Y("Score (%):Q", scale=alt.Scale(domain=[min_y, 101.0]), title="Score (%)"),
            color=alt.Color("Metric:N", scale=alt.Scale(domain=["Precision", "Recall", "F1-Score"], range=[GREEN_PRIMARY, GREEN_FRESH, LIME_ACCENT]), title=None),
            tooltip=["Crop:N", "Metric:N", alt.Tooltip("Score (%):Q", format=".2f")],
        )
    )
    st.altair_chart(_style_altair(chart, "Best Classifier Per-Crop Precision, Recall & F1-Score (%)", height=340), width="stretch")


def chart_reg_metric_bar(metrics_df: pd.DataFrame, metric_col: str, title: str, color: str, higher_better: bool = False) -> None:
    """Single horizontal bar chart for MAE, RMSE, or R² regression comparison."""
    sort_order = "-x" if higher_better else "x"
    df = metrics_df[["Model", metric_col]].copy()
    if HAS_PLOTLY:  # pragma: no cover
        fig = px.bar(
            df.sort_values(metric_col, ascending=higher_better),
            x=metric_col, y="Model", orientation="h",
            text=df.sort_values(metric_col, ascending=higher_better)[metric_col].map(lambda v: f"{v:.4f}"),
        )
        fig.update_traces(marker_color=color, textposition="outside")
        st.plotly_chart(_style_plotly(fig, title, height=270), width="stretch")
        return

    chart = (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopRight=7, cornerRadiusBottomRight=7, size=26, color=color)
        .encode(
            x=alt.X(f"{metric_col}:Q", title=metric_col),
            y=alt.Y("Model:N", sort=sort_order, title=None),
            tooltip=["Model:N", alt.Tooltip(f"{metric_col}:Q", format=".4f")],
        )
    )
    txt = chart.mark_text(align="left", baseline="middle", dx=6, fontWeight=700, color="#ECFCCB").encode(
        text=alt.Text(f"{metric_col}:Q", format=".4f")
    )
    st.altair_chart(_style_altair(chart + txt, title, height=250), width="stretch")


def chart_bar_series(df: pd.DataFrame, x_col: str, y_col: str, title: str, horizontal: bool = False, color: str = GREEN_MID, height: int = 340, sort_val: str | None = None) -> None:
    """General-purpose interactive bar chart for Analytics / EDA pages."""
    if HAS_PLOTLY:  # pragma: no cover
        fig = px.bar(
            df,
            x=(y_col if horizontal else x_col),
            y=(x_col if horizontal else y_col),
            orientation=("h" if horizontal else "v"),
        )
        fig.update_traces(marker_color=color)
        if not horizontal:
            fig.update_xaxes(tickangle=-35)
        st.plotly_chart(_style_plotly(fig, title, height=height), width="stretch")
        return

    if horizontal:
        chart = (
            alt.Chart(df)
            .mark_bar(cornerRadiusTopRight=6, cornerRadiusBottomRight=6, color=color)
            .encode(
                x=alt.X(f"{y_col}:Q", title=y_col),
                y=alt.Y(f"{x_col}:N", sort=sort_val or "-x", title=None),
                tooltip=[f"{x_col}:N", alt.Tooltip(f"{y_col}:Q", format=",.2f")],
            )
        )
    else:
        chart = (
            alt.Chart(df)
            .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5, color=color)
            .encode(
                x=alt.X(f"{x_col}:N", sort=sort_val, title=None, axis=alt.Axis(labelAngle=-40)),
                y=alt.Y(f"{y_col}:Q", title=y_col),
                tooltip=[f"{x_col}:N", alt.Tooltip(f"{y_col}:Q", format=",.2f")],
            )
        )
    st.altair_chart(_style_altair(chart, title, height=height), width="stretch")


def chart_histogram(series: pd.Series, x_label: str, title: str, marker_val: float | None = None, marker_label: str = "") -> None:
    """Interactive histogram with optional vertical reference marker."""
    df = pd.DataFrame({x_label: series.dropna().values})
    if HAS_PLOTLY:  # pragma: no cover
        fig = px.histogram(df, x=x_label, nbins=26, color_discrete_sequence=[TEAL])
        if marker_val is not None:
            fig.add_vline(x=marker_val, line_dash="dash", line_color=RED, line_width=2.5, annotation_text=marker_label)
        st.plotly_chart(_style_plotly(fig, title, height=290), width="stretch")
        return

    hist = (
        alt.Chart(df)
        .mark_bar(color=TEAL, opacity=0.86, cornerRadiusTopLeft=3, cornerRadiusTopRight=3)
        .encode(
            x=alt.X(f"{x_label}:Q", bin=alt.Bin(maxbins=25), title=x_label),
            y=alt.Y("count()", title="Observations"),
            tooltip=[alt.Tooltip(f"{x_label}:Q", bin=alt.Bin(maxbins=25), title=x_label), alt.Tooltip("count()", title="Count")],
        )
    )
    layers = hist
    if marker_val is not None:
        rule_df = pd.DataFrame({"val": [marker_val], "label": [marker_label]})
        rule = alt.Chart(rule_df).mark_rule(color=RED, strokeDash=[5, 4], strokeWidth=2.5).encode(
            x="val:Q",
            tooltip=["label:N", alt.Tooltip("val:Q", format=".2f")],
        )
        layers = hist + rule
    st.altair_chart(_style_altair(layers, title, height=280), width="stretch")


def chart_scatter(df: pd.DataFrame, x_col: str, y_col: str, title: str, color: str = GREEN_MID, sample_cap: int = 1200) -> None:
    """Interactive scatter plot capped smoothly for instant browser rendering."""
    plot_df = df[[x_col, y_col]].dropna()
    if len(plot_df) > sample_cap:
        plot_df = plot_df.sample(sample_cap, random_state=42)
    if HAS_PLOTLY:  # pragma: no cover
        fig = px.scatter(plot_df, x=x_col, y=y_col, opacity=0.58, color_discrete_sequence=[color])
        fig.update_traces(marker=dict(size=7))
        st.plotly_chart(_style_plotly(fig, title, height=340), width="stretch")
        return

    chart = (
        alt.Chart(plot_df)
        .mark_circle(size=42, opacity=0.55, color=color)
        .encode(
            x=alt.X(f"{x_col}:Q", title=x_col),
            y=alt.Y(f"{y_col}:Q", title=y_col),
            tooltip=[alt.Tooltip(f"{x_col}:Q", format=",.1f"), alt.Tooltip(f"{y_col}:Q", format=",.3f")],
        )
        .interactive()
    )
    st.altair_chart(_style_altair(chart, title, height=340), width="stretch")


def chart_trend_line(df: pd.DataFrame, x_col: str, y_col: str, title: str, y_label: str) -> None:
    """Smooth interactive area + line trend chart."""
    if HAS_PLOTLY:  # pragma: no cover
        fig = px.area(df, x=x_col, y=y_col, markers=True, color_discrete_sequence=[GREEN_MID])
        fig.update_yaxes(title=y_label)
        st.plotly_chart(_style_plotly(fig, title, height=330), width="stretch")
        return

    base = alt.Chart(df).encode(x=alt.X(f"{x_col}:Q", axis=alt.Axis(format="d"), title="Crop Year"))
    area = base.mark_area(opacity=0.16, color=GREEN_FRESH).encode(y=alt.Y(f"{y_col}:Q", title=y_label))
    line = base.mark_line(color="#4ADE80", strokeWidth=2.6).encode(y=f"{y_col}:Q")
    pts = base.mark_circle(color="#BEF264", stroke="#14532D", strokeWidth=1.5, size=56).encode(
        y=f"{y_col}:Q",
        tooltip=[alt.Tooltip(f"{x_col}:Q", format="d", title="Year"), alt.Tooltip(f"{y_col}:Q", format=",.3f", title=y_label)],
    )
    st.altair_chart(_style_altair(area + line + pts, title, height=320), width="stretch")
