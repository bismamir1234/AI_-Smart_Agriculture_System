# 🌱 AI Smart Agriculture Prediction System

A Python-based Machine Learning project developed by **3rd-semester BS Artificial Intelligence** students for a **university exhibition**. It combines two real agricultural datasets with transparent, leakage-free Machine Learning pipelines and an interactive **Streamlit** web application.

> **⚠️ Important Disclaimer:** This system is an **educational prototype** built for academic demonstration. All predictions are **experimental Machine Learning estimates** whose reliability depends on historical dataset quality, coverage, and measurement units. It does **not** provide guaranteed agricultural advice—always consult qualified local agronomists before making real-world farming decisions.

---

## 📌 Project Overview

| Module | Task | Dataset | Target | Algorithms Compared |
| :--- | :--- | :--- | :--- | :--- |
| **Crop Recommendation** | Multi-class Classification | `datasets/crop_recommendation.csv` (2,200 rows × 8 cols) | `label` (22 balanced crops) | Decision Tree, KNN, Random Forest, SVM |
| **Crop Yield Prediction** | Regression | `datasets/crop_yield.csv` (19,689 rows × 10 cols) | `Yield` (reported units/ha) | Linear Regression, Decision Tree, Random Forest, Gradient Boosting |

---

## 🏗️ Project Architecture

```mermaid
flowchart TD
    D1["datasets/crop_recommendation.csv"] --> EDA1["notebooks/classification_eda.ipynb"]
    D2["datasets/crop_yield.csv"] --> EDA2["notebooks/regression_eda.ipynb"]
    EDA1 --> PLOT["assets/*.png (7 EDA Charts)"]
    EDA2 --> PLOT
    D1 --> TR1["src/classification.py<br/>(Stratified 80/20 + Pipelines)"]
    D2 --> TR2["src/regression.py<br/>(Chronological Split + Pipelines)"]
    TR1 --> M1["models/crop_classifier.pkl<br/>+ classification_metrics.json"]
    TR2 --> M2["models/yield_regressor.pkl<br/>+ regression_metrics.json"]
    M1 --> INF["src/predict.py<br/>(Read-Only Joblib + Validation)"]
    M2 --> INF
    M1 --> EVAL["src/model_evaluation.py<br/>(Real Metrics Comparison)"]
    M2 --> EVAL
    INF --> APP["app.py (Streamlit Web App — 5 Pages)"]
    EVAL --> APP
    PLOT --> APP
```

### Core Design Principles
- **No Data Leakage:**
  - All imputers, scalers, and `OneHotEncoder` steps live inside `sklearn.pipeline.Pipeline` / `ColumnTransformer` objects fit **exclusively on training data**.
  - Regression **excludes `Production`** because harvest output directly determines `Yield` and is unknown before harvest.
  - Regression defaults to a **chronological split** (`1997–2015` train vs `2016–2019` test; partial year `2020` held out) to prevent future-to-past leakage.
- **Unit Compatibility Checks:**
  - **`Coconut` (172 rows)** is excluded from the combined regressor because Indian agricultural records report Coconut in **nuts/ha** rather than **tonnes/ha**.
  - Fiber crops (**`Cotton(lint)`**, **`Jute`**, **`Mesta`**) are flagged in logs and the UI because they are commonly reported in **bales (170–180 kg)** in official DES statistics.
- **Zero Hardcoded Results:**
  - `app.py` never retrains models and never fabricates predictions or accuracy scores. It loads only saved `.pkl` models via `joblib` and saved JSON metrics via `src/model_evaluation.py`.

---

## 📁 Folder Structure

