"""Vercel Serverless Function: GET /api/tests."""
from http.server import BaseHTTPRequestHandler
from vercel_helpers import send_json
from tests_and_bench import run_tests


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        send_json(self, run_tests())
