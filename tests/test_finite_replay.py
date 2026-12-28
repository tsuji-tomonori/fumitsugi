"""名前付きのモデル実行を操作ごとに確定して別接続で照合する。"""

import json
import os
from pathlib import Path

from packages.backend.src.errors import Problem
from packages.backend.src.wiki import Wiki
from packages.database.src.objects import Objects
from packages.database.src.store import transaction
from packages.tools.ci.finite_traces import plan
from packages.tools.testing.storage_trace import snapshot
from tests.test_business_decisions import ACCESS, seed
from tests.test_publication import doc, group, update
from tests.test_spec_paths import apply


def access(actions):
    seed("grant", {})
    with transaction(write=True) as db:
        db.remove("access", ACCESS)
    result = []
    for action in [None, *actions]:
        if action:
            with transaction(write=True) as db:
                if action == "withdraw":
                    Wiki(db, Objects(), "reader").withdraw_access(ACCESS, 1)
                else:
                    apply(db, {"apply": "request", "grant": "grant", "revoke(2, true)": "revoke"}[action])
        saved = snapshot()
        if ("access", ACCESS) in saved:
            row = saved["access", ACCESS][1]
            status = {"承認待ち": "Pending", "取下げ": "Withdrawn", "承認済み": "Granted", "取消済み": "Revoked"}
            result.append([status[row["status"]], row["generation"]])
        else:
            result.append(["NoneYet", 0])
    return result


def decision(actions):
    seed("publish", {})
    result = []
    for action in [None, *actions]:
        if action:
            before = snapshot()
            for accept in [True, False] if action == "step" else [action.endswith(",true)")]:
                try:
                    with transaction(write=True) as db:
                        Wiki(db, Objects(), "approver").vote("doc", "r5", accept, 5, reason="判断の記録")
                except Problem as error:
                    if action != "step" or error.code != 409 or before != snapshot():
                        raise
                else:
                    if action == "step":
                        raise ValueError("古い世代の再送が確定しました。")
        saved = snapshot()
        outcome = {"承認待ち": "pending", "公開済み": "approved", "差戻し": "returned"}
        result.append(
            [
                outcome[saved["rev", "r5"][1]["status"]],
                saved["doc", "doc"][1]["sequence"] - 5,
                sum(k == "audit" and value[1]["kind"] in ("承認", "差戻し") for (k, _), value in saved.items()),
            ]
        )
    return result


def publication(actions):
    with transaction(write=True) as db:
        w = Wiki(db, Objects(), "owner")
        first = group(w, leaders=["owner", "first"])
        second = group(w, leaders=["owner", "second"])
        key = doc(w, first)["id"]
    revisions = [None]
    result = []
    for action in [None, *actions]:
        if action:
            with transaction(write=True) as db:
                w = Wiki(db, Objects(), "owner")
                current = w.row("doc", key)
                if action.startswith("save"):
                    route = [first["id"], second["id"]] if action == "save(2)" else []
                    fresh = w.document(current | dict(steps=route, expected=current["sequence"]), key)
                    revisions.append(update(w, fresh)["latest"])
                else:
                    draft = w.row("rev", current["draft"])
                    w.me = "second" if draft["votes"] else "first"
                    w.vote(key, draft["id"], action == "approve", current["sequence"], reason="判断の記録")
        saved = snapshot()
        row = saved["doc", key][1]
        ballots = saved["rev", row["draft"]][1]["votes"] if row["draft"] else []
        result.append([revisions.index(row["published"]), revisions.index(row["draft"]), len(ballots)])
    return result


def test_quint_trace_replay(tmp_path, monkeypatch, request):
    """検証者は名前付きの閲覧、公開、競合操作を別DBで確定し、Quintの各段階と独立例に照合できる。"""
    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL"):
        monkeypatch.delenv(name, raising=False)
    traces = plan()
    if raw := os.environ.get("FUMITSUGI_FINITE_INPUT"):
        from packages.tools.ci.finite_check import checked_traces

        traces = checked_traces(Path(raw))
    assert traces == plan()
    observed = []
    for case in traces:
        monkeypatch.setenv("WIKI_DB", str(tmp_path / (case["name"] + ".db")))
        monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / case["name"]))
        execute = {"access": access, "publication": publication, "decision_race": decision}[case["model"]]
        actual = execute(case["steps"])
        assert actual == case["states"]
        observed.append(case | dict(states=actual))
    assert observed == plan()
    request.node.user_properties.append(("finite_replay", json.dumps(observed)))
