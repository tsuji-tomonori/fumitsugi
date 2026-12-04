"""障害の追跡と通知で扱うデータを確認する。"""

import base64
import gzip
import json
import logging
from types import SimpleNamespace
from unittest.mock import Mock

import boto3

from packages.backend.src.operations import api_result, notify


def test_api_trace(caplog):
    """同じ認証セッションの操作を照合でき、ログにはトークンや認証クレーム原文が残らない。"""
    claims = {"origin_jti": "session-for-test", "email": "private-address"}
    event = {"requestContext": {"authorizer": {"jwt": {"claims": claims}}}}
    with caplog.at_level(logging.INFO):
        api_result(event, SimpleNamespace(aws_request_id="first"), 200)
        api_result(event, SimpleNamespace(aws_request_id="second"), 503)
        api_result({}, None, 401)
    first, second, other = [json.loads(record.message) for record in caplog.records]
    assert first["session"] == second["session"] and len(first["session"]) == 24
    assert second["requestId"] == "second" and second["status"] == 503
    assert other["session"] is None
    assert caplog.records[1].levelno == logging.ERROR
    assert all(value not in caplog.text for value in claims.values())


def test_error_notification(monkeypatch):
    """障害通知からログを開ける。通知の対象はエラーの識別子と件数に限定する。"""
    client = Mock()
    monkeypatch.setattr(boto3, "client", lambda name: client)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    monkeypatch.setenv("TOPIC_ARN", "test-topic")
    batch = {"logGroup": "/operations", "logStream": "runtime/01", "logEvents": []}

    def send(kind):
        data = json.dumps({**batch, "messageType": kind}).encode()
        notify({"awslogs": {"data": base64.b64encode(gzip.compress(data)).decode()}}, None)

    send("CONTROL_MESSAGE")
    send("DATA_MESSAGE")
    assert not client.publish.called
    batch["logEvents"] = [
        {"id": "first", "message": json.dumps({"requestId": "request-1", "message": "private-text"})},
        {"id": "second", "message": "private-text"},
        {"id": "third", "message": "null"},
    ]
    send("DATA_MESSAGE")
    notice = client.publish.call_args.kwargs
    assert notice["TopicArn"] == "test-topic"
    assert "request-1, second, third" in notice["Message"]
    assert "private-text" not in notice["Message"]
    assert "$2Foperations" in notice["Message"]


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
    monkeypatch.setitem(sys.modules, "navigation", SimpleNamespace(decode=None))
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
    for expected, pins in ((sha, {"Api": 8}), ("b" * 40, {})):
        with expected_error(ValueError):
            verified(old, current, expected, pins, "12")
    functions.get_alias.return_value["RoutingConfig"] = {"AdditionalVersionWeights": {"8": 0.1}}
    with expected_error(ValueError, match="一意"):
        collect(cfn, functions, sha)
