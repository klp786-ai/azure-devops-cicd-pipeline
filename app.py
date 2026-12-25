"""Small web app for the Azure DevOps lab. Uses only the Python standard library."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "1.1.0"


def health():
    return {
        "status": "ok",
        "version": VERSION,
        "environment": os.environ.get("APP_ENV", "local"),
    }


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        found = self.path == "/health"
        body = json.dumps(health() if found else {"error": "try /health"}).encode()
        self.send_response(200 if found else 404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    print(f"Listening on http://127.0.0.1:{port}/health", flush=True)
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
