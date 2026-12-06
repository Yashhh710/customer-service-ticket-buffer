"""Tiny web server (Python standard library only).  Run:  python app.py  then open http://localhost:8000"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
from tests_and_bench import run_tests, run_benchmark, demo

HERE = Path(__file__).resolve().parent


class Handler(BaseHTTPRequestHandler):
    def send(self, body, kind="application/json", code=200):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def send_audio(self, data):
        """Serve MP3 with HTTP Range support (Safari will not play audio without it)."""
        size, start, end, code = len(data), 0, len(data) - 1, 200
        rng = self.headers.get("Range", "")
        if rng.startswith("bytes=") and "," not in rng:
            a, _, b = rng[6:].partition("-")
            try:
                if a == "":
                    start = max(size - int(b), 0)
                else:
                    start = int(a)
                    end = min(int(b), size - 1) if b else size - 1
                code = 206
            except ValueError:
                pass
            if code == 206 and (start > end or start >= size):
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{size}")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
        chunk = data[start:end + 1]
        self.send_response(code)
        self.send_header("Content-Type", "audio/mpeg")
        self.send_header("Accept-Ranges", "bytes")
        if code == 206:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(len(chunk)))
        self.end_headers()
        self.wfile.write(chunk)

    def do_GET(self):
        if self.path == "/":
            self.send((HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/case-study.png":
            self.send((HERE / "case-study.png").read_bytes(), "image/png")
        elif self.path.startswith("/models/") and urlsplit(self.path).path.endswith(".mp3"):
            p = (HERE / unquote(urlsplit(self.path).path).lstrip("/")).resolve()
            if p.is_file() and p.is_relative_to((HERE / "models").resolve()):
                self.send_audio(p.read_bytes())
            else:
                self.send({"error": "not found"}, code=404)
        elif self.path == "/api/tests":
            self.send(run_tests())
        elif self.path == "/api/benchmark":
            self.send(run_benchmark())
        else:
            self.send({"error": "not found"}, code=404)

    def do_POST(self):
        if self.path != "/api/demo":
            return self.send({"error": "not found"}, code=404)
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        try:
            self.send(demo(int(body["capacity"]), body["ops"]))
        except (ValueError, KeyError) as e:
            self.send({"error": str(e)}, code=400)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("Open http://localhost:8000")
    ThreadingHTTPServer(("", 8000), Handler).serve_forever()