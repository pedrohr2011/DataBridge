from .validator import ValidationResult


def build_markdown_report(source_name: str, result: ValidationResult) -> str:
    lines = [
        "# Data Quality Report",
        "",
        f"Source file: `{source_name}`",
        f"Total rows: {result.total_rows}",
        f"Valid rows: {result.valid_rows}",
        f"Quality score: {result.quality_score:.2f}%",
        "",
        "## Issues",
        "",
    ]
    if not result.issues:
        lines.append("No issues found.")
    else:
        lines.append("| Row | Field | Message |")
        lines.append("|---:|---|---|")
        for issue in result.issues:
            lines.append(f"| {issue.row_number} | `{issue.field}` | {issue.message} |")
    lines.append("")
    return "\n".join(lines)
