"""物理表と業務レコードの読み書きの登録を実装ソースと照合する。"""

import ast
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

from packages.database.src.store import SCHEMA

# 各論理レコードの守るべき条件。DBの制約と業務条件の証明範囲は区別する。
INVARIANTS = {
    "access": "申請の世代と現在の閲覧承認経路を照合する",
    "access-history": "同じ申請の再申請前の履歴を残す",
    "audit": "文書・版・操作主体の対応を失わない",
    "audit-export": "監査を許された取得の記録を残す",
    "audit-trace": "同一トランザクションに監査本体への要求ID索引を保存し、本体削除時に索引を除去する。認可は本体を再照合する",
    "bulletin": "対象組織に向けた通知の内容と世代を管理する",
    "decision": "承認判断の対象と理由を対応させる",
    "doc": "公開済み版または申請版への参照と更新番号を維持する",
    "favorite": "利用者本人と文書の組で保存する",
    "field": "項目の可視性と変更世代を維持する",
    "governance": "失効した利用者の操作と最後の管理者の削除を拒否する",
    "group": "所属・公開範囲と承認経路の変更を競合から保護する",
    "hidden-view": "本人の履歴を非表示にして他人の履歴は変えない",
    "index": "確定した版の本文と索引の版が一致する",
    "inquiry": "追跡対象と本人、回答の世代を対応させる",
    "inquiry-audit": "問い合わせの遷移を対象に結び付ける",
    "inquiry-notice": "回答通知を問い合わせの利用者に届ける",
    "notice": "確定公開した版にだけ通知を作る",
    "org-audit": "組織変更の実行結果を対応する操作に結び付ける",
    "outbox": "未確定版を索引処理へ渡さず確定版の再配送を可能にする",
    "personal-draft": "文書・執筆者ごとに個人の世代を管理し公開版を変えない",
    "personal-draft-file": "個人下書きの添付枠を同じ執筆者と文書に結び付ける",
    "policy": "変更した承認経路の世代を照合する",
    "profile": "本人情報と利用者の識別を対応させる",
    "read-receipt": "通知の既読状態を利用者本人に限定する",
    "rev": "文書・版・承認状態・本文オブジェクトの対応を保つ",
    "review": "規程評価を対象の文書版と規程に結び付ける",
    "rule": "規程と所有プロジェクト、承認状態を対応させる",
}

METHODS = {
    "get": "R",
    "rows": "R",
    "row": "R",
    "window": "R",
    "prefetch": "R",
    "put": "C/U",
    "remove": "D",
    "document_audit": "R",
    "indexed_audit": "R",
    "record_audit": "C/U",
}
DYNAMIC = {
    ("wiki.py", "row", "get"): tuple(sorted(INVARIANTS)),
    ("wiki.py", "evidence_sections", "prefetch"): ("rev", "index"),
    ("verification_cleanup.py", "cleanup", "remove"): ("outbox", "notice", "index", "rev"),
    ("governance.py", "configure", "get"): ("field", "policy"),
    ("governance.py", "configure", "put"): ("field", "policy"),
    ("activity.py", "bookmark", "get"): ("hidden-view", "favorite"),
    ("activity.py", "bookmark", "put"): ("hidden-view", "favorite"),
    ("activity.py", "bookmark", "remove"): ("hidden-view", "favorite"),
}
# SQL実行の入口を固定する。新しい直SQL・SQL文の変更は登録を見直す。
DIRECT = {
    ("store.py", "connect", "SCHEMA"),
    ("store.py", "sql", "query if self.sqlite else query.replace('?', '%s')"),
    ("store.py", "renew_read", "'BEGIN IMMEDIATE'"),
    ("store.py", "transaction", "'BEGIN IMMEDIATE' if write else 'BEGIN'"),
    ("worker.py", "migrate", "SCHEMA"),
    ("worker.py", "migrate", "\"SELECT 1 FROM pg_roles WHERE rolname='fumitsugi_app'\""),
    ("worker.py", "migrate", "'CREATE ROLE fumitsugi_app WITH LOGIN'"),
    ("worker.py", "migrate", "f\"AWS IAM GRANT fumitsugi_app TO '{role}'\""),
    ("worker.py", "migrate", "'GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app'"),
}
STORE_SQL = {
    ("get", "SELECT id,version,payload FROM entries WHERE kind=? AND id=?"),
    ("prefetch", "SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})"),
    ("rows", "SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id"),
    ("window", "SELECT id,version,payload FROM entries WHERE kind=? AND id>? ORDER BY id LIMIT ?"),
    ("document_audit", "AUDIT_RANGE"),
    ("document_audit", "LEGACY_AUDIT"),
    ("document_audit", "AUDIT_BETWEEN"),
    ("indexed_audit", "TRACE_RANGE"),
    ("indexed_audit", "SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})"),
    ("indexed_audit", "LEGACY_AUDIT"),
    ("indexed_audit", "AUDIT_AFTER"),
    ("put", "INSERT INTO entries(kind,id,version,payload) VALUES(?,?,1,?)"),
    ("put", "UPDATE entries SET version=version+1,payload=? WHERE kind=? AND id=? AND version=?"),
    ("remove", "DELETE FROM entries WHERE kind=? AND id=?"),
}
FORMAL = {
    "doc": (
        "publication.qnt",
        "safe",
        "interruptionTest",
        "tests/test_storage.py",
        "test_publication_interruptions",
    ),
    "rev": (
        "publication.qnt",
        "safe",
        "twoStagesTest",
        "tests/test_publication.py",
        "test_model_publication_replay",
    ),
    "outbox": ("publication.qnt", "safe", "interruptionTest", "tests/test_storage.py", "test_committed_outbox"),
    "index": (
        "publication.qnt",
        "safe",
        "interruptionTest",
        "tests/test_storage.py",
        "test_publication_interruptions",
    ),
    "access": ("access.qnt", "safe", "staleRevokeTest", "tests/test_governance.py", "test_revoke_document_access"),
    "governance": ("admin.qnt", "safe", "staleTest", "tests/test_governance.py", "test_admin_role_change"),
}


