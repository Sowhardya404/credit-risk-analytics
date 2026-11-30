# Credit Risk Analytics & Default Prediction System

End-to-end machine learning pipeline for loan default prediction, risk segmentation, 
and expected loss estimation — with an interactive Power BI dashboard for business stakeholders.

---

## Project Overview

This project builds a production-style credit risk system that:

- Predicts whether a borrower will default on a loan using supervised ML
- Segments borrowers into **Low / Medium / High Risk** tiers based on predicted probability
- Calculates **Expected Loss in USD** per borrower (Basel III EL = PD × LGD × EAD framework)
- Explains model predictions using **SHAP values** (industry standard for regulated environments)
- Exports scored data to **Power BI** for executive-level visual reporting

The system is designed to mirror real-world credit underwriting workflows — with explicit 
handling of data leakage, class imbalance, and business-interpretable outputs.

---

## Tech Stack

| Layer | Tools |
|---|---|
| Language | Python 3 |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn (Logistic Regression, Random Forest), XGBoost |
| Model Explainability | SHAP |
| Visualisation (Python) | Matplotlib, Seaborn |
| Business Dashboard | Microsoft Power BI |
| Notebook Environment | Jupyter Notebook |
| Data Format | CSV (Loan_Default.csv) |

---

## Dataset

**Source:** [Loan Default Dataset — Kaggle](https://www.kaggle.com/datasets/yasserh/loan-default-dataset)  
The repository includes `data/Loan_Default.csv`: 148,670 loan applications, 34 columns, and a 24.6% default rate.

---

## How to Run

### 1. Python Notebook (ML Pipeline)

**Requirements:** Python 3.10+ and pip, or use Google Colab.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

**Steps:**

1. From the repository root, start Jupyter in the notebook directory:

   ```bash
   cd notebooks
   jupyter notebook Credit_Risk_Analytics_System.ipynb
   ```

2. Run all cells from top to bottom. The notebook reads `../data/Loan_Default.csv` and writes:
   - `../final_outcome/credit_risk_scores.csv` — scores for the held-out test set
   - `../final_outcome/risk_tier_summary.csv` — summary statistics by risk tier

### 2. Power BI Dashboard

1. Open `dashboard/loan Default Prediction.pbix` in Power BI Desktop
2. Go to **Transform Data → Data Source Settings**
3. Update the file path to point to your local `credit_risk_scores.csv` and `risk_tier_summary.csv`
4. Click **Refresh** — all KPI cards and charts will update automatically

---

## Methodology

### Data Pipeline

- **Split first:** After dropping duplicate rows and the identifier, data is stratified into train and test sets before imputation, outlier filtering, and encoding
- **Missing values:** Train-derived median/mode values are applied to both splits
- **Outlier removal:** IQR cutoffs are learned from and applied only to training data; the held-out test set is not filtered
- **Encoding:** One-hot encoding is fitted only on training data and applied to both splits
- **Data leakage prevention:** Post-approval pricing and loan-structure fields are excluded before modeling

### Models Trained

| Model | Notes |
|---|---|
| Logistic Regression | Interpretable baseline; `class_weight='balanced'` |
| Random Forest | Captures non-linear interactions; depth-constrained to prevent overfitting |
| XGBoost | Gradient boosting; `scale_pos_weight` for class imbalance; early stopping |

- **Train/test split:** 80/20, stratified
- **Scaling:** `StandardScaler` fit on train only (no leakage)
- **Early stopping:** XGBoost uses a validation split taken from the training data; the test set is reserved for final evaluation
- **Validation:** 5-fold stratified cross-validation; scaling is refit per fold, while imputation, outlier filtering, and encoding are prepared on the full training split before cross-validation. Treat CV scores as potentially optimistic; the held-out test metrics are the final evaluation.

### Risk Segmentation

| Tier | Default Probability | Recommended Action |
|---|---|---|
| Low Risk | < 30% | Approve; offer competitive rates |
| Medium Risk | 30% to < 65% | Approve with standard terms |
| High Risk | >= 65% | Decline or require additional collateral |

### Expected Loss

$$EL = PD \times LGD \times EAD$$

> *Simplification: LGD = 100%, EAD = original loan amount. This is a conservative upper-bound estimate. 
> A production model would use historical recovery rates (typically 30–60% for secured mortgages).*

---

## Results

| Metric | Logistic Regression | Random Forest | XGBoost |
|---|---|---|---|
| Accuracy | 82.0% | 86.3% | 86.9% |
| ROC-AUC | 0.8088 | 0.8511 | **0.8740** |
| CV AUC (5-fold) | 0.8142 ± 0.0046 | 0.8503 ± 0.0021 | **0.8695 ± 0.0030** |

Metrics are measured on the 29,734-row held-out test set. The notebook also plots probability-calibration curves but does not calibrate the model probabilities.

**Top Random Forest feature importances:** Credit Type (EQUI), LTV, Property Value, DTI, Income.

**Business impact:**

- Proactive identification of high-risk borrowers before loan approval
- Expected Loss estimates demonstrate a simplified PD × LGD × EAD calculation
- Risk tier dashboard allows credit officers to prioritise reviews efficiently
- SHAP plots help inspect model behavior; explanations are not causal or, by themselves, regulatory approval

---

## Power BI Dashboard

The `.pbix` dashboard contains a single Executive Summary page with:

- **KPI cards** for portfolio metrics
- **Charts:** default rate and borrower counts by risk tier, plus average loan amount by tier
- **Slicer:** Filter by risk level interactively

---

## Author

**Sowhardya Biswas**  

Email:sowhardya.biswas2003@gmail.com

---

## License

This project is for educational and portfolio purposes only.

