from webcheck.checks import parse_set_cookie, check_cookies


def test_parse_good_cookie():
    result = parse_set_cookie("session=abc; Secure; HttpOnly; SameSite=Strict")
    assert result == {"name": "session", "secure": True, "httponly": True, "samesite": "strict"}

def test_parse_case_insensitive():
    result = parse_set_cookie("a = 1; SECURE; httpOnly; SameSite=LAX")
    assert result["samesite"] == "lax"
    assert result["httponly"] is True
    assert result["secure"] is True

def test_parse_no_attributes():
    result = parse_set_cookie("a=1")
    assert result == {"name": "a", "secure": False, "httponly": False, "samesite": None}

def test_parse_expires_with_comma():
    result = parse_set_cookie("remember=1; Expires=Wed, 09 Jun 2027 10:18:14 GMT; Secure; HttpOnly")
    assert result["samesite"] is None

def test_check_missing_samesite_is_weak():
    result = check_cookies(["a=1; Secure"])
    assert result[0]["samesite"] == "weak"

def test_check_none_without_secure_is_invalid():
    result = check_cookies(["a = 1; SameSite=None"])
    assert result[0]["samesite"] == "invalid"

def test_check_empty_list():
    assert check_cookies([]) == []
