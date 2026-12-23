# Phase 3 — Leakage audit

This is a descriptive audit on all rows. No field or row was removed. Full tables: `leakage_categories.csv`, `leakage_missingness.csv`, and `leakage_numeric_bins.csv`.

## Overall and selected category patterns

- Overall default rate: **24.6445%** (36,639 defaults among 148,670 rows).

### `credit_type`

| Category | Rows | Defaults | Rate |
|---|---:|---:|---:|
| EQUI | 15,298.0 | 15,297.0 | 99.99% |
| CRIF | 43,901.0 | 7,127.0 | 16.23% |
| EXP | 41,319.0 | 6,605.0 | 15.99% |
| CIB | 48,152.0 | 7,610.0 | 15.80% |

### `Gender`

| Category | Rows | Defaults | Rate |
|---|---:|---:|---:|
| Sex Not Available | 37,659.0 | 10,767.0 | 28.59% |
| Male | 42,346.0 | 11,091.0 | 26.19% |
| Female | 27,266.0 | 6,848.0 | 25.12% |
| Joint | 41,399.0 | 7,933.0 | 19.16% |

### `age`

| Category | Rows | Defaults | Rate |
|---|---:|---:|---:|
| <MISSING> | 200.0 | 200.0 | 100.00% |
| >74 | 7,175.0 | 2,153.0 | 30.01% |
| <25 | 1,337.0 | 387.0 | 28.95% |
| 65-74 | 20,744.0 | 5,571.0 | 26.86% |
| 55-64 | 32,534.0 | 8,422.0 | 25.89% |
| 45-54 | 34,720.0 | 8,349.0 | 24.05% |
| 35-44 | 32,818.0 | 7,309.0 | 22.27% |
| 25-34 | 19,142.0 | 4,248.0 | 22.19% |

### `Region`

| Category | Rows | Defaults | Rate |
|---|---:|---:|---:|
| North-East | 1,235.0 | 376.0 | 30.45% |
| central | 8,697.0 | 2,395.0 | 27.54% |
| south | 64,016.0 | 17,047.0 | 26.63% |
| North | 74,722.0 | 16,821.0 | 22.51% |

### `submission_of_application`

| Category | Rows | Defaults | Rate |
|---|---:|---:|---:|
| <MISSING> | 200.0 | 200.0 | 100.00% |
| to_inst | 95,814.0 | 27,213.0 | 28.40% |
| not_inst | 52,656.0 | 9,226.0 | 17.52% |

### `loan_type`

| Category | Rows | Defaults | Rate |
|---|---:|---:|---:|
| type2 | 20,762.0 | 7,172.0 | 34.54% |
| type3 | 14,735.0 | 3,692.0 | 25.06% |
| type1 | 113,173.0 | 25,775.0 | 22.77% |

### `loan_purpose`

| Category | Rows | Defaults | Rate |
|---|---:|---:|---:|
| p2 | 3,274.0 | 1,083.0 | 33.08% |
| <MISSING> | 134.0 | 35.0 | 26.12% |
| p1 | 34,529.0 | 8,935.0 | 25.88% |
| p3 | 55,934.0 | 13,996.0 | 25.02% |
| p4 | 54,799.0 | 12,590.0 | 22.97% |

## Missing versus present

