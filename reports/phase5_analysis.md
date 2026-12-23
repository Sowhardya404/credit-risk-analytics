# Phase 5 — Descriptive analysis

Analysis population: **124,545** filtered rows; overall default rate **16.32%**; total loan amount **40,964,422,500** (currency unspecified). These are associations, not causal effects.

Continuous variables are split into five quantile groups using predictor values only. Tables report row count, default count/rate, Wilson 95% confidence interval, and summed loan amount. See `segment_summary.csv` for the complete numbers.

## loan_type

| Group | Rows | Defaults | Rate | 95% CI | Total loan amount* |
|---|---:|---:|---:|---:|---:|
| type2 | 14,871 | 4,206 | 28.28% | 27.57%–29.01% | 3,569,821,500 |
| type3 | 7,591 | 1,434 | 18.89% | 18.03%–19.79% | 2,335,891,500 |
| type1 | 102,083 | 14,688 | 14.39% | 14.17%–14.60% | 35,058,709,500 |

![Default rates by loan_type](./figures/default_by_loan_type.png)

## loan_purpose

| Group | Rows | Defaults | Rate | 95% CI | Total loan amount* |
|---|---:|---:|---:|---:|---:|
| p2 | 2,930 | 739 | 25.22% | 23.68%–26.83% | 592,735,000 |
| p3 | 50,952 | 9,017 | 17.70% | 17.37%–18.03% | 15,004,538,000 |
| p4 | 40,552 | 6,153 | 15.17% | 14.83%–15.53% | 15,182,078,000 |
| p1 | 30,002 | 4,409 | 14.70% | 14.30%–15.10% | 10,146,263,000 |
| <MISSING> | 109 | 10 | 9.17% | 5.06%–16.07% | 38,808,500 |

![Default rates by loan_purpose](./figures/default_by_loan_purpose.png)

## credit_score

| Group | Rows | Defaults | Rate | 95% CI | Total loan amount* |
|---|---:|---:|---:|---:|---:|
| (820.0, 900.0] | 24,826 | 4,192 | 16.89% | 16.42%–17.36% | 8,176,199,000 |
| (499.999, 580.0] | 25,193 | 4,143 | 16.45% | 15.99%–16.91% | 8,241,804,500 |
| (740.0, 820.0] | 24,797 | 4,062 | 16.38% | 15.93%–16.85% | 8,207,220,500 |
| (580.0, 659.0] | 24,718 | 3,968 | 16.05% | 15.60%–16.52% | 8,131,157,000 |
| (659.0, 740.0] | 25,011 | 3,963 | 15.85% | 15.40%–16.30% | 8,208,041,500 |

![Default rates by credit_score](./figures/default_by_credit_score.png)

## dtir1

| Group | Rows | Defaults | Rate | 95% CI | Total loan amount* |
|---|---:|---:|---:|---:|---:|
| (46.0, 61.0] | 24,341 | 6,501 | 26.71% | 26.16%–27.27% | 7,957,316,500 |
| (4.999, 30.0] | 27,968 | 4,364 | 15.60% | 15.18%–16.03% | 8,913,012,000 |
| (42.0, 46.0] | 20,375 | 2,980 | 14.63% | 14.15%–15.12% | 6,657,057,500 |
| (37.0, 42.0] | 23,700 | 3,115 | 13.14% | 12.72%–13.58% | 8,059,950,000 |
| (30.0, 37.0] | 28,161 | 3,368 | 11.96% | 11.59%–12.34% | 9,377,086,500 |

![Default rates by dtir1](./figures/default_by_dtir1.png)

## LTV

| Group | Rows | Defaults | Rate | 95% CI | Total loan amount* |
|---|---:|---:|---:|---:|---:|
| (87.967, 263.542] | 24,903 | 5,884 | 23.63% | 23.10%–24.16% | 8,128,649,500 |
| (78.646, 87.967] | 24,618 | 4,291 | 17.43% | 16.96%–17.91% | 8,476,567,000 |
| (0.966, 56.805] | 24,920 | 3,619 | 14.52% | 14.09%–14.97% | 7,415,050,000 |
| (69.572, 78.646] | 25,204 | 3,444 | 13.66% | 13.25%–14.09% | 8,567,126,000 |
| (56.805, 69.572] | 24,900 | 3,090 | 12.41% | 12.01%–12.82% | 8,377,030,000 |

![Default rates by LTV](./figures/default_by_LTV.png)

## income

