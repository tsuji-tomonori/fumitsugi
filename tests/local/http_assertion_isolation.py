"""同一ケースの別実行文脈を直接 HTTP 検査と混ぜないことを JUnit の有効時に検証する。"""

import json
from concurrent.futures import ThreadPoolExecutor
from contextvars import Context, copy_context

import pytest

from packages.tools.testing.http_trace import Operation

ROUTE = ("GET", "/synthetic", 200)
OPERATION = Operation("合成の本文", ROUTE, 'body == {"ok": True}', status_assertion="status == 200")
TRACE = json.dumps({"route": ROUTE, "number": 7})


def unrelated():
    ready = {"ok": True}
    assert ready["ok"]


def test_only_own_assertions_join_the_http_receipt(http_assertions, request):
    """別スレッドや別文脈の成功を残しても、直接照合には本来の二式だけを順に残す。"""
    assert request.config.getoption("xmlpath"), "この合成試験は --junitxml と共に実行する。"
    status, body = 200, {"ok": True}
    with ThreadPoolExecutor(max_workers=1) as worker, http_assertions("own", OPERATION, TRACE):
        saved_scope = copy_context()
        worker.submit(unrelated).result()
        worker.submit(copy_context().run, unrelated).result()
        Context().run(unrelated)
        assert status == 200
        assert body == {"ok": True}

    saved_scope.run(unrelated)

    def observations(key):
        return [value for label, value in request.node.user_properties if label == key]

    (raw,) = observations("http_assertion")
    assert json.loads(raw)["assertions"] == list(OPERATION.assertions)
    recorded = observations("observation")
    attached = [line.split(" → ")[0] for line in recorded if line.endswith("true [HTTP 7]")]
    assert [line.split(" ", 1)[1] for line in attached] == list(OPERATION.assertions)
    ordinary = [line for line in recorded if 'ready["ok"] → ' in line]
    assert len(ordinary) == 4 and all("[HTTP " not in line for line in ordinary)


@pytest.mark.parametrize("change", ["missing", "extra", "order"])
def test_http_assertions_still_fail_when_own_checklist_differs(http_assertions, request, change):
    """自分の期待式が欠落・余分・順序違いなら照合成功を書かない。"""
    assert request.config.getoption("xmlpath"), "この合成試験は --junitxml と共に実行する。"
    status, body = 200, {"ok": True}
    with pytest.raises(ValueError, match="操作別に実行した検査式がありません"):
        with http_assertions("incomplete", OPERATION, TRACE):
            if change == "order":
                assert body == {"ok": True}
            assert status == 200
            if change == "extra":
                assert len(body) == 1
                assert body == {"ok": True}
    assert not any(key == "http_assertion" for key, _ in request.node.user_properties)
