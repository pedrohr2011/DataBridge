import re


STATUS_MAP = {
    "ativo": "active",
    "active": "active",
    "inativo": "inactive",
    "inactive": "inactive",
    "em atendimento": "in_progress",
    "in progress": "in_progress",
    "pendente": "pending",
    "pending": "pending",
}


def normalize_phone(value: str, country_code: str = "+55") -> str:
    digits = re.sub(r"\D+", "", value or "")
    if not digits:
        return ""
    if digits.startswith("55"):
        return f"+{digits}"
    return f"{country_code}{digits}"


def normalize_status(value: str) -> str:
    clean = " ".join((value or "").strip().lower().split())
    return STATUS_MAP.get(clean, clean.replace(" ", "_"))
