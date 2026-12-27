"""同一隔離DB・immutable本文で旧APIと共同床候補を実HTTPから切戻し再生する。"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path
from uuid import UUID

# 表計算の保存形式を理解しないことを調査済みの参照版。
LEGACY = "24c7be9abd3eadaf5758fadb8d899649563cd2d6"
# 初期native対応（当時の公式PR先端）。新型の実保存正本には非対応。
LEGACY_READER = "56f3fffff6cf35a6848fca66206f8e7fc4e75914"
DRIVER = Path(__file__).resolve()
REPORT = Path("build/native-spreadsheet-compatibility.json")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def synthetic_book(document, amount):
    def table(name):
        return {
            "id": f"{document}/{name}",
            "name": "経費",
            "sheets": [
                {
                    "id": "sheet",
                    "name": "明細",
                    "calculation_version": 1,
                    "rows": [{"id": "r1"}, {"id": "r2"}],
                    "columns": [{"id": "c1"}, {"id": "c2"}],
                    "cells": [
                        {"row": "r1", "column": "c1", "input": {"kind": "text", "value": "001"}},
                        {
                            "row": "r2",
                            "column": "c2",
                            "input": {"kind": "blank", "value": None},
                            "formula": f"=1+{amount - 1}",
                            "result": {"kind": "number", "value": amount},
                        },
                    ],
                }
            ],
        }

    managed = table("two")
    sheet = managed["sheets"][0]
    sheet.update(calculation_version=1, calculation_at="2000-02-29T15:00:00Z", calculation_zone="Asia/Tokyo")
    sheet["rows"].extend([{"id": "r3"}, {"id": "r4", "hidden": True}])
    sheet["cells"] = [
        {
            "row": "r1",
            "column": "c1",
            "input": {"kind": "time", "value": "08:09:10"},
            "style": {
                "font": "mono",
                "font_size": 12,
                "italic": True,
                "underline": True,
                "vertical": "middle",
                "indent": 2,
                "wrap": True,
                "orientation": "vertical",
                "negative": "parentheses",
                "zero": "dash",
                "borders": {"bottom": {"line": "double", "width": 2, "color": "#123456"}},
            },
        },
        {"row": "r1", "column": "c2", "input": {"kind": "datetime", "value": "2000-03-01T00:00:00"}},
        {"row": "r2", "column": "c1", "input": {"kind": "number", "value": amount}},
        {
            "row": "r2",
            "column": "c2",
            "input": {"kind": "blank", "value": None},
            "formula": "=NOW()",
            "result": {"kind": "datetime", "value": "2000-03-01T00:00:00"},
        },
        {
            "row": "r3",
            "column": "c1",
            "input": {"kind": "blank", "value": None},
            "formula": "=TODAY()",
            "result": {"kind": "date", "value": "2000-03-01"},
        },
        {
            "row": "r3",
            "column": "c2",
            "input": {"kind": "blank", "value": None},
            "formula": "=SUM(A2,2)",
            "result": {"kind": "number", "value": amount + 2},
        },
    ]
    return {
        "format_version": 1,
        "document": document,
        "tables": [table("one"), managed],
        "placements": [{"section": 1, "table": f"{document}/one"}, {"section": 1, "table": f"{document}/two"}],
    }


JOINT_STEPS = ("joint-seed", "joint-write", "joint-rollback", "joint-read")


def archive_checkout(checkout, source, destination):
    archive = destination.with_suffix(".tar")
    subprocess.run(
        ["git", "archive", "--format=tar", "-o", str(archive), source, "packages"], cwd=checkout, check=True
    )
    with tarfile.open(archive) as tar:
        tar.extractall(destination, filter="data")


def archived_reader_contract(checkout, source):
    from packages.infra.approval_graph_floor import reader_contract

    with tempfile.TemporaryDirectory(prefix="joint-reader-contract-") as temp:
        previous = Path(temp) / "previous"
        previous.mkdir()
        archive_checkout(checkout, source, previous)
        try:
            return reader_contract(previous)
        except FileNotFoundError:
            return None


def physical_snapshot(folder):
    import sqlite3

    with sqlite3.connect(folder / "db.sqlite") as conn:
        rows = conn.execute("SELECT kind,id,version,payload FROM entries ORDER BY kind,id").fetchall()
    directory = folder / "objects"
    objects = {
        file.relative_to(directory).as_posix(): sha(file.read_bytes())
        for file in directory.rglob("*")
        if file.is_file()
    }
    return rows, objects


def joint_read_audit(before, after, document, revision):
    old, new = set(before[0]), set(after[0])
    added = new - old
    assert old <= new and before[1] == after[1] and len(added) == 2
    by_kind = {row[0]: row for row in added}
    assert set(by_kind) == {"audit", "audit-trace"}
    _, key, version, encoded = by_kind["audit"]
    event = json.loads(encoded)
    assert key.startswith("y/") and version == 1 and event["id"] == key
    assert (event["kind"], event["actor"], event["document"], event["revision"]) == (
        "作業版閲覧",
        "owner",
        document,
        revision,
    )
    _, index_key, index_version, index_payload = by_kind["audit-trace"]
    trace = event["trace"]
    assert str(UUID(trace)) == trace
    assert index_version == 1 and index_key == trace.replace("-", "") + "/" + key.removeprefix("y/")
    assert json.loads(index_payload) == {"id": index_key, "event": key}


def joint_step(folder, action):
    """旧互換床と候補の別HTTPプロセスで同一の表・経路・監査原本を移し、切戻しを実測する。"""
    from fastapi.testclient import TestClient

    from packages.backend.src.api import app, principal

    state_path = folder / "joint-state.json"
    state = (
        json.loads(state_path.read_text())
        if state_path.exists()
        else {"immutable": {}, "rejections": 0, "audited_reads": 0}
    )
    actor = "owner"
    app.dependency_overrides[principal] = lambda: (actor, False, False)

    with TestClient(app, raise_server_exceptions=False) as client:

        def http(method, path, data=None, code=200):
            response = client.request(method, path, json=data)
            assert response.status_code == code, (action, method, path, response.status_code, response.text[:500])
            return response.json()

        def unchanged(method, path, data=None, code=409):
            before = physical_snapshot(folder)
            http(method, path, data, code)
            assert physical_snapshot(folder) == before
            state["rejections"] += 1

        active = action in ("joint-seed", "joint-write")
        me = http("GET", "/api/me")
        assert all(
            (me.get(feature) is True) == active for feature in ("native_spreadsheets", "approval_graph_enabled")
        )
        if not active:
            assert "native_spreadsheets" not in me and "approval_graph_enabled" not in me
        if action == "joint-seed":
            project = http(
                "POST",
                "/api/groups",
                {
                    "kind": "プロジェクト",
                    "name": "共同床合成",
                    "leaders": ["owner", "review-a"],
                    "members": ["review-b"],
                },
                201,
            )["id"]
            doc = http("POST", "/api/documents", {"project": project}, 201)
            key = doc["id"]
            path = "/api/documents/" + key
            body = {"title": "表付き共同床", "sections": [{"heading": "明細", "text": ""}]}
            published = http(
                "POST",
                path + "/revisions",
                body | {"expected": doc["sequence"], "spreadsheet": synthetic_book(key, 3)},
                201,
            )
            old = http("GET", path)
            assert old["id"] == published["published"] and len(old["spreadsheet"]["tables"]) == 2
            state.update(key=key, project=project, body=body, old=old["id"], old_book=old["spreadsheet"])
            stages = [{"id": "a", "assignee": "person/review-a"}, {"id": "b", "assignee": "person/review-b"}]
            configured = http(
                "PUT",
                path + "/settings",
                {
                    "expected": published["sequence"],
                    "project": project,
                    "steps": stages,
                    "access_steps": stages,
                    "request_access": True,
                },
            )
            state["configured"] = configured
            saved = http(
                "PUT",
                path + "/personal-draft",
                {
                    "title": "本人表作業",
                    "text": "## 明細",
                    "expected": configured["sequence"],
                    "generation": 0,
                    "spreadsheet": old["spreadsheet"],
                },
            )
            state["personal"] = saved
            actor = "reader"
            unchanged("GET", path, code=404)
            state["access"] = http("POST", path + "/access-requests", {}, 201)
            actor = "owner"
            state["immutable"][old["id"]] = physical_snapshot(folder)[1][old["id"]]
            assert all(state["access"]["steps"])
        else:
            key = state["key"]
            path = "/api/documents/" + key
            assert (
                http("GET", path)["spreadsheet"]
                == state[
                    "old_book" if action == "joint-write" else "new_book" if action == "joint-read" else "old_book"
                ]
            )
            personal = http("GET", path + "/personal-draft")["draft"]
            assert (
                personal["spreadsheet"] == state["old_book"]
                and personal["generation"] == state["personal"]["generation"]
            )
            before = physical_snapshot(folder)
            work = http("GET", path + "?workspace=true")
            expected = state["old"] if action == "joint-write" else state["new"]
            assert (
                work["id"] == expected
                and work["spreadsheet"] == state["old_book" if action == "joint-write" else "new_book"]
            )
            joint_read_audit(before, physical_snapshot(folder), key, expected)
            state["audited_reads"] += 1
        if action == "joint-write":
            configured = state["configured"]
            unchanged(
                "PUT",
                path + "/personal-draft",
                {
                    "title": "旧クライアント",
                    "text": "## 明細\n旧本文",
                    "expected": configured["sequence"],
                    "generation": state["personal"]["generation"],
                },
            )
            pending = http(
                "POST",
                path + "/revisions",
                state["body"] | {"expected": configured["sequence"], "spreadsheet": synthetic_book(key, 4)},
                201,
            )
            assert pending["published"] == state["old"] and pending["draft"] != state["old"]
            state.update(
                pending=pending,
                new=pending["draft"],
                new_book=http("GET", path + "?workspace=true")["spreadsheet"],
            )
            state["immutable"][state["new"]] = physical_snapshot(folder)[1][state["new"]]
            actor = "review-a"
            state["pending"] = http(
                "POST",
                path + "/votes",
                {
                    "expected": pending["sequence"],
                    "revision": state["new"],
                    "accept": True,
                    "stage_id": key + "/a",
                },
            )
            access_path = "/api/access-requests/" + state["access"]["id"] + "/votes"
            state["access"] = http(
                "POST",
                access_path,
                {"expected": state["access"]["generation"], "accept": True, "stage_id": key + "/a"},
            )
            assert state["pending"]["published"] == state["old"] and state["access"]["status"] == "承認待ち"
        elif action == "joint-rollback":
            pending = state["pending"]
            unchanged(
                "POST",
                path + "/revisions",
                state["body"] | {"expected": pending["sequence"], "spreadsheet": synthetic_book(key, 5)},
            )
            unchanged(
                "PUT",
                path + "/personal-draft",
                {
                    "title": "停止中",
                    "text": "## 明細",
                    "expected": pending["sequence"],
                    "generation": state["personal"]["generation"],
                    "spreadsheet": state["old_book"],
                },
            )
            actor = "reader"
            unchanged("GET", path, code=404)
            actor = "review-b"
            unchanged(
                "POST",
                path + "/votes",
                {"expected": pending["sequence"], "revision": state["new"], "accept": True},
                code=422,
            )
            access_path = "/api/access-requests/" + state["access"]["id"] + "/votes"
            unchanged("POST", access_path, {"expected": state["access"]["generation"], "accept": True}, code=422)
            approved = http(
                "POST",
                path + "/votes",
                {
                    "expected": pending["sequence"],
                    "revision": state["new"],
                    "accept": True,
                    "stage_id": key + "/b",
                },
            )
            grant = http(
                "POST",
                access_path,
                {"expected": state["access"]["generation"], "accept": True, "stage_id": key + "/b"},
            )
            assert approved["published"] == state["new"] and grant["status"] == "承認済み"
            actor = "reader"
            latest = http("GET", path)
            assert latest["id"] == state["new"] and latest["spreadsheet"] == state["new_book"]
            state["access"] = grant
        elif action == "joint-read":
            from packages.database.src.store import transaction

            with transaction() as db:
                assert db.get("doc", key)["published"] == state["new"]
                assert db.get("rev", state["new"])["vote_stages"] == [key + "/a", key + "/b"]
                assert db.get("access", state["access"]["id"])["vote_stages"] == [key + "/a", key + "/b"]
            actor = "reader"
            assert http("GET", path)["spreadsheet"] == state["new_book"]
        rows, objects = physical_snapshot(folder)
        assert all(objects.get(key) == digest for key, digest in state["immutable"].items())
        audits = [list(row) for row in rows if row[0] in ("audit", "audit-trace")]
        assert all(row in audits for row in state.get("audits", []))
        state["audits"] = audits
    state_path.write_text(json.dumps(state, ensure_ascii=False))


def actor_step(folder, action):
    sys.path.insert(0, str(Path.cwd()))
    if action in JOINT_STEPS:
        joint_step(folder, action)
        return
    from fastapi.testclient import TestClient

    from packages.backend.src.api import app, principal
    from packages.database.src.store import transaction

    state_file = folder / "state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    objects = folder / "objects"

    def login(name):
        app.dependency_overrides[principal] = lambda: (name, False, False)

    def stored():
        # 拒否時の監査・索引を含む全物理行と全原本を照合する。
        return physical_snapshot(folder)

    def check_blobs():
        assert all(sha((objects / key).read_bytes()) == value for key, value in state["immutable"].items())

    login("owner")
    with TestClient(app) as client:
        if action == "legacy":
            group = client.post(
                "/api/groups",
                json={
                    "kind": "プロジェクト",
                    "name": "切戻し合成",
                    "leaders": ["owner", "lead"],
                    "members": ["editor"],
                },
            )
            group.raise_for_status()
            response = client.post(
                "/api/documents", json={"project": group.json()["id"], "steps": ["project_leader"]}
            )
            response.raise_for_status()
            state.update(document=response.json()["id"], sequence=response.json()["sequence"], immutable={})
        key = state["document"]
        path = f"/api/documents/{key}"

        def revision(book=None, title="旧形式"):
            payload = {
                "title": title,
                "expected": state["sequence"],
                "sections": [{"heading": "明細", "text": "旧版本文" if book is None else ""}],
            }
            if book is not None:
                payload["spreadsheet"] = book
            return client.post(path + "/revisions", json=payload)

        def approve(pending):
            login("lead")
            result = client.post(
                path + "/votes",
                json={"expected": pending["sequence"], "revision": pending["draft"], "accept": True},
            )
            result.raise_for_status()
            login("owner")
            state.update(sequence=result.json()["sequence"], published=result.json()["published"])
            state["immutable"][state["published"]] = sha((objects / state["published"]).read_bytes())
            return result.json()

        def reader():
            login("reader")
            response = client.get(path)
            response.raise_for_status()
            login("owner")
            return response.json()

        if action == "legacy":
            saved = revision()
            assert saved.status_code == 201
            approved = approve(saved.json())
            state["legacy"] = approved["published"]
            assert reader()["sections"][0]["text"] == "旧版本文"
        elif action == "off":
            assert "native_spreadsheets" not in client.get("/api/me").json()
            assert reader()["id"] == state["legacy"] and "spreadsheet" not in reader()
            before = stored()
            assert revision(synthetic_book(key, 3)).status_code == 409
            assert stored() == before
        elif action == "on":
            assert client.get("/api/me").json()["native_spreadsheets"] is True
            # 旧候補の未管理式や虚偽キャッシュは、新規公開を許可せず既存原本を保持する。
            before = stored()
            old_objects = {file.name: sha(file.read_bytes()) for file in objects.iterdir() if file.is_file()}
            unmanaged = synthetic_book(key, 3)
            unmanaged["tables"][0]["sheets"][0].pop("calculation_version")
            rejected = revision(unmanaged, title="未管理式の公開")
            assert rejected.status_code == 422 and "未検証の数式" in rejected.json()["detail"]
            assert stored() == before
            forged = synthetic_book(key, 3)
            forged["tables"][0]["sheets"][0]["cells"][1]["result"]["value"] = 4
            rejected = revision(forged, title="虚偽キャッシュの公開")
            assert rejected.status_code == 422 and isinstance(rejected.json()["detail"], list)
            assert stored() == before
            assert {
                file.name: sha(file.read_bytes()) for file in objects.iterdir() if file.is_file()
            } == old_objects
            result = revision(synthetic_book(key, 3), title="表付き初版")
            result.raise_for_status()
            pending = result.json()
            assert reader()["id"] == state["legacy"]
            approve(pending)
            current = reader()
            state["native"] = current["id"]
            state["book"] = current["spreadsheet"]
            assert len(state["book"]["tables"]) == 2
            first_sheet = state["book"]["tables"][0]["sheets"][0]
            assert first_sheet["calculation_version"] == 1
            assert first_sheet["cells"][1]["formula"] == "=1+2"
            assert first_sheet["cells"][1]["result"]["value"] == 3
            sheet = state["book"]["tables"][1]["sheets"][0]
            assert (sheet["calculation_at"], sheet["calculation_zone"], sheet["calculation_version"]) == (
                "2000-02-29T15:00:00Z",
                "Asia/Tokyo",
                1,
            )
            assert sheet["rows"][-1]["hidden"] is True
            assert sheet["cells"][0]["input"] == {"kind": "time", "value": "08:09:10"}
            assert sheet["cells"][0]["style"]["borders"]["bottom"] == {
                "line": "double",
                "width": 2,
                "color": "#123456",
            }
            assert sheet["cells"][0]["style"]["orientation"] == "vertical"
            assert sheet["cells"][3]["result"] == {"kind": "datetime", "value": "2000-03-01T00:00:00"}
            assert sheet["cells"][4]["result"] == {"kind": "date", "value": "2000-03-01"}
            assert sheet["cells"][5]["result"] == {"kind": "number", "value": 5}
            draft = client.put(
                path + "/personal-draft",
                json={
                    "title": "本人表作業",
                    "text": "## 明細",
                    "generation": 0,
                    "expected": state["sequence"],
                    "spreadsheet": state["book"],
                },
            )
            draft.raise_for_status()
            state["draft_generation"] = draft.json()["generation"]
        elif action == "old-client":
            before = stored()
            assert revision().status_code == 409
            # 既存native個人下書きと初回の旧クライアント両方の省略を拒否する。
            payload = {
                "title": "旧クライアント",
                "text": "## 明細\n本文のみ",
                "generation": state["draft_generation"],
                "expected": state["sequence"],
            }
            assert client.put(path + "/personal-draft", json=payload).status_code == 409
            login("editor")
            assert client.put(path + "/personal-draft", json=payload | {"generation": 0}).status_code == 409
            login("owner")
            assert stored() == before
        elif action == "pending":
            result = revision(synthetic_book(key, 4), title="表付き改訂")
            result.raise_for_status()
            state["pending"] = result.json()
            state["sequence"] = state["pending"]["sequence"]
            assert reader()["spreadsheet"] == state["book"]
            work = client.get(path + "?workspace=true")
            work.raise_for_status()
            work_sheet = work.json()["spreadsheet"]["tables"][0]["sheets"][0]
            assert work_sheet["calculation_version"] == 1
            assert work_sheet["cells"][1]["formula"] == "=1+3"
            assert work_sheet["cells"][1]["result"]["value"] == 4
            state["pending_book"] = work.json()["spreadsheet"]
            assert state["pending_book"]["tables"][1]["sheets"][0]["cells"][5]["result"] == {
                "kind": "number",
                "value": 6,
            }
            state["immutable"][state["pending"]["draft"]] = sha((objects / state["pending"]["draft"]).read_bytes())
        elif action == "rollback-off":
            assert "native_spreadsheets" not in client.get("/api/me").json()
            assert reader()["spreadsheet"] == state["book"]
            assert client.get(path + "?workspace=true").json()["spreadsheet"] == state["pending_book"]
            assert client.get(path + "/personal-draft").json()["draft"]["spreadsheet"] == state["book"]
            before = stored()
            assert revision().status_code == 409
            assert revision(synthetic_book(key, 5)).status_code == 409
            assert stored() == before
            # 対応済みのOFF床なら申請済みの確定でも表を消さない。
            approve(state["pending"])
            assert reader()["spreadsheet"] == state["pending_book"]
        elif action == "restore-on":
            assert client.get("/api/me").json()["native_spreadsheets"] is True
            assert reader()["spreadsheet"] == state["pending_book"]
        elif action == "legacy-reader":
            # 同じWorkbook.format_version=1を読む初期native APIでも、新型を旧形式に復元できない。
            before = stored()
            login("reader")
            denied = client.get(path)
            assert denied.status_code == 409, denied.text
            codes = [denied.status_code]
            login("owner")
            for suffix in ("?workspace=true", "/personal-draft"):
                denied = client.get(path + suffix)
                assert denied.status_code == 409, denied.text
                codes.append(denied.status_code)
            assert stored() == before
            state["legacy_reader_rejected_new_contract"] = codes
        elif action == "legacy-hazard":
            # 陰性再生は複製したDB・objectだけに対して実施。
            assert "spreadsheet" not in reader()
            accepted = revision(title="非対応版の危険な上書き")
            assert accepted.status_code == 201
            approve(accepted.json())
            assert "spreadsheet" not in reader()
            assert state["published"] != state["native"]
            state["old_api_can_drop_tables"] = True
        else:
            raise ValueError(action)
        check_blobs()
        with transaction() as db:
            assert db.get("doc", key)["published"] == state["published"]
    state_file.write_text(json.dumps(state, ensure_ascii=False))


def compare(base=LEGACY, output=REPORT, previous_reader=LEGACY_READER, joint_base=None):
    with tempfile.TemporaryDirectory(prefix="native-floor-replay-") as temp:
        root = Path(temp)
        old = root / "old"
        old.mkdir()

        current = Path.cwd()
        archive_checkout(current, base, old)
        legacy_reader = root / "legacy-reader"
        legacy_reader.mkdir()
        archive_checkout(current, previous_reader, legacy_reader)
        fixture = root / "data"
        fixture.mkdir()
        current = Path.cwd()
        cases = [
            ("legacy", old, False),
            ("off", current, False),
            ("on", current, True),
            ("old-client", current, True),
            ("pending", current, True),
            ("rollback-off", current, False),
            ("restore-on", current, True),
        ]
        safe_env = {key: os.environ[key] for key in ("PATH", "LANG", "LC_ALL", "SYSTEMROOT") if key in os.environ}

        def step(name, source, active, data):
            env = safe_env | {
                "PYTHONPATH": str(source),
                "WIKI_DB": str(data / "db.sqlite"),
                "WIKI_OBJECTS": str(data / "objects"),
                "AWS_EC2_METADATA_DISABLED": "true",
                "ORIGIN_SECRET": "native-floor-synthetic",
                "FUMITSUGI_NATIVE_SPREADSHEETS": "1" if active else "0",
                "FUMITSUGI_APPROVAL_GRAPH_ENABLED": "1" if active and name in JOINT_STEPS else "0",
            }
            subprocess.run(
                [sys.executable, str(DRIVER), "--step", name, "--folder", str(data)],
                cwd=source,
                env=env,
                check=True,
                timeout=30,
            )

        for name, source, active in cases:
            step(name, source, active, fixture)
        preserved = (fixture / "db.sqlite").read_bytes()
        preserved_physical = physical_snapshot(fixture)
        state = json.loads((fixture / "state.json").read_text())
        # 旧APIの危険性を安全な独立コピーで再現する。正の試験データは不可変。
        negative = root / "negative"
        shutil.copytree(fixture, negative)
        step("legacy-hazard", old, False, negative)
        hazard = json.loads((negative / "state.json").read_text())
        assert hazard["old_api_can_drop_tables"] is True
        assert (fixture / "db.sqlite").read_bytes() == preserved and physical_snapshot(
            fixture
        ) == preserved_physical
        narrowed = root / "narrow-reader"
        shutil.copytree(fixture, narrowed)
        step("legacy-reader", legacy_reader, False, narrowed)
        statuses = json.loads((narrowed / "state.json").read_text())["legacy_reader_rejected_new_contract"]
        assert statuses == [409, 409, 409]
        assert (fixture / "db.sqlite").read_bytes() == preserved and physical_snapshot(
            fixture
        ) == preserved_physical
        from packages.infra.approval_graph_floor import NATIVE_READER_FORMAT, reader_contract

        candidate = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        previous = subprocess.check_output(["git", "rev-parse", joint_base or "HEAD^1"], text=True).strip()
        contract = reader_contract(current)
        previous_contract = archived_reader_contract(current, previous)
        matched = previous != candidate and previous_contract == contract
        replay_previous = previous if matched else candidate
        previous_checkout = root / "joint-previous"
        previous_checkout.mkdir()
        archive_checkout(current, replay_previous, previous_checkout)
        pair = root / "joint-data"
        pair.mkdir()
        for source, name, active in zip(
            (previous_checkout, current, previous_checkout, current),
            JOINT_STEPS,
            (True, True, False, False),
            strict=True,
        ):
            step(name, source, active, pair)
        observed = json.loads((pair / "joint-state.json").read_text())
        # 異契約の旧版を互換床とみなさない。現版の二プロセスの回帰自体は毎回実行する。
        joint = {
            "previous": previous,
            "candidate": candidate,
            "replay_previous": replay_previous,
            "replay_kind": "cross-source" if matched else "self-replay",
            "reader_contract": contract,
            "previous_reader_contract": previous_contract,
            "production_activation": False,
            "scope": "synthetic-only",
            "status": "verified"
            if matched
            else "same-source"
            if previous == candidate
            else "reader-contract-mismatch",
            "cases": list(JOINT_STEPS),
            "immutable_versions": len(observed["immutable"]),
            "audited_reads": observed["audited_reads"],
            "rejected_operations": observed["rejections"],
        }
        report = {
            "legacy": base,
            "candidate": candidate,
            "joint": joint,
            "scope": "synthetic-only",
            "reader_contract": reader_contract(current),
            "native_reader_format": NATIVE_READER_FORMAT,
            "legacy_reader": previous_reader,
            "legacy_reader_negative": "published, working and personal workbook read refused without data mutation",
            "legacy_reader_http_statuses": statuses,
            "extended_contract": ["time", "datetime", "style", "hidden-axis", "managed-formula", "clock-context"],
            "production_activation": False,
            "cases": [name for name, _, _ in cases],
            "verified_immutable_versions": len(state["immutable"]),
            "legacy_api_negative": "old API accepts a body-only revision and loses the current table projection",
            "old_api_pin": "must reject after shared floor registration",
        }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--step")
    parser.add_argument("--folder", type=Path)
    parser.add_argument("--base", default=LEGACY)
    parser.add_argument("--joint-base")
    args = parser.parse_args()
    if args.step:
        actor_step(args.folder, args.step)
    else:
        print(json.dumps(compare(args.base, joint_base=args.joint_base), ensure_ascii=False))