| Column | Missing rows | Missing default rate | Present rows | Present default rate |
|---|---:|---:|---:|---:|
| ID | 0 | — | 148,670 | 24.64% |
| year | 0 | — | 148,670 | 24.64% |
| loan_limit | 3,344 | 26.35% | 145,326 | 24.61% |
| Gender | 0 | — | 148,670 | 24.64% |
| approv_in_adv | 908 | 26.54% | 147,762 | 24.63% |
| loan_type | 0 | — | 148,670 | 24.64% |
| loan_purpose | 134 | 26.12% | 148,536 | 24.64% |
| Credit_Worthiness | 0 | — | 148,670 | 24.64% |
| open_credit | 0 | — | 148,670 | 24.64% |
| business_or_commercial | 0 | — | 148,670 | 24.64% |
| loan_amount | 0 | — | 148,670 | 24.64% |
| rate_of_interest | 36,439 | 100.00% | 112,231 | 0.18% |
| Interest_rate_spread | 36,639 | 100.00% | 112,031 | 0.00% |
| Upfront_charges | 39,642 | 92.04% | 109,028 | 0.14% |
| term | 41 | 36.59% | 148,629 | 24.64% |
| Neg_ammortization | 121 | 26.45% | 148,549 | 24.64% |
| interest_only | 0 | — | 148,670 | 24.64% |
| lump_sum_payment | 0 | — | 148,670 | 24.64% |
| property_value | 15,098 | 99.99% | 133,572 | 16.13% |
| construction_type | 0 | — | 148,670 | 24.64% |
| occupancy_type | 0 | — | 148,670 | 24.64% |
| Secured_by | 0 | — | 148,670 | 24.64% |
| total_units | 0 | — | 148,670 | 24.64% |
| income | 9,150 | 13.54% | 139,520 | 25.37% |
| credit_type | 0 | — | 148,670 | 24.64% |
| Credit_Score | 0 | — | 148,670 | 24.64% |
| co-applicant_credit_type | 0 | — | 148,670 | 24.64% |
| age | 200 | 100.00% | 148,470 | 24.54% |
| submission_of_application | 200 | 100.00% | 148,470 | 24.54% |
| LTV | 15,098 | 99.99% | 133,572 | 16.13% |
| Region | 0 | — | 148,670 | 24.64% |
| Security_Type | 0 | — | 148,670 | 24.64% |
| Status | 0 | — | 148,670 | 24.64% |
| dtir1 | 24,121 | 67.62% | 124,549 | 16.32% |

## Suspicious patterns to interpret, not automatic deletion rules

- `credit_type`: highest observed group rate is **99.99%** in `EQUI` (n=15,298); inspect full rows in category/missingness tables.
- `property_value`: highest observed group rate is **100.00%** in `5208000.0` (n=1); inspect full rows in category/missingness tables.
- `LTV`: highest observed group rate is **100.00%** in `172.6851852` (n=1); inspect full rows in category/missingness tables.
- `dtir1`: highest observed group rate is **67.62%** in `<MISSING>` (n=24,121); inspect full rows in category/missingness tables.
- `rate_of_interest`: highest observed group rate is **100.00%** in `4.865` (n=1); inspect full rows in category/missingness tables.
- `Interest_rate_spread`: highest observed group rate is **100.00%** in `<MISSING>` (n=36,639); inspect full rows in category/missingness tables.
- `Upfront_charges`: highest observed group rate is **100.00%** in `1359.4` (n=1); inspect full rows in category/missingness tables.
- `submission_of_application`: highest observed group rate is **100.00%** in `<MISSING>` (n=200); inspect full rows in category/missingness tables.

Patterns such as a category with 100% defaults, or missingness concentrated in one outcome group, can indicate data leakage, selection effects, or a legitimate data-collection process. This audit cannot distinguish those explanations or establish when fields were recorded. In particular, all pricing/charge variables remain excluded from future model inputs as specified, pending later phases. No removal decision is made here.

## Numeric-bin audit notes

Numeric values are also grouped into descriptive quantile bins in `leakage_numeric_bins.csv`; these bins are not business-defined thresholds. Single-value numeric categories are not interpreted as segment findings because they can have tiny sample sizes.

Particularly notable missingness results: `property_value`/`LTV` missing rows have default rate **99.99%** (15,098 rows each); `dtir1` missing rows **67.62%** (24,121 rows). `rate_of_interest` missing rows are **100.00%** defaults (36,439); `Interest_rate_spread` missing rows are **100.00%** (36,639); `Upfront_charges` missing rows are **92.04%** (39,642). These are strong outcome associations and potential leakage/selection signals, not proof of why values are missing.

The `EQUI` category has 15,298 rows and 15,297 defaults (**99.99%**, not exactly 100%). It is a high-risk warning and potentially outcome-proxy-like pattern; timing and business meaning are not established.
