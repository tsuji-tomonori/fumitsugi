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
    batch = {"logGroup": "/operations", "logStream": "runtime/01", "logEvents": []}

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
    batch = {
        "messageType": "DATA_MESSAGE",
        "logGroup": "/fixture/operations",
        "logStream": "fixture-stream",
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
    from packages.frontend.src.web_app import navigation

    monkeypatch.setitem(sys.modules, "navigation", navigation)
    monkeypatch.setitem(sys.modules, "pyodide.http", SimpleNamespace(pyfetch=fetch))
    spec = spec_from_file_location("browser_tab_test", Path("packages/frontend/src/web_app/session.py"))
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
        "logStream": "worker",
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
    assert classify({"record": {"status": "timeout", "requestId": rid}}) == (Failure.TIMEOUT, rid, rid, [rid])
    assert classify({"record": "unknown", "level": "INFO"}) is None
    assert "sensitive" not in str(classify({"level": "ERROR", "requestId": "sensitive"}))


def test_production_receipt(expected_error):
    """実配備の最小記録を新規保存・再読込し、同じ版の再送を許しつつ異なる内容を拒否する。"""
    from io import BytesIO

    from botocore.exceptions import ClientError

    from packages.tools.ci.production_receipt import persist

    client = Mock()
    sha = "a" * 40
    data = json.dumps({"sha": sha, "lifecycle": "success"}, sort_keys=True).encode()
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


def test_alias_source_history(expected_error):
    """関数別の保持版と配備元を結び、未知の旧版を区別し、誤った切戻し先・別SHAと機密値を拒否する。"""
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

    from packages.infra.approval_graph_floor import coordinated_configuration, graph_configuration
    from packages.tools.ci.approval_graph_rollout import (
        gate,
        get_proof,
        verify_after,
        verify_archive,
        verify_g6,
        verify_run,
    )

    floor = {"version": 9, "source_sha": "a" * 40, "production_run": 70}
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
    source = json.loads(Path("deploy/approval-graph.json").read_text())
    assert graph_configuration(source, json.loads(Path("deploy/rollback.json").read_text())) == source
    # 実際にdeploy.ymlが呼ぶ入口でも、共同床と表計算の本番ON拒否を使う。
    from packages.tools.ci.approval_graph_rollout import run as rollout

    monkeypatch.chdir(tmp_path)
    (tmp_path / "deploy").mkdir()
    before = tmp_path / "previous.json"
    output = tmp_path / "gate.json"
    monkeypatch.setenv("GITHUB_SHA", "e" * 40)
    (tmp_path / "deploy/rollback.json").write_text("{}")

    def save_config(graph, native):
        (tmp_path / "deploy/approval-graph.json").write_text(json.dumps(graph))
        (tmp_path / "deploy/native-spreadsheet.json").write_text(json.dumps(native))

    save_config(default, default)
    before.write_text(json.dumps({"release_sha": None, "functions": {}}))
    rollout(before, output, repository)
    assert json.loads(output.read_text())["enabled"] == {"approval_graph": False, "native_spreadsheet": False}
    joint_api = fixture_api | {"native_spreadsheet_format": 1, "native_spreadsheet_enabled": False}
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

    def receipt(repo, requested, *, joint=False):
        assert repo == repository and joint is True
        fetched.append(requested)
        return {
            "verified": joint_before if requested["production_run"] == 70 else joint_registered,
            "production_run": str(requested["production_run"]),
        }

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
    with expected_error(ValueError, match="本番編集"):
        rollout(before, output, repository)
    save_config(registered, default)
    with expected_error(ValueError, match="同一"):
        rollout(before, output, repository)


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
