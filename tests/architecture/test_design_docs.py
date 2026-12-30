"""設計書の各項目を実装の定義と照合する。"""

import json
from pathlib import Path

from packages.tools.design_docs import api_docs, boundary_docs, database_docs, formal_docs, infra_docs


def test_generated_design(tmp_path, expected_error, monkeypatch):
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
    assert "`activity.metrics`" in (tmp_path / "crud.md").read_text(encoding="utf-8")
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
    target.write_text(original)

    # SQLはStoreに集約し、動的種別と宣言された物理表を登録から消さない。
    from packages.tools.testing import storage_inventory as inventory

    target = tmp_path / "packages/backend/src/activity.py"
    original = target.read_text()
    for code, expected in (
        ('wiki.db.sql("SELECT 1")', "共通Store外のSQL"),
        ('wiki.db.get(other_kind, "example")', "動的レコード種別が未登録"),
        ("alias: object = wiki.db", "保存先の別名"),
        ('getattr(wiki.db, "get")', "反射呼出し"),
        ('wiki.db.get(kind="doc", key="example")', "読取り・SQL呼出し"),
    ):
        target.write_text(original + f"\ndef surprise(wiki, other_kind): {code}\n")
        with expected_error(ValueError, match=expected):
            sources(tmp_path)
    changed = original.replace('else "favorite"', 'else "doc"')
    assert changed != original
    target.write_text(changed)
    with expected_error(ValueError, match="個人別の動的レコード種別"):
        sources(tmp_path)
    target.write_text(original)
    target = tmp_path / "packages/backend/src/apis/profiles.py"
    original = target.read_text()
    changed = original.replace('w.configure("field",', 'w.configure("doc",')
    assert changed != original
    target.write_text(changed)
    with expected_error(ValueError, match="設定の動的レコード種別"):
        sources(tmp_path)
    target.write_text(original)
    assert sources(tmp_path) == sources()
    with monkeypatch.context() as isolated:
        invalid = inventory.SCHEMA.replace("PRIMARY KEY (kind, id)", "PRIMARY KEY (id)")
        assert invalid != inventory.SCHEMA
        isolated.setattr(inventory, "SCHEMA", invalid)
        with expected_error(ValueError, match="物理表の定義か主キー"):
            physical_schema()
    with monkeypatch.context() as isolated:
        isolated.setitem(inventory.INVARIANTS, "unreferenced", "実装に対応しない類型")
        with expected_error(ValueError, match="実装のない参照"):
            sources(tmp_path)

    # 存在するモデルだけでなく、登録した証明義務と実装検査のassertが必要。
    for testpath in {item[3] for item in inventory.FORMAL.values()}:
        shutil.copy2(Path(testpath), tmp_path / testpath)
    assert formal_references(tmp_path) == inventory.FORMAL
    model = tmp_path / "tests/formal/publication.qnt"
    original = model.read_text()
    for name, replacement in (("val safe =", "val different ="), ("run interruptionTest =", "run different =")):
        changed = original.replace(name, replacement)
        assert changed != original
        model.write_text(changed)
        with expected_error(ValueError, match="形式検査の参照"):
            formal_references(tmp_path)
    model.write_text(original)
    implementation = tmp_path / "tests/test_storage.py"
    original = implementation.read_text()
    implementation.write_text("def test_publication_interruptions():\n    pass\n")
    with expected_error(ValueError, match="実装検査の関数か検査式"):
        formal_references(tmp_path)
    implementation.write_text(original)
    with monkeypatch.context() as isolated:
        isolated.delitem(inventory.FORMAL_SCOPE, "doc")
        with expected_error(ValueError, match="形式対応の範囲"):
            formal_references(tmp_path)
    assert formal_references(tmp_path) == inventory.FORMAL
    model.unlink()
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

    from packages.tools.design_docs import (
        LAYOUT_ROLES,
        lambda_layout,
        layer_inventory,
        layout_docs,
        layout_inventory,
        layout_python,
    )

    root = Path(__file__).resolve().parents[2]
    rows = layout_inventory(root)
    by_path = {row[0]: row for row in rows}
    assert len(by_path) == len(rows)
    assert {row[1] for row in rows} == set(LAYOUT_ROLES)
    assert set(by_path) == {path.as_posix() for path in layout_python(root, "packages")}
    assert by_path["packages/backend/src/api.py"][2] == ("業務Lambda:packages/backend/src/api.py",)
    assert by_path["packages/frontend/src/web_app/app.py"][2] == ("Web:app.py",)
    assert by_path["packages/model/src/spreadsheet_formula.py"][2] == (
        "業務Lambda:packages/model/src/spreadsheet_formula.py",
        "Web:spreadsheet_formula.py",
    )
    assert by_path["packages/model/encoder/handler.py"][2] == ("独立推論Lambda:handler.py",)
    assert by_path["packages/tools/ci/cognito/index.py"][2] == ("認証補助Lambda:index.py",)
    assert "packages/backend/src/wiki.py" in by_path["packages/backend/src/api.py"][3]
    assert by_path["packages/backend/src/api.py"][4]
    layout_docs(out, root)
    current = (out / "repository-layout.md").read_bytes()
    layout_docs(out, root)
    assert (out / "repository-layout.md").read_bytes() == current
    assert "直接参照なしは未テストを意味しない" in current.decode()
    assert "移行の順序" not in current.decode()
    assert "| `packages/backend/src/apis/` |" in current.decode()
    assert "| `packages/frontend/src/web_app/routing/` |" in current.decode()
    assert "- `packages/backend/src/schemas.py`" in current.decode()
    with expected_error(ValueError, match="読取り互換性"):
        layer_inventory([row for row in rows if row[0] != "packages/backend/src/schemas.py"], root)
    with expected_error(ValueError, match="配置が未登録.*extra"):
        layer_inventory([*rows, ("packages/backend/src/extra/new.py", "backend", (), (), ())], root)
    with expected_error(ValueError, match="配置が未登録.*actions"):
        layer_inventory([row for row in rows if "/actions/" not in row[0]], root)
    # Root has no copied real sources: explicitly reject a new unmapped owner and malformed build declarations.
    shadow = tmp_path / "shadow"
    (shadow / "packages" / "unknown").mkdir(parents=True)
    with expected_error(ValueError, match="責務の未登録"):
        layout_inventory(shadow)
    for owner in ("backend", "agent"):
        (shadow / "packages" / owner / "src").mkdir(parents=True)
    build = shadow / "packages/tools/build_lambda.py"
    build.parent.mkdir()
    build.write_text('for part in ("backend", "agent"):\n    pass\n')
    assert lambda_layout(shadow) == (Path("packages/backend/src"), Path("packages/agent/src"))
    for invalid in ('("backend", "backend")', '("backend", "unknown")', "selected"):
        build.write_text(f"for part in {invalid}:\n    pass\n")
        with expected_error(ValueError, match="配布の正本集合"):
            lambda_layout(shadow)
    source_path = shadow / "packages/backend/src/model.py"
    source_path.write_text("pass\n")
    linked = shadow / "packages/agent/src/linked.py"
    linked.symlink_to(source_path)
    with expected_error(ValueError, match="配置正本にリンク"):
        layout_python(shadow, "packages")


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
    assert "|personal_request|'PUT'|" in source
    assert "|fresh|'GET'|" in source
    assert "|personal_finished|更新|'personal'|" in source
    assert "|keep_personal|更新|'personal'|" in source
    assert "|button|'下書きを保存'|arguments=keep_personal|" in source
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


