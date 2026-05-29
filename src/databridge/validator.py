from dataclasses import dataclass
from typing import Iterable

from .schema import Schema


@dataclass(frozen=True)
class ValidationIssue:
    row_number: int
    field: str
    message: str


@dataclass(frozen=True)
class ValidationResult:
    total_rows: int
    valid_rows: int
    issues: list[ValidationIssue]

    @property
    def quality_score(self) -> float:
        if self.total_rows == 0:
            return 100.0
        return round((self.valid_rows / self.total_rows) * 100, 2)


def validate_rows(rows: Iterable[dict[str, str]], schema: Schema) -> ValidationResult:
    row_list = list(rows)
    issues: list[ValidationIssue] = []
    seen: dict[str, set[str]] = {field.name: set() for field in schema.fields if field.unique}
    invalid_rows: set[int] = set()

    for index, row in enumerate(row_list, start=1):
        for field in schema.fields:
            value = (row.get(field.name) or "").strip()
            if field.required and value == "":
                issues.append(ValidationIssue(index, field.name, "required value is missing"))
                invalid_rows.add(index)
            if field.unique and value:
                if value in seen[field.name]:
                    issues.append(ValidationIssue(index, field.name, f"duplicate value `{value}`"))
                    invalid_rows.add(index)
                seen[field.name].add(value)

    return ValidationResult(
        total_rows=len(row_list),
        valid_rows=len(row_list) - len(invalid_rows),
        issues=issues,
    )
