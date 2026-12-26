"""
Step 2: Dataset Collection and Loading
======================================
AI Smart Agriculture Prediction System

This script loads and inspects the two REAL agricultural datasets stored
in the `datasets/` folder. No data is generated, modified, or trained on here.

Datasets:
1. datasets/crop_recommendation.csv  (Classification task)
   - Target column: `label`
2. datasets/crop_yield.csv           (Regression task)
   - Target column: `Yield`

Run from inside `Smart_Agriculture_AI/`:
    python src/load_datasets.py
"""

from pathlib import Path
import pandas as pd

# Display all columns nicely without wrapping awkwardly in the terminal
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

# Resolve project root and datasets folder relative to this file
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASETS_DIR = PROJECT_ROOT / "datasets"


def inspect_dataset(file_path: Path, title: str) -> pd.DataFrame:
    """Load a CSV file and print a beginner-friendly inspection report."""
    print("=" * 80)
    print(title)
    print("=" * 80)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found at: {file_path}\n"
            "Please download the CSV file and place it in the datasets/ folder."
        )

    # Load CSV using pandas
    df = pd.read_csv(file_path)

    print(f"\nFile Path   : {file_path}")
    print(f"File Size   : {file_path.stat().st_size:,} bytes")
    print(f"Shape       : {df.shape[0]:,} rows x {df.shape[1]} columns")

    print("\n--- Actual Column Names ---")
    print(list(df.columns))

    print("\n--- Data Types ---")
    print(df.dtypes.to_string())

    print("\n--- Missing Values per Column ---")
    missing = df.isnull().sum()
    print(missing.to_string())
    print(f"Total missing values: {int(missing.sum())}")

    print(f"\nDuplicate rows: {int(df.duplicated().sum())}")

    print("\n--- First 5 Rows ---")
    print(df.head(5).to_string())

    print("\n--- Statistical Summary (Numeric Columns) ---")
    print(df.describe().round(2).to_string())

    # Summarize text / categorical columns if any exist
    cat_cols = df.select_dtypes(exclude="number").columns.tolist()
    if cat_cols:
        print("\n--- Summary (Categorical / Text Columns) ---")
        print(df[cat_cols].describe().to_string())

    return df


def main() -> None:
    """Load and verify both agricultural datasets."""
    # ------------------------------------------------------------------
    # DATASET 1: Crop Recommendation (Classification)
    # ------------------------------------------------------------------
    crop_rec_path = DATASETS_DIR / "crop_recommendation.csv"
    df_rec = inspect_dataset(
        crop_rec_path,
        "DATASET 1: Crop Recommendation (Classification)",
    )

    print("\n--- Extra Checks: Crop Recommendation ---")
    if "label" in df_rec.columns:
        label_counts = df_rec["label"].value_counts()
        print(f"Unique crop labels ({len(label_counts)}):")
        print(label_counts.to_string())

    # ------------------------------------------------------------------
    # DATASET 2: Crop Yield Prediction (Regression)
    # ------------------------------------------------------------------
    crop_yield_path = DATASETS_DIR / "crop_yield.csv"
    df_yield = inspect_dataset(
        crop_yield_path,
        "DATASET 2: Crop Yield Prediction (Regression)",
    )

    print("\n--- Extra Checks: Crop Yield ---")
    if "Crop_Year" in df_yield.columns:
        print(f"Year range: {df_yield['Crop_Year'].min()} to {df_yield['Crop_Year'].max()}")
    if "Crop" in df_yield.columns:
        print(f"Unique crops: {df_yield['Crop'].nunique()}")
        trailing_crops = df_yield["Crop"].dropna().str.endswith(" ").sum()
        print(f"Rows with trailing spaces in 'Crop': {int(trailing_crops)}")
    if "Season" in df_yield.columns:
        print(f"Unique seasons (raw): {sorted(df_yield['Season'].dropna().unique().tolist())}")
        trailing_seasons = df_yield["Season"].dropna().str.endswith(" ").sum()
        print(f"Rows with trailing spaces in 'Season': {int(trailing_seasons)}")
    if "State" in df_yield.columns:
        print(f"Unique states: {df_yield['State'].nunique()}")
    for col in ["Area", "Production", "Yield"]:
        if col in df_yield.columns:
            zeros = int((df_yield[col] == 0).sum())
            neg = int((df_yield[col] < 0).sum())
            print(f"Column '{col}': {zeros} zero values, {neg} negative values")

    print("\n" + "=" * 80)
    print("Verification complete: Both CSV files loaded successfully.")
    print("=" * 80)


if __name__ == "__main__":
    main()
