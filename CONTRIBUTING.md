# Contributing to WindCtrl Validator

This repository validates offline CSV controller observations and produces engineering reports. Keep the validation contract transparent, reproducible, and clearly separated from certified turbine specifications.

## Development workflow

Use Python 3.11 or 3.12 in a virtual environment. Install development dependencies with `python -m pip install -r requirements-dev.txt`. Run the Python test suite with `python -m pytest` before submitting a change. Follow the existing package layout under `src/`; avoid adding application logic directly to the Streamlit presentation layer.

Use focused branches and conventional commits, for example `fix(validation): reject non-finite power values`, `test(csv): cover duplicate timestamps`, and `docs(schema): clarify power units`.

## Validation expectations

- Preserve explicit units, inclusive tolerance semantics, and the special zero-demand absolute allowance.
- Validate required columns, IDs, timestamps, finite numeric values, duplicate records, and operating-state consistency.
- Keep comparable-row counts visible when a metric excludes invalid or non-comparable readings.
- Escape formula-like text in spreadsheet-facing exports.
- Update the schema documentation and representative fixtures whenever the data contract changes.
- MATLAB implements only the documented power-check subset; do not claim complete Python parity.

## Data and reporting

Use synthetic or appropriately licensed offline observations. Do not add proprietary telemetry, customer data, credentials, or manufacturer thresholds. Example reports must be reproducible from committed fixtures and clearly labeled as demonstrations. Keep generated outputs intentional and review their size before committing.

## Pull requests

Use the repository pull-request template. Include the exact test commands and results, changed assumptions or thresholds, and any unavailable MATLAB/CI checks. Do not claim a hardware-in-the-loop test, control simulation, vendor endorsement, or certification.