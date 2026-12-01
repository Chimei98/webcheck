# webcheck
 
>A Python CLI that audits a website's HTTP security headers and cookies, and reports what is missing, weak or invalid. TLS checks are planned.

---

## Purpose
 
Misconfigured security headers are one of the most common findings in web security assessments (OWASP Top 10 — A05: Security Misconfiguration). They are cheap to fix, but easy to forget. `webcheck` makes them visible in one command.
 
## Demo
 
```console
$ python -m webcheck http://localhost:8001
{
  "url": "http://localhost:8001/",
  "status": 200,
  "headers": {
    "strict-transport-security": {
      "present": false,
      "value": null,
      "status": "missing"
    },
    "content-security-policy": {
      "present": false,
      "value": null,
      "status": "missing"
    },
    "x-content-type-options": {
      "present": true,
      "value": "nosniff",
      "status": "ok"
    },
    "x-frame-options": {
      "present": true,
      "value": "deny",
      "status": "ok"
    },
    "referrer-policy": {
      "present": true,
      "value": "unsafe-url",
      "status": "weak"
    },
    "permissions-policy": {
      "present": false,
      "value": null,
      "status": "missing"
    }
  },
  "cookies": [
    {
      "name": "session",
      "secure": "ok",
      "httponly": "ok",
      "samesite": "ok"
    },
    {
      "name": "theme",
      "secure": "ok",
      "httponly": "missing",
      "samesite": "ok"
    },
    {
      "name": "tracker",
      "secure": "missing",
      "httponly": "missing",
      "samesite": "invalid"
    },
    {
      "name": "remember",
      "secure": "ok",
      "httponly": "ok",
      "samesite": "weak"
    }
  ]
}
```
 
## What it checks
### Headers
 
| Header | Protects against | `ok` when |
|:--|:--|:--|
| `Strict-Transport-Security` | Protocol downgrade, SSL stripping | present (`max-age` check: planned) |
| `Content-Security-Policy` | XSS, data injection | present (policy analysis: planned) |
| `X-Content-Type-Options` | MIME sniffing | `nosniff` |
| `X-Frame-Options` | Clickjacking | `DENY` or `SAMEORIGIN` |
| `Referrer-Policy` | Leaking URLs to third parties | `no-referrer`, `same-origin`, `strict-origin` or `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Abuse of browser features (camera, mic, etc.) | present |

### Cookies

Each `Set-Cookie` in the response is parsed and checked individually.

| Attribute | Protects against | `ok` when | Otherwise |
|---|---|---|---|
| `Secure` | Cookie sent over plain HTTP (sniffing, MITM) | present | `missing` |
| `HttpOnly` | Cookie theft via XSS (`document.cookie`) | present | `missing` |
| `SameSite` | CSRF | `Strict` or `Lax`; `None` together with `Secure` | `weak` if absent; `invalid` if `None` without `Secure` or unknown value |

A missing `SameSite` is reported as `weak` rather than `ok`: some browsers default to `Lax`, but the server should not rely on that. 

Status values:
 
- `ok`: present with a secure value
- `weak`: valid, but leaks information (e.g. `Referrer-Policy: unsafe-url`)
- `invalid`: value not recognised by browsers
- `missing`: header not sent
- `present`: header sent, value not validated yet
## Installation
 
```bash
git clone https://github.com/Chimei98/webcheck.git
cd webcheck
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
 
- Requires Python 3.10+.
 
## Usage
 
```bash
python -m webcheck <url>
```
 
Try it locally without accessing anyone's server:
 
```bash
python scripts/demo_server.py
python -m webcheck http://localhost:8001
```
---
## Design
 
- `fetch.py` does network I/O only. `checks.py` is pure logic: it takes a dict of headers and returns a result. This keeps every check unit-testable without a network.
- Header names and values are normalised (case, whitespace) before comparison, because browsers treat them case-insensitively.
- "Valid" is not the same as "secure": `Referrer-Policy: unsafe-url` is a valid value but is reported as `weak`. `origin` and `origin-when-cross-origin` are also `weak`, because they send the origin even on HTTPS → HTTP navigation.
- `Referrer-Policy` may contain a comma-separated fallback list; like a browser, `webcheck` evaluates the last recognised value.
- `Set-Cookie` headers are read with `resp.raw.headers.getlist("Set-Cookie")` instead of `resp.headers`. `requests` merges repeated headers with `", "`, which breaks cookies whose `Expires` date contains a comma.
## Testing
 
```bash
python -m pytest -v
```
 
Tests never make network requests.

---

## Responsible use
 
>Only scan systems you own or have explicit written permission to test. This tool sends ordinary GET requests, but unauthorised scanning may still be illegal in your jurisdiction.

---

## Checkpoints
 
- [x] v0.1: fetch + security header presence, JSON output
- [x] v0.2: per-header status (`ok` / `weak` / `invalid` / `missing`), case-insensitive values, `Referrer-Policy` lists
- [x] **v0.3** — cookie checks (`Secure`, `HttpOnly`, `SameSite`), one result per cookie
- ...
## Limitations
 
- Analyses a single URL; does not crawl.
- CSP is checked for presence only, not for weak directives (e.g. `unsafe-inline`). 
- Cookie checks cover `Secure`, `HttpOnly` and `SameSite` only. `__Host-`/`__Secure-` prefixes, `Domain`, `Path` and expiry are not validated yet.

---

## Development notes

> I designed and implemented the header-validation logic, including the decision to assess header *values* (not just presence) and to distinguish valid-but-weak configurations. Development followed a test-first workflow. I used an AI assistant for code review and project scaffolding, the same way I'd use a senior reviewer.

---

## References
 
- [OWASP Secure Headers Project](https://owasp.org/www-project-secure-headers/)
- [MDN — HTTP headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)
- [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie)
## License
 
MIT
 