def physical_schema():
    with sqlite3.connect(":memory:") as db:
        db.execute(SCHEMA)
        tables = db.execute("SELECT name FROM sqlite_schema WHERE type='table'").fetchall()
        columns = db.execute("PRAGMA table_info(entries)").fetchall()
    result = [(row[1], row[2], row[3], row[5]) for row in columns]
    if tables != [("entries",)] or result != [
        ("kind", "varchar(32)", 1, 1),
        ("id", "varchar(100)", 1, 2),
        ("version", "bigint", 1, 0),
        ("payload", "TEXT", 1, 0),
    ]:
        raise ValueError("物理表の定義か主キーが登録と異なります。")
    return result


class Calls(ast.NodeVisitor):
    def __init__(self, path):
        self.path = path
        self.functions = []
        self.rows = []
        self.dynamic = set()
        self.direct = set()
        self.store_sql = set()

    def visit_FunctionDef(self, node):
        self.functions.append(node.name)
        self.generic_visit(node)
        self.functions.pop()

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_Call(self, node):
        if not isinstance(node.func, ast.Attribute) or not node.args:
            self.generic_visit(node)
            return
        owner = ast.unparse(node.func.value)
        method = node.func.attr
        arg = node.args[0]
        function = ".".join(self.functions)
        site = (self.path.name, function, method)
        if method == "execute":
            self.direct.add((self.path.name, function, ast.unparse(arg)))
        elif method == "sql":
            if self.path.name != "store.py" or owner != "self":
                raise ValueError("共通Store外のSQL呼出しが未登録です。")
            if isinstance(arg, ast.Constant):
                sql = arg.value
            elif isinstance(arg, ast.JoinedStr):
                sql = "".join(
                    v.value if isinstance(v, ast.Constant) else "{" + ast.unparse(v.value) + "}"
                    for v in arg.values
                )
            else:
                sql = ast.unparse(arg)
            self.store_sql.add((function, sql))
        elif method in METHODS and (
            owner == "db"
            or owner.endswith(".db")
            or (self.path.name == "store.py" and owner == "self")
            or (method == "row" and owner in {"self", "self.wiki", "wiki", "w"})
        ):
            if method == "document_audit":
                kinds = ("audit",)
            elif method in ("record_audit", "indexed_audit"):
                kinds = ("audit", "audit-trace")
            elif isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                kinds = (arg.value,)
            elif isinstance(arg, ast.Name) and arg.id == "kind" and site in DYNAMIC:
                self.dynamic.add(site)
                kinds = DYNAMIC[site]
            else:
                raise ValueError(f"動的レコード種別が未登録です。{site}")
            for kind in kinds:
                if kind not in INVARIANTS:
                    raise ValueError(f"レコード種別が未登録です。{kind}")
                self.rows.append((kind, METHODS[method], self.path.name, function, node.lineno, method))
        self.generic_visit(node)


def dynamic_sources(root):
    base = root / "packages/backend/src"
    for filename, name, expected in (
        ("wiki.py", "evidence_sections", {"rev", "index"}),
        ("verification_cleanup.py", "cleanup", {"outbox", "notice", "index", "rev"}),
    ):
        tree = ast.parse((base / filename).read_text())
        func = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name)
        loops = [
            set(ast.literal_eval(n.iter))
            for n in ast.walk(func)
            if isinstance(n, ast.For) and isinstance(n.target, ast.Name) and n.target.id == "kind"
        ]
        if loops != [expected]:
            raise ValueError(f"動的レコードのループが登録と異なります。{name}")
    tree = ast.parse((base / "activity.py").read_text())
    bookmark = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "bookmark")
    assignments = [
        n.value
        for n in ast.walk(bookmark)
        if isinstance(n, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "kind" for target in n.targets)
    ]
    if (
        len(assignments) != 1
        or not isinstance(assignments[0], ast.IfExp)
        or {ast.literal_eval(assignments[0].body), ast.literal_eval(assignments[0].orelse)}
        != {"hidden-view", "favorite"}
    ):
        raise ValueError("個人別の動的レコード種別が登録と異なります。")
    configured = set()
    for path in base.rglob("*.py"):
        for n in ast.walk(ast.parse(path.read_text())):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "configure":
                configured.add(ast.literal_eval(n.args[0]))
    if configured != {"policy", "field"}:
        raise ValueError("設定の動的レコード種別が登録と異なります。")


