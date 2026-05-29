# Architecture

DataBridge is organized as a small validation pipeline.

1. CSV rows are loaded as dictionaries.
2. A `Schema` describes required and unique fields.
3. `validate_rows` inspects rows and returns a `ValidationResult`.
4. `build_markdown_report` turns the result into a human-readable report.

The modules are intentionally independent so new adapters can be added without changing validation logic.

## Boundaries

- Input adapters read files.
- Normalizers standardize field values.
- Validators decide whether rows are acceptable.
- Reporters format results for humans and CI logs.

## Failure Handling

Validation never stops on the first issue. It collects all row-level issues so migration work can be planned in batches.
