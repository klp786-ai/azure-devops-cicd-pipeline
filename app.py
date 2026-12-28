"""Small web app for the CI/CD lab. Uses only the Python standard library."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = "1.1.0"
# Azure App Service sets this variable, so the app knows where it is running.
ON_AZURE = "WEBSITE_SITE_NAME" in os.environ


def health():
    return {
        "status": "ok",
        "version": VERSION,
        "environment": os.environ.get("APP_ENV", "azure" if ON_AZURE else "local"),
    }


def home_page():
    info = health()
    return (
        "<!DOCTYPE html><title>CI/CD lab</title>"
        "<body style='font-family:sans-serif;text-align:center;margin-top:15vh'>"
        "<h1>Welcome from Kalpana's CI/CD pipeline</h1>"
        f"<p>Version {info['version']}, running in {info['environment']}</p>"
        "<p><a href='/health'>Health check</a></p>"
    )


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.reply(200, "text/html; charset=utf-8", home_page())
        elif self.path == "/health":
            self.reply(200, "application/json", json.dumps(health()))
        else:
            self.reply(404, "application/json", json.dumps({"error": "not found"}))

    def reply(self, status, content_type, text):
        body = text.encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    host = "0.0.0.0" if ON_AZURE else "127.0.0.1"
    port = int(os.environ.get("PORT", "8000" if ON_AZURE else "8080"))
    print(f"Listening on {host}:{port}", flush=True)
    ThreadingHTTPServer((host, port), Handler).serve_forever()
