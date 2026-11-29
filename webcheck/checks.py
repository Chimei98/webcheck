SECURITY_HEADERS = [
    "strict-transport-security",
    "content-security-policy",
    "x-content-type-options",
    "x-frame-options",
    "referrer-policy",
    "permissions-policy",
]

VALID_VALUES = {
    "x-frame-options": {"deny", "sameorigin"},
    "x-content-type-options": {"nosniff"},
    "referrer-policy": {
        "no-referrer",
        "same-origin",
        "strict-origin",
        "strict-origin-when-cross-origin",
    },
}

WEAK_VALUES = {
    "referrer-policy": {
        "unsafe-url",
        "no-referrer-when-downgrade",
        "origin",
        "origin-when-cross-origin",
    },
}

def check_headers(headers: dict[str, str]) -> dict:
    normalized_headers = {k.lower(): v for k, v in headers.items()}

    result = {}

    for name in SECURITY_HEADERS:
        if name in normalized_headers:
            value = normalized_headers[name]
            result[name] = {
                "present": True,
                "value": value,
                "status": _status(name, value)
            }
        else:
            result[name] = {
                "present": False,
                "value": None,
                "status": "missing"
            }

    return result


def _status(name: str, value: str) -> str:
    if name not in VALID_VALUES:
        return "present"

    value = value.strip().lower()

    if name == "referrer-policy":
        value = value.split(',')
        for policy in reversed(value):
            if policy.strip() in VALID_VALUES[name]:
                return "ok"
            elif policy.strip() in WEAK_VALUES.get(name, set()):
                return "weak"
        return "invalid"

    if value in VALID_VALUES[name]:
        return "ok"

    elif value in WEAK_VALUES.get(name, set()):
        return "weak"

    else:
        return "invalid"