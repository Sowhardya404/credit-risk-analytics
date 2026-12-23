import numpy as np
import pandas as pd

from src.analysis import (
    EXCLUDED_FEATURES,
    approval_scenario,
    checked_application_features,
    expected_loss_proxy,
    rule_scores,
    stratified_indices,
)


def test_features_exclude_forbidden_columns():
    columns = ["loan_amount", "Credit_Score", "Status", "ID", "Gender", "Region"]
    features = checked_application_features(columns)
    assert features == ["loan_amount", "Credit_Score"]
    assert not (set(features) & EXCLUDED_FEATURES)


def test_stratified_split_has_no_overlap_and_preserves_each_class():
    y = np.array([0] * 80 + [1] * 20)
    train, validation, test = stratified_indices(y, seed=42)
    assert len(set(train) & set(validation)) == 0
    assert len(set(train) & set(test)) == 0
    assert len(set(validation) & set(test)) == 0
    for part in (train, validation, test):
        assert set(y[part]) == {0, 1}


def test_rule_scores_stay_between_zero_and_one():
    frame = pd.DataFrame({"Credit_Score": [650, 750], "dtir1": [35, 45], "LTV": [70, 85]})
    for values in rule_scores(frame, training_default_rate=0.2).values():
        assert np.all((values >= 0) & (values <= 1))


def test_expected_loss_proxy_formula():
    assert np.isclose(expected_loss_proxy(0.10, 0.40, 1000), 40.0)


def test_approval_scenario_loss_total():
    frame = pd.DataFrame({"Status": [0, 1, 0], "loan_amount": [100, 200, 300]})
    result = approval_scenario(frame, [True, True, False], lgd=0.5)
    assert result["loan_amount_approved_total"] == 300
    assert result["default_rate_among_approved"] == 0.5
    assert result["expected_loss_proxy"] == 75.0

