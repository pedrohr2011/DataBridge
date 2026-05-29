from dataclasses import dataclass


@dataclass(frozen=True)
class Field:
    name: str
    required: bool = False
    unique: bool = False
    kind: str = "text"


@dataclass(frozen=True)
class Schema:
    fields: list[Field]

    def field_names(self) -> list[str]:
        return [field.name for field in self.fields]
