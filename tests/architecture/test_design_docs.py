"""設計書の各項目を実装の定義と照合する。"""

import json
from pathlib import Path

from packages.tools.design_docs import api_docs, boundary_docs, database_docs, formal_docs, infra_docs


def test_generated_design(tmp_path, expected_error):
    """仕様の変更がAPI詳細・スキーマ・DB定義・インフラ設定の各資料に反映される。"""
    spec = {
        "paths": {
            "/api/example": {
                "post": {
                    "operationId": "example",
                    "summary": "登録",
                    "responses": {"201": {"description": "作成"}},
                }
            }
        },
        "components": {"schemas": {"Example": {"type": "object"}}},
    }
    api_docs(tmp_path, spec)
    assert "(apis/example.md)" in (tmp_path / "api.md").read_text(encoding="utf-8")
    detail = (tmp_path / "apis/example.md").read_text(encoding="utf-8")
    assert json.loads(detail.split("```json\n")[1].split("\n```")[0])["responses"]["201"]["description"] == "作成"
    assert "## Example" in (tmp_path / "schemas.md").read_text(encoding="utf-8")
    database_docs(tmp_path)
    assert "PRIMARY KEY (kind, id)" in (tmp_path / "database.md").read_text(encoding="utf-8")
    assert "`wiki.metrics`" in (tmp_path / "crud.md").read_text(encoding="utf-8")
    assert "| `outbox` | 削除 | `worker.process` |" in (tmp_path / "crud.md").read_text(encoding="utf-8")
    from packages.tools.testing.storage_inventory import formal_references, physical_schema, sources

    assert physical_schema()[0][-1] == 1
    assert physical_schema()[1][-1] == 2
    assert ("outbox", "D", "worker.py") in {(r[0], r[1], r[2]) for r in sources()}
    indexed = {(r[0], r[1], r[2], r[3]) for r in sources()}
    assert {
        ("audit-trace", "C/U", "store.py", "record_audit"),
        ("audit-trace", "D", "store.py", "remove"),
        ("audit-trace", "R", "insights.py", "audit_rows"),
    } <= indexed
    assert "migration" not in formal_references()
    assert "物理表・論理レコードの登録" in (tmp_path / "crud.md").read_text()

    from packages.tools.testing.storage_evidence import EXPECTED, RECEIPTS, direct_assertions, receipt
    from packages.tools.testing.storage_trace import checked, native_operation

    for node, (key, _, _) in RECEIPTS.items():
        values = {key: [json.dumps(EXPECTED[key])], "assertion_line": list(map(str, direct_assertions(node)))}
        assert receipt(values, node)
        with expected_error(ValueError, match="欠落"):
            receipt({}, node)
        with expected_error(ValueError, match="期待"):
            receipt(values | {key: [json.dumps({})]}, node)
        with expected_error(ValueError, match="未実行"):
            receipt(values | {"assertion_line": []}, node)
    insert = ("INSERT", "doc", "key")
    assert native_operation("INSERT INTO entries(kind,id,version,payload) VALUES('doc','key',1,'a''b')") == insert
    assert native_operation("UPDATE unrelated SET version=1") == ("UNREGISTERED", None, None)
    committed = {("doc", "key"): (1, {"id": "key"})}
    assert checked([insert], [insert, ("COMMIT", None, None)], {}, committed, set(committed))["changed"] == 1
    with expected_error(ValueError, match="一致しません"):
        checked([insert], [("INSERT", "rev", "key"), ("COMMIT", None, None)], {}, committed, set(committed))
    with expected_error(ValueError, match="差分"):
        checked([insert], [insert, ("COMMIT", None, None)], {}, committed, set())
    with expected_error(ValueError, match="拒否"):
        checked([], [("COMMIT", None, None)], {}, {}, set(), rollback=True)

    import shutil

    for name in ("packages/backend/src", "packages/database/src", "tests/formal"):
        shutil.copytree(Path(name), tmp_path / name)
    target = tmp_path / "packages/backend/src/worker.py"
    original = target.read_text()
    import re

    changed, count = re.subn(r'db\.put\(\s*"index"', 'db.put("unregistered"', original, count=1)
    assert count == 1
    target.write_text(changed)
    with expected_error(ValueError, match="未登録"):
        sources(tmp_path)
    target.write_text(original.replace("conn.execute(SCHEMA)", 'conn.execute("DROP TABLE entries")'))
    with expected_error(ValueError, match="登録が不一致"):
        sources(tmp_path)
    target.write_text(original)
    target = tmp_path / "packages/database/src/store.py"
    original = target.read_text()
    target.write_text(original.replace('self.put("audit-trace"', 'self.put("unregistered"'))
    with expected_error(ValueError, match="未登録"):
        sources(tmp_path)
    target.write_text(original.replace("self.sql(TRACE_RANGE,", "self.sql(AUDIT_RANGE,"))
    with expected_error(ValueError, match="登録が不一致"):
        sources(tmp_path)
    target.write_text(original)
    target = tmp_path / "packages/backend/src/verification_cleanup.py"
    original = target.read_text()
    changed = original.replace('("outbox", "notice", "index", "rev")', '("outbox", "notice", "index", "doc")')
    assert changed != original
    target.write_text(changed)
    with expected_error(ValueError, match="ループが登録と異なります"):
        sources(tmp_path)
    (tmp_path / "tests/formal/publication.qnt").unlink()
    with expected_error(FileNotFoundError):
        formal_references(tmp_path)
    infra_docs(
        tmp_path, {"Resources": {"Worker": {"Type": "AWS::Lambda::Function", "Properties": {"Timeout": 45}}}}
    )
    assert '"Timeout": 45' in (tmp_path / "infrastructure.md").read_text(encoding="utf-8")


