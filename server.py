#!/usr/bin/env python3
"""
System Overflow — Web Novel Server
Serves static HTML files from the public/ directory.
"""
import http.server
import socketserver
import os
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8502
BASE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(BASE, "public")

os.chdir(PUBLIC)

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=PUBLIC, **kw)
    def log_message(self, fmt, *a):
        print(f"[{self.log_date_time_string()}] {a[0]} {a[1]} {a[2]}")

print(f"╔══════════════════════════════════════╗")
print(f"║  SYSTEM OVERFLOW — Web Novel Server  ║")
print(f"║  Serving: {PUBLIC}")
print(f"║  URL:     http://0.0.0.0:{PORT}")
print(f"╚══════════════════════════════════════╝")

with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    httpd.serve_forever()
