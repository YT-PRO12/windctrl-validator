"""CSV export should be safe without mutating the validation result."""
import csv
import io

import pandas as pd

from windctrl.validation import safe_csv


def test_safe_csv_preserves_column_order_and_source_dataframe():
    frame = pd.DataFrame(
        {
            "turbine_id": ["=WT-1", "WT-2"],
            "status": ["PASS", "FAIL"],
            "actual_power_kw": [-3.0, 4.0],
        }
    )
    before = frame.copy(deep=True)
    rows = list(csv.DictReader(io.StringIO(safe_csv(frame))))
    assert list(rows[0].keys()) == ["turbine_id", "status", "actual_power_kw"]
    assert rows[0]["turbine_id"] == "'=WT-1"
    pd.testing.assert_frame_equal(frame, before)


def test_non_string_object_values_keep_csv_field_semantics():
    frame = pd.DataFrame({"label": [None, 7, True, "safe"]}, dtype=object)
    rows = list(csv.DictReader(io.StringIO(safe_csv(frame))))
    assert [row["label"] for row in rows] == ["", "7", "True", "safe"]