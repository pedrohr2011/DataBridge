import argparse
import csv
from pathlib import Path

from .reporter import build_markdown_report
from .schema import Field, Schema
from .validator import validate_rows


DEFAULT_SCHEMA = Schema(
    fields=[
        Field("external_id", required=True, unique=True),
        Field("name", required=True),
        Field("email", required=True),
        Field("status", required=True),
    ]
)


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate messy CSV data before database migration.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--report", type=Path, default=Path("data-quality-report.md"))
    args = parser.parse_args()

    rows = load_csv(args.input)
    result = validate_rows(rows, DEFAULT_SCHEMA)
    args.report.write_text(build_markdown_report(args.input.name, result), encoding="utf-8")
    print(f"Quality score: {result.quality_score:.2f}%")
    return 0 if not result.issues else 1


if __name__ == "__main__":
    raise SystemExit(main())
