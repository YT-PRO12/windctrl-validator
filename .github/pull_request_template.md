## Change summary
<!-- Describe the validation/reporting behavior changed. -->

## Validation contract
- [ ] CSV schema and units remain explicit.
- [ ] Inclusive/exclusive tolerance boundaries are tested.
- [ ] Zero-demand and invalid/non-finite inputs are handled deliberately.
- [ ] Exported values are safe from spreadsheet formula injection.
- [ ] Python and MATLAB behavior is described only to the extent actually implemented.

## Verification
Commands actually run:
```text
<!-- e.g. python -m pytest; include exact result and runtime. -->
```
- [ ] Synthetic fixtures are used; no proprietary telemetry is included.
- [ ] Generated report examples are reproducible or clearly labeled.
- [ ] MATLAB checks are marked unrun when MATLAB is unavailable.

## Reviewer notes
<!-- Explain changed assumptions, thresholds, units, and known limitations. -->