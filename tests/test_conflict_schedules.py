"""取引の読取、更新、確定、返却と外部処理の境界。"""

import asyncio
import json

import pytest

from packages.backend.src import api, outbox
from packages.database.src import store
from packages.tools.ci import conflict_schedule as model
from packages.tools.testing.storage_trace import snapshot
from tests import conflict_orders418 as real


@pytest.mark.parametrize(
    ("name", "reverse"),
    [
        pytest.param(name, reverse, id=f"{name}-{int(reverse)}")
        for name in model.PAIRS
        for reverse in (False, True)
    ],
)
def test_conflict_orders(tmp_path, monkeypatch, request, name, reverse):
    """業務担当者は双方の確定順で管理者、承認、失効、返却、再配信の同期点と対象外データの不変を確認できる。"""
    before = real.prepare(tmp_path / "order", monkeypatch, name)
    if name in ("search", "quote"):
        record = real.read_race(before, name, reverse)
    elif name == "worker":
        record = real.worker_race(before, reverse, monkeypatch)
    else:
        actions = model.PAIRS[name]
        first, second = actions[::-1] if reverse else actions
        record = real.race(before, first, second)
    result = model.validate(name, reverse, record)
    assert record["connections"] >= 3 and record["unchanged"]
    assert result["admins"] and result["events"] == model.steps(name, reverse)
    assert result == model.outcome(name, reverse)
    request.node.user_properties.append(("conflict_case", json.dumps(record)))


@pytest.mark.parametrize("kind", ("publish", "grant"))
def test_response_loss(tmp_path, monkeypatch, request, kind):
    """決定者は承認確定後に応答が届かなくても同じ内容の再送で監査・通知・世代を増やさない。"""
    before = real.prepare(tmp_path / "lost", monkeypatch, kind)
    record = real.lost_response(before, kind)
    assert record["events"][-1] == ["resend", "reject-409"]
    assert record["events"][3:5] == [["original", "commit"], ["original", "lost"]]
    assert not record["duplicate"]
    assert model.validate("lost-" + kind, False, record) == model.outcome("lost-" + kind, False)
    request.node.user_properties.append(("conflict_case", json.dumps(record)))


def test_external_boundary(tmp_path, monkeypatch, expected_error, request):
    """運用者は模擬SQLSTATE競合の取消と、送信後の応答消失で重複し得る外部配送を区別できる。"""
    import boto3

    class SerializationFailure(Exception):
        sqlstate = "40001"

    before = real.prepare(tmp_path / "boundary", monkeypatch, "worker")
    with expected_error(store.Conflict) as failure:
        with store.transaction(write=True) as db:
            db.remove("outbox", "r5")
            raise SerializationFailure
    assert isinstance(failure.value.__cause__, SerializationFailure)
    response = asyncio.run(api.conflict(None, failure.value))
    assert response.status_code == 409 and snapshot() == before
    sent = []

    class Queue:
        def send_message(self, **input):
            sent.append(input["MessageBody"])
            if len(sent) == 1:
                raise TimeoutError("送信後の応答消失")

    monkeypatch.setattr(boto3, "client", lambda service, **options: Queue())
    monkeypatch.setenv("QUEUE_URL", "synthetic://queue")
    job = before["outbox", "r5"][1]
    outbox.dispatch([job])
    assert sent == ["r5"] and snapshot() == before
    outbox.recover()
    recovered = snapshot()
    outbox.recover()
    assert snapshot() == recovered and sent == ["r5", "r5"]
    assert recovered["outbox", "r5"][0] == before["outbox", "r5"][0] + 1
    request.node.user_properties.append(
        (
            "external_boundary",
            json.dumps(
                dict(
                    sqlstate=failure.value.__cause__.sqlstate,
                    status=response.status_code,
                    retry_limit=len(sent) - 1,
                    simulated_deliveries=len(sent),
                    external_atomic=len(set(sent)) == len(sent),
                )
            ),
        )
    )
