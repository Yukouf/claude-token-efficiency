"""Discount codes. Percent values are whole percentages (10 means 10%)."""

CODES = {
    "WELCOME10": {"type": "percent", "value": 10},
    "SPRING20": {"type": "percent", "value": 20},
    "FIVEOFF": {"type": "fixed", "value": 5},
}


def lookup(code: str | None):
    if not code:
        return None
    return CODES.get(code.strip().upper())
