from unittest.mock import MagicMock

from starlette.requests import Request

from packages.backend.src.api import principal
from packages.backend.src.schemas import Revision
from packages.backend.src.wiki import Problem
from tests.test_publication import doc, group, update


def test_claims(expected_error, monkeypatch):
    """アクセス用トークンと監査グループの所属をAPI Gatewayのクレームから読む。"""

    from packages.backend.src.browser_session import COOKIE, proof

    monkeypatch.setenv("ORIGIN_SECRET", "unit-fixture")

    def actor(cookie=True, **fields):
        req = Request(
            {
                "type": "http",
                "headers": [
                    (b"authorization", b"Bearer example"),
                    (b"cookie", (COOKIE + "=" + (proof("example") if cookie else "other")).encode()),
                ],
                "aws.event": {"requestContext": {"authorizer": {"jwt": {"claims": fields}}}},
            }
        )
        return principal(req)

    with expected_error(Problem, match="再度ログイン"):
        actor(cookie=False, sub="u", token_use="access")
    for value in ('["auditors"]', "[auditors editors]", ["auditors"]):
        assert actor(sub="u", token_use="access", **{"cognito:groups": value}) == ("u", True, False)
    assert actor(sub="u", token_use="access") == ("u", False, False)
    assert actor(sub="u", token_use="access", **{"cognito:groups": ["admins"]}) == ("u", False, True)
    with expected_error(Problem):
        actor(sub="u", token_use="id")


def test_revision_limits(expected_error):
    """添付名の重複と本文・添付のサイズ超過を公開前に弾く。"""
    data = {"title": "題", "expected": 1, "sections": [{"heading": "節", "text": "文"}]}
    item = {"name": "file", "data": "YQ=="}
    with expected_error(ValueError) as error:
        Revision(**data, attachments=[item, item])
    assert "添付名が重複" in error.value.errors()[0]["msg"]
    with expected_error(ValueError) as error:
        Revision(**data, attachments=[{**item, "name": str(i), "data": "YWFh" * 110000} for i in range(4)])
    assert "添付の合計" in error.value.errors()[0]["msg"]
    with expected_error(ValueError) as error:
        Revision(**{**data, "sections": [{"heading": "節", "text": "あ" * 8000}] * 3})
    assert "本文は50 KB以内" in error.value.errors()[0]["msg"]


def test_group_controls(wiki, expected_error):
    """上位部署のリーダーとプロジェクト所属を照合し設定の競合を止める。"""
    dept = group(wiki, "部署")
    project = group(wiki, parent=dept["id"])
    with expected_error(Problem):
        wiki.group({**dept, "expected": 9}, dept["id"])
    with expected_error(Problem):
        wiki.group({**project, "parent": None}, project["id"])
    wiki.me = "other"
    with expected_error(Problem):
        group(wiki, parent=dept["id"])
    with expected_error(Problem):
        group(wiki, parent=project["id"])
    with expected_error(Problem):
        wiki.group({**dept, "expected": 1}, dept["id"])
    with expected_error(Problem):
        group(wiki, leaders=["stranger"])
    with expected_error(Problem):
        doc(wiki, project)
    assert all("leaders" not in g for g in wiki.groups())


def test_queue_publication(wiki, monkeypatch):
    """公開版に対応する索引メッセージだけを遅延配信する。"""
    import boto3

    queue = MagicMock()
    monkeypatch.setattr(boto3, "client", lambda name, **kwargs: queue)
    monkeypatch.setenv("QUEUE_URL", "queue")
    project = group(wiki)
    published = update(wiki, doc(wiki, project))
    from uuid import UUID

    trace = wiki.db.get("outbox", published["published"])["trace"]
    assert str(UUID(trace)) == trace
    from packages.backend.src import outbox

    assert not queue.send_message.called
    outbox.dispatch(wiki.pending)
    queue.send_message.assert_called_once_with(
        QueueUrl="queue",
        MessageBody=published["published"],
        DelaySeconds=60,
        MessageAttributes={"trace": {"DataType": "String", "StringValue": trace}},
    )
    waiting = update(wiki, doc(wiki, project, steps=[project["id"]]))
    assert waiting["draft"] and queue.send_message.call_count == 1


def test_decision_table():
    """規程の確認者は根拠の真偽・不足・空の組合せから三値を一意に判断できる。"""
    from packages.model.src.decision import Verdict, decide

    for facts, expected in [
        ({}, Verdict.UNKNOWN),
        ({"A": True}, Verdict.UNKNOWN),
        ({"A": False}, Verdict.FAIL),
        ({"A": True, "B": True}, Verdict.PASS),
        ({"A": True, "B": False}, Verdict.FAIL),
    ]:
        assert decide(["A", "B"], facts) == expected
    assert decide([], {}) == Verdict.UNKNOWN
