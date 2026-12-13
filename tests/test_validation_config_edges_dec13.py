"""Configuration endpoints remain valid while values outside them fail."""
import pytest

from windctrl.validation import ValidationConfig


@pytest.mark.parametrize("field,value", [
    ("tolerance_pct", 0), ("tolerance_pct", 100),
    ("zero_tolerance_kw", 0), ("zero_tolerance_kw", 100),
    ("max_generator_temp_c", -20), ("max_generator_temp_c", 150),
])
def test_documented_configuration_endpoints_are_accepted(field, value):
    config = ValidationConfig(**{field: value})
    assert getattr(config, field) == value


@pytest.mark.parametrize("field,value", [
    ("tolerance_pct", -0.001), ("tolerance_pct", 100.001),
    ("zero_tolerance_kw", -0.001), ("zero_tolerance_kw", 100.001),
    ("max_generator_temp_c", -20.001), ("max_generator_temp_c", 150.001),
])
def test_values_beyond_documented_limits_are_rejected(field, value):
    with pytest.raises(ValueError, match=field):
        ValidationConfig(**{field: value})
