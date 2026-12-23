# Phase 8 — Approval and loss scenarios (analysis-only fallback)

No model-based probability estimates exist. The policies below are illustrative LTV cut-offs, plus an approve-all reference. All cut-offs were predefined for comparison and evaluated on validation only. No single cut-off is selected because profit/cost preferences are not supplied.

Expected loss proxy is calculated as **validation default rate among approved × LGD assumption × sum of approved loan_amount**. This applies a group-average empirical default rate rather than per-loan probabilities, and loan_amount is only a stand-in for exposure. LGD values are assumptions, not observed recoveries. Currency is undocumented; loss totals are recorded loan units. This cannot establish profit.

| Policy | LGD assumption | Approval rate | Defaults among approved | Default rate among approved | Good borrowers rejected | Expected-loss proxy |
|---|---:|---:|---:|---:|---:|---:|
| Approve all (reference) | 20% | 100.00% | 4,065 | 16.32% | 0 | 267,536,405 |
| Approve all (reference) | 40% | 100.00% | 4,065 | 16.32% | 0 | 535,072,810 |
| Approve all (reference) | 60% | 100.00% | 4,065 | 16.32% | 0 | 802,609,215 |
| Approve all (reference) | 100% | 100.00% | 4,065 | 16.32% | 0 | 1,337,682,025 |
| Approve if LTV <= 60 | 20% | 25.95% | 917 | 14.19% | 15,296 | 56,036,190 |
| Approve if LTV <= 60 | 40% | 25.95% | 917 | 14.19% | 15,296 | 112,072,381 |
| Approve if LTV <= 60 | 60% | 25.95% | 917 | 14.19% | 15,296 | 168,108,571 |
| Approve if LTV <= 60 | 100% | 25.95% | 917 | 14.19% | 15,296 | 280,180,952 |
| Approve if LTV <= 70 | 20% | 41.62% | 1,433 | 13.82% | 11,909 | 91,215,088 |
| Approve if LTV <= 70 | 40% | 41.62% | 1,433 | 13.82% | 11,909 | 182,430,175 |
| Approve if LTV <= 70 | 60% | 41.62% | 1,433 | 13.82% | 11,909 | 273,645,263 |
| Approve if LTV <= 70 | 100% | 41.62% | 1,433 | 13.82% | 11,909 | 456,075,438 |
| Approve if LTV <= 80 | 20% | 64.46% | 2,176 | 13.55% | 6,963 | 143,262,115 |
| Approve if LTV <= 80 | 40% | 64.46% | 2,176 | 13.55% | 6,963 | 286,524,231 |
| Approve if LTV <= 80 | 60% | 64.46% | 2,176 | 13.55% | 6,963 | 429,786,346 |
| Approve if LTV <= 80 | 100% | 64.46% | 2,176 | 13.55% | 6,963 | 716,310,577 |
| Approve if LTV <= 90 | 20% | 83.30% | 3,068 | 14.79% | 3,162 | 203,614,964 |
| Approve if LTV <= 90 | 40% | 83.30% | 3,068 | 14.79% | 3,162 | 407,229,928 |
| Approve if LTV <= 90 | 60% | 83.30% | 3,068 | 14.79% | 3,162 | 610,844,892 |
| Approve if LTV <= 90 | 100% | 83.30% | 3,068 | 14.79% | 3,162 | 1,018,074,820 |

Cut-offs are not recommendations; reducing approvals can lower default rate among approved while rejecting more non-defaulting borrowers. No threshold is optimized because there is no declared objective or cost/benefit assumption. Full rows including loan totals and rejection rates are in `approval_scenarios_fallback.csv`.
