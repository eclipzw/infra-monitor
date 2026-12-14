from urllib.parse import urlsplit
import os
import csv
import json
from collections import deque
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE_DIR = Path(__file__).resolve().parent


def read_logs(filename, limit=200):
    path = BASE_DIR / "logs" / filename

    if not path.exists():
        return []

    with path.open(encoding="utf-8", newline="") as file:
        rows = csv.DictReader(file)
        return list(deque(rows, maxlen=limit))


class DashboardHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if urlsplit(self.path).path == "/api/status":
            checks = read_logs("checks.csv")
            incidents = read_logs("incidents.csv", 30)

            latest = {}

            for check in checks:
                latest[check["service"]] = check

            data = {
                "services": list(latest.values()),
                "history": checks,
                "incidents": incidents
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(json.dumps(data).encode("utf-8"))

        elif urlsplit(self.path).path == "/":
            path = BASE_DIR / "dashboard.html"

            if path.exists():
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(path.read_bytes())
            else:
                self.send_error(404)

        else:
            self.send_error(404)


if __name__ == "__main__":
    print("Dashboard API: http://127.0.0.1:8080/api/status")
    server = ThreadingHTTPServer((os.getenv("DASHBOARD_HOST", "127.0.0.1"), 8080), DashboardHandler)
    server.serve_forever()