| Group | Rows | Defaults | Rate | 95% CI | Total loan amount* |
|---|---:|---:|---:|---:|---:|
| (-0.001, 3420.0] | 25,622 | 6,839 | 26.69% | 26.15%–27.24% | 4,498,883,000 |
| (3420.0, 4980.0] | 24,925 | 4,309 | 17.29% | 16.82%–17.76% | 6,409,992,500 |
| (4980.0, 6720.0] | 24,296 | 3,348 | 13.78% | 13.35%–14.22% | 7,978,584,000 |
| (6720.0, 9420.0] | 24,969 | 2,932 | 11.74% | 11.35%–12.15% | 9,954,798,500 |
| (9420.0, 578580.0] | 24,623 | 2,890 | 11.74% | 11.34%–12.15% | 12,080,059,500 |
| <MISSING> | 110 | 10 | 9.09% | 5.01%–15.93% | 42,105,000 |

![Default rates by income](./figures/default_by_income.png)

## loan_amount

| Group | Rows | Defaults | Rate | 95% CI | Total loan amount* |
|---|---:|---:|---:|---:|---:|
| (16499.999, 176500.0] | 27,331 | 5,893 | 21.56% | 21.08%–22.05% | 3,522,511,500 |
| (176500.0, 256500.0] | 25,034 | 4,244 | 16.95% | 16.49%–17.42% | 5,565,691,000 |
| (256500.0, 346500.0] | 23,742 | 3,562 | 15.00% | 14.55%–15.46% | 7,226,303,000 |
| (466500.0, 3576500.0] | 24,577 | 3,486 | 14.18% | 13.75%–14.63% | 14,910,080,500 |
| (346500.0, 466500.0] | 23,861 | 3,143 | 13.17% | 12.75%–13.61% | 9,739,836,500 |

![Default rates by loan_amount](./figures/default_by_loan_amount.png)

*Loan amount currency is undocumented; totals are in recorded units, not asserted currency. Quantile group boundaries are data-derived and may shift in another sample.

## Two-way combinations

Computed loan type × loan purpose, loan type × Region, age × loan type, and Region × loan purpose. Full output, including group sizes and Wilson intervals, is in `two_way_segments.csv`. Interpret small groups cautiously; the intervals show sampling uncertainty but not selection bias or data leakage. No causal conclusions are made.

Largest two-way groups by dimension pair:

- `Region × loan_purpose` largest cell: `North × p3`, n=24,671, default rate=15.65%.
- `age × loan_type` largest cell: `45-54 × type1`, n=24,299, default rate=14.65%.
- `loan_type × Region` largest cell: `type1 × North`, n=51,914, default rate=12.79%.
- `loan_type × loan_purpose` largest cell: `type1 × p4`, n=38,639, default rate=13.66%.

## Findings, meaning, caution

- **loan_type:** observed rate ranges from 14.39% (`type1`, n=102,083) to 28.28% (`type2`, n=14,871). This matters for describing portfolio mix and risk concentration; it is an association, and group boundaries/sample selection limit interpretation.
- **loan_purpose:** observed rate ranges from 9.17% (`nan`, n=109) to 25.22% (`p2`, n=2,930). This matters for describing portfolio mix and risk concentration; it is an association, and group boundaries/sample selection limit interpretation.
- **credit_score:** observed rate ranges from 15.85% (`(659.0, 740.0]`, n=25,011) to 16.89% (`(820.0, 900.0]`, n=24,826). This matters for describing portfolio mix and risk concentration; it is an association, and group boundaries/sample selection limit interpretation.
- **dtir1:** observed rate ranges from 11.96% (`(30.0, 37.0]`, n=28,161) to 26.71% (`(46.0, 61.0]`, n=24,341). This matters for describing portfolio mix and risk concentration; it is an association, and group boundaries/sample selection limit interpretation.
- **LTV:** observed rate ranges from 12.41% (`(56.805, 69.572]`, n=24,900) to 23.63% (`(87.967, 263.542]`, n=24,903). This matters for describing portfolio mix and risk concentration; it is an association, and group boundaries/sample selection limit interpretation.
- **income:** observed rate ranges from 9.09% (`nan`, n=110) to 26.69% (`(-0.001, 3420.0]`, n=25,622). This matters for describing portfolio mix and risk concentration; it is an association, and group boundaries/sample selection limit interpretation.
- **loan_amount:** observed rate ranges from 13.17% (`(346500.0, 466500.0]`, n=23,861) to 21.56% (`(16499.999, 176500.0]`, n=27,331). This matters for describing portfolio mix and risk concentration; it is an association, and group boundaries/sample selection limit interpretation.

The dataset is one year and the main population was selected using outcome-associated fields, so neither these intervals nor group contrasts remove population-selection concerns.
