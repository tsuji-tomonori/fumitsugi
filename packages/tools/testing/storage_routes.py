"""実在の書込み箇所とHTTP入口ごとの保存先検査を分けて管理する。"""

import ast
import json
from collections import Counter
from pathlib import Path

from packages.tools.testing.storage_inventory import INVARIANTS, sources

# 同じkindへの新しい更新箇所もレビュー対象にする。末尾の数は同じ関数内の呼出し数。
# Rはこの表ではなく既存の全Store読み書き台帳で追跡する。
WRITERS = {
    "office.py": {"save": "office-draft office-operation", "presence": "office-presence"},
    "office_versions.py": {"bind": "office-draft"},
    "activity.py": {
        "bookmark": "doc favorite hidden-view /favorite /hidden-view",
        "inquire": "inquiry inquiry-audit",
        "transition": "inquiry inquiry-audit inquiry-notice",
    },
    "directory.py": {"invite": "profile", "own_profile": "profile"},
    "governance.py": {
        "access_vote": "access doc",
        "configure": "field policy",
        "decision": "decision",
        "request_access": "access access-history doc",
        "revoke_access": "access doc",
        "validate_routes": "group group group",
        "withdraw_access": "access doc",
    },
    "insights.py": {"export": "audit-export"},
    "messages.py": {"bulletin": "bulletin", "feed": "read-receipt"},
    "organization_changes.py": {
        "apply": "doc governance governance governance group group org-audit profile /group"
    },
    "outbox.py": {"recover": "outbox"},
    "reviews.py": {"approve": "group rule", "evaluate": "doc group review", "rule": "group rule"},
    "verification_cleanup.py": {"cleanup": "/access /audit /doc /group /index /notice /outbox /rev"},
    "wiki.py": {
        "control": "doc",
        "document": "doc",
        "event": "audit",
        "fence": "group policy",
        "group": "group group",
        "personal_draft": "doc personal-draft",
        "publish": "outbox",
        "revise": "doc rev",
        "store_personal_attachments": "personal-draft-file personal-draft-file",
        "validate_groups": "group",
        "vote": "doc rev",
        "withdraw_publication": "doc rev",
    },
    "worker.py": {"process": "index notice /outbox"},
}


def writer_contract():
    result = Counter()
    for filename, functions in WRITERS.items():
        for function, tokens in functions.items():
            for item in tokens.split():
                kind = item.removeprefix("/")
                result[(filename, function, kind, "remove" if item.startswith("/") else "put")] += 1
    if "audit-trace" in INVARIANTS:
        # F/H: 監査原本と要求ID索引を同一txで書く。並列承認の資格・設定の競合防止も追加された。
        del result[("wiki.py", "event", "audit", "put")]
        for key in (
            ("wiki.py", "event", "audit", "record_audit"),
            ("wiki.py", "event", "audit-trace", "record_audit"),
            ("store.py", "record_audit", "audit", "put"),
            ("store.py", "record_audit", "audit-trace", "put"),
            ("store.py", "remove", "audit-trace", "remove"),
            ("wiki.py", "fence", "governance", "put"),
            ("governance.py", "validate_routes", "group", "put"),
            ("organization_changes.py", "apply", "policy", "put"),
        ):
            result[key] += 1
    return result


def check_writers(root=Path(".")):
    # 静的展開にはhidden-view削除も含まれるが、解除はfavoriteだけ。条件の変更を静かに見逃さない。
    tree = ast.parse((root / "packages/backend/src/activity.py").read_text())
    bookmark = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "bookmark")
    assignment = next(
        n.value
        for n in bookmark.body
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "kind" for t in n.targets)
    )
    if ast.unparse(assignment) != "'hidden-view' if command.action == '履歴から削除' else 'favorite'" or not any(
        isinstance(n, ast.If)
        and ast.unparse(n.test) == "command.action == '解除'"
        and any(
            isinstance(c, ast.Call) and ast.unparse(c) == "wiki.db.remove(kind, identifier)" for c in ast.walk(n)
        )
        for n in bookmark.body
    ):
        raise ValueError("個人履歴の未到達削除条件が変わりました。")
    sites = [r for r in sources(root) if r[1] != "R"]
    observed = Counter((file, function, kind, method) for kind, _, file, function, _, method in sites)
    if observed != writer_contract():
        raise ValueError("未登録または消失した更新箇所があります。")
    return sites


def static_summary(root=Path(".")):
    rows = sources(root)
    writes = check_writers(root)
    return {
        "kinds": len(INVARIANTS),
        "static_rows": len(rows),
        "read_rows": sum(row[1] == "R" for row in rows),
        "write_rows": len(writes),
        "write_sites": len({(f, fn, line, method) for _, _, f, fn, line, method in writes}),
    }


def observed_sites(events):
    """実SQLを実行する呼出しスタックと、登録済みASTの行を照合する。"""
    return {
        (file, function, line, kind, method)
        for kind, _, file, function, line, method in check_writers()
        if any((file, function, line, kind, verb) in events for verb in ("INSERT", "UPDATE", "DELETE"))
    }


