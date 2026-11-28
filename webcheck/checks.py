SECURITY_HEADERS = [
    "strict-transport-security",
    "content-security-policy",
    "x-content-type-options",
    "x-frame-options",
    "referrer-policy",
    "permissions-policy",
]

valid_values = {
    "x-frame-options": ["DENY", "SAMEORIGIN"],
    "x-content-type-options": ["nosniff"],
    "referrer-policy": [
        "no-referrer",
        "no-referrer-when-downgrade",
        "origin",
        "origin-when-cross-origin",
        "same-origin",
        "strict-origin",
        "strict-origin-when-cross-origin",
        "unsafe-url",
    ],
}

def check_headers(headers: dict[str, str]) -> dict:
    normalized_headers = {}

    for key, value in headers.items():
        normalized_headers[key.lower()] = value

    found_headers = [] # list that match in SECURITY_HEADERS
    missing_headers = []
    for x in SECURITY_HEADERS:
        if x in normalized_headers:
            found_headers.append(x)
        else:
            missing_headers.append(x)

    result = {
        "headers": found_headers,
        "missing_headers": missing_headers,
    }

    validation_results = {}
    for header in valid_values:
        if header in normalized_headers:
            real_value = normalized_headers.get(header)
            if real_value in valid_values[header]:
                validation_results[header] = True
            else:
                validation_results[header] = False
        else:
            validation_results[header] = None

    result["validation_results"] = validation_results

    return result