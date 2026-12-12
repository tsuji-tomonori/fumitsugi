import json
import shlex
from contextlib import contextmanager
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from packages.backend.src.api import app
from packages.backend.src.wiki import Wiki
from packages.database.src.store import Objects, transaction


@pytest.fixture
def wiki(tmp_path, monkeypatch):
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "objects"))
    with transaction(write=True) as db:
        yield Wiki(db, Objects(), "owner")


@pytest.fixture(autouse=True)
def evidence_case(request):
    if request.config.getoption("xmlpath"):
        command = shlex.join(["python", "-m", "pytest", *map(str, request.config.invocation_params.args)])
        request.node.user_properties.extend([("nodeid", request.node.nodeid), ("command", command)])


def pytest_assertion_pass(item, lineno, orig, expl):
    if item.config.getoption("xmlpath"):
        actual = expl.splitlines()[0]
        item.user_properties.append(("observation", f"L{lineno} {orig} → {actual[:400]}"))


@pytest.fixture
def expected_error(request):
    @contextmanager
    def check(error_type, **options):
        with pytest.raises(error_type, **options) as caught:
            yield caught
        error = caught.value
        detail = str(error).partition("\n")[0][:200]
        request.node.user_properties.append(("observation", f"期待した例外 {caught.typename} → {detail}"))

    return check


@pytest.fixture
def client(tmp_path, monkeypatch, request):
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-test-origin")
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "wiki.db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "objects"))
    monkeypatch.delenv("DSQL_HOST", raising=False)

    from packages.tools.testing.http_trace import trace

    counter = 0

    async def observed(scope, receive, send):
        nonlocal counter
        raw = bytearray()
        response = bytearray()
        route_info = None
        binary = False

        async def incoming():
            msg = await receive()
            raw.extend(msg.get("body", b""))
            return msg

        async def record(message):
            nonlocal route_info, binary
            if message["type"] == "http.response.start" and (route := scope.get("route")):
                method, path, status = scope["method"], route.path_format, message["status"]
                route_info = [method, path, status]
                binary = "/attachments/" in path and status == 200
                request.node.user_properties.extend(
                    [
                        ("http_response", json.dumps([method, path, status])),
                        ("observation", f"{method} {path} → HTTP {status}"),
                    ]
                )
            if message["type"] == "http.response.body":
                response.extend(message.get("body", b""))
            await send(message)

        await app(scope, incoming, record)
        if route_info:
            counter += 1
            request.node.user_properties.append(("http_trace", trace(counter, route_info, raw, response, binary)))

    try:
        with TestClient(observed) as session:
            yield session
    finally:
        app.dependency_overrides.clear()


def pytest_addoption(parser):
    parser.addoption("--write-test-plan", metavar="PATH", help="収集した全ケースのIDを保存する")


def pytest_collection_finish(session):
    if path := session.config.getoption("--write-test-plan"):
        Path(path).write_text(
            json.dumps(sorted(item.nodeid for item in session.items), ensure_ascii=False), encoding="utf-8"
        )
