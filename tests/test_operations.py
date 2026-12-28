"""障害の追跡と通知で扱うデータを確認する。"""

import base64
import gzip
import json
import logging
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import boto3

from packages.backend.src.operations import api_result, notify

FIXTURE_STREAM = "2026/12/25/fixture-stream[1][0123456789abcdef0123456789abcdef]"


def test_api_trace(caplog):
    """同じ認証セッションの操作を照合でき、ログにはトークンや認証クレーム原文が残らない。"""
    claims = {"sub": "private-user", "origin_jti": "session-for-test", "email": "private-address"}
    event = {"requestContext": {"authorizer": {"jwt": {"claims": claims}}}}
    with caplog.at_level(logging.INFO):
        api_result(event, SimpleNamespace(aws_request_id="00000000-0000-4000-a000-000000000001"), 200)
        api_result(event, SimpleNamespace(aws_request_id="00000000-0000-4000-a000-000000000002"), 503)
        api_result({}, None, 401)
    first, second, other = [json.loads(record.message) for record in caplog.records]
    assert first["session"] == second["session"] and len(first["session"]) == 24
    assert second["requestId"] == "00000000-0000-4000-a000-000000000002" and second["status"] == 503
    assert other["session"] is None
    assert caplog.records[1].levelno == logging.ERROR
    assert all(value not in caplog.text for value in claims.values())


def test_error_notification(monkeypatch):
    """障害通知からログを開ける。通知の対象はエラーの識別子と件数に限定する。"""
    client = Mock()
    monkeypatch.setattr(boto3, "client", lambda name, **kwargs: client)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    monkeypatch.setenv("DELIVERY_ARN", "test-flow")
    monkeypatch.setenv("FAILURE_LOG_GROUP", "/operations")
    batch = {"logGroup": "/operations", "logStream": FIXTURE_STREAM, "logEvents": []}

    def send(kind):
        data = json.dumps({**batch, "messageType": kind}).encode()
        notify({"awslogs": {"data": base64.b64encode(gzip.compress(data)).decode()}}, None)

    send("CONTROL_MESSAGE")
    send("DATA_MESSAGE")
    assert not client.start_execution.called
    batch["logEvents"] = [
        {
            "id": "first",
            "timestamp": 1000000,
            "message": json.dumps(
                {"level": "ERROR", "requestId": "00000000-0000-4000-a000-000000000001", "message": "private-text"}
            ),
        },
        {"id": "22", "message": "private-text"},
        {"id": "33", "message": "null"},
    ]
    send("DATA_MESSAGE")
    notice = client.start_execution.call_args.kwargs
    assert client.start_execution.call_count == 1 and notice["stateMachineArn"] == "test-flow"
    message = json.loads(notice["input"])["message"]
    assert "00000000-0000-4000-a000-000000000001" in message
    assert "private-text" not in message and "$2Foperations" in message
    assert "start$3D700000$26end$3D1300000" in message


def test_failure_batch_resume(monkeypatch):
    """通知を実行と相関IDで分け、一時障害後の再送では通知済みを飛ばして残りを届ける。"""
    from botocore.exceptions import ClientError

    first = "00000000-0000-4000-a000-000000000001"
    worker = "00000000-0000-4000-a000-000000000002"
    second = "00000000-0000-4000-a000-000000000003"
    third = "00000000-0000-4000-a000-000000000004"
    private = ("a" * 24, "fixture-document-body", "fixture-authorization-token")
    pending = []
    accepted = {}

    def message(event, trace, request_id, stamp, status=503):
        typed = dict(operation=event, trace=trace, requestId=request_id, session=private[0], status=status)
        return {
            "id": trace,
            "timestamp": stamp,
            "message": json.dumps(
                dict(level="ERROR", message=json.dumps(typed), document=private[1], authorization=private[2])
            ),
        }

    def deliver(*, stateMachineArn, name, input):
        assert stateMachineArn == "fixture-delivery"
        assert isinstance(name, str) and len(name) == 64
        pending.append(name)
        if name in accepted:
            raise ClientError({"Error": {"Code": "ExecutionAlreadyExists"}}, "StartExecution")
        if len(pending) == 2:
            raise ClientError({"Error": {"Code": "ThrottlingException"}}, "StartExecution")
        accepted[name] = json.loads(input)

    client = Mock()
    client.start_execution.side_effect = deliver
    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: client)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    monkeypatch.setenv("DELIVERY_ARN", "fixture-delivery")
    monkeypatch.setenv("FAILURE_LOG_GROUP", "/fixture/operations")
    batch = {
        "messageType": "DATA_MESSAGE",
        "logGroup": "/fixture/operations",
        "logStream": FIXTURE_STREAM,
        "logEvents": [
            message("api", first, first, 1000000),
            message("index", second, worker, 2000000),
            message("index", third, worker, 4000000),
            message("index", "00000000-0000-4000-a000-000000000005", worker, 5000000, status=200),
        ],
    }
    event = {"awslogs": {"data": base64.b64encode(gzip.compress(json.dumps(batch).encode())).decode()}}
    raised = False
    try:
        notify(event, None)
    except ClientError as exc:
        raised = exc.response["Error"]["Code"] == "ThrottlingException"
    assert raised, "[incident-resume] 一時障害を配送成功にしない"
    assert len(accepted) == 1 and len(pending) == 2
    notify(event, None)
    assert pending[0] == pending[2] and pending[1] == pending[3]
    assert len(pending) == 5 and len(accepted) == 3
    for payload, trace, request, bounds in zip(
        accepted.values(),
        (first, second, third),
        (first, worker, worker),
        ((700000, 1300000), (1700000, 2300000), (3700000, 4300000)),
        strict=True,
    ):
        assert list(payload) == ["message"]
        text = payload["message"]
        assert f"要求ID：{request}\n相関ID：{trace}\n" in text
        assert all(value not in text for value in private)
        assert "fixture-stream" in text and f"start$3D{bounds[0]}$26end$3D{bounds[1]}" in text
        assert all(value not in text for value in (first, worker, second, third) if value not in {trace, request})


def test_browser_session_exchange(monkeypatch):
    """ログイン元でコードを交換したときだけ画面専用Cookieを発行し、更新資格はブラウザーに返さない。"""
    from io import BytesIO
    from urllib.error import HTTPError, URLError
    from urllib.parse import parse_qs

    from packages.backend.src import browser_session as sessions

    for name, value in {
        "ORIGIN_SECRET": "fixture-origin",
        "PORTAL_URL": "https://wiki.example/",
        "TOKEN_ENDPOINT": "https://auth.example/token",
        "BROWSER_CLIENT": "client",
    }.items():
        monkeypatch.setenv(name, value)
    event = {
        "requestContext": {"http": {"method": "POST"}},
        "headers": {"origin": "https://wiki.example", "x-fumitsugi-origin": "fixture-origin"},
        "body": json.dumps({"code": "one-time", "verifier": "a" * 43}),
    }
    response = Mock(return_value=BytesIO(b'{"access_token":"sample","refresh_token":"refresh-example"}'))
    monkeypatch.setattr(sessions, "urlopen", response)
    result = sessions.handler(event, None)
    assert result["statusCode"] == 200 and json.loads(result["body"]) == {"access_token": "sample"}
    assert (
        sessions.proof("sample") in result["cookies"][0]
        and "Secure; HttpOnly; SameSite=Strict" in result["cookies"][0]
    )
    assert parse_qs(response.call_args.args[0].data.decode())["redirect_uri"] == ["https://wiki.example/"]
    assert sessions.handler({**event, "headers": {}}, None)["statusCode"] == 403
    for body in ("{}", "null", '{"code":"a","verifier":"x"}'):
        assert sessions.handler({**event, "body": body}, None)["statusCode"] == 400
    response.return_value = BytesIO(b'{"access_token":""}')
    assert sessions.handler(event, None)["statusCode"] == 503
    for error, status in [
        (HTTPError("", 400, "", None, None), 401),
        (HTTPError("", 503, "", None, None), 503),
        (URLError("offline"), 503),
    ]:
        response.side_effect = error
        assert sessions.handler(event, None)["statusCode"] == status
    event["requestContext"]["http"]["method"] = "DELETE"
    assert "Max-Age=0" in sessions.handler(event, None)["cookies"][0]
    event["requestContext"]["http"]["method"] = "GET"
    assert sessions.handler(event, None)["statusCode"] == 405


