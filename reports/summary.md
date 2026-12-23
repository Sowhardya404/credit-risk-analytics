# Manager summary — Loan Default Risk Analysis

## Purpose

This project explores borrower default patterns and simple approval scenarios using the supplied 2019 loan dataset. It is an educational portfolio analysis, not a production lending tool.

## What we observed

The source has 148,670 rows and a 24.6445% default share. For the main analysis, rows with `credit_type=EQUI` or missing property value or DTI were excluded after leakage patterns were examined. This left 124,545 rows and a 16.32% default share. Because the filter was outcome-informed, results represent only this selected population.

Within that population, type2 loans had a 28.28% observed default rate (4,206/14,871), versus 14.39% for type1 loans (14,688/102,083). The p2 loan-purpose code had a 25.22% rate (739/2,930), but the code’s meaning is undocumented. The lowest income quantile had a 26.69% rate, compared with 11.74% in the highest quantile; income period and currency are unknown.

## Modeling and scenario status

The intended scikit-learn model comparison could not run because Windows Application Control blocked a compiled library extension. Instead, an illustrative LTV rule (`LTV > 80`) was evaluated: ROC-AUC was 0.5653 on validation and 0.5707 on the held-out test split. This is modest ranking performance for a binary rule, not a probability model and not a policy recommendation.

For validation scenarios, approving only loans with LTV ≤ 80 corresponds to a 64.46% approval rate and 13.55% observed defaults among approved loans; 6,963 non-defaulting applicants were rejected. Loss figures apply assumed LGD values to a group-level observed default-rate proxy and recorded loan amounts. Currency and recovery experience are unavailable, so these estimates do not establish profit.

## Recommendation and cautions

Treat the work as descriptive exploration only. Do not use its rule to make real lending decisions. Resolve the local software restriction before claiming a fitted model; verify application-time field availability; obtain documented currency, exposure, recovery, and business-cost information; and evaluate a suitable population over time. Group differences were measured but do not establish causes or demonstrate fairness.
