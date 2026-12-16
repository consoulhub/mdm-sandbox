"""A tiny web app for the consoulhub app-server run (spokes-mcp T-0092). Standard library only."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

COMMIT = os.environ.get("COMMIT", "unknown")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body, ctype = json.dumps({"ok": True}).encode(), "application/json"
        else:
            body = (
                "<!doctype html><meta charset=utf-8><title>consoulhub sandbox app</title>"
                "<h1>consoulhub sandbox app</h1><p>Served from its own server, behind Caddy.</p>"
                "<p>Marker: ch-app-t0092</p>"
            ).encode()
            ctype = "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