def test_tab_session_binding(monkeypatch, expected_error):
    """本人確認時と異なるタブの認証状態で更新せず、以前の応答で新しいログインを消さない。"""
    import asyncio
    import sys
    from importlib.util import module_from_spec, spec_from_file_location
    from pathlib import Path
    from types import SimpleNamespace
    from unittest.mock import AsyncMock, MagicMock

    values = {"access": "first"}
    store = SimpleNamespace(getItem=values.get, removeItem=lambda key: values.pop(key, None))
    window = SimpleNamespace(localStorage=store, sessionStorage={})
    fetch = AsyncMock()
    monkeypatch.setitem(sys.modules, "js", SimpleNamespace(window=window))
    from packages.frontend.src.web_app.routing import navigation

    monkeypatch.syspath_prepend(str(Path("packages/frontend/src/web_app").resolve()))
    monkeypatch.setitem(sys.modules, "routing.navigation", navigation)
    monkeypatch.setitem(sys.modules, "pyodide.http", SimpleNamespace(pyfetch=fetch))

    class JsException(Exception):
        """CPython stand-in for the browser FFI exception boundary."""

    monkeypatch.setitem(sys.modules, "pyodide.ffi", SimpleNamespace(JsException=JsException))
    spec = spec_from_file_location("browser_tab_test", Path("packages/frontend/src/web_app/apis/session.py"))
    session = module_from_spec(spec)
    spec.loader.exec_module(session)
    assert session.bind_session() == "first"
    values["access"] = "second"
    with expected_error(ValueError, match="変わりました"):
        asyncio.run(session.request("documents", "POST", {}))
    fetch.assert_not_awaited()
    assert session.bind_session() == "second"

    async def late(*args, **kwargs):
        values["access"] = "third"
        return MagicMock(status=401)

    fetch.side_effect = late
    with expected_error(ValueError, match="変わりました"):
        asyncio.run(session.request("me"))
    assert values["access"] == session.bind_session() == "third"
    fetch.side_effect = JsException("network error")
    with expected_error(session.ServiceUnavailable, match="通信"):
        asyncio.run(session.request("me"))
    assert session.bind_session() == "third"
    fetch.side_effect = None
    fetch.return_value.status = 401
    with expected_error(ValueError, match="有効期限"):
        asyncio.run(session.request("me"))
    assert session.bind_session() is None


def test_publication_log_chain(wiki, caplog, monkeypatch, expected_error):
    """同一要求の公開・索引・障害通知を追跡し、別利用者、本文、添付、認証秘密をログに混ぜない。"""
    from uuid import uuid4

    from pydantic import ValidationError

    from packages.backend.src import outbox, worker
    from packages.backend.src.event_log import Event, Operation, active, scope, session_id
    from tests.test_publication import doc, group, update

    request = SimpleNamespace(aws_request_id=str(uuid4()))
    worker_request = SimpleNamespace(aws_request_id=str(uuid4()))
    claims = {"sub": "first-person", "origin_jti": "original-secret", "jti": "initial-token"}

    def event(**changed):
        return {"requestContext": {"authorizer": {"jwt": {"claims": claims | changed}}}}

    session = session_id(event())
    assert session and session_id(event(jti="renewed-token")) == session
    assert session_id(event(sub="second-person")) != session
    assert session_id(event(origin_jti="new-login")) != session
    queue = Mock()
    monkeypatch.setenv("QUEUE_URL", "test")
    monkeypatch.setattr(boto3, "client", lambda service, **kwargs: queue)
    with caplog.at_level(logging.INFO), scope(request, session=session):
        published = update(wiki, doc(wiki, group(wiki)), text="private-document")
        api_result(event(), request, 201)
    assert active.get() is None
    assert not queue.send_message.called
    outbox.dispatch(wiki.pending)
    sent = queue.send_message.call_args.kwargs
    trace = sent["MessageAttributes"]["trace"]["StringValue"]
    assert wiki.db.get("outbox", published["published"])["trace"] == request.aws_request_id
    monkeypatch.setattr(worker, "process", Mock(side_effect=ValueError("private-attachment")))
    record = {
        "body": sent["MessageBody"],
        "messageId": str(uuid4()),
        "messageAttributes": {"trace": {"stringValue": trace}},
    }
    assert worker.consume({"Records": [record]}, worker_request)["batchItemFailures"]
    events = [Event.model_validate_json(item.message) for item in caplog.records]
    assert [e.operation for e in events] == [Operation.PUBLICATION, Operation.API, Operation.INDEX]
    assert {str(e.trace) for e in events} == {request.aws_request_id}, "索引まで相関を維持"
    assert str(events[-1].requestId) == worker_request.aws_request_id
    assert events[-1].session is None and events[-1].status == 500
    data = {
        "messageType": "DATA_MESSAGE",
        "logGroup": "/log",
        "logStream": FIXTURE_STREAM,
        "logEvents": [{"id": "123", "message": json.dumps({"message": events[-1].model_dump_json()})}],
    }
    for key, value in {"AWS_REGION": "test", "DELIVERY_ARN": "test"}.items():
        monkeypatch.setenv(key, value)
    notify({"awslogs": {"data": base64.b64encode(gzip.compress(json.dumps(data).encode())).decode()}}, None)
    message = json.loads(queue.start_execution.call_args.kwargs["input"])["message"]
    assert trace in message
    assert not any(
        s in message + caplog.text
        for s in [*claims.values(), "private-document", "private-attachment", "手順.txt"]
    )
    # 同じ索引の入口で、正常終了時は辞書どおり INFO、処理例外は ERROR になる。
    from packages.backend.src.event_log import Failure

    assert caplog.records[-1].levelno == logging.ERROR and events[-1].failure == Failure.ASYNC
    caplog.clear()
    monkeypatch.setattr(worker, "process", Mock())
    with caplog.at_level(logging.INFO):
        assert worker.consume({"Records": [record]}, worker_request) == {"batchItemFailures": []}
    (logged,) = caplog.records
    indexed = Event.model_validate_json(logged.message)
    assert (indexed.operation, indexed.status, indexed.failure, logged.levelno) == (
        Operation.INDEX,
        200,
        None,
        logging.INFO,
    )

    for bad in (
        {"secret": "hidden"},
        {"operation": "free text"},
        {"status": 999},
        {"trace": "raw body"},
        {"session": "token"},
    ):
        with expected_error(ValidationError):
            Event.model_validate(events[0].model_dump() | bad)


def test_failure_categories():
    """障害を処理・DB・タイムアウト・外部依存・非同期に分け、正常・不正形式と機密値を除外する。"""
    import sqlite3

    from botocore.exceptions import EndpointConnectionError

    from packages.backend.src.event_log import Failure, failure_kind
    from packages.backend.src.operations import failure_event

    assert [
        failure_kind(e)
        for e in (
            ValueError(),
            sqlite3.OperationalError(),
            TimeoutError(),
            EndpointConnectionError(endpoint_url="sensitive"),
        )
    ] == [Failure.APPLICATION, Failure.DATABASE, Failure.TIMEOUT, Failure.DEPENDENCY]
    rid = "00000000-0000-4000-a000-000000000001"

    def classify(data):
        return failure_event({"id": "123", "message": json.dumps(data)})

    for category in Failure:
        event = {
            "operation": "index" if category == Failure.ASYNC else "api",
            "trace": rid,
            "requestId": rid,
            "session": None,
            "status": 500,
            "failure": category,
        }
        assert classify({"message": json.dumps(event)})[:3] == (category, rid, rid)
        assert classify({"message": json.dumps(event | {"status": 200})}) is None
    assert classify({"record": {"status": "timeout", "requestId": rid}}) == (
        Failure.TIMEOUT,
        rid,
        rid,
        [rid],
        False,
    )
    assert classify({"record": "unknown", "level": "INFO"}) is None
    assert "sensitive" not in str(classify({"level": "ERROR", "requestId": "sensitive"}))


def test_production_receipt(expected_error, monkeypatch, tmp_path):
    """実配備の最小記録を新規保存・再読込し、同じ版の再送を許しつつ異なる内容を拒否する。"""
    from io import BytesIO

    from botocore.exceptions import ClientError

    from packages.tools.ci.production_receipt import persist

    client = Mock()
    sha = "a" * 40
    expected = {"sha": sha, "lifecycle": "success"}
    if json.loads(Path("deploy/native-spreadsheet.json").read_text())["enabled"]:
        expected["native_spreadsheets"] = "success"
    data = json.dumps(expected, sort_keys=True).encode()
    client.get_object.side_effect = [{"Body": BytesIO(data)}, {"Body": BytesIO(data)}, {"Body": BytesIO(b"{}")}]
    persist(client, "private", sha)
    assert client.put_object.call_args.kwargs == {
        "Bucket": "private",
        "Key": f"commits/{sha}/production.json",
        "IfNoneMatch": "*",
        "Body": data,
        "ContentType": "application/json",
    }
    client.put_object.side_effect = ClientError({"Error": {"Code": "PreconditionFailed"}}, "PutObject")
    persist(client, "private", sha)
    with expected_error(ValueError, match="一致"):
        persist(client, "private", sha)
    client.put_object.side_effect = ClientError({"Error": {"Code": "AccessDenied"}}, "PutObject")
    before = client.get_object.call_count
    with expected_error(ClientError, match="AccessDenied"):
        persist(client, "private", sha)
    assert client.get_object.call_count == before
    # 実CLIを隔離SDKで呼び、CloudFormation出力とSHAを正しく引き渡す。
    import runpy
    import sys

    client.put_object.side_effect = None
    client.get_object.side_effect = [{"Body": BytesIO(data)}]
    cf = tmp_path / "outputs.json"
    cf.write_text(json.dumps({"Fumitsugi": {"VerificationBucket": "fixture-private"}}))
    monkeypatch.setattr(sys, "argv", ["production_receipt", str(cf), sha])
    monkeypatch.setattr(boto3, "client", lambda name: client)
    runpy.run_module("packages.tools.ci.production_receipt", run_name="__main__")
    assert client.put_object.call_args.kwargs["Bucket"] == "fixture-private"
    assert client.put_object.call_args.kwargs["Key"] == f"commits/{sha}/production.json"


