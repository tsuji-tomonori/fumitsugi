import base64
import hashlib
import json
import os
import secrets
from http.cookies import SimpleCookie
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlencode, urlsplit

from fastapi import Request
from fastapi.testclient import TestClient

from packages.backend.src import browser_session
from packages.backend.src.api import app, principal
from tests.e2e.model_fixture100 import install as install_model_fixture

PORT = int(os.environ.get("FUMITSUGI_TEST_PORT", "8042"))
ORIGIN = f"http://127.0.0.1:{PORT}"
CHALLENGES = {}


def browser_actor(request: Request):
    accounts = {
        "Bearer browser-fixture": ("browser-user", True, True),
        "Bearer review-fixture": ("reviewer", False, True),
        "Bearer editor-fixture": ("writer", False, False),
        "Bearer reader-fixture": ("reader", False, False),
        "Bearer document-recovery-reader-fixture": ("document-recovery-outsider", False, False),
        "Bearer reader-fixture-auditor": ("usage-auditor", True, False),
        "Bearer suspension-fixture": ("suspend-reviewer", False, True),
        "Bearer suspension-peer-fixture": ("suspend-peer", False, False),
    }
    subjects = {"Bearer login-fixture": "reader", "Bearer second-login-fixture": "second-reader"}
    if subject := subjects.get(request.headers.get("authorization")):
        request.scope["aws.event"] = {
            "requestContext": {"authorizer": {"jwt": {"claims": {"sub": subject, "token_use": "access"}}}}
        }
        return principal(request)
    account = accounts.get(request.headers.get("authorization"))
    if account is None:
        return principal(request)
    if account[0] == "reader":
        request.scope["aws.event"] = {
            "requestContext": {
                "authorizer": {"jwt": {"claims": {"sub": "reader", "username": "reader-fixture-contact"}}}
            }
        }
    request.scope["fumitsugi.test.actor"] = account[0]
    return account


app.dependency_overrides[principal] = browser_actor
install_model_fixture()
native_atomic = os.getenv("FUMITSUGI_NATIVE_GUIDE_ATOMIC") == "1"
if native_atomic:
    from tests.e2e.native_atomic_fixture100 import install as install_native_atomic

    install_native_atomic()

if os.environ.get("RECORD_BROWSER") == "1":
    from packages.tools.testing.browser_contract import observe

    api = TestClient(observe(app))
else:
    api = TestClient(app, raise_server_exceptions=not native_atomic)


class Portal(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory="packages/frontend/dist", **kwargs)

    def forward(self):
        size = int(self.headers.get("Content-Length", 0))
        response = api.request(
            self.command,
            self.path,
            content=self.rfile.read(size),
            headers={
                "Content-Type": "application/json",
                "X-Test-Screen": self.headers.get("X-Test-Screen", ""),
                "X-Test-Action": self.headers.get("X-Test-Action", ""),
                "Authorization": self.headers.get("Authorization", ""),
                "Cookie": self.headers.get("Cookie", ""),
                **(
                    {"X-Fumitsugi-Answer": self.headers["X-Fumitsugi-Answer"]}
                    if "X-Fumitsugi-Answer" in self.headers
                    else {}
                ),
            },
        )
        self.send_response(response.status_code)
        self.send_header("Content-Type", response.headers.get("content-type", "application/json"))
        if (
            self.command == "GET"
            and response.status_code == 200
            and (
                urlsplit(self.path).path == "/api/profile"
                or (
                    urlsplit(self.path).path.startswith("/api/documents/")
                    and "/attachments/" in urlsplit(self.path).path
                )
            )
        ):
            for name in ("Cache-Control", "Content-Disposition"):
                if name in response.headers:
                    self.send_header(name, response.headers[name])
        self.end_headers()
        self.wfile.write(response.content)

    def browser_login(self):
        event = {
            "headers": {
                "origin": self.headers.get("Origin", ""),
                "x-fumitsugi-origin": os.environ["ORIGIN_SECRET"],
            },
            "body": self.rfile.read(int(self.headers.get("Content-Length", 0))).decode(),
            "requestContext": {"http": {"method": self.command}},
        }
        response = browser_session.handler(event, None)
        self.send_response(response["statusCode"])
        for key, value in response["headers"].items():
            self.send_header(key, value)
        for cookie in response.get("cookies", []):
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        self.wfile.write(response["body"].encode())

    def do_POST(self):
        if self.path == "/login/session":
            return self.browser_login()
        if self.path == "/fixture/token":
            form = parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode())
            digest = hashlib.sha256(form["code_verifier"][0].encode()).digest()
            challenge = base64.urlsafe_b64encode(digest).decode().rstrip("=")
            saved, actor = CHALLENGES.pop(form["code"][0], (None, None))
            if saved != challenge:
                return self.send_error(400)
            self.send_response(200)
            self.end_headers()
            self.wfile.write(json.dumps({"access_token": actor}).encode())
            return
        self.forward()

    do_DELETE = browser_login
    do_PUT = forward

    def traced_app(self, expected):
        from packages.tools.ci.browser_trace import traced_app

        try:
            body = traced_app(expected)
        except ValueError:
            self.send_error(409)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/x-python; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Vary", "X-Test-Python-Trace")
        self.send_header("X-Test-Python-Trace", expected)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/app.py" and os.getenv("TRACE_BROWSER") == "1":
            if expected := self.headers.get("X-Test-Python-Trace"):
                self.traced_app(expected)
                return
        if path == "/fixture/oauth2/authorize":
            params = parse_qs(urlsplit(self.path).query)
            code = secrets.token_urlsafe(20)
            cookies = SimpleCookie(self.headers.get("Cookie", ""))
            account = "second-login-fixture" if "fixture_second_account" in cookies else "login-fixture"
            CHALLENGES[code] = params["code_challenge"][0], account
            self.send_response(302)
            self.send_header("Location", "/?" + urlencode({"code": code, "state": params["state"][0]}))
            self.end_headers()
        elif path == "/fixture/logout":
            self.send_response(302)
            self.send_header("Location", "/")
            self.end_headers()
        elif path.startswith("/api/"):
            self.forward()
        elif path == "/auth.json":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(json.dumps({"client": "test", "domain": ORIGIN + "/fixture"}).encode())
        else:
            super().do_GET()


if __name__ == "__main__":
    os.environ.update(
        PORTAL_URL=ORIGIN + "/",
        BROWSER_CLIENT="test",
        TOKEN_ENDPOINT=ORIGIN + "/fixture/token",
        ORIGIN_SECRET="browser-fixture-origin",
    )
    from packages.backend.src import directory
    from packages.database.src.store import transaction

    original_directory_request = directory.directory_request

    def synthetic_contact(payload, unavailable):
        if payload.get("operation") == "verified_contact":
            if payload != {
                "operation": "verified_contact",
                "subject": "reader",
                "username": "reader-fixture-contact",
            }:
                raise ValueError("合成の連絡先以外は照合しない。")
            return {"subject": "reader", "contact": "browser-contact@example.invalid"}
        return original_directory_request(payload, unavailable)

    directory.directory_request = synthetic_contact
    if os.environ.get("RECORD_BROWSER") == "1":
        from tests.e2e.trace99_invite import install

        install()
    with transaction(write=True) as db:
        if not db.get("profile", "reader"):
            db.put("profile", {"id": "reader", "name": "検証利用者", "display_name": "閲覧担当"})
    ThreadingHTTPServer(("127.0.0.1", PORT), Portal).serve_forever()
