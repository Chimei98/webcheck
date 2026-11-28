from webcheck.checks import SECURITY_HEADERS, check_headers


def test_all_headers_reported():
    result = check_headers({})
    assert set(result) == set(SECURITY_HEADERS)


def test_missing_header():
    result = check_headers({})
    assert result["content-security-policy"] == {
        "present": False, "value": None, "status": "missing"
    }


def test_header_name_case_insensitive():
    result = check_headers({"X-FRAME-OPTIONS": "DENY"})
    assert result["x-frame-options"]["present"] is True


def test_value_case_insensitive():
    result = check_headers({"X-Frame-Options": "deny"})
    assert result["x-frame-options"]["status"] == "ok"


def test_invalid_value():
    result = check_headers({"X-Content-Type-Options": "sniff"})
    assert result["x-content-type-options"]["status"] == "invalid"


def test_valid_but_weak_value():
    result = check_headers({"Referrer-Policy": "unsafe-url"})
    assert result["referrer-policy"]["status"] == "weak"


def test_referrer_policy_list_uses_last_known_value():
    result = check_headers({"Referrer-Policy": "no-referrer, strict-origin-when-cross-origin"})
    assert result["referrer-policy"]["status"] == "ok"


def test_unvalidated_header_is_present():
    result = check_headers({"Strict-Transport-Security": "max-age=31536000"})
    assert result["strict-transport-security"]["status"] == "present"