def test_alias_source_history(expected_error):
    """関数別の保持版と配備元を結び、未知の旧版を区別し、誤った切戻し先・別SHAと機密値を拒否する。"""
    from packages.infra.approval_graph_floor import reader_contract
    from packages.tools.ci.alias_history import PREFIXES, collect, verified

    sha = "a" * 40
    cfn, functions = Mock(), Mock()
    cfn.get_paginator.return_value.paginate.return_value = [
        {
            "StackResourceSummaries": [
                {
                    "ResourceType": "AWS::Lambda::Function",
                    "LogicalResourceId": prefix + "ABC123",
                    "PhysicalResourceId": name,
                }
                for name, prefix in PREFIXES.items()
            ]
        }
    ]
    functions.get_alias.return_value = {"FunctionVersion": "9"}
    functions.get_function_configuration.return_value = {
        "Version": "9",
        "CodeSha256": "hash",
        "Environment": {"Variables": {"ORIGIN_SECRET": "private-value"}},
    }
    old = collect(cfn, functions, "b" * 40)
    assert old["functions"]["Api"]["source_sha"] is None
    functions.get_function_configuration.return_value["Environment"]["Variables"]["FUMITSUGI_SOURCE_SHA"] = sha
    current = collect(cfn, functions, sha)
    saved = verified(old, current, sha, {"Api": 9}, "12")
    assert "private-value" not in json.dumps(saved) and saved["rollback"]["release_sha"] == "b" * 40
    functions.get_function_configuration.return_value["Environment"]["Variables"].update(
        FUMITSUGI_APPROVAL_GRAPH_FORMAT="1",
        FUMITSUGI_APPROVAL_GRAPH_ENABLED="0",
        FUMITSUGI_NATIVE_SPREADSHEET_FORMAT="1",
        FUMITSUGI_NATIVE_SPREADSHEETS="0",
    )
    formats = collect(cfn, functions, sha)["functions"]["Api"]
    assert formats["approval_graph_format"] == formats["native_spreadsheet_format"] == 1
    assert formats["approval_graph_enabled"] is formats["native_spreadsheet_enabled"] is False
    assert "private-value" not in json.dumps(formats)
    contract = reader_contract(Path(__file__).resolve().parents[1])
    variables = functions.get_function_configuration.return_value["Environment"]["Variables"]
    variables.update(
        FUMITSUGI_NATIVE_SPREADSHEET_FORMAT="2",
        FUMITSUGI_SHARED_READER_SHA256=contract,
        FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN="0",
        FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN="0",
    )
    latest = collect(cfn, functions, sha)["functions"]["Api"]
    assert latest["approval_graph_format"] == 1 and latest["native_spreadsheet_format"] == 2
    assert latest["reader_contract"] == contract and "private-value" not in json.dumps(latest)
    variables.update(FUMITSUGI_NATIVE_SPREADSHEETS="1", FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN="8")
    with expected_error(ValueError, match="実行・試行"):
        collect(cfn, functions, sha)
    variables.update(FUMITSUGI_NATIVE_RELEASE_RUN="9", FUMITSUGI_NATIVE_RELEASE_ATTEMPT="2")
    live = collect(cfn, functions, sha)["functions"]["Api"]
    assert (live["native_release_run"], live["native_release_attempt"]) == (9, 2)
    variables.update(FUMITSUGI_NATIVE_SPREADSHEETS="0", FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN="0")
    del variables["FUMITSUGI_SHARED_READER_SHA256"]
    with expected_error(ValueError, match="読取り契約"):
        collect(cfn, functions, sha)
    variables["FUMITSUGI_SHARED_READER_SHA256"] = contract
    variables["FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN"] = "7"
    with expected_error(ValueError, match="有効化証跡"):
        collect(cfn, functions, sha)
    variables.update(FUMITSUGI_APPROVAL_GRAPH_ENABLED="1")
    assert collect(cfn, functions, sha)["functions"]["Api"]["approval_graph_activation_run"] == 7
    variables.update(FUMITSUGI_APPROVAL_GRAPH_ENABLED="0", FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN="0")
    for expected, pins in ((sha, {"Api": 8}), ("b" * 40, {})):
        with expected_error(ValueError):
            verified(old, current, expected, pins, "12")
    functions.get_alias.return_value["RoutingConfig"] = {"AdditionalVersionWeights": {"8": 0.1}}
    with expected_error(ValueError, match="一意"):
        collect(cfn, functions, sha)


