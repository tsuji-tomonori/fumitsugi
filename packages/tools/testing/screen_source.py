"""画面の登録・条件・部品・通信のコード上の出典を列挙する。"""

import ast
from pathlib import Path

from packages.frontend.src.web_app.navigation import PATHS

ROOT = Path("packages/frontend/src/web_app")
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
}


def expression(node):
    if node is None:
        return "—"
    value = " ".join(ast.unparse(node).splitlines()).replace("|", "&#124;").replace("`", "&#96;")
    return value if len(value) <= 200 else value[:200] + "…"


def registration(root):
    tree = ast.parse((root / "navigation.py").read_text())
    function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "menu")
    assignment = next(
        n
        for n in function.body
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "allowed" for t in n.targets)
    )
    if not isinstance(assignment.value, ast.Dict):
        raise ValueError("画面の表示条件が抽出できません。")
    guards = {
        ast.literal_eval(key): expression(value)
        for key, value in zip(assignment.value.keys, assignment.value.values, strict=True)
    }
    if not guards.keys() <= PATHS.keys():
        raise ValueError("未登録の画面の表示条件があります。")
    return [(page, slug, guards.get(page, "共通入口")) for page, slug in PATHS.items()]


class Calls(ast.NodeVisitor):
    def __init__(self, path):
        self.path = path
        self.stack = []
        self.controls = []
        self.requests = []
        self.raw_requests = []
        self.state = []
        self.parents = []
        self.guards = []

    def generic_visit(self, node):
        self.parents.append(node)
        super().generic_visit(node)
        self.parents.pop()

    def visit_FunctionDef(self, node):
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_If(self, node):
        self.visit(node.test)
        self.guards.append(expression(node.test))
        for statement in node.body:
            self.visit(statement)
        self.guards.pop()
        self.guards.append("not (" + expression(node.test) + ")")
        for statement in node.orelse:
            self.visit(statement)
        self.guards.pop()

    def result_target(self):
        for parent in reversed(self.parents):
            if isinstance(parent, ast.Assign):
                return ", ".join(map(expression, parent.targets))
            if isinstance(parent, (ast.AnnAssign, ast.NamedExpr)):
                return expression(parent.target)
            if isinstance(parent, ast.Return):
                return "return"
            if isinstance(parent, ast.keyword):
                return parent.arg or "**kwargs"
        return "式／戻り値不使用"

    def visit_Subscript(self, node):
        if isinstance(node.value, ast.Name) and node.value.id == "state":
            action = "更新" if isinstance(node.ctx, ast.Store) else "読込"
            self.state.append(
                (
                    f"{self.path}:{node.lineno}",
                    ".".join(self.stack) or "module",
                    action,
                    expression(node.slice),
                    " and ".join(self.guards) or "—",
                )
            )
        self.generic_visit(node)

    def visit_Call(self, node):
        name = ast.unparse(node.func)
        column = f"{self.path}:{node.lineno}"
        owner = ".".join(self.stack) or "module"
        guard = " and ".join(self.guards) or "—"
        keywords = {word.arg: word.value for word in node.keywords}
        if name == "request":
            route_node = node.args[0] if node.args else keywords.get("path")
            method_node = node.args[1] if len(node.args) > 1 else keywords.get("method") or ast.Constant("GET")
            data = expression(node.args[2] if len(node.args) > 2 else keywords.get("data"))
            target = self.result_target()
            self.requests.append(
                (column, owner, expression(method_node), expression(route_node), data, target, guard)
            )
            # 照合にはMarkdown用の置換・省略をしていない完全な式を使う。
            self.raw_requests.append(
                (column, owner, ast.unparse(method_node), ast.unparse(route_node), data, target, guard)
            )
        if name in ("state.get", "state.setdefault", "state.update", "state.pop"):
            items = (
                [expression(node.args[0])]
                if node.args and name != "state.update"
                else [k for k in keywords if k] or [expression(arg) for arg in node.args]
            )
            self.state.extend((column, owner, name, item, guard) for item in items)
        if (
            name in ("add", "append")
            and len(node.args) >= 2
            and isinstance(node.args[1], ast.Constant)
            and node.args[1].value
            in ("button", "input", "select", "textarea", "a", "td", "th", "dialog", "p", "img", "table")
        ):
            label = expression(node.args[2]) if len(node.args) > 2 else "—"
            attributes = "、".join(
                f"{key}={expression(value)}"
                for key, value in sorted(keywords.items(), key=lambda item: item[0] or "")
            )
            self.controls.append(
                (column, owner, name + "(" + node.args[1].value + ")", label, attributes or "—", guard)
            )
        if name in CONTROLS:
            label = expression(node.args[0] if node.args else keywords.get("id"))
            events = {
                k: expression(v)
                for k, v in keywords.items()
                if k and (k.startswith("on_") or k in {"id", "type", "required", "disabled", "checked", "value"})
            }
            if name in {"button", "link", "field", "choices", "route_input"}:
                events["arguments"] = ", ".join(map(expression, node.args[1:3]))
            events = "、".join(k + "=" + v for k, v in sorted(events.items()))
            self.controls.append((column, owner, name, label, events or "—", guard))
        self.generic_visit(node)


def source_rows(root=ROOT):
    pages = registration(root)
    controls, requests, states = [], [], []
    for path in sorted(root.rglob("*.py")):
        calls = Calls(path.relative_to(root).as_posix())
        calls.visit(ast.parse(path.read_text()))
        controls.extend(calls.controls)
        requests.extend(calls.requests)
        states.extend(calls.state)
    if not controls or not requests:
        raise ValueError("画面部品か通信のコード在庫が空です。")
    rows = [
        "",
        "## コード上の出典（静的な在庫）",
        "",
        "画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。",
        "下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全分岐の実行確認ではない。動的な式を固定値と扱わない。",
        "長い式は先頭200文字を表示し、完全な式は記載したファイル・行を参照する。",
        "",
        "| 画面 | URLの登録名 | 表示条件 |",
        "| --- | --- | --- |",
    ]
    rows.extend("|" + "|".join(page) + "|" for page in pages)
    rows.extend(
        [
            "",
            "### 部品・入力・イベント",
            "",
            "| ソース | 関数 | 部品 | 入力・表示 | 引数・イベント | 分岐 |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    )
    rows.extend("|" + "|".join(row) + "|" for row in controls)
    rows.extend(
        [
            "",
            "### API呼出し式と応答の使用先",
            "",
            "APIの入出力型は [入出力スキーマ](schemas.md)、権限と実測保存先は上の表で確認する。",
            "| ソース | 関数 | メソッド | パス式 | 入力式 | 応答の代入・返却 | 分岐 |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    rows.extend("|" + "|".join(row) + "|" for row in requests)
    rows.extend(
        [
            "",
            "### 画面状態の読込・更新のソース",
            "",
            "stateへのアクセス式と条件をコードから列挙する。式が動的な場合はそのまま表示し、固定の状態値や読み出した情報を推定しない。",
            "",
            "|ソース|操作関数|操作|状態キー／式|分岐|",
            "|---|---|---|---|---|",
        ]
    )
    rows.extend("|" + "|".join(row) + "|" for row in states)
    return rows
