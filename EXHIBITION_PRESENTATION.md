# 🎤 AI Smart Agriculture Prediction System
## University Exhibition Presentation Guide (5–7 Minutes)

> **Speaker Note:** Keep each slide to ~30–40 seconds during the exhibition walkthrough. Always emphasize that outputs are **experimental ML estimates** based on historical datasets, not guaranteed agricultural advice.

---

### Slide 1 — Title Slide
- **Title:** AI Smart Agriculture Prediction System
- **Subtitle:** Machine Learning for Crop Recommendation & Yield Estimation
- **Presented By:** 3rd-Semester BS Artificial Intelligence Team
- **Tech Stack:** Python • Pandas • NumPy • Matplotlib • Scikit-learn • Joblib • Streamlit

---

### Slide 2 — Problem Statement
- Farmers often select crops and estimate expected harvests using guesswork or outdated rules of thumb.
- Wrong crop selection leads to wasted fertilizer, water stress, soil degradation, and lower income.
- **Core Challenge:** How can we turn real soil, climate, and historical agricultural records into an easy-to-use, transparent decision-support prototype?

---

### Slide 3 — Objectives
1. Analyze two **authentic** agricultural datasets with clean Exploratory Data Analysis (EDA).
2. Build a **Classification** pipeline to recommend suitable crops from soil and weather inputs.
3. Build a **Regression** pipeline to estimate crop yield per hectare using pre-harvest features only.
4. Compare multiple ML algorithms honestly using proper evaluation metrics and **leakage-free validation**.
5. Present the results through a modern, beginner-friendly **Streamlit** web application for farmers and visitors.

---

### Slide 4 — Real Datasets & Data Quality
| Dataset | Rows × Columns | Missing / Duplicates | Key Notes |
| :--- | :--- | :--- | :--- |
| **Crop Recommendation** (`crop_recommendation.csv`) | `2,200 × 8` | `0` / `0` | 22 balanced crops (**100 rows each**); features: `N`, `P`, `K`, `temperature`, `humidity`, `ph`, `rainfall` |
| **Crop Yield** (`crop_yield.csv`) | `19,689 × 10` | `0` / `0` | Historical `1997–2020` Indian states data; no `Temperature` column; trimmed trailing spaces in `Season` & `Crop` |

**Key Real-World Catch:** `Coconut` (`172` rows) is recorded in **nuts/ha** instead of **tonnes/ha**, so we separated it to prevent severely distorted regression errors! Fiber crops (`Cotton(lint)`, `Jute`, `Mesta`) are also flagged for bale-unit review.

---