```text
Smart_Agriculture_AI/
├── .streamlit/
│   └── config.toml                 # Green & white Streamlit theme
├── .vscode/
│   └── settings.json               # VS Code interpreter & Jupyter config
├── assets/                         # Saved EDA & evaluation PNG charts
│   ├── classification_correlation_heatmap.png
│   ├── classification_feature_distributions.png
│   ├── classification_label_distribution.png
│   ├── regression_relationships_heatmap.png
│   ├── regression_temporal_split.png
│   ├── regression_yield_by_season_and_crops.png
│   └── regression_yield_distributions.png
├── datasets/
│   ├── crop_recommendation.csv     # 2,200 rows × 8 cols (real Kaggle dataset)
│   └── crop_yield.csv              # 19,689 rows × 10 cols (1997–2020 historical)
├── models/                         # Saved .pkl models & real *_metrics.json (created after training)
├── notebooks/
│   ├── classification_eda.ipynb    # Step 3A: EDA & preprocessing pipeline
│   ├── classification.ipynb        # Step 4A: 4-classifier training & comparison
│   ├── regression_eda.ipynb        # Step 3B: EDA, unit check & chronological split
│   └── regression.ipynb            # Step 4B: 4-regressor training & comparison
├── src/
│   ├── load_datasets.py            # Dataset verification & inspection script
│   ├── generate_eda_artifacts.py   # Reproduces all 7 EDA charts in assets/
│   ├── classification.py           # Trains 4 classifiers & exports crop_classifier.pkl
│   ├── regression.py               # Trains 4 regressors & exports yield_regressor.pkl
│   ├── model_evaluation.py         # Reusable real-metrics loader & comparison module
│   ├── predict.py                  # Read-only Joblib inference & input validation
│   └── test_predictions.py         # Independent validation & live-model test suite
├── app.py                          # 5-page Streamlit web application
├── EXHIBITION_PRESENTATION.md      # Short slide-by-slide university exhibition deck
├── requirements.txt                # Required Python packages
└── README.md                       # Project documentation (this file)
```

---

## 📊 Dataset Details

### 1. Crop Recommendation (`datasets/crop_recommendation.csv`)
- **Shape:** `2,200 rows × 8 columns` | **Missing:** `0` | **Duplicates:** `0`
- **Features:** `N`, `P`, `K` (`int64`), `temperature`, `humidity`, `ph`, `rainfall` (`float64`)
- **Target:** `label` (`22` unique crops, balanced at **100 rows each**)
- **Source:** Authentic *Crop Recommendation Dataset* (Atharva Ingle / Kaggle, via public GitHub mirror)

### 2. Crop Yield Prediction (`datasets/crop_yield.csv`)
- **Shape:** `19,689 rows × 10 columns` | **Missing:** `0` | **Duplicates:** `0`
- **Actual Columns:** `Crop`, `Crop_Year`, `Season`, `State`, `Area`, `Production`, `Annual_Rainfall`, `Fertilizer`, `Pesticide`, `Yield`
- **Important Note:** This dataset does **not** contain a `Temperature` column. Trailing spaces in `Season` (`19,689` rows) and `Crop` (`172` rows) are automatically stripped during loading/preprocessing.
- **Engineered Pre-Harvest Ratios:** `Fertilizer_per_ha = Fertilizer / Area` and `Pesticide_per_ha = Pesticide / Area`
- **Source:** Historical *Agricultural Crop Yield in Indian States (1997–2020)* (Kaggle / Govt. of India DES mirror)

---

## ⚙️ Setup & Execution Commands

### 1. Open Project in VS Code
Open the **`Smart_Agriculture_AI`** folder directly in VS Code (**File → Open Folder...**). `.vscode/settings.json` automatically configures `.venv\Scripts\python.exe`.

### 2. Create & Activate Virtual Environment
On Windows, **Python 3.12** is recommended for reliable prebuilt ML wheels:

```powershell
# Create virtual environment (if .venv does not already exist)
py -3.12 -m venv .venv

# Activate (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Alternative: Windows Command Prompt (cmd)
.venv\Scripts\activate.bat
```
*(If PowerShell blocks activation scripts, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once.)*

### 3. Install Dependencies
> **Low Disk Space Tip (Windows):** If drive `C:` is full, check `pip cache` (`py -3.12 -m pip cache purge` frees temporary download cache) or move the project folder to a drive with more free space (e.g., `D:`) and recreate `.venv`.

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify Datasets & Regenerate EDA Charts
```powershell
python src/load_datasets.py
python src/generate_eda_artifacts.py
```

### 5. Train Both ML Modules & Save Real Models + Metrics
```powershell
# Classification -> models/crop_classifier.pkl + models/classification_metrics.json
python src/classification.py

# Regression -> models/yield_regressor.pkl + models/regression_metrics.json
python src/regression.py

# Optional: compare against random 80/20 split (classroom demo only)
python src/regression.py --split-mode random
```

