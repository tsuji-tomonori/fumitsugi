"""隔離DBで旧HTTP版と、並列承認を理解する無効状態の版を実際に切り替える。"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path
from uuid import UUID

DRIVER = Path(__file__).resolve()


def audit_storage_has_index(store):
    capabilities = [callable(getattr(store, name, None)) for name in ("record_audit", "audit_index_key")]
    assert capabilities[0] == capabilities[1], "監査原本と索引の仕様を確認できません。"
    return capabilities[0]


def read_observation(before, after, status, document, revision, indexed):
    rows_before, objects_before = before
    rows_after, objects_after = after
    old = {tuple(row) for row in rows_before}
    new = {tuple(row) for row in rows_after}
    expected = (2 if indexed else 1) if status == 200 else 0
    extra = new - old
    assert old <= new and objects_before == objects_after and len(extra) == expected, (
        "読取り前後の確定行・原本が期待と一致しません。"
    )
    if not expected:
        return 0
    by_kind = {row[0]: row for row in extra}
    assert set(by_kind) == ({"audit", "audit-trace"} if indexed else {"audit"}), (
        "監査原本または索引の追加種別が不正です。"
    )
    _, key, version, payload = by_kind["audit"]
    receipt = json.loads(payload)
    assert version == 1 and receipt["id"] == key and receipt["kind"] == "作業版閲覧"
    assert receipt["document"] == document and receipt["revision"] == revision and receipt["actor"] == "owner"
    if indexed:
        assert key.startswith("y/")
        trace = receipt["trace"]
        assert str(UUID(trace)) == trace
        _, index_key, index_version, index_payload = by_kind["audit-trace"]
        assert index_version == 1 and index_key == trace.replace("-", "") + "/" + key.removeprefix("y/")
        assert json.loads(index_payload) == {"id": index_key, "event": key}
    return expected


def read_observation_contract():
    # 旧版の1行と索引対応版の2行を、実測と同じ型の固定負例で区別する。
    row = ("doc", "doc", 1, "{}")
    before = ([row], {"body": "unchanged"})
    audit = {
        "id": "y/doc/event",
        "kind": "作業版閲覧",
        "actor": "owner",
        "document": "doc",
        "revision": "rev",
        "trace": "00000000-0000-4000-8000-000000000001",
    }
    event = ("audit", audit["id"], 1, json.dumps(audit))
    index_key = "00000000000040008000000000000001/doc/event"
    index = ("audit-trace", index_key, 1, json.dumps({"id": index_key, "event": audit["id"]}))

    def result(*rows):
        return ([row, *rows], before[1])

    assert read_observation(before, result(event), 200, "doc", "rev", False) == 1
    assert read_observation(before, result(event, index), 200, "doc", "rev", True) == 2
    assert read_observation(before, before, 409, "doc", "rev", True) == 0
    for after, status, indexed in (
        (result(event), 200, True),
        (result(event, index), 200, False),
        (result(event, ("audit-trace", index_key, 1, json.dumps({"id": index_key, "event": "wrong"}))), 200, True),
        (result(event, ("audit-trace", "wrong", 1, index[3])), 200, True),
        (result(event, index), 409, True),
        (([event, index, ("doc", "doc", 2, "{}")], before[1]), 200, True),
        (([row, event, index], {"body": "changed"}), 200, True),
    ):
        try:
            read_observation(before, after, status, "doc", "rev", indexed)
        except AssertionError:
            pass
        else:
            raise ValueError("誤った監査原本・索引または拒否時副作用を受け入れました。")


def step(folder, action):
    sys.path.insert(0, str(Path.cwd()))
    from fastapi.testclient import TestClient

    from packages.backend.src.api import app, principal
    from packages.database.src.store import Store, transaction

    state_path = folder / "graph-state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    actor = "owner"
    admin = True
    app.dependency_overrides[principal] = lambda: (actor, False, admin)

    def snapshot():
        with transaction() as db:
            rows = list(db.sql("SELECT kind,id,version,payload FROM entries ORDER BY kind,id"))
        objects = {
            str(file.relative_to(folder / "objects")): hashlib.sha256(file.read_bytes()).hexdigest()
            for file in (folder / "objects").rglob("*")
            if file.is_file()
        }
        return rows, objects

    indexed = audit_storage_has_index(Store)

    with TestClient(app, raise_server_exceptions=False) as client:

        def http(method, path, data=None, expected=200):
            result = client.request(method, path, json=data)
            assert result.status_code == expected, (method, path, result.status_code, result.text[:1000])
            return result.json()

        if action == "seed":
            project = http(
                "POST",
                "/api/groups",
                {
                    "kind": "プロジェクト",
                    "name": "隔離並列承認",
                    "leaders": ["owner"],
                    "members": ["review-a", "review-b"],
                },
                201,
            )["id"]
            condition = http(
                "POST",
                "/api/groups",
                {
                    "kind": "部署",
                    "name": "条件参照先",
                    "leaders": ["owner"],
                },
                201,
            )["id"]
            stages = [{"id": "a", "assignee": "person/review-a"}, {"id": "b", "assignee": "person/review-b"}]
            route = [
                {"id": "a", "assignee": "person/review-a"},
                {"id": "b", "assignee": "person/review-b", "when_any": [condition]},
            ]
            pub = http("POST", "/api/documents", {"project": project}, 201)
            access = http("POST", "/api/documents", {"project": project}, 201)

            def revise(doc, text, expected):
                return http(
                    "POST",
                    "/api/documents/" + doc["id"] + "/revisions",
                    {
                        "title": "合成文書",
                        "sections": [{"heading": "本文", "text": text}],
                        "expected": expected,
                    },
                    201,
                )

            published = revise(pub, "旧公開版", pub["sequence"])
            opened = revise(access, "閲覧文書", access["sequence"])
            pub_route = http(
                "PUT",
                "/api/documents/" + pub["id"] + "/settings",
                {
                    "project": project,
                    "expected": published["sequence"],
                    "steps": route,
                },
            )
            pending = revise(pub, "未公開新版", pub_route["sequence"])
            http(
                "PUT",
                "/api/documents/" + access["id"] + "/settings",
                {
                    "project": project,
                    "expected": opened["sequence"],
                    "request_access": True,
                    "access_steps": stages,
                },
            )
            actor, admin = "reader", False
            access_request = http("POST", "/api/documents/" + access["id"] + "/access-requests", {}, 201)
            state.update(
                condition=condition,
                project=project,
                pub_id=pub["id"],
                pending=pending,
                original=published["published"],
                access_doc=access["id"],
                access_revision=opened["published"],
                access=access_request,
            )
        elif action == "old":
            before = snapshot()
            doc_path = "/api/documents/" + state["pub_id"]
            current = client.get(doc_path + "?workspace=true")
            after_read = snapshot()
            audits = read_observation(
                before, after_read, current.status_code, state["pub_id"], state["pending"]["draft"], indexed
            )
            before = after_read
            impact = http(
                "POST", "/api/organization-changes/preview", {"action": "削除", "target": state["condition"]}
            )
            actor, admin = "review-a", False
            old_vote = client.post(
                doc_path + "/votes",
                json={
                    "revision": state["pending"]["draft"],
                    "expected": state["pending"]["sequence"],
                    "accept": True,
                },
            )
            assert old_vote.status_code >= 400, "段階IDなしの旧式投票が通ってしまった。"
            assert snapshot() == before, "旧HTTP版の読取・拒否で記録が変化した。"
            graph_aware = (Path.cwd() / "packages/backend/src/approval_graph.py").exists()
            if graph_aware:
                assert impact["references"] >= 1
                assert current.status_code == 200
            state["old_observation"] = {
                "graph_aware": graph_aware,
                "workspace": current.status_code,
                "legacy_vote": old_vote.status_code,
                "delete_references": impact["references"],
                "rejected_operations_unchanged": True,
                "read_audit": audits,
                "audit_index": indexed,
            }
        else:
            doc_path = "/api/documents/" + state["pub_id"]
            access_path = "/api/access-requests/" + state["access"]["id"]
            before = snapshot()
            view = http("GET", doc_path + "?workspace=true")
            after_read = snapshot()
            audits = read_observation(before, after_read, 200, state["pub_id"], state["pending"]["draft"], indexed)
            before = after_read
            assert view["settings"]["published"] == state["original"]
            assert view["settings"]["draft"] == state["pending"]["draft"]
            assert len(view["progress"]["stages"]) == 2
            impact = http(
                "POST", "/api/organization-changes/preview", {"action": "削除", "target": state["condition"]}
            )
            assert impact["references"] == 1
            http(
                "POST",
                "/api/organization-changes",
                {
                    "change": {"action": "削除", "target": state["condition"]},
                    "receipt": impact["receipt"],
                },
                409,
            )
            http(
                "PUT",
                doc_path + "/settings",
                {
                    "project": state["project"],
                    "expected": state["pending"]["sequence"],
                    "steps": view["settings"]["steps"],
                },
                409,
            )
            actor, admin = "review-a", False
            http(
                "POST",
                doc_path + "/votes",
                {
                    "revision": state["pending"]["draft"],
                    "expected": state["pending"]["sequence"],
                    "accept": True,
                },
                422,
            )
            http("POST", access_path + "/votes", {"expected": state["access"]["generation"], "accept": True}, 422)
            assert snapshot() == before
            actor, admin = "reader", False
            assert http("GET", doc_path)["id"] == state["original"]
            http("GET", "/api/documents/" + state["access_doc"], expected=404)
            pub_version = state["pending"]["sequence"]
            access_version = state["access"]["generation"]
            for name in ("b", "a"):
                actor, admin = "review-" + name, False
                row = http(
                    "POST",
                    doc_path + "/votes",
                    {
                        "revision": state["pending"]["draft"],
                        "expected": pub_version,
                        "accept": True,
                        "stage_id": state["pub_id"] + "/" + name,
                    },
                )
                pub_version = row["sequence"]
                assert row["published"] == (state["original"] if name == "b" else state["pending"]["draft"])
                access = http(
                    "POST",
                    access_path + "/votes",
                    {
                        "expected": access_version,
                        "accept": True,
                        "stage_id": state["access_doc"] + "/" + name,
                    },
                )
                access_version = access["generation"]
                assert access["status"] == ("承認待ち" if name == "b" else "承認済み")
            actor, admin = "reader", False
            assert http("GET", doc_path)["id"] == state["pending"]["draft"]
            assert http("GET", "/api/documents/" + state["access_doc"])["id"] == state["access_revision"]
            with transaction() as db:
                assert db.get("rev", state["pending"]["draft"])["vote_stages"] == [
                    state["pub_id"] + "/b",
                    state["pub_id"] + "/a",
                ]
                assert db.get("access", state["access"]["id"])["vote_stages"] == [
                    state["access_doc"] + "/b",
                    state["access_doc"] + "/a",
                ]
                assert db.get("group", state["condition"]) is not None
            state["floor_observation"] = {
                "feature": "OFF",
                "pending_routes": "preserved",
                "delete": "refused",
                "legacy_vote": "refused",
                "settings": "refused",
                "publication": "joined",
                "access": "joined",
                "storage": "verified",
                "read_audit": audits,
                "audit_index": indexed,
            }
    state_path.write_text(json.dumps(state))


def compare(base):
    read_observation_contract()
    with tempfile.TemporaryDirectory(prefix="fumitsugi-graph-") as tmp:
        folder = Path(tmp)
        old = folder / "old"
        old.mkdir()
        archive = folder / "old.tar"
        subprocess.run(["git", "archive", "--format=tar", "-o", str(archive), base, "packages"], check=True)
        with tarfile.open(archive) as files:
            files.extractall(old, filter="data")
        isolated = {key: os.environ[key] for key in ("PATH", "LANG", "LC_ALL", "SYSTEMROOT") if key in os.environ}
        isolated.update(
            WIKI_DB=str(folder / "db.sqlite"),
            WIKI_OBJECTS=str(folder / "objects"),
            AWS_EC2_METADATA_DISABLED="true",
        )
        current = Path.cwd()
        for checkout, action, enabled in ((current, "seed", "1"), (old, "old", "0"), (current, "floor", "0")):
            subprocess.run(
                [sys.executable, str(DRIVER), "--step", action, "--folder", str(folder)],
                cwd=checkout,
                env={**isolated, "PYTHONPATH": str(checkout), "FUMITSUGI_APPROVAL_GRAPH_ENABLED": enabled},
                check=True,
                timeout=45,
            )
        state = json.loads((folder / "graph-state.json").read_text())
    return {
        "previous": subprocess.check_output(["git", "rev-parse", base], text=True).strip(),
        "current": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "old": state["old_observation"],
        "floor": state["floor_observation"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--step", choices=["seed", "old", "floor"])
    parser.add_argument("--folder", type=Path)
    parser.add_argument("--base")
    args = parser.parse_args()
    if args.step:
        step(args.folder, args.step)
    else:
        result = compare(args.base)
        Path("build").mkdir(exist_ok=True)
        Path("build/approval-graph-compatibility.json").write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        )
        print(json.dumps(result, ensure_ascii=False))
