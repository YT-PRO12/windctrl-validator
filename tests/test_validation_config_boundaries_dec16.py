import pytest
from windctrl.validation import ValidationConfig


@pytest.mark.parametrize(
    "config",
    [
        {"tolerance_pct": 0},
        {"tolerance_pct": 100},
        {"zero_tolerance_kw": 0},
        {"zero_tolerance_kw": 100},
        {"max_generator_temp_c": -20},
        {"max_generator_temp_c": 150},
    ],
)
def test_configuration_accepts_documented_inclusive_boundaries(config):
    ValidationConfig(**config)


@pytest.mark.parametrize(
    "config",
    [
        {"tolerance_pct": -0.001},
        {"tolerance_pct": 100.001},
        {"zero_tolerance_kw": -0.001},
        {"zero_tolerance_kw": 100.001},
        {"max_generator_temp_c": -20.001},
        {"max_generator_temp_c": 150.001},
    ],
)
def test_configuration_rejects_values_immediately_outside_limits(config):
    with pytest.raises(ValueError):
        ValidationConfig(**config)