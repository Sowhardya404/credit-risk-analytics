# Decisions log

No data-cleaning or modelling decisions have been made yet. Record each decision here with its reason as the relevant phase is completed.

## Phase 2 — Data understanding

- Read `data/Loan_Default.csv` without modifying or moving it.
- Kept all rows; no deduplication, imputation, recoding, or outlier removal was performed. Reason: this phase is descriptive, and no changes should be made before the leakage audit and explicit cleaning phase.
- Recorded code values as observed rather than guessing undocumented category meanings.
- Marked application-time availability as `not sure` where it could not be determined from the dataset alone. Descriptive labels and tentative availability are in `reports/data_dictionary.csv`.
- Treated IQR/range flags and zero values as review signals, not automatic errors, because authoritative limits and units are not documented.

## Phase 3 — Leakage audit

- Computed default rates for observed categorical values and missing/present groups for every column; numeric descriptive quantile bins are included separately.
- No rows or columns were removed. Reason: the audit is evidence for a later, explicit decision; outcome-associated patterns do not by themselves establish leakage or justify deletion.
- Flagged `credit_type=EQUI`, outcome-linked missingness, and pricing/charge fields for review. No final leakage classification is asserted solely from this dataset.

## Phase 4 — Cleaning

- Main population: retain `credit_type != EQUI`, non-missing `property_value`, and non-missing `dtir1`. Reason: this was the agreed main-population choice following the Phase 3 outcome-association audit. This outcome-informed restriction changes the target population and limits generalizability.
- Saved the filtered analysis copy to `data/processed/loans_main_population.csv`; raw source remains unchanged.
- Did not remove extreme values. IQR counts are flags for later review only because no authoritative bounds/units are available.
- Excluded from modelling as specified: ID, year, Status, credit_type, rate_of_interest, Interest_rate_spread, Upfront_charges, submission_of_application. Other fields unavailable at application will also be excluded; uncertain fields require review.
- Re-ran category and missing/present default-rate audits on filtered population; results are in the `*_filtered.csv` reports.

## Phase 5 — Descriptive analysis

- Used the Phase 4 main population; no additional row removal or imputation.
- Used five quantile bins for numeric segment summaries, calculated from predictor values only, and Wilson 95% intervals for observed default proportions.
- Reported loan amount totals in recorded units because currency is undocumented.
- Kept categories such as loan purpose as supplied; did not infer meanings for p1-p4.
- Described differences as associations, not causes; noted small groups and outcome-informed population selection as limitations.

## Phase 6 — Modelling attempt (blocked)

- Modelling did not run: importing scikit-learn fails because Windows Application Control blocks a compiled scikit-learn extension DLL (`_datasets_pair`). Reinstalling scikit-learn in the project venv succeeded at the package-manager level but the import remains blocked.
- No model, split, metric, calibration result, or permutation importance is reported. No fallback or substitute model was used.
- Next action: resolve the local Application Control restriction or use a permitted Python environment with a working scikit-learn build, then rerun Phase 6 from the planned fixed-seed stratified pipeline.

## Phase 6 — Analysis-only fallback

- Because scikit-learn imports remain blocked by Windows Application Control, used a fixed-seed manual stratified 60/20/20 split and transparent rule comparators instead of fitted models. This is a documented deviation and does not fulfill the original model-comparison requirement.
- Used predeclared illustrative rules: Credit_Score < 700, dtir1 > 40, LTV > 80, and their OR combination; no threshold was tuned toward a target score.
- Selected the demonstration rule on validation ROC-AUC, with PR-AUC tie-break; reported test metrics once for that selected rule.
- Corrected PR-AUC implementation to aggregate tied scores by threshold before finalizing the report. Metrics in `phase6_analysis_only.md` and `phase6_fallback_validation.csv` reflect the corrected calculation.
- Did not claim calibrated probabilities, model explanations, logistic regression, or boosting. Rule flags are not expected-loss probabilities.

## Phase 7 — Fairness check (analysis-only fallback)

- Compared test-set approval proxy, observed default rate, false-positive rate, and false-negative rate by Gender, age, and Region for the validation-selected LTV rule.
- Did not use sensitive groups in the rule. Calibration is not assessed because the rule produces binary flags rather than probabilities.
- Reported group gaps descriptively without declaring the rule fair; noted small-group and selected-population limitations.

## Phase 8 — Approval/loss fallback

- Compared approve-all reference with predeclared LTV cut-offs 60, 70, 80, and 90 using validation only; no business-optimal cutoff chosen because no profit/cost objective is supplied.
- LGD values 20%, 40%, 60%, and 100% are assumptions. Loan amount is a recorded-unit stand-in for exposure; currency is unknown.
- Because no per-loan PD model exists, used the observed validation default rate among approved loans as an explicitly labelled group-level empirical PD proxy. Loss totals are therefore illustrative, not calibrated expected loss or profit.
- Defined a good borrower as Status=0 for the descriptive rejected-good count.

## Phase 9 — Power BI exports (fallback)

- Exported one row per test loan with source ID-derived row key, segment fields, recorded loan amount, actual Status, LTV rule flag, and rule label.
- Left `predicted_probability` blank because no probability model was fitted; did not encode flags as probabilities or fake low/medium/high model tiers.
- Exported validation-only policy × LGD scenarios to Power BI folder. Included caveats that empirical group PD and loss are proxies/assumptions, not calibrated per-loan predictions.
- Added README documenting fields and limitations. No dashboard was created.

## Phase 10 — Finish

- Moved reusable split, feature exclusion, rule scoring, and loss-proxy calculations into `src/analysis.py`.
- Added five pytest checks for excluded features, deterministic stratification properties, score bounds, and loss calculations.
- Updated requirements to the packages used by the analysis-only project; removed scikit-learn because it is not used by the fallback and its binary was blocked in this environment.
- Updated README and manager summary with code-generated findings and explicit fallback, selection, unit, fairness, and loss limitations.
- Verified a fresh temporary virtual environment could install `requirements.txt` and pass all five tests. No model-based scikit-learn workflow was verified.
