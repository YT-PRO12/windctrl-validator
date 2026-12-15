"""CSV formula-injection protection for user-controlled text columns."""
import csv
import io

import pandas as pd

from windctrl.validation import safe_csv


def test_formula_prefixes_are_neutralized_after_leading_whitespace():
    values = [
        "=1+1",
        "+SUM(A1:A2)",
        "-1+2",
        '@HYPERLINK("https://example.test")',
        "  =2+2",
        "\t+SUM(1,1)",
    ]
    frame = pd.DataFrame({"operator_note": values})
    rows = list(csv.DictReader(io.StringIO(safe_csv(frame))))
    assert [row["operator_note"] for row in rows] == ["'" + value for value in values]


def test_formula_protection_does_not_rewrite_numeric_measurements():
    frame = pd.DataFrame(
        {
            "power_kw": [-2.5, 0.0, 1.25],
            "turbine_id": ["WT-1", "WT-2", "WT-3"],
        }
    )
    rows = list(csv.DictReader(io.StringIO(safe_csv(frame))))
    assert [row["power_kw"] for row in rows] == ["-2.5", "0.0", "1.25"]
    assert frame["power_kw"].tolist() == [-2.5, 0.0, 1.25]