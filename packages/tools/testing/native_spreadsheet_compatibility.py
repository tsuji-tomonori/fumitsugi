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


def actor_step(folder, action):
    sys.path.insert(0, str(Path.cwd()))
    from fastapi.testclient import TestClient

    from packages.backend.src.api import app, principal
    from packages.database.src.store import transaction

    state_file = folder / "state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    objects = folder / "objects"

    def login(name):
        app.dependency_overrides[principal] = lambda: (name, False, False)

    def stored(*, all_rows=False):
        # 物理payloadの世代・公開版を独立に観測する。
        import sqlite3

        with sqlite3.connect(folder / "db.sqlite") as conn:
            query = "SELECT kind,id,version,payload FROM entries"
            if not all_rows:
                query += " WHERE kind IN ('doc','rev','personal-draft','outbox')"
            return conn.execute(query + " ORDER BY kind,id").fetchall()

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
            before = stored(all_rows=True)
            old_objects = {file.name: sha(file.read_bytes()) for file in objects.iterdir() if file.is_file()}
            unmanaged = synthetic_book(key, 3)
            unmanaged["tables"][0]["sheets"][0].pop("calculation_version")
            rejected = revision(unmanaged, title="未管理式の公開")
            assert rejected.status_code == 422 and "未検証の数式" in rejected.json()["detail"]
            assert stored(all_rows=True) == before
            forged = synthetic_book(key, 3)
            forged["tables"][0]["sheets"][0]["cells"][1]["result"]["value"] = 4
            rejected = revision(forged, title="虚偽キャッシュの公開")
            assert rejected.status_code == 422 and isinstance(rejected.json()["detail"], list)
            assert stored(all_rows=True) == before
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
            before = stored(all_rows=True)
            login("reader")
            denied = client.get(path)
            assert denied.status_code == 409, denied.text
            codes = [denied.status_code]
            login("owner")
            for suffix in ("?workspace=true", "/personal-draft"):
                denied = client.get(path + suffix)
                assert denied.status_code == 409, denied.text
                codes.append(denied.status_code)
            assert stored(all_rows=True) == before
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


def compare(base=LEGACY, output=REPORT, previous_reader=LEGACY_READER):
    with tempfile.TemporaryDirectory(prefix="native-floor-replay-") as temp:
        root = Path(temp)
        old = root / "old"
        old.mkdir()

        def extract(source, destination):
            archive = root / (destination.name + ".tar")
            subprocess.run(["git", "archive", "--format=tar", "-o", str(archive), source, "packages"], check=True)
            with tarfile.open(archive) as tar:
                tar.extractall(destination, filter="data")

        extract(base, old)
        legacy_reader = root / "legacy-reader"
        legacy_reader.mkdir()
        extract(previous_reader, legacy_reader)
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
        state = json.loads((fixture / "state.json").read_text())
        # 旧APIの危険性を安全な独立コピーで再現する。正の試験データは不可変。
        negative = root / "negative"
        shutil.copytree(fixture, negative)
        step("legacy-hazard", old, False, negative)
        hazard = json.loads((negative / "state.json").read_text())
        assert hazard["old_api_can_drop_tables"] is True
        assert (fixture / "db.sqlite").read_bytes() == preserved
        narrowed = root / "narrow-reader"
        shutil.copytree(fixture, narrowed)
        step("legacy-reader", legacy_reader, False, narrowed)
        statuses = json.loads((narrowed / "state.json").read_text())["legacy_reader_rejected_new_contract"]
        assert statuses == [409, 409, 409]
        assert (fixture / "db.sqlite").read_bytes() == preserved
        from packages.infra.approval_graph_floor import NATIVE_READER_FORMAT, reader_contract

        report = {
            "legacy": base,
            "candidate": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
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
    args = parser.parse_args()
    if args.step:
        actor_step(args.folder, args.step)
    else:
        print(json.dumps(compare(args.base), ensure_ascii=False))
