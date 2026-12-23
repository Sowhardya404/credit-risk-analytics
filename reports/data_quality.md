# Phase 2 — Data understanding and quality

Input: `data/Loan_Default.csv` (read-only). The file was not changed.

- Shape: **148,670 rows × 34 columns**.
- Exact duplicate rows: **0**.
- Target `Status`: values [0, 1]; mean/default share **24.6445%**.
- Year: values [2019].

## Missing values

| Column | Missing | Percent |
|---|---:|---:|
| Upfront_charges | 39,642 | 26.66% |
| Interest_rate_spread | 36,639 | 24.64% |
| rate_of_interest | 36,439 | 24.51% |
| dtir1 | 24,121 | 16.22% |
| property_value | 15,098 | 10.16% |
| LTV | 15,098 | 10.16% |
| income | 9,150 | 6.15% |
| loan_limit | 3,344 | 2.25% |
| approv_in_adv | 908 | 0.61% |
| submission_of_application | 200 | 0.13% |
| age | 200 | 0.13% |
| loan_purpose | 134 | 0.09% |
| Neg_ammortization | 121 | 0.08% |
| term | 41 | 0.03% |

## Numeric checks

| Column | Min | Max | Zero count | IQR outlier flags* |
|---|---:|---:|---:|---:|
| ID | 24890 | 173559 | 0 | 0 |
| year | 2019 | 2019 | 0 | 0 |
| loan_amount | 16500 | 3.5765e+06 | 0 | 1,895 |
| rate_of_interest | 0 | 8 | 1 | 856 |
| Interest_rate_spread | -3.638 | 3.357 | 9 | 445 |
| Upfront_charges | 0 | 60000 | 20,770 | 2,880 |
| term | 96 | 360 | 0 | 26,944 |
| property_value | 8000 | 1.6508e+07 | 0 | 5,266 |
| income | 0 | 578580 | 1,260 | 6,546 |
| Credit_Score | 500 | 900 | 0 | 0 |
| LTV | 0.967478 | 7831.25 | 0 | 1,882 |
| Status | 0 | 1 | 112,031 | 0 |
| dtir1 | 5 | 61 | 0 | 2,013 |

*IQR flags use 1.5×IQR and are review flags, not errors or deletion recommendations. Zero may be valid or a data issue depending on field. No rows were removed.

## Category checks

- **loan_limit** (3 observed values): `cf` 135,348, `ncf` 9,978, `nan` 3,344.
- **Gender** (4 observed values): `Male` 42,346, `Joint` 41,399, `Sex Not Available` 37,659, `Female` 27,266.
- **approv_in_adv** (3 observed values): `nopre` 124,621, `pre` 23,141, `nan` 908.
- **loan_type** (3 observed values): `type1` 113,173, `type2` 20,762, `type3` 14,735.
- **loan_purpose** (5 observed values): `p3` 55,934, `p4` 54,799, `p1` 34,529, `p2` 3,274, `nan` 134.
- **Credit_Worthiness** (2 observed values): `l1` 142,344, `l2` 6,326.
- **open_credit** (2 observed values): `nopc` 148,114, `opc` 556.
- **business_or_commercial** (2 observed values): `nob/c` 127,908, `b/c` 20,762.
- **Neg_ammortization** (3 observed values): `not_neg` 133,420, `neg_amm` 15,129, `nan` 121.
- **interest_only** (2 observed values): `not_int` 141,560, `int_only` 7,110.
- **lump_sum_payment** (2 observed values): `not_lpsm` 145,286, `lpsm` 3,384.
- **construction_type** (2 observed values): `sb` 148,637, `mh` 33.
- **occupancy_type** (3 observed values): `pr` 138,201, `ir` 7,340, `sr` 3,129.
- **Secured_by** (2 observed values): `home` 148,637, `land` 33.
- **total_units** (4 observed values): `1U` 146,480, `2U` 1,477, `3U` 393, `4U` 320.
- **credit_type** (4 observed values): `CIB` 48,152, `CRIF` 43,901, `EXP` 41,319, `EQUI` 15,298.
- **co-applicant_credit_type** (2 observed values): `CIB` 74,392, `EXP` 74,278.
- **age** (8 observed values): `45-54` 34,720, `35-44` 32,818, `55-64` 32,534, `65-74` 20,744, `25-34` 19,142, `>74` 7,175, `<25` 1,337, `nan` 200.
- **submission_of_application** (3 observed values): `to_inst` 95,814, `not_inst` 52,656, `nan` 200.
- **Region** (4 observed values): `North` 74,722, `south` 64,016, `central` 8,697, `North-East` 1,235.
- **Security_Type** (2 observed values): `direct` 148,637, `Indriect` 33.

## Interpretation notes

- `rate_of_interest`, `Interest_rate_spread`, and `Upfront_charges` include zeros; zero is not automatically impossible, but requires audit.
- `income` includes zero and a high maximum; currency/period are unknown.
- `Credit_Score` ranges from 500 to 900 in this file. This is an observed range, not a validation rule.
- `LTV` has a high maximum; values are flagged for review, not deleted.
- Short codes and spelling (for example `Indriect`) are preserved as observed. Their intended meanings are not inferred.
- Application-time availability is tentative and explicitly marked `not sure` where the data alone cannot establish timing. See `data_dictionary.csv`.

## Range and zero review

Observed checks (counts are calculated from the source file):

- Negative numeric values: found only in `Interest_rate_spread` (**21,883**); negative spread is not automatically impossible.
- `LTV` above 100: **1,799** rows; review as potentially unusual, not an automatic error.
- `Status` outside 0/1: **0** rows.
- `year` other than 2019: **0** rows.
- `loan_amount` at or below zero: **0** rows.
- `term` at or below zero: **0** rows.
- `income` equal to zero: **1,260** rows; whether this is valid is unclear.
- `rate_of_interest` equal to zero: **1** row; review, do not silently change.

No authoritative business validation limits were supplied. Consequently, these checks identify candidates for review rather than declaring all unusual values impossible.