def test_approval_graph_rollout_floor(tmp_path, expected_error, monkeypatch):
    """並列承認の対応版と本番証跡を先に固定し、床登録前の活性化・旧版への切戻し・証跡の流用を拒む。"""
    import hashlib
    import io
    import json
    from zipfile import ZipFile

    from packages.infra.approval_graph_floor import coordinated_configuration, graph_configuration, reader_contract
    from packages.tools.ci.approval_graph_rollout import (
        gate,
        get_proof,
        verify_after,
        verify_archive,
        verify_g6,
        verify_run,
    )

    floor = {
        "version": 9,
        "source_sha": "a" * 40,
        "production_run": 70,
        "reader_contract": reader_contract(Path(__file__).resolve().parents[1]),
    }
    default = {"enabled": False, "floor": None, "activation_run": None}
    registered = {"enabled": False, "floor": floor, "activation_run": None}
    active = {"enabled": True, "floor": floor, "activation_run": 71}
    fixture_api = {
        "version": "9",
        "source_sha": floor["source_sha"],
        "code_sha256": "fixture-code",
        "approval_graph_format": 1,
        "approval_graph_enabled": False,
    }
    first = {"release_sha": floor["source_sha"], "functions": {"Api": fixture_api}, "approval_graph_floor": None}
    proof = {"verified": first, "production_run": "70"}
    shared = {"approval_graph": registered, "native_spreadsheet": registered}
    dormant = dict.fromkeys(shared, default)
    assert coordinated_configuration(shared, {}) == floor
    assert coordinated_configuration(shared, {"Api": 9}) == floor
    assert coordinated_configuration(dormant, {"Api": 2}) is None
    assert coordinated_configuration(shared | {"native_spreadsheet": active}, {}) == floor
    for config, pins in (
        ({"approval_graph": registered}, {}),
        (shared | {"native_spreadsheet": default}, {}),
        (shared | {"native_spreadsheet": registered | {"floor": floor | {"version": 10}}}, {}),
        (shared | {"native_spreadsheet": registered | {"floor": floor | {"source_sha": "c" * 40}}}, {}),
        (shared | {"native_spreadsheet": registered | {"floor": floor | {"production_run": 71}}}, {}),
        (shared | {"native_spreadsheet": active}, {"Api": 9}),
        (shared | {"approval_graph": active}, {"Api": 9}),
        (shared, {"Api": 10}),
        (shared, {"Unknown": 1}),
        (shared, {"Api": True}),
        (shared, {"Api": 9, "Worker": 3}),
    ):
        with expected_error(ValueError):
            coordinated_configuration(config, pins)
    assert graph_configuration(default, {"Api": 2}) == default
    assert gate(default, {}, {"release_sha": None, "functions": {}})["result"] == "未活性"
    assert gate(registered, {}, first, proof=proof)["floor"] == floor
    prior_registration = {
        "release_sha": "b" * 40,
        "functions": {"Api": fixture_api | {"version": "10", "source_sha": "b" * 40}},
        "approval_graph_floor": floor,
    }
    activation = {"verified": prior_registration, "production_run": "71"}
    assert gate(active, {}, prior_registration, activation_proof=activation)["enabled"]
    deployed = {
        **prior_registration,
        "functions": {
            "Api": prior_registration["functions"]["Api"] | {"version": "11", "approval_graph_enabled": True}
        },
    }
    verify_after(active, {}, deployed)
    assert gate(active, {}, deployed)["enabled"]
    assert gate(registered, {"Api": 9}, deployed)["enabled"] is False
    rolled_back = {**prior_registration, "functions": {"Api": fixture_api}}
    verify_after(registered, {"Api": 9}, rolled_back)
    assert gate(registered, {}, rolled_back)["floor"] == floor
    verify_after(default, {"Api": 2}, {"functions": {"Api": {"version": "2"}}})

    for bad, pins in (
        ({}, {}),
        ({**default, "enabled": 1}, {}),
        ({**registered, "floor": []}, {}),
        ({**registered, "floor": floor | {"version": True}}, {}),
        ({**registered, "floor": floor | {"source_sha": "invalid"}}, {}),
        ({**default, "enabled": True, "activation_run": 71}, {}),
        ({**active, "activation_run": None}, {}),
        ({**registered, "activation_run": 71}, {}),
        (registered, {"Api": 8}),
        (registered, {"Api": 10}),
        (active, {"Api": 9}),
    ):
        with expected_error(ValueError):
            graph_configuration(bad, pins)
    for config, pins, live, receipt, activation_receipt in (
        (active, {}, first, proof, None),
        (registered, {}, first, None, None),
        (registered, {"Worker": 3}, first, proof, None),
        (registered, {}, first | {"release_sha": "c" * 40}, proof, None),
        (registered, {}, first | {"functions": {"Api": fixture_api | {"code_sha256": "other"}}}, proof, None),
        (registered, {}, first | {"functions": {"Api": fixture_api | {"approval_graph_format": 0}}}, proof, None),
        (active, {}, prior_registration, None, None),
        (active, {}, prior_registration, None, activation | {"production_run": "99"}),
        (default, {}, rolled_back, None, None),
        (registered | {"floor": floor | {"version": 8}}, {}, rolled_back, None, None),
        (registered, {}, rolled_back | {"functions": {"Api": fixture_api | {"version": "8"}}}, None, None),
        (registered, {}, rolled_back | {"functions": {"Api": fixture_api | {"source_sha": "f" * 40}}}, None, None),
    ):
        with expected_error(ValueError):
            gate(config, pins, live, proof=receipt, activation_proof=activation_receipt)
    for current in (
        deployed | {"approval_graph_floor": None},
        deployed | {"functions": {"Api": fixture_api}},
        deployed | {"functions": {"Api": fixture_api | {"version": "8", "approval_graph_enabled": True}}},
    ):
        with expected_error(ValueError):
            verify_after(active, {}, current)

    repository = "tsuji-tomonori/fumitsugi"
    run = {
        "id": 70,
        "head_sha": floor["source_sha"],
        "head_branch": "main",
        "event": "push",
        "status": "completed",
        "conclusion": "success",
        "path": ".github/workflows/deploy.yml",
        "repository": {"full_name": repository},
        "run_attempt": 2,
    }
    name = verify_run(run, repository, floor)
    assert name == "live-versions-" + floor["source_sha"] + "-2"
    for key, value in (
        ("conclusion", "failure"),
        ("head_sha", "d" * 40),
        ("path", ".github/workflows/check.yml"),
        ("repository", {"full_name": "other/repo"}),
        ("run_attempt", 0),
        ("head_branch", "feature"),
    ):
        with expected_error(ValueError):
            verify_run(run | {key: value}, repository, floor)
    g6 = {
        "name": "G6 配備・本番確認・証跡",
        "status": "completed",
        "conclusion": "success",
        "run_id": 70,
        "run_attempt": 2,
    }
    verify_g6([g6])
    for jobs in ([], [g6, g6], [g6 | {"conclusion": "skipped"}], [g6 | {"status": "in_progress"}]):
        with expected_error(ValueError, match="G6"):
            verify_g6(jobs)
    buffer = io.BytesIO()
    with ZipFile(buffer, "w") as zip:
        zip.writestr("verified.json", json.dumps(proof))
    raw = buffer.getvalue()
    metadata = {"name": name, "digest": "sha256:" + hashlib.sha256(raw).hexdigest(), "expired": False, "id": 5}
    assert verify_archive(raw, metadata, name) == proof
    for change in ({"expired": True}, {"digest": "sha256:other"}, {"name": "other"}):
        with expected_error(ValueError):
            verify_archive(raw, metadata | change, name)
    commands = []

    def gh_command(command, timeout):
        commands.append(command)
        path = command[-1]
        if path.endswith("/runs/70"):
            return json.dumps(run).encode()
        if path.endswith("/runs/70/attempts/2/jobs"):
            return json.dumps([{"jobs": [g6]}]).encode()
        if path.endswith("/runs/70/artifacts"):
            return json.dumps([{"artifacts": [metadata]}]).encode()
        assert path.endswith("/artifacts/5/zip")
        return raw

    monkeypatch.setattr("subprocess.check_output", gh_command)
    assert get_proof(repository, floor) == proof
    assert len(commands) == 4
    assert get_proof(repository, floor, joint=True) == proof
    assert len(commands) == 8
    deploy = Path(".github/workflows/deploy.yml").read_text()
    assert deploy.index("-m packages.tools.ci.approval_graph_rollout") < deploy.index("deploy --parameters")
    assert "approval-graph-gate-" in deploy
    assert (
        deploy.index("-m packages.tools.build_lambda")
        < deploy.index("-m packages.infra.approval_graph_floor")
        < deploy.index("deploy --parameters")
    )
    source = json.loads(Path("deploy/approval-graph.json").read_text())
    assert graph_configuration(source, json.loads(Path("deploy/rollback.json").read_text())) == source
    # 本番操作と片付けの記録がない旧証跡での有効化を拒否する。
    from packages.tools.ci.approval_graph_rollout import native_gate_record
    from packages.tools.ci.approval_graph_rollout import run as rollout

    monkeypatch.chdir(tmp_path)
    (tmp_path / "deploy").mkdir()
    before = tmp_path / "previous.json"
    output = tmp_path / "gate.json"
    for key, value in {
        "GITHUB_ACTIONS": "true",
        "GITHUB_REPOSITORY": repository,
        "GITHUB_SHA": "e" * 40,
        "VERIFIED_COMMIT": "e" * 40,
        "GITHUB_RUN_ID": "72",
        "GITHUB_RUN_ATTEMPT": "1",
        "GITHUB_WORKFLOW_REF": repository + "/.github/workflows/deploy.yml@refs/heads/main",
        "GITHUB_REF": "refs/heads/main",
        "GITHUB_EVENT_NAME": "push",
    }.items():
        monkeypatch.setenv(key, value)
    (tmp_path / "deploy/rollback.json").write_text("{}")

    def save_config(graph, native):
        (tmp_path / "deploy/approval-graph.json").write_text(json.dumps(graph))
        (tmp_path / "deploy/native-spreadsheet.json").write_text(json.dumps(native))

    save_config(default, default)
    before.write_text(json.dumps({"release_sha": None, "functions": {}}))
    rollout(before, output, repository)
    assert json.loads(output.read_text())["enabled"] == {"approval_graph": False, "native_spreadsheet": False}
    joint_api = fixture_api | {
        "native_spreadsheet_format": 2,
        "native_spreadsheet_enabled": False,
        "reader_contract": floor["reader_contract"],
        "approval_graph_activation_run": None,
        "native_spreadsheet_activation_run": None,
    }
    joint_before = {
        "release_sha": floor["source_sha"],
        "functions": {"Api": joint_api},
        "approval_graph_floor": None,
        "native_spreadsheet_floor": None,
    }
    joint_registered = {
        "release_sha": "b" * 40,
        "functions": {"Api": joint_api | {"version": "10", "source_sha": "b" * 40}},
        "approval_graph_floor": floor,
        "native_spreadsheet_floor": floor,
    }
    fetched = []

    def receipt(repo, requested, *, joint=False, include_identity=False):
        assert repo == repository and joint is True
        fetched.append(requested)
        result = {
            "verified": joint_before if requested["production_run"] == 70 else joint_registered,
            "production_run": str(requested["production_run"]),
        }
        if include_identity:
            result["proof_identity"] = {
                "repository": repo,
                "source_sha": requested["source_sha"],
                "run": requested["production_run"],
                "attempt": 1,
                "artifact_id": 5,
                "archive_sha256": "f" * 64,
            }
        return result

    monkeypatch.setattr("packages.tools.ci.approval_graph_rollout.get_proof", receipt)
    save_config(registered, registered)
    before.write_text(json.dumps(joint_before))
    rollout(before, output, repository)
    result = json.loads(output.read_text())
    assert result["floor"] == floor and result["enabled"] == {"approval_graph": False, "native_spreadsheet": False}
    assert fetched == [floor]
    before.write_text(json.dumps(joint_registered))
    save_config(active, registered)
    rollout(before, output, repository)
    assert json.loads(output.read_text())["enabled"] == {"approval_graph": True, "native_spreadsheet": False}
    assert fetched[-1] == {"source_sha": "b" * 40, "production_run": 71}
    save_config(registered, active)
    native_config = {"approval_graph": registered, "native_spreadsheet": active}
    native_proof = receipt(
        repository, {"source_sha": "b" * 40, "production_run": 71}, joint=True, include_identity=True
    )
    record = native_gate_record(native_config, {}, joint_registered, native_proof)
    assert record["features"] == native_config and record["proof"] == native_proof["proof_identity"]
    assert record["previous_floor"] == floor and record["deployment"]["run"] == 72
    output.unlink()
    with expected_error(ValueError, match="G6実測と片付け"):
        rollout(before, output, repository)
    assert not output.exists()
    assert fetched[-1] == {"source_sha": "b" * 40, "production_run": 71}
    save_config(registered, active | {"activation_run": 70})
    with expected_error(ValueError, match="登録した後"):
        rollout(before, output, repository)
    save_config(registered, default)
    with expected_error(ValueError, match="同一"):
        rollout(before, output, repository)
    from packages.tools.ci.approval_graph_rollout import api_marker as legacy_marker

    for malformed in (
        {},
        {"functions": {"Api": {"approval_graph_format": 0}}},
        {"functions": {"Api": fixture_api | {"version": "0"}}},
        {"functions": {"Api": fixture_api | {"code_sha256": ""}}},
    ):
        with expected_error(ValueError):
            legacy_marker(malformed)
    invalid_zip = io.BytesIO()
    with ZipFile(invalid_zip, "w") as archive:
        archive.writestr("other.json", "{}")
    invalid_raw = invalid_zip.getvalue()
    with expected_error(ValueError, match="構成"):
        verify_archive(
            invalid_raw, metadata | {"digest": "sha256:" + hashlib.sha256(invalid_raw).hexdigest()}, name
        )