def observed_reads(events, verb="SELECT"):
    return {
        (file, function, line, kind, method)
        for kind, op, file, function, line, method in sources()
        if op == "R" and (file, function, line, kind, verb) in events
    }


def validate_receipt(receipt, root=Path(".")):
    cases = json.loads((Path(__file__).with_name("storage_route_cases.json")).read_text())
    version = "audit-trace" if "audit-trace" in INVARIANTS else "ordinary"
    if (
        set(receipt) != {"routes", "static", "observed_sites", "observed_reads", "called_reads"}
        or receipt["routes"] != cases[version]
        or receipt["static"] != static_summary(root)
    ):
        raise ValueError("CRUDの工程・実行SQLまたは静的台帳に欠落があります。")
    static = {(f, fn, line, kind, method) for kind, _, f, fn, line, method in check_writers(root)}
    measured = {tuple(row) for row in receipt["observed_sites"]}
    unreachable = {
        row for row in static if row[:2] == ("activity.py", "bookmark") and row[3:] == ("hidden-view", "remove")
    }
    if (
        len(unreachable) != 1
        or measured != static - unreachable
        or len(measured) != len(receipt["observed_sites"])
    ):
        raise ValueError("到達可能な書込み箇所の実測が欠落または重複しています。")
    static_reads = {
        (file, function, line, kind, method)
        for kind, op, file, function, line, method in sources(root)
        if op == "R"
    }
    reads = {tuple(row) for row in receipt["observed_reads"]}
    if not reads or not reads <= static_reads or len(reads) != len(receipt["observed_reads"]):
        raise ValueError("読取りの実SQL観測が欠落または未登録です。")
    calls = {tuple(row) for row in receipt["called_reads"]}
    if not calls or not reads <= calls or not calls <= static_reads or len(calls) != len(receipt["called_reads"]):
        raise ValueError("読取りの呼出し観測が欠落または未登録です。")
    scope = read_scope(receipt, root)
    if version == "audit-trace" and scope["unmeasured"]:
        raise ValueError("未実測の読取り箇所が残っています。")
    return len(measured), sorted(unreachable)


def row_reference_scope(root=Path(".")):
    """Wiki.row の動的委譲を実在呼出しだけに限定して未参照種別を分類する。"""
    base = root / "packages/backend/src"
    references = set()
    for path in base.rglob("*.py"):
        tree = ast.parse(path.read_text())
        direct = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "row":
                if (
                    ast.unparse(node.func.value) not in {"self", "self.wiki", "wiki", "w"}
                    or not node.args
                    or not isinstance(node.args[0], ast.Constant)
                    or node.args[0].value not in INVARIANTS
                ):
                    raise ValueError("Wiki.row の未登録呼出しがあります。")
                direct.add(node.func)
                references.add(node.args[0].value)
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "getattr"
                and len(node.args) >= 2
                and isinstance(node.args[1], ast.Constant)
                and node.args[1].value == "row"
            ):
                raise ValueError("Wiki.row の間接呼出しが未登録です。")
        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and node.attr == "row" and node not in direct:
                if path.name == "spreadsheet.py" and ast.unparse(node.value) == "cell":
                    continue  # シート内の座標値であり、Wiki.rowとは異なる。
                raise ValueError("Wiki.row の間接参照が未登録です。")
        if path.name == "wiki.py":
            body = next(
                node.body for node in ast.walk(tree) if isinstance(node, ast.FunctionDef) and node.name == "row"
            )
            if ast.unparse(ast.Module(body=body, type_ignores=[])) != (
                "result = self.db.get(kind, key)\n"
                "require(result is not None, 404, '対象が見つかりません。')\n"
                "return result"
            ):
                raise ValueError("Wiki.row のDB委譲が登録と異なります。")
    inventory = {kind for kind, op, _, _, _, method in sources(root) if op == "R" and method == "row"}
    if inventory != references:
        raise ValueError("Wiki.row の実参照と台帳が不一致です。")
    return sorted(INVARIANTS.keys() - references)


def read_scope(receipt, root=Path(".")):
    """保守的な全kind展開を保持し、Wiki.rowの実呼出しのない種別だけを別表示する。"""
    inventory = sources(root)
    uncalled = row_reference_scope(root)
    unreachable = {
        (f, fn, line, kind, method)
        for kind, op, f, fn, line, method in inventory
        if op == "R" and (f, fn, method) == ("wiki.py", "row", "get") and kind in uncalled
    }
    reads = {tuple(row) for row in receipt["observed_reads"]}
    calls = {tuple(row) for row in receipt["called_reads"]}
    if calls & unreachable:
        raise ValueError("Wiki.rowへの未登録の動的呼出しを観測しました。")
    return {
        "sql": len(reads),
        "call_only": len(calls - reads),
        "not_called_kind": len(unreachable),
        "unmeasured": receipt["static"]["read_rows"] - len(calls | unreachable),
    }
