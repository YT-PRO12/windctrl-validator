# Wind controller validation regression cases

- Reject duplicate CSV headers and missing required columns.
- Reject boolean values in numeric configuration fields.
- Keep row limits enforced before expensive validation work.
- Preserve original input frames when producing validation results.
- Escape spreadsheet formula prefixes in exported text fields.

Review note: these are regression expectations. They are not a claim that the checks have been executed.