def test_incident_tracking():
    """配備失敗の実行URLを全状態で照合し、再実行では同じ障害を、別の実行では別の障害を追跡する。"""
    from packages.tools.ci.incident import report

    issues = []

    def create(title, body):
        issues.append(dict(number=len(issues) + 1, title=title, body=body, state="open"))
        return len(issues)

    def run(number):
        return report("test/sample", str(number), "f" * 40, issues, create)

    assert run(11) == run(11) == 1
    issues[0]["state"] = "closed"
    assert run(11) == 1 and run(112) == 2
    assert len(issues) == 2


def test_lifecycle_http_receipt(tmp_path):
    """障害時の空応答やHTMLでもHTTP結果を保存し、本文や認証情報は証跡から除く。"""
    import os
    import subprocess

    script = """
    const assert = require("node:assert/strict");
    const fs = require("node:fs");
    const {api, writeResult} = require("./tests/e2e/lifecycle.cjs");
    (async () => {
      const secret = "fixture-secret-value";
      const page = {evaluate: (callback, args) => callback(args)};
      global.localStorage = {getItem: () => secret};
      const code = (status, content) => {
        global.fetch = async () => new Response(content, {status});
      };
      writeResult("実行中");
      for (const text of [`<html>${secret}</html>`, null]) {
        code(503, text);
        await assert.rejects(api(page, "me", 200), /HTTP応答/);
      }
      code(200, "<html>invalid</html>");
      await assert.rejects(api(page, "me", 200), /JSON形式/);
      code(200, JSON.stringify({subject: secret}));
      assert.equal((await api(page, "me", 200)).subject, secret);
      code(404, '{"detail":"not found"}');
      assert.equal((await api(page, "missing", 404)).detail, "not found");
      writeResult("失敗");
      const receipt = fs.readFileSync(process.env.DIAGNOSTICS + "/browser.json", "utf-8");
      assert.ok(!receipt.includes(secret));
      assert.ok(!receipt.includes("invalid"));
      const [stage, later] = JSON.parse(receipt).events;
      assert.equal(stage.status, "失敗");
      assert.deepEqual(stage.http, [
        {expected:200, observed:503}, {expected:200, observed:503},
        {expected:200, observed:200}, {expected:200, observed:200},
        {expected:404, observed:404},
      ]);
      assert.equal(later.status, "未到達");
    })().catch(error => { console.error(error); process.exitCode = 1; });
    """
    assert (
        subprocess.run(
            ["node", "-e", script], env=os.environ | {"DIAGNOSTICS": str(tmp_path)}, check=True
        ).returncode
        == 0
    )


def test_monthly_results(expected_error):
    """入口での応答と円建て請求を対象月別に集計し、欠測・未確定・合成値を実績の合格に含めない。"""
    from datetime import date

    from packages.tools.ci.monthly import evaluate

    month = "2026-01"

    def sample(i):
        return dict(id=i, month=month, synthetic=False, route="閲覧", result="成功", ms=i * 100)

    rows = [sample(i) for i in range(1, 21)]
    invoice = dict(
        month=month, synthetic=False, confirmed=True, yen={"固定": 30, "従量": 400, "税": 45, "共有": 25}
    )

    def report(day="2026-02-01"):
        return evaluate(month, date.fromisoformat(day), rows, {"閲覧": 20}, invoice)

    rows.extend([sample(1), sample(21) | {"synthetic": True}, sample(22) | {"month": "2025-12"}])
    assert report()["routes"]["閲覧"]["p95_ms"] == 1900
    assert report()["routes"]["閲覧"]["passed"] and report()["within_budget"]
    assert report()["routes"]["検索"]["passed"] is None
    assert report("2026-01-18")["within_budget"] is None
    assert report("2026-01-18")["routes"]["閲覧"]["passed"] is None
    rows[5]["result"] = "失敗"
    rows[6]["result"] = "期限超過"
    assert report()["routes"]["閲覧"]["passed"] is False
    assert report()["routes"]["閲覧"]["timeout"] == 1
    rows[6]["ms"] = None
    invoice["yen"]["税"] = 46
    assert report()["within_budget"] is False and report()["routes"]["閲覧"]["passed"] is None
    invoice["confirmed"] = False
    assert report()["within_budget"] is None
    rows.append(sample(1) | {"ms": 20})
    with expected_error(ValueError):
        report()


def test_incident_batch_summary(monkeypatch):
    """同一実行の重複障害だけをまとめて調査時間帯と安全な絞り込み先を示し、別相関・長大入力・通知元外を混入させない。"""
    import hashlib

    from botocore.exceptions import ClientError

    from packages.backend.src.operations import NOTICE_MAX_BYTES

    ids = [f"00000000-0000-4000-a000-{n:012d}" for n in range(1, 6)]
    request_id, other, worker, trace_a, trace_b = ids
    secret = "fixture-document-question-signature-token"
    client = Mock()
    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: client)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    monkeypatch.setenv("DELIVERY_ARN", "fixture-delivery")
    monkeypatch.setenv("FAILURE_LOG_GROUP", "/fixture/operations")
    batch = {
        "messageType": "DATA_MESSAGE",
        "logGroup": "/fixture/operations",
        "logStream": FIXTURE_STREAM,
    }

    def typed(event_id, operation, request, trace, stamp, category):
        return {
            "id": event_id,
            "timestamp": stamp,
            "message": json.dumps(
                {
                    "level": "ERROR",
                    "message": json.dumps(
                        {
                            "operation": operation,
                            "requestId": request,
                            "trace": trace,
                            "status": 503,
                            "failure": category,
                            "session": "c" * 24,
                        }
                    ),
                    "question": secret,
                    "document": secret,
                    "signature": secret,
                    "token": secret,
                }
            ),
        }

    rows = [
        typed("first", "api", request_id, request_id, 1_000_000, "外部依存"),
        typed("duplicate", "publication", request_id, request_id, 1_300_000, "非同期"),
        typed("duplicate", "publication", request_id, request_id, 9_000_000, "非同期"),
        typed("invalid-trace", "api", request_id, other, 9_000_000, "処理"),
        typed("other", "api", other, other, 4_000_000, "処理"),
        typed("index-a", "index", worker, trace_a, 5_000_000, "非同期"),
        typed("index-b", "index", worker, trace_b, 6_000_000, "非同期"),
        {
            "id": "runtime",
            "timestamp": 1_600_000,
            "message": json.dumps(
                {
                    "record": {"status": "timeout", "requestId": request_id, "secret": secret},
                }
            ),
        },
        {"id": secret, "timestamp": True, "message": json.dumps({"level": "ERROR", "message": secret})},
    ]

    def send(items, **change):
        data = json.dumps(batch | {"logEvents": items} | change).encode()
        notify({"awslogs": {"data": base64.b64encode(gzip.compress(data)).decode()}}, None)

    send(rows, logGroup="/fixture/reporter")
    assert not client.start_execution.called, "[incident-reporter-boundary] 配送関数の障害は再通知しない"
    send(rows)
    notices = [call.kwargs for call in client.start_execution.call_args_list]
    assert len(notices) == 5, "[incident-summary] 別実行は分離し重複行はまとめる"
    by_key = {
        tuple(key): json.loads(record["input"])["message"]
        for key, record in zip(
            (
                [request_id],
                [other],
                [worker, trace_a],
                [worker, trace_b],
                [hashlib.sha256(secret.encode()).hexdigest()],
            ),
            notices,
            strict=True,
        )
    }
    for key, notice in zip(by_key, notices, strict=True):
        assert notice["name"] == hashlib.sha256(json.dumps([batch["logGroup"], list(key)]).encode()).hexdigest()
    summary = by_key[(request_id,)]
    assert (
        "障害ログ件数：3" in summary
        and "処理" not in summary
        and "外部依存" in summary
        and "非同期" in summary
        and "start$3D700000$26end$3D1900000" in summary
    ), "[incident-same-trace] 異なる相関IDを混ぜない"
    assert "タイムアウト" in summary and "start$3D700000$26end$3D1900000" in summary
    assert "ログ内の絞り込み条件：" + f'"{request_id}"' in summary
    assert all(value not in summary for value in ids[1:])
    assert f'"{worker}" "{trace_a}"' in by_key[(worker, trace_a)] and trace_b not in by_key[(worker, trace_a)]
    assert "時間帯：記録なし" in by_key[(hashlib.sha256(secret.encode()).hexdigest(),)]
    assert "要求ID未記録" in by_key[(hashlib.sha256(secret.encode()).hexdigest(),)]
    assert all(secret not in value and "c" * 24 not in value for value in by_key.values())
    assert all(len(value.encode()) <= NOTICE_MAX_BYTES for value in by_key.values())
    # 不正相関が先に届いても、正規の実行の観測内容は同じ。
    client.reset_mock()
    send([rows[3], *rows[:3], *rows[4:]])
    assert [call.kwargs for call in client.start_execution.call_args_list] == notices, (
        "[incident-first-trace] 不正相関の先着で正規ログを失わない"
    )
    # 同じ購読を再送しても旧版と同じ実行名・内容を使い、既配送を重複させない。
    client.reset_mock()
    client.start_execution.side_effect = ClientError(
        {"Error": {"Code": "ExecutionAlreadyExists"}}, "StartExecution"
    )
    send(rows)
    assert [call.kwargs for call in client.start_execution.call_args_list] == notices
    client.reset_mock()
    client.start_execution.side_effect = None
    send([rows[0]] * 1000, logStream=secret * 1024)
    (notice,) = client.start_execution.call_args_list
    message = json.loads(notice.kwargs["input"])["message"]
    assert "障害ログ件数：1" in message and "ログのリンクを生成できません" in message
    assert secret not in message and len(message.encode()) <= NOTICE_MAX_BYTES


