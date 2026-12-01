import json
import sys

from webcheck.fetch import fetch
from webcheck.checks import check_headers
from webcheck.checks import check_cookies

def main() -> int:
    if len(sys.argv) != 2:
        print("uso: python -m webcheck <url>", file=sys.stderr)
        return 2
    resp = fetch(sys.argv[1])
    raw_cookies = resp.raw.headers.getlist("Set-Cookie")
    cookies = check_cookies(raw_cookies)
    result = {
        "url": resp.url,
        "status": resp.status_code,
        "headers": check_headers(dict(resp.headers)),
        "cookies": cookies,
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())