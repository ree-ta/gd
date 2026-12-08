import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.request

class GDProxy(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_cors()
        self.end_headers()

    def do_GET(self):
        self.send_response(200)
        self.send_cors()
        self.end_headers()
        self.wfile.write(b"GD Proxy Active")

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length)
        
        target = f"https://boomlings.com{self.path}"
        if "boomlings.com" in self.path:
            target = self.path[self.path.find("http"):]

        req = urllib.request.Request(
            target,
            data=body,
            headers={
                "User-Agent": "",
                "Content-Type": "application/x-www-form-urlencoded"
            },
            method="POST"
        )
        try:
            with urllib.request.urlopen(req) as resp:
                data = resp.read()
                self.send_response(resp.status)
                self.send_cors()
                self.end_headers()
                self.wfile.write(data)
        except Exception as e:
            self.send_response(502)
            self.send_cors()
            self.end_headers()
            self.wfile.write(str(e).encode())

    def send_cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")

port = int(os.environ.get("PORT", 10000))
HTTPServer(("0.0.0.0", port), GDProxy).serve_forever()