### Slide 5 — System Architecture & Preventing Data Leakage
- **Preprocessing inside `sklearn` Pipelines:** Imputers, scalers, and `OneHotEncoder` are fit **only on training data**.
- **No Target Leakage:** `Production` is strictly **excluded** from yield prediction inputs (farmers don't know harvest production before harvest!).
- **No Future-to-Past Leakage:** Historical yield data uses a **chronological split**:
  - Train: `1997–2015` (`15,265` rows)
  - Test: `2016–2019` (`4,215` rows)
  - Partial year `2020` (`37` Uttarakhand-only rows) held out separately.
- **Deployment Separation:** Models are saved once with `joblib` and loaded **read-only** in `app.py` via `src/predict.py`.

---

### Slide 6 — Classification Module (Crop Recommendation)
- **Goal:** Predict the best crop (`label`, 22 classes) from 7 soil & weather readings.
- **Split:** Stratified 80/20 split (`1,760` train / `440` test — `80` train & `20` test per crop).
- **Algorithms Compared:**
  1. **Decision Tree** — easy-to-read `if/else` threshold rules (mirrors agronomist rules).
  2. **K-Nearest Neighbors (KNN)** — classifies using the 5 most similar scaled soil/climate samples (`StandardScaler`).
  3. **Random Forest** — ensemble of 200 trees reducing overfitting on non-linear patterns.
  4. **Support Vector Machine (SVM)** — RBF-kernel maximum-margin classifier (`StandardScaler`).
- **Winner Selection:** Highest actual test **Accuracy** (tie-break: **Macro F1-Score**), saved to `models/crop_classifier.pkl`.

---

### Slide 7 — Regression Module (Crop Yield Prediction)
- **Goal:** Estimate reported crop `Yield` per hectare using pre-harvest features (`Crop`, `Season`, `State`, `Crop_Year`, `Area`, `Annual_Rainfall`, `Fertilizer`, `Pesticide` + engineered `Fertilizer_per_ha` and `Pesticide_per_ha`).
- **Algorithms Compared:**
  1. **Linear Regression** — simple, interpretable baseline.
  2. **Decision Tree Regressor** — captures non-linear crop/region splits.
  3. **Random Forest Regressor** — averages 200 trees to reduce variance.
  4. **Gradient Boosting Regressor** — builds sequential trees that correct previous errors.
- **Winner Selection:** Lowest actual test **RMSE** (tie-break: highest **R² Score**, lowest **MAE**), saved to `models/yield_regressor.pkl`.

---

### Slide 8 — Evaluation Metrics (Explained Simply)
- **Classification:**
  - **Accuracy:** % of crops predicted correctly overall.
  - **Precision & Recall (Macro):** Average correctness and coverage across all 22 crops equally.
  - **F1-Score (Macro):** Balanced harmonic mean of precision and recall.
  - **Confusion Matrix:** Shows exactly which crops the model confuses with one another.
- **Regression:**
  - **MAE:** Average absolute error in the same unit as yield.
  - **MSE:** Average squared error (penalizes big misses strongly).
  - **RMSE:** Square root of MSE — back in yield units, penalizing large errors.
  - **R² Score:** Share of yield variation explained compared to predicting the average.

*(Note for presenter: Show live generated numbers from the **Model Performance** tab in Streamlit after executing `src/classification.py` and `src/regression.py`—never quote estimated/placeholder numbers.)*

---

### Slide 9 — Live Streamlit Web Demo (5 Pages)
1. **Home Dashboard** — Project overview, dataset KPIs, and quick navigation.
2. **Crop Recommendation** — Live soil/weather input form → predicted crop + Top-5 confidence chart.
3. **Crop Yield Prediction** — Pre-harvest input form → estimated yield/ha & total output vs historical crop median.
4. **Model Performance** — Real saved metrics tables, comparison bar charts, confusion matrices, and actual-vs-predicted plots.
5. **Data Visualization** — Interactive crop balance, NPK nutrient profiles, rainfall analysis, and yield trends over time.

---

### Slide 10 — Real-World Applications
- Supporting agricultural extension officers and students during exploratory crop planning.
- Demonstrating soil-nutrient and rainfall sensitivity interactively for farmer education.
- Rapid prototyping of regional yield forecasting dashboards using public government statistics.
- Teaching core BS AI concepts: EDA, unit validation, leakage prevention, Pipelines, and model deployment.

---

### Slide 11 — Limitations & Responsible Use
- **Experimental Estimates Only:** This system does **not** provide guaranteed agricultural advice.
- **Dataset Scope:** Predictions reflect patterns in historical records (e.g., `crop_yield.csv` lacks temperature, soil type, irrigation method, seed variety, and pest outbreak data).
- **Reporting Unit Differences:** `Coconut` is excluded (nuts/ha), and fiber crops (`Cotton(lint)`, `Jute`, `Mesta`) require bale-unit awareness.
- **Regional Generalization:** A model trained on historical Indian state aggregates may not generalize directly to other countries, climates, or extreme weather events.
- **Always Verify Locally:** Real farming decisions should be validated with soil lab tests and local agricultural experts.

---

### Slide 12 — Future Work & Q&A
- Add live weather API integration and GPS soil-moisture IoT sensor feeds.
- Integrate local Pakistani agricultural datasets (e.g., Punjab/Sindh district crop statistics).
- Train dedicated models for unit-distinct crops (e.g., Coconut in nuts/ha, fiber crops in bales/ha).
- Add explainable AI (feature importance / SHAP) and multilingual farmer-friendly UI (Urdu / English).
- **Thank you! Any questions?**