def test_design_source_independent_boundaries(tmp_path, expected_error):
    """設計生成の配布・直接依存・保護・容量を独立の既知入力と実正本の双方で確認する。"""
    from packages.tools.ci.capacity import LAMBDA_LAYER_LIMIT, LAMBDA_LIMIT
    from packages.tools.design_docs import LAYOUT_ROLES, architecture_docs, layout_imports, layout_inventory

    out = tmp_path / "docs"
    architecture_docs(out)
    assert "backend --> database" in (out / "architecture.md").read_text()
    assert "業務Lambda:packages/backend/src/api.py" in (out / "repository-layout.md").read_text()
    structured = {
        "paths": {
            "/fixed": {
                "parameters": [],
                "get": {"operationId": "fixed", "summary": "固定", "responses": {"200": {"description": "成功"}}},
            }
        },
    }
    api_docs(out, structured)
    assert "GET /fixed" in (out / "api.md").read_text()
    assert "PARAMETERS" not in (out / "api.md").read_text()
    models = tmp_path / "formal"
    models.mkdir()
    (models / "note.md").write_text("掲載しない")
    (models / "bad.qnt").write_text("// \nmodule broken {}")
    with expected_error(ValueError, match="対象業務"):
        formal_docs(out, models)
    (models / "bad.qnt").write_text("// 合成の形式仕様\nmodule checked {}")
    formal_docs(out, models)
    report = (out / "formal.md").read_text()
    assert "合成の形式仕様" in report and "掲載しない" not in report
    # 固定値の資料表示。AWSアカウントや配備実績ではない。
    tree = {
        "Resources": {
            "Body": {
                "Type": "AWS::S3::Bucket",
                "Properties": {
                    "BucketEncryption": {"rule": "fixture"},
                    "PublicAccessBlockConfiguration": {"BlockPublicAcls": True},
                    "UnusedSecret": "do-not-print",
                },
            },
            "Policy": {
                "Type": "AWS::S3::BucketPolicy",
                "Properties": {"Bucket": {"Ref": "Body"}, "PolicyDocument": {"Statement": []}},
            },
            "Worker": {"Type": "AWS::Lambda::Function", "Properties": {}},
        }
    }
    capacity = {
        "measurements": {"functions": {"Worker": {"code": 120, "total": 480, "layers": [{"id": "fixture"}]}}},
        "reserved_concurrency": 2,
        "account": {"reason": "実割当は未確認"},
        "observations": None,
    }
    infra_docs(out, tree, capacity)
    protected = (out / "storage-protection.md").read_text()
    assert '"BlockPublicAcls": true' in protected and '"Ref": "Body"' in protected
    assert "do-not-print" not in protected
    report = (out / "infrastructure.md").read_text()
    assert f"| `Worker` | 120 | 360 | 480 | {LAMBDA_LIMIT - 480} | 1 | {LAMBDA_LAYER_LIMIT - 1} |" in report
    assert "実割当は未確認" in report and "同じ合成元の容量証跡" in report
    shadow = tmp_path / "shadow"
    for owner in LAYOUT_ROLES:
        (shadow / "packages" / owner).mkdir(parents=True)
    with expected_error(ValueError, match="ソース欠落"):
        layout_inventory(shadow)
    path = Path("packages/backend/src/sub/__init__.py")
    sibling = path.with_name("sibling.py")
    (shadow / path.parent).mkdir(parents=True)
    (shadow / path).write_text("from . import sibling\nfrom unknown import foreign\n")
    (shadow / sibling).write_text("pass\n")
    assert layout_imports(shadow, path, {"packages.backend.src.sub.sibling": sibling}, {}) == {sibling}


