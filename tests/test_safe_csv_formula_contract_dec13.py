"""CSV export must neutralize formulas without mutating source records."""
import csv
import io

import pandas as pd

from windctrl.validation import safe_csv


def test_formula_prefixes_are_escaped_and_plain_text_is_preserved():
    source = pd.DataFrame({
        "operator_note": ["=1+1", "  +SUM(A1:A2)", "-2+3", "@HYPERLINK(\"x\")", "normal text"],
        "numeric_reading": [1.5, 2.5, 3.5, 4.5, 5.5],
    })
    before = source.copy(deep=True)
    exported = safe_csv(source)
    rows = list(csv.DictReader(io.StringIO(exported)))
    assert [row["operator_note"] for row in rows] == [
        "'=1+1", "'  +SUM(A1:A2)", "'-2+3", "'@HYPERLINK(\"x\")", "normal text"
    ]
    assert [row["numeric_reading"] for row in rows] == ["1.5", "2.5", "3.5", "4.5", "5.5"]
    pd.testing.assert_frame_equal(source, before)
