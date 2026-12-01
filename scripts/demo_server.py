from http.server import HTTPServer, SimpleHTTPRequestHandler

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        # Headers
        self.send_header("X-Frame-Options", "deny")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "unsafe-url")
            # Cookies
        self.send_header("Set-Cookie", "session=abc123; Secure; HttpOnly; SameSite=Strict")
        self.send_header("Set-Cookie", "theme=dark; Secure; SameSite=Lax")
        self.send_header("Set-Cookie", "tracker=xyz; SameSite=None")
        self.send_header("Set-Cookie", "remember=1; Expires=Wed, 09 Jun 2027 10:18:14 GMT; Secure; HttpOnly")
        super().end_headers()

if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
