from http.server import HTTPServer, SimpleHTTPRequestHandler

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("X-Frame-Options", "deny")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "unsafe-url")
        super().end_headers()

if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