def test_formal_docs(tmp_path):
    """レビュー担当者は日本語の対象業務と、Quintの不変条件・Leanの定理を検証対象のソースと照合できる。"""
    source = Path("tests/formal")
    formal_docs(tmp_path, source)
    report = (tmp_path / "formal.md").read_text(encoding="utf-8")
    for path in (source / "publication.qnt", source / "Decision.lean"):
        title, body = path.read_text(encoding="utf-8").split("\n", 1)
        assert f"## {title[3:]}\n" in report
        assert body.rstrip("\n") in report


def test_public_module_descriptions(tmp_path, expected_error):
    """公開境界の和名・入出力・副作用を生成資料に反映し、内部・第三者・生成ファイルを検査対象から除く。"""
    source = tmp_path / "public.py"
    for name in ("internal.py", "vendor/example.py", "generated/example.py"):
        path = tmp_path / name
        path.parent.mkdir(exist_ok=True)
        path.write_text("内部用", encoding="utf-8")
    out = tmp_path / "docs"
    source.write_text('"""判定。\n\n入出力：観測から結果を返す。\n副作用：外部に書き込まない。"""')
    boundary_docs(out, tmp_path, [source.name])
    report = (out / "boundaries.md").read_text()
    assert "## 判定" in report and "観測から結果を返す。" in report and "外部に書き込まない。" in report
    assert "example.py" not in report and "internal.py" not in report
    for invalid in ("pass", '"""判定。\n\n入出力：観測から結果を返す。"""'):
        source.write_text(invalid)
        with expected_error(ValueError, match="public.py"):
            boundary_docs(out, tmp_path, [source.name])


def test_log_dictionary_and_writers(tmp_path):
    """業務ログの全項目と列挙値を型から生成し、本番コードのログ出力を共通ロガーに限定する。"""
    import ast

    from packages.backend.src.event_log import Event, Operation
    from packages.tools.design_docs import log_dictionary

    log_dictionary(tmp_path)
    report = (tmp_path / "log-dictionary.md").read_text()
    assert all(
        f"`{name}` | {field.title} | {field.description}" in report for name, field in Event.model_fields.items()
    )
    assert all(value in report for value in Operation)

    def forbidden(source):
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.Import) and any(
                n.name.split(".")[0] in {"logging", "loguru", "structlog"} for n in node.names
            ):
                return True
            if isinstance(node, ast.ImportFrom) and node.module in {"logging", "loguru", "structlog"}:
                return True
            if isinstance(node, ast.Call) and ast.unparse(node.func) in {
                "print",
                "sys.stderr.write",
                "sys.stdout.write",
                "os.write",
            }:
                return True
        return False

    assert all(
        forbidden(s)
        for s in ("import logging as log", "from logging import info", "print('値')", "sys.stderr.write('値')")
    )
    for pkg in ("agent", "backend", "database", "model", "frontend"):
        for path in (Path("packages") / pkg / "src").rglob("*.py"):
            if path != Path("packages/backend/src/event_log.py"):
                assert not forbidden(path.read_text()), path


