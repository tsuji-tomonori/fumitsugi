import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from fastapi import Request
from fastapi.testclient import TestClient

from packages.backend.src.api import app, principal


def browser_actor(request: Request):
    accounts = {
        "Bearer browser-fixture": ("browser-user", True, True),
        "Bearer review-fixture": ("reviewer", False, True),
        "Bearer reader-fixture": ("reader", False, False),
    }
    return accounts[request.headers["authorization"]]


app.dependency_overrides[principal] = browser_actor
api = TestClient(app)


class Portal(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory="packages/frontend/dist", **kwargs)

    def forward(self):
        size = int(self.headers.get("Content-Length", 0))
        response = api.request(
            self.command,
            self.path,
            content=self.rfile.read(size),
            headers={"Content-Type": "application/json", "Authorization": self.headers.get("Authorization", "")},
        )
        self.send_response(response.status_code)
        self.send_header("Content-Type", response.headers.get("content-type", "application/json"))
        self.end_headers()
        self.wfile.write(response.content)

    do_POST = forward
    do_PUT = forward

    def do_GET(self):
        path = urlsplit(self.path).path
        if path.startswith("/api/"):
            self.forward()
        elif path == "/auth.json":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(json.dumps({"client": "test", "domain": "http://localhost"}).encode())
        else:
            super().do_GET()


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8042), Portal).serve_forever()