def test_incident_source_and_order(monkeypatch, caplog, expected_error):
    """正規のAPI・公開・索引ログだけを配信条件に沿ってまとめ、不正相関の順序・壊れた一行・再送で通知を失わない。"""
    from hashlib import sha256

    from botocore.exceptions import ClientError

    from packages.backend.src.event_log import Failure, Operation, emit, scope
    from packages.backend.src.operations import NOTICE_MAX_BYTES
    from packages.tools.log_inventory import subscription_terms

    pattern = '{ ($.level = "ERROR") || ($.record.status = "error") || ($.record.status = "timeout") }'
    assert subscription_terms(pattern) == {
        ("level", "ERROR"),
        ("record.status", "error"),
        ("record.status", "timeout"),
    }
    for wrong in (
        pattern.replace(' || ($.record.status = "timeout")', ""),
        pattern.replace('$.level = "ERROR"', '$.level = "INFO"'),
        pattern.replace(" || ", " && "),
        pattern.replace('$.record.status = "error"', '$.record.status = "ERROR"'),
        pattern.replace('$.record.status = "timeout"', '$.record.status = "error"'),
    ):
        with expected_error(ValueError, match="障害購読条件"):
            subscription_terms(wrong)

    request, other, worker = [f"00000000-0000-4000-a000-{value:012d}" for value in (101, 102, 103)]
    secret = "fixture-private-document-question-signature-token"
    with caplog.at_level(logging.INFO), scope(SimpleNamespace(aws_request_id=request), session="c" * 24):
        api_event = emit(Operation.API, 503, Failure.DEPENDENCY)
        publication = emit(Operation.PUBLICATION, 503, Failure.ASYNC)
        normal = emit(Operation.API, 200)
    with caplog.at_level(logging.INFO), scope(SimpleNamespace(aws_request_id=worker), trace=request):
        indexed = emit(Operation.INDEX, 500, Failure.ASYNC)
    with caplog.at_level(logging.INFO), scope(SimpleNamespace(aws_request_id=worker), trace=other):
        indexed_other = emit(Operation.INDEX, 500, Failure.DATABASE)
    assert (str(api_event.requestId), str(api_event.trace)) == (request, request)
    assert (str(indexed.requestId), str(indexed.trace)) == (worker, request)
    assert [item.levelno for item in caplog.records] == [
        logging.ERROR,
        logging.ERROR,
        logging.INFO,
        logging.ERROR,
        logging.ERROR,
    ]

    def row(event, name, stamp, **changed):
        value = event.model_dump(mode="json") | changed
        return {
            "id": name,
            "timestamp": stamp,
            "message": json.dumps(
                {
                    "level": "ERROR" if value["status"] >= 500 else "INFO",
                    "message": json.dumps(value),
                    "document": secret,
                    "question": secret,
                    "signature": secret,
                    "token": secret,
                }
            ),
        }

    wrong_api = row(api_event, "wrong-api", 9_000_000, trace=other, failure="処理")
    wrong_pub = row(publication, "wrong-pub", 8_000_000, trace=other, failure="タイムアウト")
    good_api = row(api_event, "api", 1_000_000)
    good_publication = row(publication, "publication", 1_300_000)
    good_index = row(indexed, "index", 2_000_000)
    good_index_other = row(indexed_other, "index-other", 4_000_000)
    good_runtime = {
        "id": "runtime",
        "timestamp": 1_600_000,
        "message": json.dumps({"record": {"status": "error", "requestId": request}, "document": secret}),
    }
    malformed = [
        {"id": "broken-json", "message": "{" + secret},
        {"id": "over-deep", "message": "[" * 100_000 + '"' + secret + '"' + "]" * 100_000},
        {"id": "not-text", "message": None},
        {"message": secret},
        {"id": "", "message": secret},
        None,
    ]
    rows = [
        wrong_api,
        wrong_pub,
        *malformed,
        good_api,
        good_publication,
        good_api,
        row(normal, "normal", 9_000_000),
        good_index,
        good_index_other,
        good_runtime,
    ]
    group = "/fixture/operations"
    client = Mock()
    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: client)
    monkeypatch.setenv("FAILURE_LOG_GROUP", group)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    monkeypatch.setenv("DELIVERY_ARN", "fixture-delivery")

    def send(items, log_group=group):
        data = json.dumps(
            {
                "messageType": "DATA_MESSAGE",
                "logGroup": log_group,
                "logStream": FIXTURE_STREAM,
                "logEvents": items,
            }
        )
        notify({"awslogs": {"data": base64.b64encode(gzip.compress(data.encode())).decode()}}, None)

    def actual():
        return {call.kwargs["name"]: call.kwargs["input"] for call in client.start_execution.call_args_list}

    def name(key):
        return sha256(json.dumps([group, key]).encode()).hexdigest()

    send(rows)
    notices = actual()
    assert set(notices) == {name([request]), name([worker, request]), name([worker, other])}
    summary = json.loads(notices[name([request])])["message"]
    assert f"要求ID：{request}\n相関ID：{request}\n" in summary
    assert "障害ログ件数：3" in summary and "非同期" in summary and "外部依存" in summary and "処理" in summary
    assert "タイムアウト" not in summary and other not in summary and worker not in summary
    assert "start$3D700000$26end$3D1900000" in summary and f'"{request}"' in summary
    assert other not in notices[name([worker, request])] and request not in notices[name([worker, other])]
    assert all(secret not in item and "c" * 24 not in item for item in notices.values())
    assert all(len(json.loads(item)["message"].encode()) <= NOTICE_MAX_BYTES for item in notices.values())

    client.reset_mock()
    send(list(reversed(rows)), "/fixture/reporter")
    assert not client.start_execution.called
    send(list(reversed(rows)))
    assert actual() == notices
    client.reset_mock()
    client.start_execution.side_effect = ClientError(
        {"Error": {"Code": "ExecutionAlreadyExists"}}, "StartExecution"
    )
    send(rows)
    assert actual() == notices


