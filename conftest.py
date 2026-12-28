import json
import shlex
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from inspect import currentframe
from pathlib import Path
from threading import Thread, current_thread

import pytest
from fastapi.testclient import TestClient

from packages.backend.src.api import app
from packages.backend.src.wiki import Wiki
from packages.database.src.objects import Objects
from packages.database.src.store import transaction


@dataclass
class _HttpAssertionScope:
    item: pytest.Item
    thread: Thread
    number: int
    executed: list[str]
    active: bool = True


_HTTP_ASSERTION_SCOPE = ContextVar[_HttpAssertionScope | None]("http_assertion_scope", default=None)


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


def direct_assertion(item):
    code = getattr(getattr(item, "function", None), "__code__", None)
    frame = currentframe()
    try:
        while frame is not None:
            if frame.f_globals.get("__name__") == "_pytest.assertion.rewrite":
                return frame.f_back is not None and frame.f_back.f_code is code
            frame = frame.f_back
        return False
    finally:
        del frame


def pytest_assertion_pass(item, lineno, orig, expl):
    if item.config.getoption("xmlpath"):
        if direct_assertion(item):
            item.user_properties.append(("assertion_line", str(lineno)))
        scope = _HTTP_ASSERTION_SCOPE.get()
        if scope is not None and scope.active and scope.item is item and scope.thread is current_thread():
            scope.executed.append(orig)
            actual = f"true [HTTP {scope.number}]"
        else:
            actual = expl.splitlines()[0][:400]
        item.user_properties.append(("observation", f"L{lineno} {orig} → {actual}"))


@pytest.fixture
def coverage_samples():
    """合成の測定件数を、Coverage.pyが出す実行箇所と同じ形にする。"""

    def file(summary):
        lines = list(range(1, summary["num_statements"] + 1))
        branches = [[line, line + 1] for line in range(1, summary["num_branches"] + 1)]
        n, b = summary["covered_lines"], summary["covered_branches"]
        return {
            "summary": dict(summary),
            "executed_lines": lines[:n],
            "missing_lines": lines[n:],
            "excluded_lines": [],
            "executed_branches": branches[:b],
            "missing_branches": branches[b:],
        }

    return file


@pytest.fixture
def expected_error(request):
    @contextmanager
    def observe(line, error_type, options):
        with pytest.raises(error_type, **options) as caught:
            yield caught
        if line is not None and request.config.getoption("xmlpath"):
            request.node.user_properties.append(("expected_error_line", str(line)))
        error = caught.value
        detail = str(error).partition("\n")[0][:200]
        request.node.user_properties.append(("observation", f"期待した例外 {caught.typename} → {detail}"))

    def check(error_type, **options):
        code = getattr(getattr(request.node, "function", None), "__code__", None)
        frame = currentframe()
        try:
            caller = frame.f_back if frame is not None else None
            line = caller.f_lineno if caller is not None and caller.f_code is code else None
        finally:
            del frame
        return observe(line, error_type, options)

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
def http_assertions(request):
    from packages.tools.testing.http_trace import digest

    @contextmanager
    def capture(key, operation, recorded):
        record = json.loads(recorded)
        assert record["route"] == list(operation.route)
        executed = []
        # pytest の項目はスレッド間で共有され、ContextVar も別スレッドにコピーできる。
        scope = _HttpAssertionScope(request.node, current_thread(), record["number"], executed)
        token = _HTTP_ASSERTION_SCOPE.set(scope)
        try:
            yield
        finally:
            scope.active = False
            _HTTP_ASSERTION_SCOPE.reset(token)
        if request.config.getoption("xmlpath"):
            if tuple(executed) != operation.assertions:
                raise ValueError("操作別に実行した検査式がありません。")
            receipt = dict(
                key=key,
                number=record["number"],
                digest=digest(recorded),
                status=record["route"][2],
                predicate=True,
                assertions=executed,
            )
            request.node.user_properties.append(("http_assertion", json.dumps(receipt)))

    return capture


@pytest.fixture
def boundary_http_assertions(request, http_assertions):
    from packages.tools.testing.http_trace import boundary_operations

    def capture():
        operation = boundary_operations(request.node.nodeid)["boundary"]
        (recorded,) = [value for key, value in request.node.user_properties if key == "http_trace"]
        return http_assertions("boundary", operation, recorded)

    return capture


@pytest.fixture
def checked_response(client, request, http_assertions):
    from packages.tools.testing.http_trace import CASE_OPERATIONS

    @contextmanager
    def check(key, path, **options):
        operation = CASE_OPERATIONS[request.node.nodeid][key]
        before = len(request.node.user_properties)
        response = client.request(operation.route[0], path, **options)
        (recorded,) = [value for item, value in request.node.user_properties[before:] if item == "http_trace"]
        observed_status = response.status_code
        with http_assertions(key, operation, recorded):
            assert observed_status == operation.route[2]
            yield response

    return check


@pytest.fixture
def checked_http(checked_response):
    def check(key, path, verify=None, **options):
        with checked_response(key, path, **options) as response:
            if verify is not None:
                verify(response)
            else:
                body = response.json()
                if key == "empty-rules":
                    predicate = body == []
                elif key == "rule-approve":
                    fixture_actor = "lead"
                    predicate = body.get("approved_by") == fixture_actor
                else:
                    detail = body.get("detail")
                    predicate = isinstance(detail, str) and bool(detail)
                assert predicate
        return response

    return check


def pytest_addoption(parser):
    parser.addoption("--write-test-plan", metavar="PATH", help="収集した全ケースのIDを保存する")


def pytest_collection_finish(session):
    if path := session.config.getoption("--write-test-plan"):
        Path(path).write_text(
            json.dumps(sorted(item.nodeid for item in session.items), ensure_ascii=False), encoding="utf-8"
        )
