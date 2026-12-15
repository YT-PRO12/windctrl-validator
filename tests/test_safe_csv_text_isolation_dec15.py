"""CSV export must be safe without mutating the validation result."""
import pandas as pd
from windctrl.validation import safe_csv

def test_safe_csv_preserves_column_order_and_source_dataframe():
    frame=pd.DataFrame({"turbine_id":["=WT-1","WT-2"],"status":["PASS","FAIL"],"actual_power_kw":[-3.0,4.0]})
    before=frame.copy(deep=True)
    exported=safe_csv(frame)
    assert exported.splitlines()[0]=="turbine_id,status,actual_power_kw"
    assert "'=WT-1" in exported
    pd.testing.assert_frame_equal(frame,before)

def test_non_string_object_values_are_not_coerced_to_formula_text():
    frame=pd.DataFrame({"label":[None,7,True,"safe"]},dtype=object)
    exported=safe_csv(frame)
    assert "None" in exported and "7" in exported and "True" in exported