def test_incident_stream_metadata_boundary(monkeypatch):
    """通知の出力先は設定されたロググループとLambdaが生成する形式に限定し、異常な短い名前とクエリを転記しない。"""
    from packages.backend.src.operations import NOTICE_MAX_BYTES

    client = Mock()
    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: client)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    monkeypatch.setenv("DELIVERY_ARN", "synthetic-delivery")
    group = "/fixture/operations"
    monkeypatch.setenv("FAILURE_LOG_GROUP", group)
    request = "00000000-0000-4000-a000-000000000163"
    batch = {
        "messageType": "DATA_MESSAGE",
        "logGroup": group,
        "logEvents": [
            {
                "id": "one",
                "timestamp": 1_000_000,
                "message": json.dumps({"level": "ERROR", "requestId": request}),
            },
        ],
    }

    def send(stream, **change):
        client.reset_mock()
        data = json.dumps(batch | {"logStream": stream} | change).encode()
        notify({"awslogs": {"data": base64.b64encode(gzip.compress(data)).decode()}}, None)
        if not client.start_execution.called:
            return None
        payload = client.start_execution.call_args.kwargs
        return payload["name"], json.loads(payload["input"])["message"]

    name, normal = send(FIXTURE_STREAM)
    assert "/log-events/" in normal and "fixture-stream" in normal
    assert "start$3D700000$26end$3D1300000" in normal
    latest = "2026/12/25/fixture-stream[$LATEST][01234567-89ab-cdef-0123-456789abcdef]"
    latest_name, message = send(latest)
    assert latest_name == name and "/log-events/" in message and "$24LATEST" in message
    for invalid in (
        "short-document-question-token",
        "signature=secret42",
        FIXTURE_STREAM + "?token=secret42",
        FIXTURE_STREAM.replace("12/25", "02/30"),
        FIXTURE_STREAM.replace("[1]", "[zero]"),
        FIXTURE_STREAM.replace("[1]", "[" + "1" * 512 + "]"),
        FIXTURE_STREAM.replace("fixture-stream", "a" * 65),
        FIXTURE_STREAM.replace("0123456789abcdef0123456789abcdef", "short"),
        None,
        1,
    ):
        rejected_name, summary = send(invalid)
        assert rejected_name == name and "/log-events/" not in summary
        assert "$2Ffixture$2Foperations" in summary and "700000〜1300000" in summary
        assert request in summary and "secret42" not in summary and "short-document-question-token" not in summary
        assert len(summary.encode()) <= NOTICE_MAX_BYTES
    assert send(FIXTURE_STREAM, logGroup="/fixture/secret42") is None
    # 数字32桁を文字列に変換して別実行のUUIDと誤認しない。
    numeric = 12345678901234567890123456789012
    previous = batch["logEvents"]
    batch["logEvents"] = [
        {
            "id": "numeric-request",
            "timestamp": 1_000_000,
            "message": json.dumps({"level": "ERROR", "requestId": numeric, "record": {"requestId": [numeric]}}),
        }
    ]
    _, malformed_request = send(FIXTURE_STREAM)
    assert "要求ID未記録" in malformed_request and str(numeric) not in malformed_request
    batch["logEvents"] = previous
    # 旧設定（購読元記録なし）では通知・識別子は維持するが、任意のロググループをリンクへコピーしない。
    monkeypatch.delenv("FAILURE_LOG_GROUP")
    unchanged, summary = send(FIXTURE_STREAM)
    assert unchanged == name and "cloudwatch/home" not in summary and request in summary
    _, summary = send(FIXTURE_STREAM, logGroup="short-document-question-token")
    assert "short-document-question-token" not in summary and "cloudwatch/home" not in summary


def test_incident_conflicting_origin_and_timestamp(monkeypatch, caplog):
    """実出力ログの行ID・外側実行ID・時刻が対立した場合は別実行に結び付けず、正規原本・通知の再送識別子を維持する。"""
    from hashlib import sha256

    from botocore.exceptions import ClientError

    from packages.backend.src.event_log import Failure, Operation, emit, scope
    from packages.backend.src.operations import NOTICE_MAX_BYTES, failure_event

    request, other, worker, independent = [
        f"00000000-0000-4000-a000-{value:012d}" for value in (270, 271, 272, 273)
    ]
    secret = "fixture-do-not-forward-question-document-signature-token"
    with caplog.at_level(logging.ERROR), scope(SimpleNamespace(aws_request_id=request), session="a" * 24):
        emit(Operation.API, 503, Failure.DEPENDENCY)
        emit(Operation.PUBLICATION, 503, Failure.ASYNC)
    with caplog.at_level(logging.ERROR), scope(SimpleNamespace(aws_request_id=worker), trace=other):
        emit(Operation.INDEX, 500, Failure.DATABASE)
    with caplog.at_level(logging.ERROR), scope(SimpleNamespace(aws_request_id=independent)):
        emit(Operation.API, 500, Failure.APPLICATION)
    records = [item.message for item in caplog.records]
    assert len(records) == 4 and all(item.levelno == logging.ERROR for item in caplog.records)
    assert secret not in caplog.text and json.loads(records[0])["requestId"] == request

    def row(identifier, record, stamp, outer=None):
        envelope = {
            "level": "ERROR",
            "message": records[record],
            "question": secret,
            "document": secret,
            "signature": secret,
            "token": secret,
        }
        if outer is not None:
            envelope["requestId"] = outer
        return {"id": identifier, "timestamp": stamp, "message": json.dumps(envelope)}

    valid = row("valid", 0, 1_000_000, request)
    time_a = row("ambiguous-time", 1, 400_000, request)
    time_b = row("ambiguous-time", 1, 9_000_000, request)
    collision_a = row("ambiguous-id", 0, 8_000_000, request)
    collision_b = row("ambiguous-id", 2, 7_000_000, worker)
    category_a = row("ambiguous-category", 0, 6_000_000, request)
    category_b = row("ambiguous-category", 1, 5_000_000, request)
    rejected_outer = row("foreign-outer", 0, 9_000_000, other)
    valid_index = row("index", 2, 2_000_000, worker)
    missing_time_a = row("only-uncertain-time", 3, 3_000_000, independent)
    missing_time_b = row("only-uncertain-time", 3, 4_000_000, independent)
    runtime_bad = {
        "id": "runtime-foreign",
        "timestamp": 9_000_000,
        "message": json.dumps(
            {
                "level": "ERROR",
                "requestId": other,
                "record": {"status": "timeout", "requestId": request},
                "token": secret,
            }
        ),
    }
    runtime_good = {
        "id": "runtime-valid",
        "timestamp": 1_600_000,
        "message": json.dumps(
            {
                "level": "ERROR",
                "requestId": request,
                "record": {"status": "error", "requestId": request},
                "token": secret,
            }
        ),
    }
    assert failure_event(rejected_outer) is None and failure_event(runtime_bad) is None
    assert failure_event(valid) is not None and failure_event(runtime_good) is not None
    # AWS外側がない従来形式は従来と同じ実行名・相関を保持する。
    assert failure_event(row("legacy", 0, 1_000_000)) == failure_event(valid)

    client = Mock()
    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: client)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    group = "/fixture/operations"
    monkeypatch.setenv("FAILURE_LOG_GROUP", group)
    monkeypatch.setenv("DELIVERY_ARN", "fixture-delivery")
    rows = [
        collision_a,
        time_a,
        valid,
        category_a,
        valid_index,
        runtime_bad,
        missing_time_a,
        collision_b,
        time_b,
        rejected_outer,
        category_b,
        runtime_good,
        missing_time_b,
        valid,
        collision_a,  # 矛盾判定後の再出現でも、別実行へ復活させない。
        time_a,  # 矛盾判定後に最初と同じ時刻が再出現しても根拠に戻さない。
    ]

    def send(items, source=group):
        client.reset_mock()
        data = json.dumps(
            {"messageType": "DATA_MESSAGE", "logGroup": source, "logStream": FIXTURE_STREAM, "logEvents": items}
        ).encode()
        notify({"awslogs": {"data": base64.b64encode(gzip.compress(data)).decode()}}, None)
        return {
            call.kwargs["name"]: json.loads(call.kwargs["input"])["message"]
            for call in client.start_execution.call_args_list
        }

    def name(*parts):
        return sha256(json.dumps([group, list(parts)]).encode()).hexdigest()

    expected = send(rows)
    assert set(expected) == {name(request), name(worker, other), name(independent)}
    message = expected[name(request)]
    assert "障害ログ件数：3" in message and "外部依存" in message and "非同期" in message and "処理" in message
    assert "タイムアウト" not in message and "700000〜1900000" in message
    assert "start$3D700000$26end$3D1900000" in message and other not in message and worker not in message
    assert f'"{request}"' in message and independent not in message
    index_message = expected[name(worker, other)]
    assert "障害ログ件数：1" in index_message and "start$3D1700000$26end$3D2300000" in index_message
    assert f'"{worker}" "{other}"' in index_message and request not in index_message
    uncertain = expected[name(independent)]
    assert "障害ログ件数：1" in uncertain and "調査時間帯：記録なし" in uncertain and "start$3D" not in uncertain
    assert all(
        secret not in value and "a" * 24 not in value and len(value.encode()) <= NOTICE_MAX_BYTES
        for value in expected.values()
    )
    assert send(list(reversed(rows))) == expected
    assert send(rows, "/fixture/reporter") == {}
    client.start_execution.side_effect = ClientError(
        {"Error": {"Code": "ExecutionAlreadyExists"}}, "StartExecution"
    )
    assert send(rows) == expected


