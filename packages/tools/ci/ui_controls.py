"""実際の配布元から汎用ボタンと操作の区分を照合する。"""

import ast
import hashlib
import re
from collections import Counter
from pathlib import Path

WEB = Path("packages/frontend/src/web_app")
FACTORY = "components/controls.py"
OPERATIONS = {"view_button": "view", "edit_button": "execute", "remove_button": "danger"}
GROUPS = {"VIEW", "EXECUTE", "DANGER", "CONDITIONAL"}
SPECIAL = {
    "native_chart_ui.py",
    "native_data_ui.py",
    "native_export_ui.py",
    "native_grid_ui.py",
    "native_import_ui.py",
    "native_pivot_ui.py",
    "native_rule_ui.py",
    "native_table_ui.py",
    "rich_editor.py",
}
RISK = re.compile("取消を確定|取り下げ|削除|掲載停止|利用停止|受付停止|破棄|失効|権限を解除|^解除$")


def raw(node):
    if isinstance(node, ast.Attribute) and node.attr == "button":
        return True
    return (
        isinstance(node, ast.Call)
        and ast.unparse(node.func).split(".")[-1] in {"createElement", "getattr"}
        and any(isinstance(n, ast.Constant) and n.value == "button" for arg in node.args for n in ast.walk(arg))
    )


def exceptions(trees):
    special = {}
    for path in sorted(SPECIAL):
        declarations = [
            ast.dump(node)
            for node in ast.walk(trees[path])
            if isinstance(node, ast.Call) and (raw(node) or raw(node.func))
        ]
        special[path] = declarations
    return special


def register(tree):
    groups = {
        node.targets[0].id: ast.literal_eval(node.value)
        for node in tree.body
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in GROUPS
    }
    names = Counter(name for group in groups.values() for name in group)
    if groups.keys() != GROUPS or set(names.values()) != {1}:
        raise ValueError("操作区分の不足または重複です。")
    if set(groups["DANGER"]) != {"revoke", "withdraw_access", "withdraw_submission"} or set(
        groups["CONDITIONAL"]
    ) != {"change_publication", "commit_admin_change", "shelf_change"}:
        raise ValueError("危険操作の区分が不正です。")
    return {name: group.lower() for group, members in groups.items() for name in members}


def classified(call, names):
    fn = ast.unparse(call.func)
    if fn == "dom_button":
        return ast.literal_eval(call.args[0]), "DOM"
    if fn not in {"button", "link", *OPERATIONS}:
        return None
    attrs = {kw.arg: kw.value for kw in call.keywords}
    if any(k in attrs for k in ("role", "data_intent", "tabindex", "type")):
        raise ValueError("共通部品の役割や操作目的を上書きしています。")
    if not call.args or any(
        isinstance(v, ast.Constant) and (not isinstance(v.value, str) or not v.value.strip())
        for v in [call.args[0], *[attrs[k] for k in ("aria_label",) if k in attrs]]
    ):
        raise ValueError("操作名が空です。")
    label = call.args[0]
    handler = ast.unparse(call.args[1]) if fn == "button" else fn
    intent = names.get(handler) if fn == "button" else OPERATIONS.get(fn, "view")
    if not intent:
        raise ValueError(f"未登録の操作です。{handler}")
    if intent not in ("danger", "conditional") and (
        isinstance(label, ast.Constant)
        and isinstance(label.value, str)
        and RISK.search(label.value)
        or "style" in attrs
        and "danger" in ast.unparse(attrs["style"])
    ):
        raise ValueError("危険操作の意図と表示が一致しません。")
    return intent, handler


def inspect(trees):
    names = register(trees[FACTORY])
    special = exceptions(trees)
    signature = hashlib.sha256(repr(special).encode()).hexdigest()
    if signature != "4069e6e498df08f6ed8297b295c28b9034fdb3c4053890dd00c80b17b6b88f0c":
        raise ValueError("編集とグリッドに固有の操作の範囲が異なります。")
    rows = []
    for path, tree in sorted(trees.items()):
        if path == FACTORY:
            continue
        for node in ast.walk(tree):
            if (
                path not in SPECIAL
                and isinstance(node, (ast.alias, ast.Call, ast.Attribute))
                and (raw(node) or isinstance(node, ast.alias) and node.name == "button" and node.asname)
            ):
                raise ValueError(f"汎用ボタンの直接生成です。{path}:{node.lineno}")
            if isinstance(node, ast.Call) and (found := classified(node, names)):
                rows.append([path, node.lineno, *found])
    if missing := names.keys() - {row[-1] for row in rows}:
        raise ValueError(f"未使用の操作があります。{sorted(missing)}")
    return {"sites": sorted(rows), "editors": {p: len(items) for p, items in special.items()}}


def stylesheet(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    declarations = {
        ".entry": {"display": "flex", "flex-wrap": "wrap", "gap": "var(--gap)"},
        ".row": {"display": "flex", "gap": "var(--gap-controls)"},
        "button": {"padding": "var(--action-padding)"},
        ":focus-visible": {"outline": "3px solid var(--focus)"},
        "button.danger": {"color": "var(--error)"},
        "button.danger:focus-visible": {"outline-color": "var(--error)"},
    }
    for selectors, properties in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        targets = {s.strip() for s in selectors.split(",")}
        for item in properties.split(";"):
            key, _, value = item.partition(":")
            key, value = key.strip().lower(), value.strip()
            if key == "z-index" and not re.fullmatch(r"var\(--layer-[a-z-]+\)", value):
                raise ValueError("重ね順の直接指定です。")
            if targets != {":root"} and re.search(r"#[\da-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch)\(", value):
                raise ValueError("共通定義外の固定色です。")
            if key in {"gap", "row-gap", "column-gap"} and not re.fullmatch(
                r"var\(--(?:gap(?:-[a-z-]+)?|space)\)", value
            ):
                raise ValueError("部品の余白が未登録です。")
            for select in targets & declarations.keys():
                if key in declarations[select] and declarations[select][key] == value:
                    del declarations[select][key]
    if any(declarations.values()):
        raise ValueError("一覧・余白・フォーカスまたは危険操作の指定が不足しています。")


def report():
    stylesheet(Path("packages/frontend/public/ui.css").read_text())
    return inspect({path.relative_to(WEB).as_posix(): ast.parse(path.read_text()) for path in WEB.rglob("*.py")})
