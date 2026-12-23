"""Reusable descriptive and rule-based analysis helpers for this project."""

import numpy as np
import pandas as pd

SEED = 42
EXCLUDED_FEATURES = {
    "ID", "year", "Status", "credit_type", "rate_of_interest",
    "Interest_rate_spread", "Upfront_charges", "submission_of_application",
    "Gender", "age", "Region",
}
APPLICATION_FEATURES = {
    "loan_amount", "term", "property_value", "Secured_by",
    "total_units", "Credit_Score", "LTV", "dtir1",
}


def stratified_indices(y, seed=SEED):
    """Return deterministic 60/20/20 train/validation/test row indices."""
    y = np.asarray(y)
    rng = np.random.default_rng(seed)
    train, validation, test = [], [], []
    for label in np.unique(y):
        indices = np.flatnonzero(y == label)
        rng.shuffle(indices)
        n_train = int(len(indices) * 0.60)
        n_validation = int(len(indices) * 0.20)
        train.extend(indices[:n_train])
        validation.extend(indices[n_train:n_train + n_validation])
        test.extend(indices[n_train + n_validation:])
    return tuple(np.asarray(part, dtype=int) for part in (train, validation, test))


def checked_application_features(columns):
    """Select only explicitly allowed application-time features."""
    selected = [c for c in columns if c in APPLICATION_FEATURES]
    if set(selected) & EXCLUDED_FEATURES:
        raise ValueError("Excluded fields found in features")
    return selected


def rule_scores(frame, training_default_rate):
    """Return a constant baseline and binary illustrative rule flags.

    These binary flags are rankings/indicators, not calibrated probabilities.
    """
    return {
        "Predict training average": np.full(len(frame), training_default_rate, dtype=float),
        "Credit score < 700 rule": (frame["Credit_Score"] < 700).astype(float).to_numpy(),
        "DTI > 40 rule": (frame["dtir1"] > 40).astype(float).to_numpy(),
        "LTV > 80 rule": (frame["LTV"] > 80).astype(float).to_numpy(),
        "Any of three rules": (
            (frame["Credit_Score"] < 700)
            | (frame["dtir1"] > 40)
            | (frame["LTV"] > 80)
        ).astype(float).to_numpy(),
    }


def expected_loss_proxy(default_rate, lgd, loan_amount_total):
    """Illustrative group-level loss proxy, not a per-loan model estimate."""
    return float(default_rate * lgd * loan_amount_total)


def approval_scenario(frame, approved, lgd):
    """Summarize one validation approval scenario using group-average PD proxy."""
    approved = np.asarray(approved, dtype=bool)
    subset = frame.loc[approved]
    count = len(subset)
    rate = float(subset["Status"].mean()) if count else np.nan
    total = float(subset["loan_amount"].sum())
    return {
        "approved_rows": count,
        "approval_rate": count / len(frame) if len(frame) else np.nan,
        "defaults_among_approved": int(subset["Status"].sum()),
        "default_rate_among_approved": rate,
        "good_borrowers_rejected": int(((~approved) & (frame["Status"].to_numpy() == 0)).sum()),
        "loan_amount_approved_total": total,
        "expected_loss_proxy": expected_loss_proxy(rate, lgd, total),
    }