def test_browser_contract(expected_error):
    """合成画面とSQLの対応では未登録の更新先、認可の欠落と主要な成功通信の欠測を拒否する。"""
    from packages.backend.src.api import app
    from packages.tools.testing.browser_actions import ACTIONS, DOC, STATES, WRITES, checked_actions
    from packages.tools.testing.browser_contract import matrix, sql_kind
    from packages.tools.testing.screen_source import source_rows

    assert sql_kind("UPDATE entries SET payload=? WHERE kind=?", ("body", "doc")) == "UPDATE doc"
    for sql in ("DROP TABLE entries", "INSERT INTO entries"):
        with expected_error(ValueError):
            sql_kind(sql, ("unknown",))
    events = [
        ["documents", "POST", "/api/documents/{key}/revisions", 201, ["INSERT rev"]],
        ["questions", "POST", "/api/answers", 200, ["SELECT doc"]],
        ["documents", "GET", "/api/documents/{key}", 200, ["INSERT audit"]],
    ]
    spec = app.openapi()
    rows = matrix(spec, events)
    assert len(rows) == sum(len(item) for item in spec["paths"].values())
    with expected_error(ValueError):
        matrix(spec, events[1:])
    with expected_error(ValueError):
        matrix(spec, [["fixture", *events[0][1:]], *events[1:]])
    bad = json.loads(json.dumps(spec))
    del bad["paths"]["/api/answers"]["post"]["x-fumitsugi-permission"]
    with expected_error(ValueError):
        matrix(bad, events)
    observed = []
    checks = []
    for action, routes in ACTIONS.items():
        requests = [list(route) for route in routes.elements()]
        checks.append({"action": action, "requests": requests, "storage_checked": True, "state": STATES[action]})
        observed.extend(
            [
                "workspace",
                *row[:3],
                sorted(WRITES[action])
                if row[0] != "GET"
                else (["INSERT audit", "INSERT audit-trace"] if row[1] == DOC else []),
                action,
                row[3],
            ]
            for row in requests
        )
    assert checked_actions(observed, checks) == ACTIONS
    source = "\n".join(source_rows())
    assert "|編集・承認|workspace|bool(projects or work)|" in source
    assert "|keep_personal|'PUT'|" in source
    assert "state['personal']" in source
    assert "|button|'執筆を始める'|arguments=create_doc" in source
    for change in (
        lambda rows: rows.pop(),
        lambda rows: next(row for row in rows if row[1:3] == ["GET", DOC])[4].remove("INSERT audit-trace"),
        lambda rows: next(row for row in rows if row[1:3] == ["GET", "/api/groups"])[4].append("UPDATE doc"),
        lambda rows: next(row for row in rows if row[-1] == "workspace=true").__setitem__(-1, ""),
        lambda rows: rows.append(
            ["workspace", "PUT", "/api/documents/{key}/personal-draft", 200, [], "preview", ""]
        ),
        lambda rows: next(row for row in rows if row[0:2] == ["workspace", "PUT"]).__setitem__(4, ["INSERT rev"]),
        lambda rows: next(row for row in rows if row[0:2] == ["workspace", "POST"]).__setitem__(0, "documents"),
    ):
        altered = json.loads(json.dumps(observed))
        change(altered)
        with expected_error(ValueError):
            checked_actions(altered, checks)
    with expected_error(ValueError):
        checked_actions(observed, checks[:-1])
    with expected_error(ValueError):
        checked_actions(observed, [*checks[:-1], checks[-1] | {"storage_checked": False}])
    with expected_error(ValueError):
        checked_actions(observed, [*checks[:-1], checks[-1] | {"state": STATES["draft"]}])
