"""実際の配布元から汎用ボタンと操作の区分を照合する。"""

import ast
import hashlib
import re
from collections import Counter
from pathlib import Path

WEB = Path("packages/frontend/src/web_app")
FACTORY = "components/controls.py"
OPERATIONS = {"view_button": "view", "edit_button": "execute", "remove_button": "danger"}
ORIGINS = {"button": "components.ui", "link": "components.ui"} | dict.fromkeys(
    (*OPERATIONS, "dom_button"), "components.controls"
)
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
        and any(
            isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value.lower() == "button"
            for arg in node.args
            for n in ast.walk(arg)
        )
    )


def unregistered(node, imported, calls):
    if isinstance(node, ast.ImportFrom):
        return any(
            item.name in ORIGINS
            and (item.asname is not None or node.module != ORIGINS[item.name])
            or item.asname is not None
            and item.asname in ORIGINS
            for item in node.names
        )
    if isinstance(node, ast.Attribute):
        return node.attr in ORIGINS and node.attr != "link"
    if isinstance(node, ast.Name):
        return node.id in imported and node not in calls
    return isinstance(node, ast.Call) and raw(node)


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
        if (
            not call.args
            or not isinstance(call.args[0], ast.Constant)
            or call.args[0].value not in ("view", "danger")
        ):
            raise ValueError("動的な操作の目的が未登録です。")
        return call.args[0].value, "DOM"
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
    if fn == "button" and len(call.args) < 2:
        raise ValueError("操作の処理が未登録です。")
    handler = ast.unparse(call.args[1]) if fn == "button" else fn
    intent = names.get(handler) if fn == "button" else OPERATIONS.get(fn, "view")
    if not intent:
        raise ValueError(f"未登録の操作です。{handler}")
    if intent not in ("danger", "conditional") and (
        isinstance(label, ast.Constant)
        and isinstance(label.value, str)
        and RISK.search(label.value)
        or any("danger" in ast.unparse(attrs[key]) for key in ("style", "classes") if key in attrs)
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
        imported = {
            item.name
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom)
            for item in node.names
            if item.name in ORIGINS
        }
        calls = {node.func for node in ast.walk(tree) if isinstance(node, ast.Call)}
        for node in ast.walk(tree):
            if (
                path not in SPECIAL
                and isinstance(node, (ast.ImportFrom, ast.Attribute, ast.Name, ast.Call))
                and unregistered(node, imported, calls)
            ):
                raise ValueError(f"汎用ボタンの直接生成です。{path}:{node.lineno}")
            if isinstance(node, ast.Call) and (found := classified(node, names)):
                rows.append([path, node.lineno, *found])
    if missing := names.keys() - {row[-1] for row in rows}:
        raise ValueError(f"未使用の操作があります。{sorted(missing)}")
    return {"sites": sorted(rows), "editors": {p: len(items) for p, items in special.items()}}


def check_paint(key, value, shared):
    if re.search(r"#[\da-f]{3,8}\b|\b(?:rgba?|hsla?|hwb|(?:ok)?l(?:ab|ch)|color)\(", value, re.I):
        raise ValueError("共通定義外の固定色です。")
    if not re.fullmatch(
        r"(?:[\w-]+-)?color|background(?:-image)?|fill|stroke|(?:box|text)-shadow|outline"
        r"|border(?:-(?:top|bottom|left|right|inline|block|start|end))*",
        key,
    ):
        return
    if set(re.findall(r"var\(\s*(--[\w-]+)", value)) - shared:
        raise ValueError("共通定義外の色変数です。")
    stripped = re.sub(
        r"var\(\s*--[\w-]+\s*\)|-?(?:\d*\.)?\d+(?:px|rem|em|deg)?|(?:linear|radial)-gradient\(",
        " ",
        value,
    )
    if set(re.findall("[a-z]+", stripped.lower())) - {
        "inherit",
        "currentcolor",
        "none",
        "solid",
        "dashed",
        "dotted",
        "double",
        "inset",
        "outset",
        "auto",
        "to",
        "top",
        "right",
        "bottom",
        "left",
    }:
        raise ValueError("共通定義外の固定色です。")


def stylesheet(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    defined = set(re.findall(r"(--[\w-]+)\s*:", css))
    if missing := set(re.findall(r"var\(\s*(--[\w-]+)", css)) - defined:
        raise ValueError(f"未定義のCSS変数です。{sorted(missing)}")
    shared = {
        name for block in re.findall(r":root\s*\{([^{}]+)\}", css) for name in re.findall(r"(--[\w-]+)\s*:", block)
    }
    declarations = {
        ".entry": {"display": "flex", "flex-wrap": "wrap", "gap": "var(--gap)"},
        ".row": {"display": "flex", "gap": "var(--gap-controls)"},
        "button": {"padding": "var(--action-padding)"},
        ":focus-visible": {"outline": "3px solid var(--focus)"},
        "button.danger": {"color": "var(--error)"},
        "button.danger:focus-visible": {"outline-color": "var(--error)"},
    }
    remaining = {(target, key) for target, values in declarations.items() for key in values}
    for selectors, properties in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        targets = {s.strip() for s in selectors.split(",")}
        for item in properties.split(";"):
            key, _, value = item.partition(":")
            key, value = key.strip().lower(), value.strip()
            if targets != {":root"} and (key in shared or key.startswith(("--gap", "--layer-"))):
                raise ValueError("共通のCSS変数を個別に定義または上書きしています。")
            if key == "z-index" and not re.fullmatch(r"var\(--layer-[a-z-]+\)", value):
                raise ValueError("重ね順の直接指定です。")
            if targets != {":root"} or not key.startswith("--"):
                check_paint(key, value, shared)
            if key in {"gap", "row-gap", "column-gap"} and not re.fullmatch(
                r"var\(--(?:gap(?:-[a-z-]+)?|space)\)", value
            ):
                raise ValueError("部品の余白が未登録です。")
            for select in targets & declarations.keys():
                if key in declarations[select]:
                    if declarations[select][key] == value:
                        remaining.discard((select, key))
                    elif key != "gap":
                        raise ValueError(f"共通部品の指定が不足しています。{select} {key}")
    if remaining:
        raise ValueError("一覧・余白・フォーカスまたは危険操作の指定が不足しています。")


def report():
    stylesheet(Path("packages/frontend/public/ui.css").read_text())
    return inspect({path.relative_to(WEB).as_posix(): ast.parse(path.read_text()) for path in WEB.rglob("*.py")})