def test_paging_receipts_are_required(expected_error):
    """ページ取得の旧新比較と作業版・利用状況の同版証跡を必須化し、原標本・p95・計測漏れ・退行を拒否する。"""
    from copy import deepcopy

    from packages.database.src.store import (
        CATALOG_COUNTS_SQLITE,
        CATALOG_KEYS_SQLITE,
        CATALOG_REVERSE_KEYS_SQLITE,
        CATALOG_SQLITE,
    )
    from packages.tools.testing import paging_evidence as evidence

    # 合成の小さな証跡fixture。実性能とは別に、公開変換の受理・拒否を検証する。
    plan = [[1, 0, 0, "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>?)"]]
    raw = [float(i) for i in range(1, 12)]

    def cost(doc, *, profile=0, sql=30, size=1000, statements=()):
        rows = {"group": 2}
        if doc:
            rows["doc"] = doc
        if profile:
            rows["profile"] = profile
        return {
            "samples": 11,
            "elapsed_ms": raw[:],
            "p95_ms": 11,
            "rows": rows,
            "decoded_bytes": {k: n * 10 for k, n in rows.items()},
            "sql": sql,
            "bytes": size,
            "document_statements": list(statements),
        }

    measurements = {
        label: {
            "before": cost(100, statements=["SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id"]),
            "after": cost(20, sql=10, statements=[CATALOG_SQLITE]),
        }
        for actor in ("reader", "outsider")
        for label in (
            *[
                f"{actor}-{endpoint}-{pos}"
                for endpoint in ("documents", "notices")
                for pos in ("first", "middle", "last")
            ],
            actor + "-search",
        )
    }
    measurements["owner-search-tail"] = {
        "before": cost(805),
        "after": cost(805, statements=[CATALOG_SQLITE] * 3),
    }
    for pos in ("first", "middle", "last"):
        measurements[f"roster-{pos}"] = {
            "legacy_all": cost(0, profile=807, size=10000),
            "after": cost(0, profile=7 if pos == "last" else 10),
        }
    remaining = {
        "dataset_documents": 805,
        "dataset_roster": 807,
        "plan": plan,
        "measurements": measurements,
        "revocation_rechecked": True,
        "dsql_execution": False,
    }

    def work_cost(doc, rev, *, size, statements, aggregate=False, reverse=False):
        rows = {"doc": doc, "rev": rev}
        versions = rows.copy()

        return {
            "samples": 11,
            "elapsed_ms": raw[:],
            "p95_ms": 11,
            "sql_count": 10,
            "decoded_rows": rows,
            "decoded_bytes": {k: n * 10 for k, n in rows.items()},
            "response_bytes": size,
            "doc_sql": statements,
            "doc_version_sql": ["SELECT id,version FROM entries WHERE kind=? AND id IN (?)"],
            "version_rows": versions,
            "version_logical_bytes": {k: n * 32 for k, n in versions.items()},
            "query_rows": {"aggregate": 2, "page-key": 20, "group-key": 3} if aggregate else {},
            "query_bytes": {"aggregate": 76, "page-key": 660, "group-key": 99} if aggregate else {},
            "aggregation_sql": [
                CATALOG_COUNTS_SQLITE,
                CATALOG_REVERSE_KEYS_SQLITE if reverse else CATALOG_KEYS_SQLITE,
            ]
            * 2
            if aggregate
            else [],
        }

    workspace = {
        "dataset_documents": 205,
        "permitted_candidates": 43,
        "plan": plan,
        "dsql_execution": False,
        **{
            view: {
                "legacy": work_cost(
                    205, 43 if view == "workspace" else 30, size=10000, statements=["SELECT legacy"]
                ),
                "pages": [
                    {
                        "page": n,
                        **work_cost(
                            43 if view == "workspace" else 10,
                            43 if view == "workspace" else 10,
                            size=1000,
                            statements=[CATALOG_SQLITE] * 2
                            if view == "workspace"
                            else ["SELECT id,version,payload FROM entries WHERE kind=? AND id IN (?)"],
                            aggregate=view == "metrics",
                            reverse=view == "metrics" and n == 3,
                        ),
                    }
                    for n in pages
                ],
                "all_eligible_revision_reads": view == "workspace",
            }
            for view, pages in (("workspace", [1, 3, 5]), ("metrics", [1, 2, 3]))
        },
    }
    for node, key, proof, marker in (
        (evidence.REMAINING_NODE, evidence.REMAINING_KEY, remaining, "reader-notices-middle"),
        (evidence.WORKSPACE_NODE, evidence.WORKSPACE_KEY, workspace, "workspace/3"),
    ):
        values = {key: [json.dumps(proof)]}
        text = "\n".join(evidence.render(values, node))
        assert marker in text and "原標本" in text and "実DSQLは未実行" in text
        for bad, target in (({}, node), (values, evidence.NODE), ({key: values[key] * 2}, node)):
            with expected_error(ValueError):
                evidence.render(bad, target)
        for corrupt in (True, 10, float("nan"), float("inf"), 0):
            modified = deepcopy(proof)
            sample = (
                modified["measurements"]["reader-documents-first"]["after"]
                if key == evidence.REMAINING_KEY
                else modified["metrics"]["pages"][0]
            )
            sample["p95_ms"] = corrupt
            with expected_error(ValueError, match="p95"):
                evidence.render({key: [json.dumps(modified)]}, node)
        modified = deepcopy(proof)
        sample = (
            modified["measurements"]["reader-documents-first"]["after"]
            if key == evidence.REMAINING_KEY
            else modified["metrics"]["pages"][0]
        )
        sample["elapsed_ms"].pop()
        with expected_error(ValueError, match="原標本"):
            evidence.render({key: [json.dumps(modified)]}, node)

    missing = deepcopy(remaining)
    missing["measurements"].pop("reader-notices-middle")
    with expected_error(ValueError, match="欠落"):
        evidence.render({evidence.REMAINING_KEY: [json.dumps(missing)]}, evidence.REMAINING_NODE)
    missing = deepcopy(workspace)
    missing["metrics"]["pages"].pop()
    with expected_error(ValueError, match="欠落"):
        evidence.render({evidence.WORKSPACE_KEY: [json.dumps(missing)]}, evidence.WORKSPACE_NODE)
    broken = deepcopy(remaining)
    broken["measurements"]["reader-documents-first"]["after"]["rows"]["doc"] = 100
    with expected_error(ValueError, match="退行"):
        evidence.render({evidence.REMAINING_KEY: [json.dumps(broken)]}, evidence.REMAINING_NODE)
    broken = deepcopy(workspace)
    broken["metrics"]["pages"][0]["decoded_rows"]["rev"] = 43
    with expected_error(ValueError, match="退行"):
        evidence.render({evidence.WORKSPACE_KEY: [json.dumps(broken)]}, evidence.WORKSPACE_NODE)

    # 既知の正常形を維持したまま、部分記録・別母集団・型偽造・索引消失を独立に注入する。
    for field, bad_value in (
        ("plan", []),
        ("plan", [[1, 0, 0, "SCAN entries"]]),
        ("plan", plan + [[1, 0, 0, "TEMP B-TREE FOR ORDER BY"]]),
    ):
        with expected_error(ValueError, match="実行計画"):
            evidence.render(
                {evidence.REMAINING_KEY: [json.dumps(remaining | {field: bad_value})]}, evidence.REMAINING_NODE
            )
    for field, bad_value in (("rows", {"doc": True}), ("sql", True), ("document_statements", ["DELETE entries"])):
        candidate = deepcopy(remaining)
        candidate["measurements"]["reader-documents-first"]["after"][field] = bad_value
        with expected_error(ValueError):
            evidence.render({evidence.REMAINING_KEY: [json.dumps(candidate)]}, evidence.REMAINING_NODE)
    candidate = deepcopy(remaining)
    candidate["measurements"]["reader-documents-first"]["after"].pop("elapsed_ms")
    with expected_error(ValueError, match="観測項目"):
        evidence.render({evidence.REMAINING_KEY: [json.dumps(candidate)]}, evidence.REMAINING_NODE)
    candidate = deepcopy(remaining)
    candidate["measurements"]["reader-documents-first"].pop("before")
    with expected_error(ValueError, match="旧新"):
        evidence.render({evidence.REMAINING_KEY: [json.dumps(candidate)]}, evidence.REMAINING_NODE)
    with expected_error(ValueError, match="欠落"):
        evidence.render(
            {evidence.WORKSPACE_KEY: [json.dumps(workspace | {"dsql_execution": True})]}, evidence.WORKSPACE_NODE
        )
    candidate = deepcopy(workspace)
    candidate["metrics"]["pages"][0]["version_rows"]["doc"] = True
    with expected_error(ValueError, match="物理世代"):
        evidence.render({evidence.WORKSPACE_KEY: [json.dumps(candidate)]}, evidence.WORKSPACE_NODE)
    candidate = deepcopy(workspace)
    candidate["workspace"]["legacy"]["decoded_rows"]["doc"] = 204
    with expected_error(ValueError, match="比較母集団"):
        evidence.render({evidence.WORKSPACE_KEY: [json.dumps(candidate)]}, evidence.WORKSPACE_NODE)
