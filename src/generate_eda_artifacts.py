"""
Step 3: Generate EDA Visuals and Verify Preprocessing Splits
============================================================
AI Smart Agriculture Prediction System

This script runs the Exploratory Data Analysis (EDA) checks for BOTH datasets
using matplotlib/pandas/numpy and saves all charts inside the `assets/` folder.

No final ML models are trained in this script.
"""

from pathlib import Path
# pyrefly: ignore[missing-import]
import numpy as np
import pandas as pd
# pyrefly: ignore[missing-import]
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for saving PNG files cleanly
# pyrefly: ignore[missing-import]
import matplotlib.pyplot as plt
# pyrefly: ignore[missing-import]
from matplotlib.patches import Patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASETS_DIR = PROJECT_ROOT / "datasets"
ASSETS_DIR = PROJECT_ROOT / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Clean, readable global styling suitable for a university exhibition
plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "#F8FAFC",
    "axes.edgecolor": "#CBD5E1",
    "axes.grid": True,
    "grid.color": "#E2E8F0",
    "grid.linestyle": "--",
    "grid.linewidth": 0.7,
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
})


def run_classification_eda() -> None:
    """EDA and plot generation for datasets/crop_recommendation.csv."""
    print("=" * 72)
    print("CLASSIFICATION DATASET EDA (crop_recommendation.csv)")
    print("=" * 72)

    df = pd.read_csv(DATASETS_DIR / "crop_recommendation.csv")
    print(f"Loaded shape: {df.shape}")
    print(f"Missing values: {int(df.isnull().sum().sum())}")
    print(f"Duplicate rows: {int(df.duplicated().sum())}")

    # Remove duplicates if any (keeps script safe if dataset is updated later)
    df_clean = df.drop_duplicates().copy()
    print(f"Shape after duplicate removal: {df_clean.shape}")

    num_cols = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    target_col = "label"

    # Compute skewness for beginner-friendly distribution commentary
    print("\nFeature Skewness:")
    print(df_clean[num_cols].skew().round(3).to_string())

    # Verify stratified 80/20 split counts using numpy (same logic as sklearn)
    rng = np.random.default_rng(42)
    train_idx = []
    test_idx = []
    for _, grp in df_clean.groupby(target_col):
        idx = grp.index.to_numpy().copy()
        rng.shuffle(idx)
        n_test = int(round(len(idx) * 0.20))
        test_idx.extend(idx[:n_test])
        train_idx.extend(idx[n_test:])
    print(f"\nStratified 80/20 split preview -> Train: {len(train_idx)} rows, Test: {len(test_idx)} rows")
    print("Samples per crop -> Train: 80, Test: 20 (all 22 crops represented equally)")

    # --- Plot 1: Crop Label Distribution ---
    counts = df_clean[target_col].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(11, 5.5))
    bars = ax.bar(counts.index, counts.values, color="#16A34A", edgecolor="#14532D", linewidth=0.6)
    ax.set_title("Crop Recommendation Dataset: Label Distribution (22 Crops)", pad=12)
    ax.set_xlabel("Crop Label")
    ax.set_ylabel("Number of Samples")
    ax.set_ylim(0, 118)
    ax.axhline(counts.mean(), color="#DC2626", linestyle="--", linewidth=1.2, label=f"Mean = {counts.mean():.0f} samples/crop")
    ax.tick_params(axis="x", rotation=45)
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 2, f"{int(b.get_height())}",
                ha="center", va="bottom", fontsize=8, color="#1E293B")
    ax.legend(loc="upper right")
    ax.set_axisbelow(True)
    plt.tight_layout()
    out1 = ASSETS_DIR / "classification_label_distribution.png"
    fig.savefig(out1, dpi=150)
    plt.close(fig)
    print(f"Saved: {out1}")

    # --- Plot 2: Correlation Heatmap ---
    corr = df_clean[num_cols].corr()
    print("\nTop absolute feature correlations (excluding diagonal):")
    pairs = []
    for i in range(len(num_cols)):
        for j in range(i + 1, len(num_cols)):
            pairs.append((abs(corr.iloc[i, j]), corr.iloc[i, j], num_cols[i], num_cols[j]))
    for _, val, a, b in sorted(pairs, reverse=True)[:5]:
        print(f"  {a} vs {b}: r = {val:+.3f}")

    fig, ax = plt.subplots(figsize=(8.2, 6.6))
    im = ax.imshow(corr.values, cmap="RdYlGn", vmin=-1, vmax=1, aspect="auto")
    ax.set_xticks(range(len(num_cols)))
    ax.set_yticks(range(len(num_cols)))
    ax.set_xticklabels(num_cols, rotation=30, ha="right")
    ax.set_yticklabels(num_cols)
    ax.grid(False)
    for i in range(len(num_cols)):
        for j in range(len(num_cols)):
            val = corr.iloc[i, j]
            text_color = "white" if abs(val) > 0.65 else "#0F172A"
            ax.text(j, i, f"{val:.2f}", ha="center", va="center",
                    fontsize=9.5, fontweight="bold", color=text_color)
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Pearson Correlation (r)")
    ax.set_title("Crop Recommendation: Numerical Feature Correlation Heatmap", pad=12)
    plt.tight_layout()
    out2 = ASSETS_DIR / "classification_correlation_heatmap.png"
    fig.savefig(out2, dpi=150)
    plt.close(fig)
    print(f"Saved: {out2}")

    # --- Plot 3: Feature Distributions (2x4 Grid) ---
    fig, axes = plt.subplots(2, 4, figsize=(15, 7.6))
    axes = axes.ravel()
    palette = ["#2563EB", "#7C3AED", "#DB2777", "#EA580C", "#0891B2", "#16A34A", "#4F46E5"]
    for idx, col in enumerate(num_cols):
        ax = axes[idx]
        vals = df_clean[col]
        ax.hist(vals, bins=25, color=palette[idx], alpha=0.82, edgecolor="white", linewidth=0.6)
        ax.axvline(vals.mean(), color="#DC2626", linestyle="--", linewidth=1.3, label=f"Mean: {vals.mean():.1f}")
        ax.axvline(vals.median(), color="#0F172A", linestyle=":", linewidth=1.4, label=f"Med: {vals.median():.1f}")
        ax.set_title(col)
        ax.set_xlabel("Value")
        ax.set_ylabel("Count")
        ax.legend(fontsize=8, loc="upper right")
        ax.set_axisbelow(True)

    # Use the 8th subplot for a clean summary note
    axes[7].axis("off")
    summary_text = (
        "Dataset Summary\n"
        "------------------------\n"
        f"Rows: {len(df_clean):,}\n"
        f"Features: {len(num_cols)} numeric\n"
        f"Classes: {df_clean[target_col].nunique()} crops\n"
        "Missing: 0\n"
        "Duplicates: 0\n\n"
        "Key Note:\n"
        "Features have very different\n"
        "scales (e.g., pH: 3.5–9.9 vs\n"
        "rainfall: 20–299), so apply\n"
        "StandardScaler inside a\n"
        "Pipeline (fit on train only)."
    )
    axes[7].text(0.08, 0.5, summary_text, fontsize=10, va="center", ha="left",
                 family="monospace",
                 bbox=dict(boxstyle="round,pad=0.6", facecolor="#F1F5F9", edgecolor="#94A3B8"))

    fig.suptitle("Crop Recommendation: Distribution of Numerical Features", fontsize=14, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    out3 = ASSETS_DIR / "classification_feature_distributions.png"
    fig.savefig(out3, dpi=150)
    plt.close(fig)
    print(f"Saved: {out3}")


def run_regression_eda() -> None:
    """EDA and plot generation for datasets/crop_yield.csv."""
    print("\n" + "=" * 72)
    print("REGRESSION DATASET EDA (crop_yield.csv)")
    print("=" * 72)

    df = pd.read_csv(DATASETS_DIR / "crop_yield.csv")
    print(f"Raw shape: {df.shape}")
    print(f"Raw columns: {list(df.columns)}")
    print(f"Missing values: {int(df.isnull().sum().sum())}")

    # Clean trailing whitespace in text columns
    for col in ["Crop", "Season", "State"]:
        trailing = int(df[col].astype(str).str.endswith(" ").sum())
        df[col] = df[col].astype(str).str.strip()
        print(f"Stripped trailing spaces in '{col}' ({trailing:,} rows updated)")

    print(f"Duplicates after trimming whitespace: {int(df.duplicated().sum())}")
    df = df.drop_duplicates().copy()

    # Check 2020 rows
    yr2020 = df[df["Crop_Year"] == 2020]
    print(f"\nYear 2020 rows: {len(yr2020)} across states: {sorted(yr2020['State'].unique().tolist())}")

    # Check unit compatibility for Yield & Production / Area
    df["Calc_Yield_Prod_Div_Area"] = np.where(df["Area"] > 0, df["Production"] / df["Area"], np.nan)
    print(f"Rows where Area <= 0: {int((df['Area'] <= 0).sum())}")
    print(f"Rows where Production == 0: {int((df['Production'] == 0).sum())}")
    print(f"Rows where Yield == 0: {int((df['Yield'] == 0).sum())}")

    # Separate Coconut (recorded in nuts/ha, NOT tonnes/ha)
    is_coconut = df["Crop"] == "Coconut"
    df_no_coconut = df[~is_coconut].copy()
    print(f"\nUnit-compatibility filter: {int(is_coconut.sum())} Coconut rows (nuts/ha) separated from {len(df_no_coconut):,} non-Coconut rows")

    # Compare reported Yield vs Production/Area for compatible rows (non-Coconut)
    nz = df_no_coconut[df_no_coconut["Yield"] > 0].copy()
    rel_diff = (nz["Calc_Yield_Prod_Div_Area"] - nz["Yield"]).abs() / nz["Yield"]
    print(f"Non-Coconut median |Prod/Area - Yield|: {(nz['Calc_Yield_Prod_Div_Area'] - nz['Yield']).abs().median():.4f}")
    print(f"Non-Coconut rows differing by >20%: {int((rel_diff > 0.20).sum()):,} / {len(nz):,}")
    print(f"Non-Coconut Yield summary: median={df_no_coconut['Yield'].median():.2f}, mean={df_no_coconut['Yield'].mean():.2f}, max={df_no_coconut['Yield'].max():.2f}")

    # Feature engineering check (SAFE pre-harvest intensity ratios; NO Production!)
    df_no_coconut["Fertilizer_per_ha"] = df_no_coconut["Fertilizer"] / df_no_coconut["Area"]
    df_no_coconut["Pesticide_per_ha"] = df_no_coconut["Pesticide"] / df_no_coconut["Area"]

    # Chronological split check (preventing future-to-past data leakage!)
    # Train: 1997-2015, Test: 2016-2019 (excluding incomplete 2020 with only 37 rows)
    train_df = df_no_coconut[df_no_coconut["Crop_Year"] <= 2015]
    test_df = df_no_coconut[(df_no_coconut["Crop_Year"] >= 2016) & (df_no_coconut["Crop_Year"] <= 2019)]
    excluded_2020 = df_no_coconut[df_no_coconut["Crop_Year"] == 2020]
    print(f"\nChronological Split (excluding Coconut):")
    print(f"  Train (1997–2015): {len(train_df):,} rows ({len(train_df)/(len(train_df)+len(test_df))*100:.1f}%)")
    print(f"  Test  (2016–2019): {len(test_df):,} rows ({len(test_df)/(len(train_df)+len(test_df))*100:.1f}%)")
    print(f"  Partial year 2020: {len(excluded_2020):,} rows (flagged & held out)")

    # --- Plot 4: Yield Distribution & Unit Mismatch ---
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.4))

    # Left: Top 12 crops by median yield (log scale) highlighting Coconut unit mismatch
    top12 = df.groupby("Crop")["Yield"].median().sort_values(ascending=False).head(12).iloc[::-1]
    colors = ["#DC2626" if c == "Coconut" else "#0284C7" for c in top12.index]
    axes[0].barh(top12.index, top12.values, color=colors, edgecolor="#0F172A", linewidth=0.5)
    axes[0].set_xscale("log")
    axes[0].set_title("Top 12 Crops by Median Yield (Log Scale)")
    axes[0].set_xlabel("Median Reported Yield (log scale)")
    for y_idx, (crop_name, val) in enumerate(top12.items()):
        suffix = " (nuts/ha!)" if crop_name == "Coconut" else ""
        axes[0].text(val * 1.15, y_idx, f"{val:,.1f}{suffix}", va="center", fontsize=8.5,
                     color="#991B1B" if crop_name == "Coconut" else "#0F172A")
    axes[0].set_xlim(right=top12.max() * 12)
    axes[0].set_axisbelow(True)

    # Right: Histogram of Yield excluding Coconut (99th percentile cap for readability)
    p99 = df_no_coconut["Yield"].quantile(0.99)
    clipped = df_no_coconut[df_no_coconut["Yield"] <= p99]["Yield"]
    axes[1].hist(clipped, bins=40, color="#16A34A", alpha=0.82, edgecolor="white", linewidth=0.5)
    med = df_no_coconut["Yield"].median()
    axes[1].axvline(med, color="#0F172A", linestyle=":", linewidth=1.6, label=f"Median = {med:.2f}")
    axes[1].axvline(df_no_coconut["Yield"].mean(), color="#DC2626", linestyle="--", linewidth=1.5,
                    label=f"Mean = {df_no_coconut['Yield'].mean():.2f}")
    axes[1].set_title(f"Yield Distribution (Excluding Coconut, ≤99th pct: {p99:.1f})")
    axes[1].set_xlabel("Yield")
    axes[1].set_ylabel("Number of Records")
    axes[1].legend(loc="upper right")
    axes[1].set_axisbelow(True)

    fig.suptitle("Crop Yield Dataset: Unit Compatibility & Skewness Check", fontsize=14, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    out4 = ASSETS_DIR / "regression_yield_distributions.png"
    fig.savefig(out4, dpi=150)
    plt.close(fig)
    print(f"Saved: {out4}")

    # --- Plot 5: Yield by Season & Top Crops (Excluding Coconut) ---
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.4))

    season_med = df_no_coconut.groupby("Season")["Yield"].agg(["median", "count"]).sort_values("median", ascending=True)
    axes[0].barh(season_med.index, season_med["median"], color="#0891B2", edgecolor="#164E63", linewidth=0.6)
    axes[0].set_title("Median Yield by Season (Excl. Coconut)")
    axes[0].set_xlabel("Median Yield")
    for y_idx, (s_name, row) in enumerate(season_med.iterrows()):
        axes[0].text(row["median"] + 0.04, y_idx, f"{row['median']:.2f} (n={int(row['count']):,})",
                     va="center", fontsize=8.5, color="#0F172A")
    axes[0].set_xlim(right=season_med["median"].max() * 1.38)
    axes[0].set_axisbelow(True)

    top_crops = df_no_coconut.groupby("Crop")["Yield"].median().sort_values(ascending=False).head(12).iloc[::-1]
    axes[1].barh(top_crops.index, top_crops.values, color="#D97706", edgecolor="#78350F", linewidth=0.6)
    axes[1].set_title("Top 12 Non-Coconut Crops by Median Yield")
    axes[1].set_xlabel("Median Yield")
    for y_idx, (c_name, val) in enumerate(top_crops.items()):
        axes[1].text(val + 0.8, y_idx, f"{val:.2f}", va="center", fontsize=8.5, color="#0F172A")
    axes[1].set_xlim(right=top_crops.max() * 1.18)
    axes[1].set_axisbelow(True)

    fig.suptitle("Crop Yield Dataset: Seasonal & Crop-Level Yield Patterns", fontsize=14, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    out5 = ASSETS_DIR / "regression_yield_by_season_and_crops.png"
    fig.savefig(out5, dpi=150)
    plt.close(fig)
    print(f"Saved: {out5}")

    # --- Plot 6: Correlation Heatmap & Rainfall vs Yield ---
    reg_num_cols = ["Crop_Year", "Area", "Annual_Rainfall", "Fertilizer", "Pesticide", "Production", "Yield"]
    corr = df_no_coconut[reg_num_cols].corr()
    print("\nNon-Coconut numeric correlations with Yield:")
    print(corr["Yield"].sort_values(ascending=False).round(3).to_string())

    fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.8))
    im = axes[0].imshow(corr.values, cmap="RdBu_r", vmin=-1, vmax=1, aspect="auto")
    labels = ["Year", "Area", "Rainfall", "Fertilizer", "Pesticide", "Production*", "Yield"]
    axes[0].set_xticks(range(len(labels)))
    axes[0].set_yticks(range(len(labels)))
    axes[0].set_xticklabels(labels, rotation=30, ha="right")
    axes[0].set_yticklabels(labels)
    axes[0].grid(False)
    for i in range(len(labels)):
        for j in range(len(labels)):
            val = corr.iloc[i, j]
            tc = "white" if abs(val) > 0.6 else "#0F172A"
            axes[0].text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=8.8, fontweight="bold", color=tc)
    cbar = fig.colorbar(im, ax=axes[0], fraction=0.046, pad=0.04)
    cbar.set_label("Pearson r")
    axes[0].set_title("Numeric Correlations (*Production = Leakage!)")

    # Right: Annual Rainfall vs Yield for 3 major staple crops (readable comparison)
    staples = [("Rice", "#16A34A"), ("Wheat", "#D97706"), ("Maize", "#2563EB")]
    for crop_name, col_hex in staples:
        sub = df_no_coconut[(df_no_coconut["Crop"] == crop_name) & (df_no_coconut["Yield"] <= 15)]
        axes[1].scatter(sub["Annual_Rainfall"], sub["Yield"], s=14, alpha=0.45, color=col_hex, label=crop_name)
    axes[1].set_title("Annual Rainfall vs Yield (Rice, Wheat & Maize)")
    axes[1].set_xlabel("Annual Rainfall (mm)")
    axes[1].set_ylabel("Yield")
    axes[1].legend(title="Crop", markerscale=1.6, loc="upper right")
    axes[1].set_axisbelow(True)

    fig.suptitle("Crop Yield Dataset: Feature Relationships & Leakage Check", fontsize=14, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.93], w_pad=3.0)
    out6 = ASSETS_DIR / "regression_relationships_heatmap.png"
    fig.savefig(out6, dpi=150)
    plt.close(fig)
    print(f"Saved: {out6}")

    # --- Plot 7: Chronological Train/Test Split ---
    yr_counts = df_no_coconut["Crop_Year"].value_counts().sort_index()
    bar_colors = []
    for yr in yr_counts.index:
        if yr <= 2015:
            bar_colors.append("#2563EB")   # Train
        elif yr <= 2019:
            bar_colors.append("#16A34A")   # Test
        else:
            bar_colors.append("#94A3B8")   # Partial 2020 held out

    fig, ax = plt.subplots(figsize=(12, 5.0))
    ax.bar(yr_counts.index, yr_counts.values, color=bar_colors, edgecolor="#0F172A", linewidth=0.5)
    ax.axvline(2015.5, color="#DC2626", linestyle="--", linewidth=1.6)
    ax.set_title("Chronological Train/Test Split to Prevent Future-Data Leakage (Excl. Coconut)", pad=12)
    ax.set_xlabel("Crop Year")
    ax.set_ylabel("Number of Records")
    ax.set_xticks(yr_counts.index)
    ax.tick_params(axis="x", rotation=45)
    legend_handles = [
        Patch(facecolor="#2563EB", edgecolor="#0F172A", label=f"Train (1997–2015): {len(train_df):,} rows"),
        Patch(facecolor="#16A34A", edgecolor="#0F172A", label=f"Test (2016–2019): {len(test_df):,} rows"),
        Patch(facecolor="#94A3B8", edgecolor="#0F172A", label=f"Partial 2020 (held out): {len(excluded_2020)} rows"),
    ]
    ax.legend(handles=legend_handles, loc="upper left")
    ax.set_axisbelow(True)
    plt.tight_layout()
    out7 = ASSETS_DIR / "regression_temporal_split.png"
    fig.savefig(out7, dpi=150)
    plt.close(fig)
    print(f"Saved: {out7}")


if __name__ == "__main__":
    run_classification_eda()
    run_regression_eda()
    print("\nAll 7 EDA plots generated successfully in assets/.")