def test_incident_recorded_identifiers_only(monkeypatch, caplog, tmp_path, expected_error):
    """障害の要求IDと業務相関IDを記録の有無で分け、旧配送識別子・調査時刻を維持し、出力条件の変更を検査する。"""
    from hashlib import sha256
    from pathlib import Path
    from shutil import copytree

    from botocore.exceptions import ClientError

    from packages.backend.src.event_log import Failure, Operation, emit, scope
    from packages.backend.src.operations import NOTICE_MAX_BYTES
    from packages.tools.log_inventory import WRITER_FLOW, writer_sites

    traces = [f"00000000-0000-4000-a000-{value:012d}" for value in (372, 373, 374, 375, 376)]
    trace, runtime, combined, outer, foreign = traces
    secret = "synthetic-question-document-signature-token"
    events = {}
    for key in (trace, combined, outer):
        with caplog.at_level(logging.ERROR), scope(trace=key, session="e" * 24):
            item = emit(Operation.API, 503, Failure.DEPENDENCY)
        assert item.requestId is None and str(item.trace) == key
        events[key] = caplog.records[-1].message

    def typed(key, stamp, **extra):
        return {
            "id": "typed-" + key,
            "timestamp": stamp,
            "message": json.dumps({"level": "ERROR", "message": events[key], "token": secret} | extra),
        }

    def runtime_row(key, stamp, **extra):
        return {
            "id": key,
            "timestamp": stamp,
            "message": json.dumps({"level": "ERROR", "record": {"status": "error"}, "document": secret} | extra),
        }

    rows = [
        typed(trace, 1_000_000),
        runtime_row("recorded-runtime", 2_000_000, requestId=runtime),
        runtime_row(secret, 3_000_000),
        typed(combined, 4_000_000),
        runtime_row("combined-runtime", 4_500_000, requestId=combined),
        typed(outer, 5_000_000, requestId=outer),
        typed(trace, 9_000_000, requestId=foreign) | {"id": "unrelated-outer"},
    ]
    group = "/fixture/operations"
    client = Mock()
    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: client)
    monkeypatch.setenv("FAILURE_LOG_GROUP", group)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    monkeypatch.setenv("DELIVERY_ARN", "fixture-delivery")

    def send(items):
        client.reset_mock()
        batch = {"messageType": "DATA_MESSAGE", "logGroup": group, "logStream": FIXTURE_STREAM, "logEvents": items}
        notify({"awslogs": {"data": base64.b64encode(gzip.compress(json.dumps(batch).encode())).decode()}}, None)
        return {
            call.kwargs["name"]: json.loads(call.kwargs["input"])["message"]
            for call in client.start_execution.call_args_list
        }

    def name(key):
        return sha256(json.dumps([group, [key]]).encode()).hexdigest()

    missing_key = sha256(secret.encode()).hexdigest()
    observed = send(rows)
    assert set(observed) == {name(key) for key in (trace, runtime, missing_key, combined, outer)}
    missing = observed[name(missing_key)]
    assert "要求ID：未記録\n相関ID：未記録\n" in missing and "要求ID未記録" in missing
    assert missing_key not in missing and "絞り込み条件" not in missing and "2700000〜3300000" in missing
    actual_trace = observed[name(trace)]
    assert f"要求ID：未記録\n相関ID：{trace}\n" in actual_trace and f'絞り込み条件："{trace}"' in actual_trace
    assert "700000〜1300000" in actual_trace and foreign not in actual_trace
    actual_runtime = observed[name(runtime)]
    assert (
        f"要求ID：{runtime}\n相関ID：未記録\n" in actual_runtime and f'絞り込み条件："{runtime}"' in actual_runtime
    )
    resumed = observed[name(combined)]
    assert f"要求ID：{combined}\n相関ID：{combined}\n" in resumed
    assert "障害ログ件数：2" in resumed and "3700000〜4800000" in resumed
    confirmed_outer = observed[name(outer)]
    assert f"要求ID：{outer}\n相関ID：{outer}\n" in confirmed_outer
    assert all(
        secret not in item and "e" * 24 not in item and len(item.encode()) <= NOTICE_MAX_BYTES
        for item in observed.values()
    )
    assert send(list(reversed(rows))) == observed
    client.start_execution.side_effect = ClientError(
        {"Error": {"Code": "ExecutionAlreadyExists"}}, "StartExecution"
    )
    assert send(rows) == observed

    source = tmp_path / "source"
    backend = source / "packages/backend/src"
    copytree(Path("packages/backend/src"), backend, ignore=lambda *_: ["__pycache__"])
    original = writer_sites(source)
    assert len(WRITER_FLOW) == 10 and len(original) == 9 and sum(map(len, original.values())) == 10
    for filename, before, after in (
        ("worker.py", "except Exception:", "except TimeoutError:"),
        ("api.py", "@app.exception_handler(Exception)", "@app.exception_handler(TimeoutError)"),
        ("operations.py", "if active.get() is not None:", "if active.get() is None:"),
        ("event_log.py", "logging.ERROR if status >= 500 else logging.INFO", "logging.INFO"),
    ):
        target = backend / filename
        before_source = target.read_text()
        after_source = before_source.replace(before, after, 1)
        assert before_source != after_source
        target.write_text(after_source)
        with expected_error(ValueError, match="実出力条件"):
            writer_sites(source)
        target.write_text(before_source)
        assert writer_sites(source) == original
    file = backend / "worker.py"
    file.write_text("# synthetic comment only\n" + file.read_text())
    assert writer_sites(source).keys() == original.keys()


def test_lambda_untyped_log_source_boundary(tmp_path, expected_error, request):
    """配備対象の直接ログを拒み、型付き出力とツール・テスト・通常のファイル処理を区別する。"""
    from shutil import copytree

    from packages.tools.ci.source_policy import LAMBDA_SOURCE_AREAS, violations
    from packages.tools.log_inventory import writer_sites

    root = Path.cwd()
    baseline = writer_sites(root)
    assert len(baseline) == 9 and sum(map(len, baseline.values())) == 10
    fixture = tmp_path / "source"
    for area in LAMBDA_SOURCE_AREAS:
        copytree(root / area, fixture / area, ignore=lambda *_: ["__pycache__"])
    assert writer_sites(fixture) == baseline
    cases = (
        ("print", "packages/backend/src/", "def untyped(value):\n    print(value)\n"),
        ("builtins-alias", "packages/backend/src/", "from builtins import print as p\np('synthetic')\n"),
        ("logging-alias", "packages/backend/src/", "import logging as l\nl.error('synthetic')\n"),
        (
            "logger-import",
            "packages/agent/src/",
            "from logging import getLogger as g\ng(__name__).info('synthetic')\n",
        ),
        ("logger-argument", "packages/backend/src/", "def untyped(logger, value):\n    logger.error(value)\n"),
        ("stdout", "packages/model/src/", "import sys as s\ns.stdout.write('synthetic')\n"),
        ("stderr", "packages/database/src/", "from sys import stderr as output\noutput.write('synthetic')\n"),
        ("traceback", "packages/model/encoder/", "from traceback import print_exc as dump\ndump()\n"),
        ("warnings", "packages/backend/src/", "from warnings import warn as message\nmessage('synthetic')\n"),
        ("descriptor", "packages/model/encoder/", "import os as io\nio.write(2,b'synthetic')\n"),
        ("standard-open", "packages/backend/src/", "open('/dev/stdout','w').write('synthetic')\n"),
        ("explicit-getattr", "packages/backend/src/", "import sys\ngetattr(sys,'stderr').write('synthetic')\n"),
        ("unresolved-import", "packages/backend/src/", "from warnings import *\nwarn('synthetic')\n"),
    )
    observed = []
    for name, area, source in cases:
        relative = area + "synthetic_untyped.py"
        changed = fixture / relative
        changed.write_text(source)
        errors = list(violations(source, relative))
        assert errors and all("型付きEvent以外" in cause for _, cause in errors), (name, errors)
        with expected_error(ValueError, match="型付きEvent以外のLambda直接ログ出力"):
            writer_sites(fixture)
        changed.unlink()
        assert writer_sites(fixture) == baseline
        observed.append(name)
    # 中央Eventの既存出力を許すが、他の関数に直接出力を追記することは許さない。
    central = fixture / "packages/backend/src/event_log.py"
    original = central.read_text()
    assert not list(violations(original, "packages/backend/src/event_log.py"))
    central.write_text(original + "\n\ndef untyped(value):\n    logging.error(value)\n")
    with expected_error(ValueError, match="型付きEvent以外のLambda直接ログ出力"):
        writer_sites(fixture)
    central.write_text(original)
    # QA376で分離された入口判定そのものも、出力条件の正本から抜けてはならない。
    entrance = fixture / "packages/backend/src/browser_session.py"
    original = entrance.read_text()
    without_secret = original.replace("secret.strip() and", "True and", 1)
    assert original != without_secret
    entrance.write_text(without_secret)
    with expected_error(ValueError, match="実出力条件"):
        writer_sites(fixture)
    entrance.write_text(original)
    assert writer_sites(fixture) == baseline
    # Lambda配布対象外のCLI・テスト・ブラウザーや、普通のファイル保存、解析用traceback文字列は対象外。
    for outside in ("packages/tools/cli.py", "tests/test_fixture.py", "packages/frontend/src/web_app/demo.py"):
        assert not list(violations("print('synthetic')\n", outside)), outside
    benign = (
        "import os, sys\nfrom traceback import format_exc\n"
        "def normal(dest, data):\n    dest.write(data)\n    return sys.version, os.path.basename(data), format_exc()\n"
    )
    assert not list(violations(benign, "packages/backend/src/synthetic_benign.py"))
    request.node.user_properties.append(
        (
            "direct_log390",
            json.dumps(
                {
                    "rejected": observed,
                    "central_extra_rejected": True,
                    "origin_control_change_rejected": True,
                    "registered_sites": 10,
                    "cli_test_browser_outside": True,
                    "platform_runtime_logs_not_claimed": True,
                },
                ensure_ascii=False,
            ),
        )
    )
