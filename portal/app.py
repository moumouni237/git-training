"""Portail du ministere (lab) : banniere sur / et controle de sante sur /health."""
from http.server import BaseHTTPRequestHandler, HTTPServer


class PortalHandler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, b"OK")
        elif self.path == "/":
            self._send(200, b"Premiere modification du projet groupe 5")
        else:
            self._send(404, b"Not Found")


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), PortalHandler).serve_forever()
