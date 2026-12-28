"""公開後の閲覧処理と再申請の実装列。"""

import json
import subprocess
import sys
from xml.etree import ElementTree as ET

from packages.backend.src.wiki import Wiki
from packages.database.src.objects import Objects
from packages.database.src.store import transaction
from packages.tools.ci import spec_coverage as spec
from packages.tools.testing.storage_trace import snapshot
from tests.test_business_decisions import ACCESS, CONTENT, seed


def apply(db, action):
    doc = db.get("doc", "doc")
    if action == "revise":
        return Wiki(db, Objects(), "owner").revise(
            "doc", CONTENT | {"expected": doc["sequence"], "expected_route": ["project_leader"]}
        )
    if action == "request":
        return Wiki(db, Objects(), "reader").request_access("doc")
    if action == "read":
        return Wiki(db, Objects(), "reader").read("doc", revision=doc["published"])
    leader = Wiki(db, Objects(), "approver")
    if action == "publish":
        return leader.vote("doc", doc["draft"], True, doc["sequence"])
    generation = db.get("access", ACCESS)["generation"]
    if action == "revoke":
        return leader.revoke_access(ACCESS, generation)
    if action in ("grant", "return"):
        return leader.access_vote(
            ACCESS, generation, action == "grant", reason="再確認" if action == "return" else None
        )
    raise ValueError(action)


def state():
    saved = snapshot()
    doc = saved["doc", "doc"][1]
    if doc["draft"] and saved["rev", doc["draft"]][1]["status"] == "承認待ち":
        return "draft"
    if not doc["published"] or saved["rev", doc["published"]][1]["status"] != "公開済み":
        raise ValueError("公開版の確定に失敗しました。")
    if ("access", ACCESS) not in saved:
        return "released"
    return {"承認済み": "granted", "取消済み": "revoked", "差戻し": "returned", "承認待ち": "pending"}[
        saved["access", ACCESS][1]["status"]
    ]


def walk(directory, monkeypatch, actions):
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.setenv("WIKI_DB", str(directory) + ".db")
    monkeypatch.setenv("WIKI_OBJECTS", str(directory))
    seed("publish", {})
    with transaction(write=True) as db:
        db.remove("access", ACCESS)
    states = [state()]
    for action in actions:
        with transaction(write=True) as db:
            result = apply(db, action)
            if action == "read" and (result["id"] != "r5" or result["sections"] != CONTENT["sections"]):
                raise ValueError("閲覧版が一致しません。")
        states.append(state())
    return states


def test_transition_pairs(tmp_path, monkeypatch, request):
    """検証者は到達できるすべての連続二遷移を最短の初期化列で再生し、各段階の確定行と照合できる。"""
    records = []
    for index, (actions, expected) in enumerate(spec.paths().items()):
        actual = walk(tmp_path / str(index), monkeypatch, actions)
        records.append((actions, actual))
        assert actual == expected
    assert len(records) == len(spec.paths())
    request.node.user_properties.append(("spec_paths", json.dumps(records)))


def test_generated_regressions(tmp_path, request):
    """開発者は判定の境界と取消の列を欠測させ、同じ入力から生成した二つの回帰を実際に実行できる。"""
    tables = spec.space.check()["tables"]
    points = {(name, spec.digest(p)): p for name in tables for p in spec.space.domain(name)}
    missing = spec.sample(tables, points, spec.paths())
    first = spec.generate(missing)
    assert first == spec.generate(spec.sample(tables, dict(reversed(points.items())), spec.paths()))
    assert len(missing) == 2 and missing[0]["input"]["sequence"] == 0
    assert missing[1]["actions"] == ["publish", "request", "grant", "revoke"]
    path = tmp_path / "test_generated.py"
    path.write_text(first)
    report = tmp_path / "results.xml"
    run = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-q",
            "-p",
            "conftest",
            "-o",
            "enable_assertion_pass_hook=true",
            f"--junitxml={report}",
            str(path),
        ],
        capture_output=True,
        text=True,
        timeout=90,
    )
    assert run.returncode == 0, run.stdout + run.stderr
    executed = ET.parse(report).findall(".//testcase")
    assert [case.get("name") for case in executed] == [f"test_regression_{i}" for i in range(len(missing))]
    assert all(
        case.find("failure") is None and case.find("error") is None and case.find("skipped") is None
        for case in executed
    )
    assert all(len(case.findall("./properties/property[@name='assertion_line']")) == 1 for case in executed)
    request.node.user_properties.append(
        ("regression_run", json.dumps({"digest": spec.digest(first), "passed": len(executed)}))
    )
