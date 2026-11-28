import json
import sys

from webcheck.fetch import fetch
from webcheck.checks import check_headers

def main() -> int:
    if len(sys.argv) != 2:
        print("uso: python -m webcheck <url>", file=sys.stderr)
        return 2
    resp = fetch(sys.argv[1])
    result = {
        "url": resp.url,
        "status": resp.status_code,
        "headers": check_headers(dict(resp.headers)),
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())