### 6. Evaluate Models & Run Independent Inference Tests
```powershell
python src/model_evaluation.py
python src/test_predictions.py
```

### 7. Launch the Streamlit Web Application
```powershell
streamlit run app.py
```

The app includes **5 pages**:
1. **Home Dashboard** — Project overview, live dataset KPIs, navigation cards, and experimental disclaimer.
2. **Crop Recommendation** — Interactive form for soil NPK & climate inputs + predicted crop & Top-5 confidence chart.
3. **Crop Yield Prediction** — Pre-harvest crop/region/input form + yield/ha estimate, implied total output, and historical crop comparison.
4. **Model Performance** — Real saved metrics tables, comparison bar charts, confusion matrices, and actual-vs-predicted plots.
5. **Data Visualization** — Interactive tabs for crop distribution, soil nutrients (NPK + pH), rainfall analysis, and yield trends over time.

---

## 📈 Actual Model Evaluation Results

### Classification (`datasets/crop_recommendation.csv` — Stratified 80/20: 1,760 train / 440 test)
| Model | Accuracy | Precision (Macro) | Recall (Macro) | F1-Score (Macro) |
| :--- | ---: | ---: | ---: | ---: |
| **Random Forest** *(Selected)* | **0.9955** | **0.9957** | **0.9955** | **0.9955** |
| SVM (`CalibratedClassifierCV`) | 0.9841 | 0.9856 | 0.9841 | 0.9840 |
| Decision Tree | 0.9795 | 0.9806 | 0.9795 | 0.9794 |
| KNN (`n_neighbors=5`) | 0.9795 | 0.9804 | 0.9795 | 0.9793 |

*Saved as `models/crop_classifier.pkl` (~1.0 MB, joblib `compress=3`).*

### Regression (`datasets/crop_yield.csv` — Chronological: 1997–2015 train `15,265` / 2016–2019 test `4,215`)
| Model | MAE | MSE | RMSE | R² Score |
| :--- | ---: | ---: | ---: | ---: |
| **Random Forest Regressor** *(Selected)* | **1.4533** | **88.2593** | **9.3946** | **0.5290** |
| Linear Regression | 3.2007 | 89.5434 | 9.4627 | 0.5222 |
| Gradient Boosting Regressor | 2.2225 | 102.0665 | 10.1028 | 0.4553 |
| Decision Tree Regressor | 1.5258 | 113.9714 | 10.6757 | 0.3918 |

*Target unit: reported yield per hectare (tonnes/ha for most crops; `Coconut` nuts/ha excluded; review `Cotton(lint)`/`Jute`/`Mesta` bales). Saved as `models/yield_regressor.pkl` (~69.5 MB, joblib `compress=3`).*

---

## ✅ Current Verification Status

| Component | Status | Notes |
| :--- | :--- | :--- |
| Folder structure, `.venv`, VS Code & Streamlit config | Verified | All packages installed in `.venv` (`pandas 3.1.2`, `scikit-learn 1.10.0`, `streamlit 1.69.0`, `joblib 1.6.0`, `jupyter 1.1.1`) |
| Datasets (`crop_recommendation.csv`, `crop_yield.csv`) | Verified | Authentic CSVs inspected via `src/load_datasets.py` |
| EDA & diagnostic plots (`assets/*.png`) | Verified | All **11** PNG charts generated |
| Python scripts (`.py`) & Notebooks (`.ipynb`) | Verified | All 8 `.py` files and 4 `.ipynb` notebooks pass syntax & JSON checks |
| Trained models (`models/*.pkl`) & real `*_metrics.json` | Verified | Zero warnings, compressed with `joblib` (`compress=3`) |
| Live inference & validation suite (`src/test_predictions.py`) | Verified | **6/6 PASS** (feature order, validation, leakage guard, unit block, both live `.pkl` models) |
| All 5 Streamlit pages & forms (`AppTest`) | Verified | **PASS** — zero exceptions, zero errors, zero deprecation warnings |

---

## 🎤 Exhibition Presentation
See [EXHIBITION_PRESENTATION.md](EXHIBITION_PRESENTATION.md) for a concise, slide-by-slide presentation guide covering the problem statement, objectives, datasets, classification, regression, algorithms, evaluation metrics, real-world applications, and limitations.
