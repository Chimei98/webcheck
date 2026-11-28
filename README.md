# WEBCHECK
> A Python CLI that audits a website's HTTP security headers, cookie flags and TLS configuration — and tells you what's missing, what's weak, and why it matters.
---

# Purpose
Misconfigured security headers are one of the most common findings in web security assessments (OWASP Top 10 — A05: Security Misconfiguration). They are cheap to fix, but easy to forget. webcheck makes them visible in one command.

### Demo
```
$ python -m webcheck http://localhost:8001
{
  "url": "http://localhost:8001/",
  "status": 200,
  "headers": {
    "x-frame-options":  {"present": true,  "value": "deny",       "status": "ok"},
    "referrer-policy":  {"present": true,  "value": "unsafe-url", "status": "weak"},
    "content-security-policy": {"present": false, "value": null,  "status": "missing"}
  }
}
```
---
# What it checks?
| Header                      |               Protects against                |                                       `ok` when |
|:----------------------------|:---------------------------------------------:|------------------------------------------------:|
| `Strict-Transport-Security` |       Protocol downgrade, SSL stripping       |                present (max-age check: planned) |
| `Content-Security-Policy`   |              XSS, data injection              |              present (policy analysis: planned) |
| `X-Content-Type-Options`    |                 MIME sniffing                 |                                       `nosniff` |
| `X-Frame-Options`           |                 Clickjacking                  |                          `DENY` or `SAMEORIGIN` |
| `Referrer-Policy `            |         Leaking URLs to third parties         | not `unsafe-url` / `no-referrer-when-downgrade` |
|` Permissions-Policy`          | Abuse of browser features (camera, mic, etc.) |                present |

- Status values: `ok` - `weak`- `invalid` - `missing` - `present`

---

## Installation
```commandline
git clone https://github.com/Chimei98/webcheck.git
cd webcheck
python -m venv && source .venv/bin/activate
pip install -r requirements.txt
```
- Requires Python 3.10+
---
## Usage
```commandline
python -m webcheck <url>
```
Try it locally without accessing anyone's server:
```commandline
python scripts/test_server.py
python -m webcheck http://localhost:8001
```

### Design
- `fetch.py` does network I/O only. `checks.py` is pure logic: it takes a dict of headers and returns a result. This keeps every check unit-testable without a network.
- Header names and values are normalised (case, whitespace) before comparison, because browsers treat them case-insensitively.
- "Valid" is not the same as "secure": `Referrer-Policy: unsafe-url` is a valid value but is reported as weak.

### Testing
```commandline
pyhton -m pytest -v
```
Tests never make network requets.

---
### Responsible use
> Only scan systems you own or have explicit written permission to test. This tool sends ordinary GET requests, but unauthorised scanning may still be illegal in your jurisdiction.

### Limitations
- Analayses a single URL; does not crawl
- CSP is checked for presence only, not for weak directives (e.g. `unsafe-inline`).

### References
- https://owasp.org/projects/secure-headers-project
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers
