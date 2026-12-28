"""文書読取画面の限定した実UI起点。在庫と証明済み実行回数を混同しない。"""

import ast
import hashlib
import json
from collections import Counter
from pathlib import Path

from packages.tools.testing.screen_routes import control_context, js_anchor

ROOT = Path("packages/frontend/src/web_app")
LEDGER = Path("packages/tools/testing/reader_ui_inventory100.json")
# 入口と直接描画委譲先を限定。ここ以外の実装・DOM・JS・間接ハンドラの全網羅ではない。
SCOPES = {
    "app": ("documents", "reader_side"),
    "reader": ("drawer_controls", "reader"),
    "reader_ai": ("reader_panel",),
    "workspace": ("content", "attachment_list", "reader_attachment_button"),
    "native_export_ui": ("Export.controls",),
    "ui": ("copy_link",),
}
SCOPE_LIMITS = (
    "文書の一覧・詳細の入口、列挙した本文/添付/AI/出力部品、共有コピーだけを対象とする。",
    "全権限の可否はこの静的在庫から推定しない。文書閲覧の既存認可、work分岐、画面部品の状態を別々に扱う。",
    "間接描画・呼出先、動的タグ、展開属性・動的繰返しは未確認として記録する。",
    "共通ヘッダー/通知/編集画面、外部JS/CSS、DOM/コールバックの全データフロー、実行時テンプレートの展開件数は対象外・未証明。",
)
CONTROLS = {
    "button",
    "field",
    "choices",
    "link",
    "route_input",
    "t.button",
    "t.input",
    "t.textarea",
    "t.select",
    "t.a",
    "t.summary",
    "t.details",
    "t.dialog",
    "t.form",
    "t.option",
}
STRUCTURAL = {
    "t.div",
    "t.span",
    "t.p",
    "t.h1",
    "t.h2",
    "t.h3",
    "t.small",
    "t.strong",
    "t.nav",
    "t.pre",
    "t.code",
    "t.aside",
    "t.label",
    "t.section",
    "t.mark",
}
PURE = {"len", "str", "bool", "int", "set", "list", "tuple", "dict", "enumerate", "range", "min", "max"}
EVENT_METHODS = {"addEventListener", "removeEventListener", "writeText", "readText", "setData", "getData", "click"}
COPY_CALL = """button("文書名とリンクをコピー", copy_link, view["title"], "文書", view["document"])"""
COPY_EFFECT = "window.navigator.clipboard.writeText(text)"
COPY_GUIDE = {
    "role": "reader",
    "screen": "#/documents",
    "condition": "ACCESS-035",
    "guide": "100-share-link",
    "source": "tests/e2e/portal.cjs",
    "action": 'await button("文書名とリンクをコピー").click()',
    "capture": 'await capture("100-share-link",button("文書名とリンクをコピー"))',
    "result": (
        "const share = await page.evaluate(() => navigator.clipboard.readText())",
        'const [title, sharedUrl] = share.split("\\n")',
        'assert.equal(title,"運用手順")',
        "assert.equal(sharedUrl,page.url())",
    ),
}


def disposition(owner, node, expression):
    name = ast.unparse(node.func)
    keywords = {word.arg for word in node.keywords}
    event = any(word and word.startswith("on_") for word in keywords)
    # 既存の具体的な非HTTP操作だけをガイドと実結果に関連づける。
    if (owner == "app.documents" and expression == canonical(COPY_CALL)) or (
        owner == "ui.copy_link" and expression == COPY_EFFECT
    ):
        return "案内・実結果の静的対応", "同一閲覧者の共有コピーと実clipboard本文を照合"
    if (
        name in CONTROLS
        or event
        or keywords & {"href", "tabindex", "role"}
        or name.rsplit(".", 1)[-1] in EVENT_METHODS
    ):
        return "未確認操作", "実UI control/event/ブラウザー副作用の候補。実案内と結果の対応は未確認"
    # 展開属性・可変タグはたとえ既存の普通の描画に見えても操作の可能性を排除しない。
    if None in keywords or "getattr(" in name or any(isinstance(arg, ast.Starred) for arg in node.args):
        return "未確認動的", "動的タグ/可変引数/属性展開を実行せず、操作の有無も未確認"
    if name in STRUCTURAL:
        return "明示非操作", "列挙済み静的表示要素。イベント/リンク/属性展開なし"
    if name in PURE:
        return "明示非操作", "列挙済み組込みデータ整形呼出。この呼出自体を手動UI操作に数えない"
    return "未確認委譲", "間接呼出/データ取得/DOM処理。新規委譲を黙って非操作としない"


def canonical(source):
    return ast.unparse(ast.parse(source, mode="eval").body)


def root_functions(tree, module):
    result = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name in SCOPES[module]:
            if node.name in result:
                raise ValueError(f"UI action 対象入口の重複: {module}.{node.name}")
            result[node.name] = node
        elif isinstance(node, ast.ClassDef):
            for child in node.body:
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    name = node.name + "." + child.name
                    if name in SCOPES[module]:
                        if name in result:
                            raise ValueError(f"UI action 対象入口の重複: {module}.{name}")
                        result[name] = child
    if set(result) != set(SCOPES[module]):
        raise ValueError(f"UI action 対象入口の欠落・重複: {module}")
    return result


def occurrences(node, parents=()):
    if isinstance(node, ast.Call):
        yield node, parents
    for child in ast.iter_child_nodes(node):
        yield from occurrences(child, (*parents, node))


def inventory(root=ROOT):
    result = {}
    for module, scopes in SCOPES.items():
        tree = ast.parse((root / f"{module}.py").read_text(encoding="utf-8"))
        functions = root_functions(tree, module)
        for name in scopes:
            owner = module + "." + name
            for call, parents in occurrences(functions[name]):
                expression = ast.unparse(call)
                status, reason = disposition(owner, call, expression)
                condition = control_context(parents, call)
                # 親withとlambdaも失わない。繰返し実行回数は推計しない。
                enclosing = [
                    ast.unparse(item.items[0].context_expr) for item in parents if isinstance(item, ast.With)
                ]
                nested = [
                    item.name for item in parents[1:] if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))
                ]
                record = {
                    "owner": owner,
                    "call": expression,
                    "context": condition,
                    "containers": enclosing,
                    "nested_handlers": nested,
                    "role": "閲覧画面の呼出元権限（未証明）"
                    if module != "workspace"
                    else "閲覧/作業版のwork条件（未証明）",
                    "status": status,
                    "reason": reason,
                }
                key = hashlib.sha256(json.dumps(record, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
                if key in result:
                    result[key]["occurrences"] += 1
                else:
                    result[key] = {**record, "occurrences": 1}
    return dict(sorted(result.items()))


def scope_report(rows):
    counts = Counter(row["status"] for row in rows.values())
    return {
        "scope": SCOPE_LIMITS,
        "call_sites": sum(row["occurrences"] for row in rows.values()),
        "classifications": dict(counts),
        "not_feature_count": True,
        "execution_verified": False,
    }


def declared():
    from packages.tools.ci.guide_traceability import load

    return load(LEDGER)


def validate(root=ROOT, ledger=None, *, manifest=None, steps=None, source=None):
    from packages.frontend.src.web_app.guide import GUIDES
    from packages.tools.ci.guide_traceability import MAP, ROLES, browser_sources, load

    ledger = declared() if ledger is None else ledger
    actual = inventory(root)
    if actual != ledger:
        missing = sorted({actual[k]["owner"] + ": " + actual[k]["call"] for k in set(actual) - set(ledger)})
        removed = sorted({ledger[k]["owner"] + ": " + ledger[k]["call"] for k in set(ledger) - set(actual)})
        changed = sorted(
            actual[k]["owner"] + ": " + actual[k]["call"]
            for k in actual.keys() & ledger.keys()
            if actual[k] != ledger[k]
        )
        raise ValueError(f"UI action 未登録・脱落・文脈差分: 新規={missing} 消失={removed} 変更={changed}")
    linked = [row for row in actual.values() if row["status"] == "案内・実結果の静的対応"]
    if Counter(row["owner"] for row in linked) != {"app.documents": 1, "ui.copy_link": 1} or any(
        row["occurrences"] != 1 for row in linked
    ):
        raise ValueError("共有コピーの実UI起点とclipboard効果が不一致")
    manifest = load(MAP)["user"] if manifest is None else manifest
    steps = load(Path("tests/e2e/guide_followups.json")) if steps is None else steps
    path = Path(COPY_GUIDE["source"])
    source = browser_sources()["portal"][path] if source is None else source
    row = manifest[COPY_GUIDE["condition"]]
    guide = COPY_GUIDE["guide"]
    role = COPY_GUIDE["role"]
    if (
        steps.get(guide) != [ROLES[role], "文書", COPY_GUIDE["screen"], COPY_GUIDE["condition"]]
        or not any(page == "文書" and shot == guide for page, shot, _ in GUIDES[ROLES[role]])
        or guide not in row["guide"]
        or guide not in row["screens"]
        or not any(location[:2] == [role, "documents"] for location in row["locations"])
        or not all(["portal", path.as_posix(), item] in row["followups"] for item in COPY_GUIDE["result"][2:])
        or not js_anchor(
            source,
            COPY_GUIDE["action"]
            + ';await page.getByText("✓ 文書名とリンクをコピーしました。").waitFor();'
            + COPY_GUIDE["capture"],
        )
        or not js_anchor(source, ";".join(COPY_GUIDE["result"]))
    ):
        raise ValueError("共有コピーの案内・具体的実結果assert不一致")
    return actual
