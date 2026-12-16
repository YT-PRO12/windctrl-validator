"""A validation run preserves caller records and keeps independent row outcomes."""
import pandas as pd

from windctrl.validation import ControllerValidator


def test_multi_turbine_results_keep_input_order_and_do_not_mutate(row):
    second = row.copy()
    second.loc[0, "timestamp"] = "2026-09-01T00:05:00Z"
    second.loc[0, "turbine_id"] = "WT-002"
    second.loc[0, "actual_power_kw"] = 1500.0
    combined = pd.concat([row, second], ignore_index=True)
    original = combined.copy(deep=True)

    result = ControllerValidator().validate(combined)

    assert result["test_id"].tolist() == [1, 2]
    assert result["turbine_id"].tolist() == ["WT-001", "WT-002"]
    assert result["status"].tolist() == ["PASS", "FAIL"]
    assert "power deviation exceeds tolerance" in result.loc[1, "failure_reasons"]
    pd.testing.assert_frame_equal(combined, original)


def test_same_timestamp_is_allowed_for_different_turbines(row):
    second = row.copy()
    second.loc[0, "turbine_id"] = "WT-002"
    result = ControllerValidator().validate(pd.concat([row, second], ignore_index=True))
    assert result["status"].tolist() == ["PASS", "PASS"]