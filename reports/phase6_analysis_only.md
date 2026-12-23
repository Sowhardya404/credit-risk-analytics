# Phase 6 — Analysis-only fallback (no fitted model)

Scikit-learn remains unavailable because Windows Application Control blocks a compiled extension. This fallback does not satisfy the planned logistic-regression / boosting comparison.

- Population: 124,545 rows. Fixed seed: 42. Manual stratified split counts: train 74,726, validation 24,908, test 24,911.
- Defaults: train 16.32%, validation 16.32%, test 16.33%.
- Gender, age, and Region are not used. Cut-offs were declared in advance for demonstration and are not bank policy.

## Rule definitions

- Credit score rule flags when `Credit_Score < 700`.
- DTI rule flags when `dtir1 > 40`.
- LTV rule flags when `LTV > 80`.
- Combined rule flags when any of the three rules does.
- Baseline assigns the training default rate to every row.

## Validation comparison

| Rule | ROC-AUC | PR-AUC | Brier |
|---|---:|---:|---:|
| LTV > 80 rule | 0.5653 | 0.1865 | 0.3669 |
| DTI > 40 rule | 0.5524 | 0.1804 | 0.4306 |
| Any of three rules | 0.5376 | 0.1743 | 0.6878 |
| Predict training average | 0.5000 | 0.1632 | 0.1366 |
| Credit score < 700 rule | 0.4943 | 0.1617 | 0.5016 |

Selected `LTV > 80 rule` by validation ROC-AUC, with PR-AUC tie-break. Full values: `phase6_fallback_validation.csv`.

## One-time test result of selected rule

- ROC-AUC: 0.5707; PR-AUC: 0.1890; Brier: 0.3649.
- Confusion counts at the rule threshold: TP 1,932, FP 6,954, TN 13,890, FN 2,135. A flag is not a literal approval decision.

Metrics are for simple rules only. Binary rules are not probability models, so no calibration curve/claim; no permutation importance/model explanation. The main population is outcome-informed and selected; illustrative thresholds are not lending recommendations.
