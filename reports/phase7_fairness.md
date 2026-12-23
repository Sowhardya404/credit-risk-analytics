# Phase 7 — Fairness check of the analysis-only rule

This is a descriptive group comparison for the validation-selected `LTV > 80` flag rule on the held-out test partition. It is not a fitted-model fairness evaluation. Flagged means the simple rule marked higher risk; “approval” here is the complement and is only a scenario proxy. The rule does not use Gender, age, or Region.

Overall test partition: **24,911** rows; rule-approval proxy **64.33%**; observed default rate **16.33%**.

## Gender

| Group | Rows | Defaults | Observed default rate | Rule approval rate | FPR | FNR |
|---|---:|---:|---:|---:|---:|---:|
| Female | 4,770 | 796 | 16.69% | 66.04% | 31.61% | 54.27% |
| Joint | 7,005 | 827 | 11.81% | 64.83% | 33.46% | 52.00% |
| Male | 6,983 | 1,266 | 18.13% | 60.10% | 37.64% | 49.92% |
| Sex Not Available | 6,153 | 1,178 | 19.15% | 67.24% | 29.73% | 54.41% |

Across listed groups, approval-rate range: **60.10%–67.24%**; FPR range **29.73%–37.64%**; FNR range **49.92%–54.41%**. These are descriptive gaps, not a fairness verdict.

## age

| Group | Rows | Defaults | Observed default rate | Rule approval rate | FPR | FNR |
|---|---:|---:|---:|---:|---:|---:|
| 25-34 | 3,205 | 421 | 13.14% | 41.22% | 57.58% | 33.25% |
| 35-44 | 5,483 | 786 | 14.34% | 57.14% | 40.62% | 43.77% |
| 45-54 | 5,905 | 964 | 16.33% | 67.43% | 29.67% | 52.59% |
| 55-64 | 5,559 | 1,000 | 17.99% | 73.50% | 23.80% | 61.20% |
| 65-74 | 3,433 | 632 | 18.41% | 75.62% | 21.28% | 61.87% |
| <25 | 204 | 43 | 21.08% | 23.04% | 73.29% | 9.30% |
| >74 | 1,122 | 221 | 19.70% | 76.65% | 19.76% | 61.99% |

Across listed groups, approval-rate range: **23.04%–76.65%**; FPR range **19.76%–73.29%**; FNR range **9.30%–61.99%**. These are descriptive gaps, not a fairness verdict.

## Region

| Group | Rows | Defaults | Observed default rate | Rule approval rate | FPR | FNR |
|---|---:|---:|---:|---:|---:|---:|
| North | 12,565 | 1,836 | 14.61% | 62.32% | 35.49% | 49.56% |
| North-East | 195 | 40 | 20.51% | 63.08% | 34.84% | 55.00% |
| central | 1,450 | 309 | 21.31% | 56.69% | 40.14% | 44.98% |
| south | 10,701 | 1,882 | 17.59% | 67.74% | 29.87% | 56.54% |

Across listed groups, approval-rate range: **56.69%–67.74%**; FPR range **29.87%–40.14%**; FNR range **44.98%–56.54%**. These are descriptive gaps, not a fairness verdict.

## Calibration and limitations

Calibration cannot be assessed meaningfully: this rule returns a binary flag, not an estimated probability. Observed default rates by group are included but are not calibration metrics. Group rates can be unstable for small groups; the test data and the population filter impose selection limits. The analysis does not declare the rule/model “fair”. Full values are in `fairness_rule_test.csv`.
