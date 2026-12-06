"""Vercel Serverless Function: POST /api/demo."""
import json
from http.server import BaseHTTPRequestHandler
from vercel_helpers import send_json
from tests_and_bench import demo


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length) or b"{}")
            send_json(self, demo(int(body["capacity"]), body["ops"]))
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as e:
            send_json(self, {"error": str(e)}, code=400)
