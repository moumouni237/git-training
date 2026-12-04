"""Tests de base : /health repond OK, la page d'accueil repond, le reste est introuvable."""
import importlib.util
import threading
import unittest
import urllib.error
import urllib.request
from http.server import HTTPServer
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "portal" / "app.py"
_spec = importlib.util.spec_from_file_location("portal_app", APP)
app = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(app)


def _get(path):
    server = HTTPServer(("127.0.0.1", 0), app.PortalHandler)
    thread = threading.Thread(target=server.handle_request, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_port}{path}"
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                return response.status, response.read()
        except urllib.error.HTTPError as err:
            return err.code, err.read()
    finally:
        thread.join(5)
        server.server_close()


class TestPortal(unittest.TestCase):
    def test_health(self):
        self.assertEqual(_get("/health"), (200, b"OK"))

    def test_home_responds(self):
        status, body = _get("/")
        self.assertEqual(status, 200)
        self.assertTrue(body)

    def test_unknown_path(self):
        self.assertEqual(_get("/inconnu")[0], 404)


if __name__ == "__main__":
    unittest.main()
