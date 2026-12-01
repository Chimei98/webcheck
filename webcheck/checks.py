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


def parse_set_cookie(raw):
    raw = raw.strip().lower()
    data = {
        "name": "...",
        "secure": False,
        "httponly": False,
        "samesite": None,
    }
    parts = raw.split(";")
    part1 = parts[0].strip()
    if "=" in part1:
        data["name"] = part1.split("=")[0].strip()
        for part in parts[1:]:
            if "secure" in part:
                data["secure"] = True
            if "httponly" in part:
                data["httponly"] = True
            if "samesite" in part:
                data["samesite"] = part.split("=")[1].strip()

    return data

def check_cookies(raw_cookies):

    results = []

    for raw in raw_cookies:
        cookie = parse_set_cookie(raw)
        result = {"name": cookie["name"]}

        if cookie["secure"]:
            result["secure"] = "ok"
        else:
            result["secure"] = "missing"

        if cookie["httponly"]:
            result["httponly"] = "ok"
        else:
            result["httponly"] = "missing"

        result["samesite"] = _samesite_status(cookie["samesite"], cookie["secure"])
        results.append(result)
    return results

def _samesite_status(_samesite, secure):
    if _samesite is None:
        return "weak"

    _samesite = _samesite.strip().lower()

    if _samesite in ("strict", "lax"):
        return "ok"
    if _samesite == "none" and secure:
        return "ok"
    else:
        return "invalid"