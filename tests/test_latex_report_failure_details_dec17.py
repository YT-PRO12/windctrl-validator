from windctrl.reporting import latex_report
from windctrl.validation import ControllerValidator, ValidationConfig


def test_report_escapes_turbine_identifier_and_reason_text(row):
    row.loc[0, "turbine_id"] = "WT_01 & QA"
    row.loc[0, "actual_power_kw"] = 1000.0
    result = ControllerValidator().validate(row)
    report = latex_report(result, ValidationConfig())
    assert r"WT\_01 \& QA" in report
    assert "power deviation exceeds tolerance" in report
    assert "FAILURES" not in report


def test_report_contains_a_clear_no_failures_row(row):
    result = ControllerValidator().validate(row)
    report = latex_report(result, ValidationConfig())
    assert r"\multicolumn{3}{l}{No failed tests.}" in report