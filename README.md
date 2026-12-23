# Credit Risk Analytics

A reproducible credit-risk analytics project using Python to turn a large loan dataset into clear portfolio findings, transparent risk-rule comparisons, fairness checks, and decision scenarios.

> **Portfolio project:** demonstrates data cleaning decisions, exploratory analysis, validation design, metric reporting, reusable Python code, tests, and Power BI ready outputs. The rule comparisons are educational and are not a production lending model.

## Project highlights

- Analyzed **148,670 loan records** with **34 fields** from a 2019 dataset.
- Documented data quality, missingness, unusual values, and potential leakage before drawing conclusions.
- Created a clearly defined analysis population of **124,545 records** and recorded why it differs from the source population.
- Compared predeclared credit-score, debt-to-income, and loan-to-value rules on separate train, validation, and test partitions.
- Evaluated the selected **LTV > 80** rule once on the held-out test partition: **ROC-AUC 0.5707** and **PR-AUC 0.1890**.
- Compared rule outcomes across gender, age, and region; reported group differences without claiming the rule is fair.
- Built approval and loss scenarios across multiple LTV cut-offs and assumed loss-given-default rates.
- Added reusable analysis functions and automated checks for the split, feature exclusions, rules, and loss calculations.

## What the analysis found

Within the selected analysis population:

| Segment | Observed default rate |
|---|---:|
| Type 2 loans | 28.28% |
| Type 1 loans | 14.39% |
| Lowest income fifth | 26.69% |
| Highest income fifth | 11.74% |

The LTV rule (`LTV > 80`) ranked defaults better than the other simple rules tested, but its test ROC-AUC of **0.5707** indicates modest separation. It is a binary indicator—not an estimated probability, optimized policy, or recommendation to approve or decline a loan.

## Method at a glance

1. Profile the source data and record quality and leakage concerns.
2. Apply the documented population filter: exclude `credit_type=EQUI` and records missing property value or DTI.
3. Create a fixed-seed, stratified **60/20/20** train/validation/test split.
4. Compare predeclared rules using validation data; evaluate the selected rule once on the test data.
5. Review group-level outcomes and illustrative approval/loss scenarios.
6. Export analysis results and document assumptions and limitations.

The population filter was chosen after reviewing outcome associations. Therefore, the findings describe this selected population and should not be generalized to all applicants without further study.

## Repository guide

| Path | Contents |
|---|---|
| `data/Loan_Default.csv` | Source dataset used by the analysis |
| `notebooks/Credit_Risk_Analytics_System.ipynb` | Original exploratory notebook |
| `src/analysis.py` | Reusable split, rule, feature-selection, and scenario helpers |
| `tests/` | Automated checks for the reusable helpers |
| `reports/` | Data-quality, leakage, descriptive, fairness, and scenario reports |
| `reports/powerbi/` | Documented Power BI-ready exports for the analysis-only workflow |
| `final_outcome/` | Existing outputs from the original notebook |
| `dashboard/` | Saved Power BI dashboard file |

The phase reports and their documented analysis-only workflow are the source for the headline rule findings. The notebook and `final_outcome/` are preserved as prior project work.

## Run locally

From the repository root, create a virtual environment, install dependencies, and run the checks:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest
```

## Important context

- The planned scikit-learn model comparison could not run because Windows Application Control blocked a compiled scikit-learn extension. The project therefore reports transparent rule comparisons and does **not** claim fitted-model results.
- The data is from 2019; performance on newer loans is unknown.
- Some category definitions, income units, currency, and recovery outcomes are undocumented.
- Loss scenarios use assumed LGD and a group-level default-rate proxy; they are not calibrated per-loan expected losses or profitability estimates.
- Fairness results are descriptive comparisons, not a fairness certification.
- These retrospective results are not intended for real lending decisions.
