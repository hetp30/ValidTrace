import json
from pathlib import Path
import tempfile
from threading import Thread
import unittest
from urllib.error import HTTPError
from urllib.request import Request, build_opener, ProxyHandler
from wsgiref.simple_server import make_server

from backend.app import workspace


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "data.sqlite3"
        self.start()
        self.addCleanup(self.stop)

    def start(self):
        self.server = make_server("127.0.0.1", 0, workspace(self.path))
        self.thread = Thread(target=self.server.serve_forever)
        self.thread.start()

    def stop(self):
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()

    def request(self, path, body=None, **headers):
        url = f"http://127.0.0.1:{self.server.server_port}{path}"
        request = Request(url, body, {"Content-Type":"application/json", **headers})
        try:
            response = build_opener(ProxyHandler({})).open(request, timeout=3)
        except HTTPError as exc:
            response = exc
        with response:
            return response.status, response.read()

    def test_dashboard_and_health(self):
        status, html = self.request("/")
        self.assertEqual(status, 200)
        self.assertIn(b"/api/projects", html)
        health = json.loads(self.request("/api/health")[1])
        self.assertEqual(health["analysis"], "portable")
        self.assertEqual(health["native_z3"], "unavailable")

    def test_project_survives_restart(self):
        self.assertEqual(json.loads(self.request("/api/projects")[1]), [])
        status, record = self.request("/api/projects", b'{"name":"Sample project"}')
        self.assertEqual(status, 201)
        self.stop()
        self.start()
        self.assertEqual(json.loads(self.request("/api/projects")[1]), [json.loads(record)])

    def test_rejections(self):
        for body, headers, status in [(b"{}",{},422),(b"x"*4097,{},413),
            (b"{}",{"Origin":"https://example.invalid"},403),
            (b"{}",{"Host":"example.invalid"},403),(b"{}",{"Content-Type":"text/plain"},415)]:
            with self.subTest(status=status):
                self.assertEqual(self.request("/api/projects", body, **headers)[0], status)

    def test_analysis_unavailable(self):
        self.assertEqual(self.request("/api/analysis", b"{}")[0], 503)