def sources(root=Path(".")):
    dynamic_sources(root)
    rows = []
    dynamic, direct, sql = set(), set(), set()
    for base in ("packages/backend/src", "packages/database/src"):
        for path in sorted((root / base).rglob("*.py")):
            calls = Calls(path)
            calls.visit(ast.parse(path.read_text()))
            rows.extend(calls.rows)
            dynamic |= calls.dynamic
            direct |= calls.direct
            sql |= calls.store_sql
    if dynamic != DYNAMIC.keys() or direct != DIRECT or sql != STORE_SQL:
        raise ValueError(
            f"SQLまたは動的種別の登録が不一致です。{dynamic ^ DYNAMIC.keys()} {direct ^ DIRECT} {sql ^ STORE_SQL}"
        )
    if {r[0] for r in rows} != INVARIANTS.keys():
        raise ValueError("レコード台帳に実装のない参照または未登録の種別があります。")
    return sorted(set(rows))


def formal_references(root=Path(".")):
    for kind, (filename, invariant, run, testpath, testname) in FORMAL.items():
        if kind not in INVARIANTS:
            raise ValueError("形式検査のレコード種別が未登録です。")
        model = (root / "tests/formal" / filename).read_text()
        test = ast.parse((root / testpath).read_text())
        if not re.search(r"\bval\s+" + invariant + r"\s*=", model) or not re.search(
            r"\brun\s+" + run + r"\s*=", model
        ):
            raise ValueError(f"形式検査の参照が存在しません。{filename}")
        functions = [n for n in test.body if isinstance(n, ast.FunctionDef) and n.name == testname]
        if len(functions) != 1 or not any(isinstance(n, ast.Assert) for n in ast.walk(functions[0])):
            raise ValueError(f"実装検査の関数か検査式がありません。{testname}")
    return FORMAL


def report_rows(root=Path(__file__).resolve().parents[3]):
    physical_schema()
    calls = sources(root)
    formal_references(root)
    by_kind = defaultdict(list)
    for record in calls:
        by_kind[record[0]].append(record)
    rows = [
        "",
        "## 物理表・論理レコードの登録と検査範囲",
        "",
        "SQLiteのDDLから物理表・列・主キーを照合。version は物理的な排他制御、payload内の世代・文書更新番号は業務上の状態。",
        "kindごとの不変条件は業務の検査対象で、DDLだけで保証する条件や全操作の形式証明ではない。",
        "",
        "| 論理種別 | 検査対象の不変条件 | 操作 | 形式仕様の関連範囲 |",
        "|---|---|---|---|",
    ]
    for kind, invariant in INVARIANTS.items():
        related = FORMAL.get(kind)
        reference = (
            f"{related[0]}:{related[1]}/{related[2]} · {related[-1]}" if related else "個別形式対応は未登録"
        )
        operations = "・".join(sorted({r[1] for r in by_kind[kind]}))
        rows.append(f"|`{kind}`|{invariant}|{operations}|{reference}|")
    rows.extend(["", "### 共通Store経由の呼出し", "", "| 種別 | 操作 | 実装 | Store入口 |", "|---|---|---|---|"])
    for kind, operation, path, function, line, method in calls:
        rows.append(f"|`{kind}`|{operation}|`{path}:{line} {function}`|`{method}`|")
    rows.extend(["", "### 直接SQL", "", "| 実装 | SQL式 |", "|---|---|"])
    for filename, function, expression in sorted(DIRECT):
        rows.append(f"|`{filename}:{function}`|`{expression}`|")
    rows.extend(["", "### 共通Storeの実行SQL", "", "| 実装 | SQL式 |", "|---|---|"])
    rows.extend(f"|`Store.{function}`|`{sql}`|" for function, sql in sorted(STORE_SQL))
    rows.extend(
        [
            "",
            "移行は同一DDLの再適用と実行ロールの権限付与。既存SQLiteデータの保持とエラー時の再試行は OPS-006 を参照。",
            "Quintのモデル検査はCIのquintジョブで実施する。DDL・実HTTP・SQL照合は PUB-035、OPS-006、QA-006 の実行証跡を参照。",
            "実DSQLの移行実績と全レコードのCRUD実行網羅率はこの資料からは確定しない。",
        ]
    )
    return rows
