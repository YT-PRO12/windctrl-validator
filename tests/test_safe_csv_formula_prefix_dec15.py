"""CSV formula-injection protection for user-controlled text columns."""
import pandas as pd
from windctrl.validation import safe_csv

def test_formula_prefixes_are_neutralized_after_leading_whitespace():
    values=["=1+1","+SUM(A1:A2)","-1+2","@HYPERLINK(\"https://example.test\")","  =2+2","\t+SUM(1,1)"]
    csv=safe_csv(pd.DataFrame({"operator_note":values}))
    for value in values:
        assert "'" + value in csv

def test_formula_protection_does_not_rewrite_numeric_measurements():
    frame=pd.DataFrame({"power_kw":[-2.5,0.0,1.25],"turbine_id":["WT-1","WT-2","WT-3"]})
    csv=safe_csv(frame)
    assert "\n-2.5," in csv
    assert frame["power_kw"].tolist()==[-2.5,0.0,1.25]