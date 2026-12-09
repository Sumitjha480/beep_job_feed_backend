"""Minimal standard-library HTTP server for the job feed."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobFeedHandler(BaseHTTPRequestHandler):
    jobs = []

    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/jobs":
            self.send_error(404, "Not found")
            return

        params = parse_qs(request.query)
        city = params.get("city", [None])[0]
        role = params.get("q", [None])[0]
        fresher_value = params.get("fresher_only", ["true"])[0].strip().casefold()
        fresher_only = fresher_value not in {"false", "0", "no"}

        body = json.dumps(
            search(self.jobs, city=city, role_contains=role, fresher_only=fresher_only)
        ).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    JobFeedHandler.jobs = load(DATA_FILE)
    server = ThreadingHTTPServer(("127.0.0.1", 8000), JobFeedHandler)
    print("Serving job feed at http://127.0.0.1:8000/jobs")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()



