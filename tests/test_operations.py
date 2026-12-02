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
