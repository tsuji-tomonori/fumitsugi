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
        if (executed := getattr(item, "_checked_http_assertions", None)) is not None:
            executed.append(orig)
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

    from packages.tools.testing.http_trace import observe

    observed = observe(app, request.node.user_properties)
    try:
        with TestClient(observed) as session:
            yield session
    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def checked_http(client, request):
    from packages.tools.testing.http_trace import EXECUTED_ASSERTIONS, OPERATIONS, digest

    def check(key, path):
        operation = OPERATIONS[key]
        before = len(request.node.user_properties)
        response = client.request(operation.route[0], path)
        (recorded,) = [value for item, value in request.node.user_properties[before:] if item == "http_trace"]
        record = json.loads(recorded)
        observed_status = response.status_code
        assert record["route"] == list(operation.route)
        body = response.json()
        if key == "empty-rules":
            predicate = body == []
        elif key == "rule-approve":
            fixture_actor = "lead"
            predicate = body.get("approved_by") == fixture_actor
        else:
            detail = body.get("detail")
            predicate = isinstance(detail, str) and bool(detail)
        request.node._checked_http_assertions = executed = []
        try:
            assert observed_status == operation.route[2]
            assert predicate
        finally:
            del request.node._checked_http_assertions
        if not request.config.getoption("xmlpath"):
            return
        if tuple(executed) != EXECUTED_ASSERTIONS:
            raise ValueError("操作別に実行した検査式がありません。")
        receipt = dict(
            key=key,
            number=record["number"],
            digest=digest(recorded),
            status=observed_status,
            predicate=predicate,
            assertions=executed,
        )
        request.node.user_properties.append(("http_assertion", json.dumps(receipt)))

    return check


def pytest_addoption(parser):
    parser.addoption("--write-test-plan", metavar="PATH", help="収集した全ケースのIDを保存する")


def pytest_collection_finish(session):
    if path := session.config.getoption("--write-test-plan"):
        Path(path).write_text(
            json.dumps(sorted(item.nodeid for item in session.items), ensure_ascii=False), encoding="utf-8"
        )
