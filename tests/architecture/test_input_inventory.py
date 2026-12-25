"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。

この検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。
"""

import ast
import json
from collections import Counter
from pathlib import Path

from packages.backend.src.api import app
from packages.tools.build_frontend import editor_contract

FRONT = Path("packages/frontend/src/web_app")
INVENTORY = Path("tests/architecture/input_inventory.json")


def names(node):
    return {child.id for child in ast.walk(node) if isinstance(child, ast.Name)}


def inputs(module, source, locations=None):
    tree = ast.parse(source)
    constants = {
        node.targets[0].id: node.value
        for node in tree.body
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
    }

    class Finder(ast.NodeVisitor):
        def __init__(self):
            self.scope = []
            self.loops = []
            self.bindings = []
            self.found = Counter()

        def visit_FunctionDef(self, node):
            self.scope.append(node.name)
            self.bindings.append({})
            self.generic_visit(node)
            self.bindings.pop()
            self.scope.pop()

        visit_AsyncFunctionDef = visit_FunctionDef

        def visit_For(self, node):
            self.loops.append(node)
            self.generic_visit(node)
            self.loops.pop()

        def visit_Assign(self, node):
            if self.bindings:
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        self.bindings[-1][target.id] = node.value
            self.generic_visit(node)

        def visit_Call(self, node):
            fn = node.func
            kind = key = None
            if isinstance(fn, ast.Name) and fn.id in {"field", "choices", "route_input"} and node.args:
                kind, key = fn.id, node.args[0]
            elif (
                isinstance(fn, ast.Name)
                and (module, fn.id)
                in {("native_inline_ui", "append"), ("native_grid_ui", "add"), ("native_data_ui", "append")}
                and len(node.args) >= 2
                and isinstance(node.args[1], ast.Constant)
                and node.args[1].value in {"input", "select", "textarea"}
            ):
                kind = "DOM-" + node.args[1].value
                fields = {item.arg: item.value for item in node.keywords}
                if "data_filter_choice" in fields:
                    kind += "[data-filter-choice]"
                    key = fields["data_filter_choice"]
                else:
                    key = fields.get("id", fields.get("aria_label", ast.Constant("id無し")))
            elif (
                isinstance(fn, ast.Name)
                and module in {"native_pivot_ui", "native_chart_ui"}
                and fn.id == "select"
                and node.args
            ):
                kind, key = ("pivot-select" if module == "native_pivot_ui" else "chart-select"), node.args[0]
            elif isinstance(fn, ast.Name) and fn.id == "DataControls" and node.args:
                kind, key = "DataControls", node.args[0]
            elif isinstance(fn, ast.Attribute):
                if (
                    module == "native_rule_ui"
                    and isinstance(fn.value, ast.Name)
                    and fn.value.id == "self"
                    and fn.attr in {"input", "select"}
                    and node.args
                ):
                    multi = next(
                        (item.value for item in node.keywords if item.arg == "multi"),
                        node.args[2] if fn.attr == "input" and len(node.args) > 2 else ast.Constant(False),
                    )
                    kind = "rule-" + fn.attr if fn.attr == "select" else "rule-input[" + ast.unparse(multi) + "]"
                    key = node.args[0]
                elif (
                    isinstance(fn.value, ast.Name)
                    and fn.value.id == "t"
                    and fn.attr in {"input", "select", "textarea"}
                ):
                    kind = fn.attr
                    fields = {item.arg: item.value for item in node.keywords}
                    key = fields.get(
                        "id", fields.get("data_graph_field", fields.get("aria_label", ast.Constant("id無し")))
                    )
                elif (
                    fn.attr == "createElement"
                    and node.args
                    and isinstance(node.args[0], ast.Constant)
                    and node.args[0].value in {"input", "select", "textarea"}
                ):
                    kind, key = "DOM", node.args[0]
                    if (
                        module == "native_import_ui"
                        and self.scope == ["columns"]
                        and node.args[0].value == "select"
                    ):
                        kind, key = "import-column-select", self.bindings[-1].get("key", ast.Constant("id無し"))
                elif (
                    fn.attr == "setAttribute"
                    and node.args
                    and isinstance(node.args[0], ast.Constant)
                    and node.args[0].value == "contenteditable"
                ):
                    kind, key = "DOM", node.args[0]
                elif isinstance(fn.value, ast.Name) and fn.value.id == "window" and fn.attr == "prompt":
                    kind, key = "prompt", node.args[0] if node.args else ast.Constant("引数無し")
            if kind is not None:
                assert key is not None
                signature = f"{module}:{'.'.join(self.scope)}:{kind}:{ast.unparse(key)}"
                # 動的IDの列挙元を含める。ループへの新規固定値追加も台帳に反映が必要。
                referenced = names(key)
                if isinstance(fn, ast.Attribute):
                    for argument in node.keywords:
                        if argument.arg == "data_graph_field":
                            referenced |= names(argument.value)
                contexts = []
                for loop in self.loops:
                    if referenced & names(loop.target):
                        iteration = loop.iter
                        if isinstance(iteration, ast.Name) and iteration.id in constants:
                            iteration = constants[iteration.id]
                        contexts.append(ast.unparse(loop.target) + " in " + ast.unparse(iteration))
                if self.bindings:
                    for name in sorted(referenced):
                        if name in self.bindings[-1]:
                            contexts.append(name + "=" + ast.unparse(self.bindings[-1][name]))
                if contexts:
                    signature += " | " + "; ".join(contexts)
                self.found[signature] += 1
                if locations is not None:
                    location = f"{module.replace('.', '/')}.py:{node.lineno}"
                    locations[location, ".".join(self.scope) or "module", node.col_offset] += 1
            self.generic_visit(node)

    finder = Finder()
    finder.visit(tree)
    return finder.found


def require_inventory(actual, declared):
    if actual != declared:
        raise ValueError(
            f"未登録入力: {sorted((actual - declared).elements())}; 余分な登録: {sorted((declared - actual).elements())}"
        )


def test_input_inventory_matches_declarations(expected_error):
    """入力宣言と台帳を双方向に照合し、実試験の根拠と未検証事項を区別する。"""
    entries = json.loads(INVENTORY.read_text())["entries"]
    actual = Counter()
    for path in FRONT.rglob("*.py"):
        actual.update(inputs(str(path.relative_to(FRONT).with_suffix("")).replace("/", "."), path.read_text()))
    declared = Counter(site for entry in entries for site in entry["sites"])
    assert all(count == 1 for count in declared.values()), "入力宣言の台帳重複"
    require_inventory(actual, declared)
    fields = editor_contract()["FORM_FIELDS"]
    contracted = {key for entry in entries for key in entry["form_fields"]}
    assert contracted == fields.keys(), f"生成契約の未登録・余剰: {contracted ^ fields.keys()}"
    paths = app.openapi()["paths"]
    for entry in entries:
        assert entry["operations"] or entry["non_form_reason"]
        for operation in entry["operations"]:
            method, path = operation.split(" ", 1)
            assert method.lower() in paths.get(path, {}), f"HTTP契約の変更・削除: {operation}"
        assert entry["contract"] and entry["inputs"] and entry["screens"]
        assert entry["form_fields"] or entry["non_form_reason"], entry["screens"]
        assert isinstance(entry["remaining"], list)
        assert entry["evidence"] or entry["remaining"], entry["screens"]
        for evidence in entry["evidence"]:
            path, observation = evidence.rsplit("#", 1)
            assert path.startswith("tests/"), evidence
            assert observation in Path(path).read_text(), f"観測根拠の変更・削除: {evidence}"

    # 負例: 宣言の追加・削除・動的候補の拡張を見逃さない。
    baseline = inputs("sample", 'def show():\n    field("example", "入力")\n')
    added = inputs("sample", 'def show():\n    field("example", "入力")\n    field("another", "追加")\n')
    with expected_error(ValueError, match="未登録入力.*another"):
        require_inventory(added, baseline)
    with expected_error(ValueError, match="余分な登録.*example"):
        require_inventory(Counter(), baseline)
    first = inputs(
        "sample", 'def show():\n    for key in ("start", "end"):\n        t.input(id="period-" + key)\n'
    )
    updated = inputs(
        "sample", 'def show():\n    for key in ("start", "end", "extra"):\n        t.input(id="period-" + key)\n'
    )
    with expected_error(ValueError, match="未登録入力.*extra"):
        require_inventory(updated, first)
    direct = inputs(
        "sample",
        'def show():\n    document.createElement("input")\n    node.setAttribute("contenteditable", "true")\n'
        '    window.prompt("追加入力")\n',
    )
    pivot = inputs(
        "native_pivot_ui",
        'def controls():\n    for i in range(3):\n        select(f"value-{i}", "項目")\n',
    )
    expanded_pivot = inputs(
        "native_pivot_ui",
        'def controls():\n    for i in range(4):\n        select(f"value-{i}", "項目")\n',
    )
    assert sum(pivot.values()) == 1
    with expected_error(ValueError, match="未登録入力.*range"):
        require_inventory(expanded_pivot, pivot)
    chart = inputs(
        "native_chart_ui",
        'def controls():\n    for i in range(6):\n        select(f"series-{i}", "系列")\n        field(f"name-{i}", "系列名")\n',
    )
    changed_chart = inputs(
        "native_chart_ui",
        'def controls():\n    for i in range(7):\n        select(f"series-{i}", "系列")\n        field(f"name-{i}", "系列名")\n',
    )
    assert sum(chart.values()) == 2
    with expected_error(ValueError, match="未登録入力.*range"):
        require_inventory(changed_chart, chart)
    rule = inputs("native_rule_ui", 'def controls(self):\n    self.input("choices", "候補", True)\n')
    changed_rule = inputs("native_rule_ui", 'def controls(self):\n    self.input("choices", "候補")\n')
    assert sum(rule.values()) == 1
    with expected_error(ValueError, match="未登録入力.*choices"):
        require_inventory(changed_rule, rule)
    imported = inputs(
        "native_import_ui",
        "def columns(self):\n    for i, name in enumerate(rows[0]):\n"
        '        key = f"native-import-column-{i + 1}"\n        document.createElement("select")\n',
    )
    changed_import = inputs(
        "native_import_ui",
        "def columns(self):\n    for i, name in enumerate(rows[0]):\n"
        '        key = f"another-column-{i + 1}"\n        document.createElement("select")\n',
    )
    assert sum(imported.values()) == 1
    with expected_error(ValueError, match="未登録入力.*column"):
        require_inventory(changed_import, imported)
    assert sum(direct.values()) == 3
    with expected_error(ValueError, match="未登録入力.*contenteditable"):
        require_inventory(direct, Counter())
