# Phase 4 — Cleaning and main population

## Population choice

The main population retains rows where `credit_type != EQUI`, `property_value` is present, and `dtir1` is present. This filter was selected **after inspecting outcome associations** in the leakage audit. It therefore changes the population and restricts how far findings apply; it must not be described as neutral cleaning or generalized to all applicants. The original CSV remains unchanged.

- Source rows: **148,670**.
- Retained: **124,545** (83.77%).
- Excluded: **24,125** (16.23%).
- Retained defaults: **20,328** (16.32%).

Counts overlap and are not additive except the combined-rule count:

- EQUI (regardless of other filter conditions): **15,298**
- property_value missing: **15,098**
- dtir1 missing: **24,121**
- excluded by combined rule: **24,125**

## Modelling exclusions (planned)

- `ID` — application identifier; not a borrower risk characteristic.
- `year` — only one value is observed, so it cannot help distinguish outcomes in this dataset.
- `Status` — outcome target, never a feature.
- `credit_type` — excluded as required, and the main population was selected using this field after outcome inspection.
- `rate_of_interest`, `Interest_rate_spread`, `Upfront_charges` — explicitly excluded because they are strongly outcome-associated and may reflect post-application pricing/charges.
- `submission_of_application` — explicitly excluded because its timing relative to application-time prediction is not established.
- Any other field marked `no` or judged unavailable at application will also be excluded. Fields marked `not sure` require conservative review before modelling.

## Extreme-value flags

Values were not deleted. `extreme_value_flags.csv` lists IQR-based review counts on the retained population. The IQR rule is a descriptive flag only; unusual records may be valid.

## Filtered leakage audit

The audit was rerun on this population. See `leakage_missingness_filtered.csv` and `leakage_categories_filtered.csv`. The filtered data has no missing `property_value` or `dtir1`, and no EQUI category by construction. Missingness in other fields remains outcome-associated in places; the filter does not resolve every possible leakage concern.
