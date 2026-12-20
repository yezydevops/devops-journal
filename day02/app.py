#!/usr/bin/env python3
import os
import signal
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = int(os.environ.get("PORT", "8000"))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"hello from app.py\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    # The default log_message already writes one line per request to stderr.


def crash(signum, frame):
    raise RuntimeError("simulated crash: CRASH_AFTER elapsed")


crash_after = int(os.environ.get("CRASH_AFTER", "0"))
if crash_after > 0:
    signal.signal(signal.SIGALRM, crash)
    signal.alarm(crash_after)

server = HTTPServer((HOST, PORT), Handler)
print(f"listening on {HOST}:{PORT}", file=sys.stderr, flush=True)
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("stopped by Ctrl+C", file=sys.stderr, flush=True)
