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

    verify_graph_stage_input_contract(expected_error)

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


def verify_graph_stage_input_contract(expected_error):
    import re
    from copy import deepcopy

    from packages.backend.src.schemas import ApprovalStage, RouteSettings

    fields = editor_contract()["FORM_FIELDS"]
    schema = ApprovalStage.model_json_schema()
    names = ("id", "assignee", "after", "when_any", "unless_any")
    for name in names:
        definition = fields["graph-" + name]
        prop = schema["properties"][name]
        assert definition["model"] == ApprovalStage.__name__ and definition["attribute"] == name
        assert definition["required"] == (name in schema["required"])
        assert definition["pattern"] == prop.get("pattern")
        assert definition["maximum"] == prop.get("maxLength")
        assert definition["maximum_items"] == prop.get("maxItems")
        assert definition["maximum_item_length"] == prop.get("items", {}).get("maxLength")
        assert definition["default"] == prop.get("default")
    routes = RouteSettings.model_json_schema()["properties"]
    assert (
        fields["step-order"]["maximum_items"] == routes["steps"]["maxItems"] == routes["access_steps"]["maxItems"]
    )

    # ブラウザーが使う正本の関数をCPythonで実行し、UIの必須性とエラー位置を照合する。
    source = FRONT / "components/approval_ui.py"
    declarations = {
        "GraphInputError",
        "graph_spec",
        "graph_attrs",
        "layers",
        "explain",
    }
    tree = ast.parse(source.read_text())
    selected = [node for node in tree.body if getattr(node, "name", None) in declarations]
    scope = {"re": re, "FORM_FIELDS": fields}
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(source), "exec"), scope)
    for name in names:
        attrs = scope["graph_attrs"](name)
        assert attrs["required"] == (name in schema["required"])
        assert attrs["aria_required"] == ("true" if name in schema["required"] else "false")
        assert attrs.get("data_max_characters") == schema["properties"][name].get("maxLength")
    role = {"admin": "管理者"}
    groups = {f"g{i}" for i in range(33)}
    first = ApprovalStage(id="s1", assignee="admin").model_dump()
    second = ApprovalStage(id="s2", assignee="person/reader", after=["s1"]).model_dump()
    stages = [first, second]
    assert scope["explain"](stages, role, groups) == [[first], [second]]
    for index, field, value in (
        (1, "id", ""),
        (1, "id", "a" * 25),
        (1, "id", "s1"),
        (1, "assignee", ""),
        (1, "assignee", "unknown"),
        (1, "assignee", "person/" + "字" * 194),
        (1, "after", ["s1", "s1"]),
        (1, "after", ["unregistered"]),
        (0, "after", ["s2"]),
        (1, "when_any", ["unknown"]),
        (1, "unless_any", ["unknown"]),
        (1, "when_any", sorted(groups)),
        (1, "unless_any", sorted(groups)),
    ):
        invalid = deepcopy(stages)
        invalid[index][field] = value
        with expected_error(scope["GraphInputError"]) as error:
            scope["explain"](invalid, role, groups)
        assert (error.value.index, error.value.field) == (index, field)
    invalid = deepcopy(stages)
    invalid[1].update(when_any=["g1"], unless_any=["g1"])
    with expected_error(scope["GraphInputError"]) as error:
        scope["explain"](invalid, role, groups)
    assert (error.value.index, error.value.field) == (1, "unless_any")
    too_many = [first | {"id": f"s{i}"} for i in range(33)]
    with expected_error(scope["GraphInputError"]) as error:
        scope["explain"](too_many, role, groups)
    assert (error.value.index, error.value.field) == (32, "id")
    assert stages == [first, second]


def test_native_optional_tool_required_fields(expected_error):
    """表・グラフ・ファイル取込だけで使う必須項目は本文の保存契約を変えず、誤入力を保持し該当欄へ戻す。"""
    from contextlib import nullcontext

    from packages.backend.src.spreadsheet import ChartSeries, ChartView, Table

    modules = {
        name: ast.parse((FRONT / (name + ".py")).read_text())
        for name in ("native_state", "native_table_ui", "native_chart_ui", "native_import_ui")
    }
    helper = [
        node
        for node in modules["native_state"].body
        if isinstance(node, ast.FunctionDef) and node.name in ("required_label", "input_error", "action_text")
    ]
    assert len(helper) == 3
    labels = []

    class Tags:
        def label(self, **attrs):
            labels.append(("label", attrs))
            return nullcontext()

        def span(self, text, **attrs):
            labels.append(("span", text, attrs))

    namespace = {"t": Tags()}
    exec(compile(ast.Module(body=helper, type_ignores=[]), "native_state.py", "exec"), namespace)
    namespace["required_label"]("name", "名前")
    assert labels == [
        ("label", {"for_": "name"}),
        ("span", "* ", {"classes": "required", "title": "必須", "aria_hidden": "true"}),
        ("span", "名前", {}),
    ]

    class Field:
        def __init__(self, value):
            self.value, self.attrs, self.focused = value, {}, False

        def setAttribute(self, key, value):
            self.attrs[key] = value

        def removeAttribute(self, key):
            self.attrs.pop(key, None)

        def focus(self):
            self.focused = True

    for model, field, caption, maximum in (
        (Table, "name", "表名", 200),
        (ChartView, "title", "タイトル", 200),
        (ChartView, "alt", "代替説明", 500),
        (ChartSeries, "name", "系列名", 200),
    ):
        schema = model.model_json_schema()
        assert field in schema["required"] and schema["properties"][field]["maxLength"] == maximum
        for value in ("", "　", "😀" * (maximum + 1)):
            control = Field(value)
            with expected_error(ValueError, match=caption):
                namespace["action_text"](control, caption, maximum)
            assert control.value == value and control.focused and control.attrs == {"aria-invalid": "true"}
            control.value = "😀" * maximum
            assert namespace["action_text"](control, caption, maximum) == control.value and not control.attrs
    trimmed = Field("  合成表  ")
    assert namespace["action_text"](trimmed, "表名", 200, trim=True) == "合成表" and trimmed.value == "  合成表  "
    untrimmed = Field("😀" * 200 + " ")
    with expected_error(ValueError, match="200文字以内"):
        namespace["action_text"](untrimmed, "表名", 200)
    assert namespace["action_text"](untrimmed, "表名", 200, trim=True) == "😀" * 200
    missing = Field("")
    with expected_error(ValueError, match="ファイル"):
        namespace["input_error"](missing, "ファイルを選択してください。")
    assert missing.attrs == {"aria-invalid": "true"} and missing.focused

    for name, keys in (
        ("native_table_ui", ("native-name",)),
        ("native_import_ui", ("native-import-file", "native-import-name")),
    ):
        calls = [node for node in ast.walk(modules[name]) if isinstance(node, ast.Call)]
        for key in keys:
            labels = [
                node
                for node in calls
                if isinstance(node.func, ast.Name)
                and node.func.id == "required_label"
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == key
            ]
            controls = [
                {arg.arg: ast.unparse(arg.value) for arg in node.keywords}
                for node in calls
                if isinstance(node.func, ast.Attribute)
                and node.func.attr == "input"
                and any(arg.arg == "id" and ast.unparse(arg.value) == repr(key) for arg in node.keywords)
            ]
            assert len(labels) == len(controls) == 1 and controls[0]["aria_required"] == "'true'"
            assert "required" not in controls[0], "未操作の追加ツールで本文保存を妨げない"
    chart = [node for node in ast.walk(modules["native_chart_ui"]) if isinstance(node, ast.Call)]
    for key, maximum in (("title", 200), ("alt", 500)):
        (item,) = [
            node
            for node in chart
            if isinstance(node.func, ast.Name)
            and node.func.id == "field"
            and isinstance(node.args[0], ast.Constant)
            and node.args[0].value == key
        ]
        assert any(arg.arg == "required" and ast.unparse(arg.value) == "True" for arg in item.keywords)
        assert str(maximum) in ast.unparse(item)
    for name, marker in (
        ("native_grid189.cjs", "[native-name-action-required]"),
        ("native_chart198.cjs", "[chart-action-no-write]"),
        ("native_import203.cjs", "[import-action-no-write]"),
    ):
        script = Path("tests/e2e") / name
        assert script.read_text().count(marker) == 1


def test_native_conditional_action_inputs(expected_error):
    """表計算の条件付き入力と関数候補は操作に必要な項目を明示し、正本が拒む値を保持して該当項目へ戻す。"""
    from types import SimpleNamespace

    from packages.backend.src.spreadsheet import PivotView, ValidationRule
    from packages.model.src import spreadsheet_import, spreadsheet_rules
    from packages.model.src.spreadsheet_functions import FUNCTIONS

    flow = Path("tests/e2e/native_functions195.cjs").read_text()
    examples = json.loads(
        next(
            line.strip().removeprefix("const examples=").removesuffix(";")
            for line in flow.splitlines()
            if line.strip().startswith("const examples=")
        )
    )
    assert examples == {name: "=" + spec[3] for name, spec in FUNCTIONS.items()}
    for marker in (
        "function-choice-required",
        "function-choice-invalid",
        "function-choice-focus",
        "function-catalog-example",
    ):
        assert flow.count(f"[{marker}]") == 1

    class Node:
        def __init__(self, value=""):
            self.value, self.attrs, self.focused, self.hidden = value, {}, False, False

        def setAttribute(self, key, value):
            self.attrs[key] = value

        def removeAttribute(self, key):
            self.attrs.pop(key, None)

        def focus(self):
            self.focused = True

    def methods(module, name=None):
        tree = ast.parse((FRONT / (module + ".py")).read_text())
        scope = (
            tree.body
            if name is None
            else next(n.body for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name)
        )
        return {node.name: node for node in scope if isinstance(node, ast.FunctionDef)}

    def execute(nodes, namespace):
        exec(compile(ast.Module(body=list(nodes), type_ignores=[]), "native-action-input.py", "exec"), namespace)

    state = methods("native_state")
    namespace = {}
    execute([state[key] for key in ("input_error", "checked_input")], namespace)
    checked = namespace["checked_input"]
    for raw, accepted in (("", False), ("B2:A1", False), ("A1:C2", True)):
        node = Node(raw)
        if not accepted:
            with expected_error(ValueError):
                checked(node, lambda: spreadsheet_import.rect(node.value))
            assert node.attrs == {"aria-invalid": "true"} and node.focused and node.value == raw
            node.value = "A1:C2"
        assert checked(node, lambda: spreadsheet_import.rect(node.value)) == (0, 1, 0, 2)
        assert not node.attrs
    optional = Node("")
    assert checked(optional, lambda: None) is None and not optional.attrs and not optional.focused

    schema = ValidationRule.model_json_schema()
    assert all(name in schema["properties"] for name in ("choices", "minimum", "maximum", "formula"))
    pivot = PivotView.model_json_schema()
    assert "destination" in pivot["required"] and pivot["properties"]["values"]["minItems"] == 1
    for config, key in (
        ({"kind": "formula", "formula": ""}, "formula"),
        ({"kind": "list", "choices": []}, "choices"),
        (
            {
                "kind": "number",
                "minimum": {"kind": "number", "value": 2},
                "maximum": {"kind": "number", "value": 1},
            },
            "maximum",
        ),
    ):
        node = Node(config[key])
        with expected_error(ValueError):
            checked(node, lambda: spreadsheet_rules.valid_config(config, "validation_rules"))
        assert node.value == config[key] and node.focused and node.attrs["aria-invalid"] == "true"

    fields = ("choices", "minimum", "maximum", "validation-formula", "value", "format-formula")
    controls = {
        key: Node()
        for key in (
            *fields,
            "validation-kind",
            "format-kind",
            "choice-fields",
            "bound-fields",
            "validation-formula-field",
            "compare-fields",
            "format-formula-field",
            "foreground",
            "background",
            "format-style",
        )
    }
    rules = {"element": controls.__getitem__, "text": lambda key: controls[key].value}
    execute([methods("native_rule_ui", "RuleControls")["visibility"]], rules)
    for group, kind, required in (
        ("validation_rules", "list", {"choices"}),
        ("validation_rules", "integer", {"minimum", "maximum"}),
        ("validation_rules", "number", {"minimum", "maximum"}),
        ("validation_rules", "date", {"minimum", "maximum"}),
        ("validation_rules", "length", {"minimum", "maximum"}),
        ("validation_rules", "formula", {"validation-formula"}),
        ("format_rules", "value", {"value"}),
        ("format_rules", "formula", {"format-formula"}),
        ("format_rules", "blank", set()),
        ("format_rules", "duplicate", set()),
        ("protections", "list", set()),
    ):
        controls["validation-kind"].value = controls["format-kind"].value = kind
        for field in fields:
            controls[field].attrs = {"aria-invalid": "true"}
            controls[field].value = "未確定"
        for color in ("foreground", "background", "format-style"):
            controls[color].attrs = {"aria-invalid": "true"}
        rules["visibility"](SimpleNamespace(group=lambda: group))
        assert all(
            controls[color].attrs.get("aria-invalid") == ("true" if group == "format_rules" else None)
            for color in ("foreground", "background", "format-style")
        )
        assert {field for field in fields if controls[field].attrs.get("aria-required") == "true"} == required
        assert {field for field in fields if controls[field].attrs.get("aria-invalid") == "true"} == required
        assert all(controls[field].value == "未確定" for field in fields)

    for module, class_name, data, scenarios in (
        (
            "native_chart_ui",
            "ChartControls",
            {"source": Node(), "range": Node("未確定")},
            [("range", True), ("pivot:sample", False)],
        ),
        (
            "native_pivot_ui",
            "PivotControls",
            {"source-sheet": Node(), "named": Node(), "source-range": Node("未確定")},
            [("other", True), ("sheet", False)],
        ),
    ):
        scope = {}
        execute([methods(module, class_name)["source_visibility"]], scope)
        target = data["range"] if "range" in data else data["source-range"]
        selection = data["source"] if "source" in data else data["source-sheet"]
        for value, required in scenarios:
            target.attrs = {"aria-invalid": "true"}
            selection.value = value
            scope["source_visibility"](
                SimpleNamespace(node=data.__getitem__, grid=lambda: SimpleNamespace(sheet={"id": "sheet"}))
            )
            assert (target.attrs.get("aria-required") == "true") is required
            assert (target.attrs.get("aria-invalid") == "true") is required
            assert target.value == "未確定"
    # 実UIの集計元確定と無効化を使い、変更後に同じ値へ戻しても旧定義を再利用しない。
    from packages.model.src import (
        spreadsheet_formula,
        spreadsheet_layout,
        spreadsheet_pivot,
    )

    class SourceNode(Node):
        textContent = ""
        cleared = 0

        def replaceChildren(self):
            self.cleared += 1

    pivot_scope = {
        **namespace,
        "engine": spreadsheet_formula,
        "layout_engine": spreadsheet_layout,
        "pivot_engine": spreadsheet_pivot,
    }
    pivot_tree = ast.parse((FRONT / "native_pivot_ui.py").read_text())
    pivot_class = next(
        node for node in pivot_tree.body if isinstance(node, ast.ClassDef) and node.name == "PivotControls"
    )
    execute([pivot_class], pivot_scope)
    row_ids = [{"id": name} for name in ("r1", "r2", "r3")]
    col_ids = [{"id": name} for name in ("c1", "c2")]
    area = {"first_row": "r1", "last_row": "r2", "first_column": "c1", "last_column": "c2"}
    sheet = {"id": "sheet", "rows": row_ids, "columns": col_ids, "data_tables": [{"id": "details", "range": area}]}
    other = {"id": "other", "rows": row_ids, "columns": col_ids, "data_tables": []}
    grid = SimpleNamespace(sheet=sheet, table={"id": "table", "sheets": [sheet, other]}, bounds=(0, 1, 0, 1))
    fields = {
        "source-sheet": SourceNode("sheet"),
        "named": SourceNode("details"),
        "source-range": SourceNode("A1:B2"),
        "source-label": SourceNode(),
        "preview": SourceNode(),
    }
    control = pivot_scope["PivotControls"](lambda: grid, lambda: None, lambda: None)
    control.node = fields.__getitem__
    control.populate_columns = lambda _, candidate: spreadsheet_pivot.source_bounds(
        grid.sheet, candidate, grid.table
    )

    def refuse_source(field):
        for action in (control.preview, control.save):
            with expected_error(ValueError, match="集計元を指定"):
                action()
            assert fields[field].focused and fields[field].attrs["aria-invalid"] == "true"
        assert control.source is None and control.confirmed_source is None and control.confirmed_context is None

    control.source_selected()
    assert control.source == {"table": "details", "source": None}
    for value in ("", "details"):
        fields["named"].value = value
        control.source_changed("named", control.source_visibility)(None)
    assert control.source is None and control.confirmed_source is None
    refuse_source("named")
    control.source_selected()
    assert control.source == {"table": "details", "source": None} and not fields["named"].attrs
    # イベントを経ない選択差分も実行直前に拒否する。
    fields["source-sheet"].value = "other"
    refuse_source("source-sheet")
    fields["named"].value = ""
    control.source_selected()
    assert control.source["source_sheet"] == "other"
    assert control.source["source"] == area
    cleared = fields["preview"].cleared
    for value in ("Z99:Z100", "A1:B2"):
        fields["source-range"].value = value
        control.source_changed("source-range")(None)
    assert fields["preview"].cleared == cleared + 2
    refuse_source("source-range")
    fields["source-range"].value = "Z99:Z100"
    with expected_error(ValueError, match="集計元シートの範囲"):
        control.source_selected()
    refuse_source("source-range")
    fields["source-range"].value = "A1:B3"
    control.source_selected()
    assert control.source["source"] == area | {"last_row": "r3"}
    assert not fields["source-range"].attrs
    grid.bounds = (1, 2, 0, 1)
    control.require_source()
    assert control.source["source_sheet"] == "other"
    grid.sheet = other
    refuse_source("source-sheet")

    for name, marker in (
        ("native_rules201.cjs", "[rule-conditional-focus]"),
        ("native_pivot197.cjs", "[pivot-source-reselect-no-write]"),
        ("native_pivot197.cjs", "[pivot-destination-focus]"),
        ("native_sheets202.cjs", "[pivot-foreign-source-reselect-no-write]"),
        ("native_sheets202.cjs", "[pivot-foreign-range-focus]"),
        ("native_chart198.cjs", "[chart-source-range-focus]"),
        ("native_import203.cjs", "[import-range-focus]"),
        ("native_import203.cjs", "[import-csv-encoding-focus]"),
        ("native_import203.cjs", "[import-csv-type-invalidate]"),
        ("native_import203.cjs", "[import-csv-no-old-consent]"),
        ("native_export204.cjs", "[export-range-focus]"),
    ):
        assert (Path("tests/e2e") / name).read_text().count(marker) == 1


def test_native_grid_action_and_loss_inputs(expected_error):
    """数式・検索・連続入力・別シート参照と損失同意は、実行時だけ必須にし、訂正する欄と入力原本を保持する。"""
    from types import SimpleNamespace
    from uuid import uuid4

    from packages.model.src import spreadsheet_formula as engine
    from packages.model.src.spreadsheet_import import accepted

    class Node:
        def __init__(self, value=""):
            self.value, self.attrs, self.focused, self.hidden, self.checked = value, {}, False, False, False

        def setAttribute(self, key, value):
            self.attrs[key] = value

        def removeAttribute(self, key):
            self.attrs.pop(key, None)

        def focus(self):
            self.focused = True

    def execute(module, class_name, selected, namespace):
        root = ast.parse((FRONT / (module + ".py")).read_text())
        body = (
            root.body
            if class_name is None
            else next(n.body for n in root.body if isinstance(n, ast.ClassDef) and n.name == class_name)
        )
        methods = [n for n in body if isinstance(n, ast.FunctionDef) and n.name in selected]
        assert {n.name for n in methods} == set(selected)
        exec(compile(ast.Module(body=methods, type_ignores=[]), "native-grid-action-input.py", "exec"), namespace)

    nodes = {
        name: Node()
        for name in (
            "grid-formula-text",
            "grid-fill-count",
            "grid-fill-direction",
            "grid-fill-series",
            "grid-search-query",
            "grid-search-mode",
            "grid-search-whole",
            "grid-search-results",
            "grid-cross-address",
            "grid-cross-named",
            "grid-cross-address-required",
        )
    }
    scope = {"node": nodes.__getitem__, "engine": engine, "LIMITS": {"row": 1000}}
    execute("native_state", None, {"input_error", "checked_input", "action_text"}, scope)
    execute(
        "native_grid_ui",
        "Editor",
        {
            "commit_formula",
            "cancel_formula",
            "fill_count",
            "fill_batch",
            "search_batch",
            "cross_address_required",
            "cross_address",
        },
        scope,
    )
    effects = []

    def idle():
        return None

    grid = SimpleNamespace(
        anchor=(0, 0),
        active=(0, 0),
        bounds=(0, 0, 0, 0),
        sheet={"name": "明細", "rows": [1, 2, 3], "columns": [1, 2]},
        table={"id": "synthetic"},
        sheet_index=0,
        select=lambda *args: effects.append(("select", args)),
        write=lambda value, *, kind: effects.append(("write", value, kind)),
        fill_range=lambda *args: effects.append(("fill", args)),
        find_range=lambda *args: effects.append(("find", args)) or [],
    )
    editor = SimpleNamespace(
        grid=grid,
        formula_target=(0, 0),
        formula_dirty=True,
        ensure_settled=idle,
        ensure_formula_idle=idle,
        render=idle,
        update_formula=idle,
        message=lambda _: None,
    )
    nodes["grid-search-results"].replaceChildren = idle
    for name in ("fill_count", "cross_address"):
        setattr(editor, name, lambda *args, name=name: scope[name](editor, *args))
    bar = nodes["grid-formula-text"]
    for bad in ("", "  =1", "=" + "1" * engine.MAX_FORMULA):
        bar.value = bad
        with expected_error(ValueError):
            scope["commit_formula"](editor, None)
        assert bar.value == bad and bar.attrs == {"aria-invalid": "true"} and bar.focused
        assert not effects and editor.formula_dirty
    bar.value = "=1+2"
    scope["commit_formula"](editor, None)
    assert effects == [("select", (0, 0)), ("write", "=1+2", "formula")]
    assert not bar.attrs and not editor.formula_dirty
    effects.clear()
    bar.value = ""
    editor.formula_dirty = True
    with expected_error(ValueError):
        scope["commit_formula"](editor, None)
    scope["cancel_formula"](editor, None)
    assert not editor.formula_dirty and not bar.attrs and not effects

    count = nodes["grid-fill-count"]
    nodes["grid-fill-direction"].value = "right"
    for raw in ("", "0", "1.5", "1001", "2"):
        count.value = raw
        with expected_error(ValueError):
            scope["fill_batch"](editor, None)
        assert count.value == raw and count.focused and count.attrs == {"aria-invalid": "true"}
        assert not effects
    count.value = "1"
    scope["fill_batch"](editor, None)
    assert effects == [("fill", ("right", 1, False))] and not count.attrs
    effects.clear()

    query = nodes["grid-search-query"]
    with expected_error(ValueError, match="検索語"):
        scope["search_batch"](editor, None)
    assert query.attrs == {"aria-invalid": "true"} and query.focused and not effects
    # 半角空白も表の実文字であり、検索語を整形せず部分一致へ渡す。
    query.value = " "
    nodes["grid-search-mode"].value = "values"
    nodes["grid-search-whole"].checked = True
    scope["search_batch"](editor, None)
    assert effects == [("find", (" ", "values", True))] and not query.attrs
    effects.clear()

    address = nodes["grid-cross-address"]
    scope["cross_address_required"](editor, None)
    assert address.attrs == {"aria-required": "true"}
    assert not nodes["grid-cross-address-required"].hidden
    for bad in ("", "Z99", "A1:B2:C3"):
        address.value = bad
        with expected_error(ValueError):
            scope["checked_input"](address, lambda: editor.cross_address(grid.sheet))
        assert address.value == bad and address.focused and address.attrs["aria-invalid"] == "true"
    address.value = "A1:B3"
    assert scope["checked_input"](address, lambda: editor.cross_address(grid.sheet)) == "'明細'!A1:B3"
    assert address.attrs == {"aria-required": "true"}
    address.attrs["aria-invalid"] = "true"
    nodes["grid-cross-named"].value = "details"
    scope["cross_address_required"](editor, None)
    assert nodes["grid-cross-address-required"].hidden and not address.attrs and address.value == "A1:B3"

    fields = {key: Node() for key in ("name", "loss", "loss-required")}
    fields["name"].value = "確認"
    scope.update(accepted=accepted, uuid4=uuid4)
    execute("native_import_ui", "FileImport", {"loss_required", "apply"}, scope)
    saved = []
    importer = SimpleNamespace(
        node=fields.__getitem__,
        doc="synthetic",
        preview=None,
        config=(),
        settings=lambda: (),
        insert=saved.append,
        invalidate=idle,
        status=lambda _: None,
    )
    for issues, blocked in (([], False), (["警告"], True), (["警告"], False)):
        importer.preview = {"issues": issues, "blocked": blocked, "sheet": {"id": "test"}}
        saved.clear()
        fields["loss"].checked = False
        required = bool(issues) and not blocked
        scope["loss_required"](importer, required)
        assert fields["loss-required"].hidden is not required
        if blocked or required:
            with expected_error(ValueError):
                scope["apply"](importer, None)
            assert not saved and (fields["loss"].attrs.get("aria-invalid") == "true") is required
            assert fields["loss"].checked is False
            fields["loss"].checked = True
            if blocked:
                with expected_error(ValueError):
                    scope["apply"](importer, None)
                assert not saved
                continue
        scope["apply"](importer, None)
        assert saved[0]["sheets"] == [{"id": "test"}]
        assert "aria-invalid" not in fields["loss"].attrs
    scope["loss_required"](importer, False)
    assert not fields["loss"].attrs

    for file, anchors in (
        ("native_formula194.cjs", ("[formula-action-focus]",)),
        ("native_batch193.cjs", ("[fill-count-focus]", "[search-query-focus]")),
        ("native_sheets202.cjs", ("[cross-address-focus]",)),
        ("native_import203.cjs", ("[import-loss-focus]",)),
    ):
        source = (Path("tests/e2e") / file).read_text()
        assert all(source.count(anchor) == 1 for anchor in anchors)


def test_native_axis_sheet_and_discard_action_contract(expected_error):
    """シート名と行列数は操作別の項目へ誤りを戻し、未保存の表の取消を確認しない限り原本と編集中内容を保持する。"""
    from types import SimpleNamespace

    from packages.model.src import spreadsheet_layout as layout_engine

    class Node:
        def __init__(self, value="", hidden=False):
            self.value, self.hidden, self.attrs, self.focused = value, hidden, {}, False

        def setAttribute(self, key, value):
            self.attrs[key] = value

        def removeAttribute(self, key):
            self.attrs.pop(key, None)

        def focus(self):
            self.focused = True

    tree = ast.parse((FRONT / "native_grid_ui.py").read_text())
    klass = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "Editor")
    methods = {n.name: n for n in klass.body if isinstance(n, ast.FunctionDef)}
    source = ast.parse((FRONT / "native_state.py").read_text())
    helpers = [
        n for n in source.body if isinstance(n, ast.FunctionDef) and n.name in {"checked_input", "input_error"}
    ]
    selected = []
    for key in ("action_number", "sheet_name", "sheet_action", "axis_action", "finish"):
        method = methods[key]
        method.decorator_list = []
        selected.append(method)
    nodes = {
        name: Node()
        for name in (
            "grid-sheet-name",
            "grid-sheet-rows",
            "grid-sheet-columns",
            "grid-size-row",
            "grid-size-column",
            "grid-frozen-row",
            "grid-frozen-column",
            "grid-cell-editor",
            "native-grid-dialog",
            "body",
        )
    }
    effects = []
    answer = [False]

    def confirm(message):
        effects.append(("confirm", message))
        return answer[0]

    namespace = {
        "node": nodes.__getitem__,
        "layout_engine": layout_engine,
        "LIMITS": {"row": 1000, "column": 100},
        "AXES": {"row": "rows", "column": "columns"},
        "window": SimpleNamespace(
            confirm=confirm,
            scrollTo=lambda *args: effects.append(("scroll", args)),
        ),
    }
    exec(compile(ast.Module(body=helpers + selected, type_ignores=[]), "axis-sheet-discard.py", "exec"), namespace)
    original = {"id": "table", "sheets": [{"id": "a", "name": "原本", "rows": [1, 2], "columns": [1, 2, 3]}]}
    grid = SimpleNamespace(
        table=original,
        original=original,
        sheet=original["sheets"][0],
        sheet_index=0,
        active=(0, 0),
        anchor=(0, 0),
        sheet_add=lambda *args: effects.append(("add", args)),
        sheet_rename=lambda name: effects.append(("rename", name)),
        sheet_duplicate=lambda name: effects.append(("duplicate", name)),
        resize=lambda *args: effects.append(("resize", args)),
        freeze=lambda *args: effects.append(("freeze", args)),
    )
    idle = lambda *_: None  # noqa: E731 # 合成画面の副作用を検査対象の保存・確認操作に限定するため
    editor = SimpleNamespace(
        grid=grid,
        guard_table_controls=idle,
        cancel_sheet_remove=idle,
        preserve_sheet_scroll=idle,
        render=lambda **_: None,
        ensure_formula_idle=idle,
        safe=lambda run: run,
        sheet_scroll={},
        formula_dirty=False,
        calculation_pending=None,
        positions={},
        return_point=(20, 3, 5),
        inline_return=None,
        commit=lambda value: effects.append(("commit", value)),
        stop_calculation=lambda: effects.append(("stop", None)),
    )
    editor.action_number = namespace["action_number"]
    editor.sheet_name = lambda action: namespace["sheet_name"](editor, action)
    rows, columns, name = (nodes[key] for key in ("grid-sheet-rows", "grid-sheet-columns", "grid-sheet-name"))
    rows.value, columns.value = "2", "3"
    for raw in ("", "　", "あ" * 201, " 原本 "):
        name.value = raw
        with expected_error(ValueError, match="シート名"):
            namespace["sheet_action"](editor, "add")
        assert not effects and name.value == raw and name.focused and name.attrs["aria-invalid"] == "true"
    name.value = "新規"
    for box, correct, invalid in ((rows, "2", ["", "0", "1001"]), (columns, "3", ["", "0", "101"])):
        for bad in invalid:
            box.value = bad
            with expected_error(ValueError, match="行列数"):
                namespace["sheet_action"](editor, "add")
            assert not effects and box.value == bad and box.focused and box.attrs["aria-invalid"] == "true"
        box.value = correct
    namespace["sheet_action"](editor, "add")
    assert effects == [("add", ("新規", 2, 3))]
    assert not any(box.attrs for box in (rows, columns, name))
    effects.clear()
    name.value = "原本"
    namespace["sheet_action"](editor, "rename")
    assert effects == [("rename", "原本")]
    effects.clear()
    with expected_error(ValueError, match="シート名"):
        namespace["sheet_action"](editor, "duplicate")
    assert not effects
    for axis in ("row", "column"):
        for action, key, invalid, good in (
            ("resize", "grid-size-" + axis, ["", "0", "2001"], "2000"),
            ("freeze", "grid-frozen-" + axis, ["", "-1", "4"], "0"),
        ):
            box = nodes[key]
            for raw in invalid:
                box.value = raw
                with expected_error(ValueError):
                    namespace["axis_action"](editor, axis, action)(None)
                assert not effects and box.value == raw and box.focused and box.attrs["aria-invalid"] == "true"
            box.value = good
            namespace["axis_action"](editor, axis, action)(None)
            assert effects == [(action, (axis, int(good)))] and not box.attrs
            effects.clear()

    nodes["native-grid-dialog"].close = lambda: effects.append(("close", None))
    nodes["body"].setSelectionRange = lambda *args: effects.append(("selection", args))
    nodes["grid-cell-editor"].hidden = True
    for mutation in ("table", "formula", "cell"):
        grid.table = {**original, "name": "変更"} if mutation == "table" else original
        editor.formula_dirty = mutation == "formula"
        nodes["grid-cell-editor"].hidden = mutation != "cell"
        answer[0] = False
        namespace["finish"](editor, False)
        assert [x[0] for x in effects] == ["confirm"]
        assert not editor.positions and not nodes["body"].focused
        effects.clear()
        answer[0] = True
        namespace["finish"](editor, False)
        assert [x[0] for x in effects] == ["confirm", "close", "selection", "scroll"]
        assert nodes["body"].focused and not editor.positions
        nodes["body"].focused = False
        effects.clear()
    grid.table, editor.formula_dirty, nodes["grid-cell-editor"].hidden = original, False, True
    answer[0] = False
    namespace["finish"](editor, False)
    assert [x[0] for x in effects] == ["close", "selection", "scroll"]
    assert editor.positions == {"table": (0, (0, 0), (0, 0))}
    effects.clear()
    editor.merge_pending = editor.replace_pending = editor.sheet_removal = None
    editor.rule_controls = SimpleNamespace(removal=None)
    namespace["finish"](editor, True)
    assert [x[0] for x in effects] == ["commit", "close", "selection", "scroll"]
    assert effects[0][1] == original

    for path, markers in (
        ("native_sheets202.cjs", ("[sheet-name-action-focus]", "[sheet-axis-action-focus]")),
        (
            "native_grid189.cjs",
            ("[grid-dimension-action-focus]", "[grid-freeze-action-focus]", "[grid-cell-discard-kept]"),
        ),
        ("native_borders190.cjs", ("[grid-dirty-cancel-kept]", "[grid-dirty-cancel-no-write]")),
    ):
        script = (Path("tests/e2e") / path).read_text()
        assert all(script.count(marker) == 1 for marker in markers)


def test_native_value_filter_and_sort_action_inputs(expected_error):
    """保存値と抽出・並べ替えの誤入力を業務拒否から区別し、既存正本で拒否した値と元版を保持する。"""
    import copy

    from packages.frontend.src.web_app.native_batch import parse_tsv
    from packages.frontend.src.web_app.native_format import InputValueError, typed_special
    from packages.frontend.src.web_app.native_grid import Grid
    from packages.frontend.src.web_app.native_tables import new_table, typed_cell
    from packages.model.src import spreadsheet_data_table as data_engine
    from packages.model.src import spreadsheet_formula as engine
    from packages.model.src.spreadsheet_rules import EditViolation
    from tests.test_native_rules import validation, value
    from tests.test_spreadsheet_data_table import model

    g = Grid(new_table("a" * 32, "明細", 3, 3))
    g.write("原本")
    base = copy.deepcopy(g.table)
    for kind, invalid in (
        ("text", "😀" * 8001),
        ("number", str(10**15 + 1)),
        ("date", "2026-02-30"),
        ("time", "24:00"),
        ("datetime", "2026-12-30T24:00"),
        ("boolean", "yes"),
        ("formula", "SUM(A1)"),
    ):
        with expected_error(InputValueError):
            g.write(invalid, kind=kind)
        assert g.table == base
    with expected_error(engine.FormulaLimit):
        g.write("=" + "1" * engine.MAX_FORMULA, kind="formula")
    assert g.table == base
    g.write(str(10**15), kind="number")
    assert g.cell()["input"] == {"kind": "number", "value": 10**15}
    g.select(1, 0)
    g.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 99)))
    before = copy.deepcopy(g.table)
    with expected_error(EditViolation):
        g.write("100", kind="number")
    assert g.table == before
    g.write("99", kind="number")
    assert g.cell()["input"]["value"] == 99
    g.rule_set("protections", {})
    before = copy.deepcopy(g.table)
    with expected_error(ValueError, match="保護") as denied:
        g.write("1", kind="number")
    assert not isinstance(denied.value, (InputValueError, EditViolation))
    assert g.table == before

    g, identifier = model()
    g.select(0, 1)
    original = copy.deepcopy(g.table)
    with expected_error(data_engine.ColumnHeaderError):
        g.write("部署")
    assert g.table == original
    with expected_error(data_engine.SortInputError) as wrong:
        g.sort_named(identifier, [{"column": "c5", "kind": "text", "direction": "asc"}])
    assert (wrong.value.column, wrong.value.field) == ("c5", "kind") and g.table == original

    class Node:
        def __init__(self, raw=""):
            self.value, self.attrs, self.focused, self.hidden = raw, {}, False, False

        def setAttribute(self, key, val):
            self.attrs[key] = val

        def removeAttribute(self, key):
            self.attrs.pop(key, None)

        def focus(self):
            self.focused = True

    def load(module, names, scope):
        body = ast.parse((FRONT / (module + ".py")).read_text()).body
        selected = [n for n in body if isinstance(n, ast.FunctionDef) and n.name in names]
        assert {n.name for n in selected} == set(names)
        exec(compile(ast.Module(body=selected, type_ignores=[]), "native-value-filter-input.py", "exec"), scope)

    scope = {"data_engine": data_engine, "typed_special": typed_special, "typed_cell": typed_cell}
    load("native_state", {"input_error", "checked_input"}, scope)
    load("native_data_ui", {"filter_boundary", "filter_inputs", "filter_required"}, scope)
    text, low, high, marker, bounds = (Node() for _ in range(5))
    filter_inputs = scope["filter_inputs"]
    required = scope["filter_required"]
    required("contains", text, low, high, marker, bounds)
    assert not marker.hidden and bounds.hidden and text.attrs == {"aria-required": "true"}
    for raw in ("", "あ" * 8001):
        text.value = raw
        with expected_error(ValueError):
            filter_inputs("c1", "contains", text, low, high)
        assert text.value == raw and text.focused and text.attrs["aria-invalid"] == "true"
    text.value = "営"
    condition = filter_inputs("c1", "contains", text, low, high)
    assert condition == {"column": "c1", "mode": "contains", "text": "営"}
    assert text.attrs == {"aria-required": "true"}
    required("number", text, low, high, marker, bounds)
    assert marker.hidden and not bounds.hidden and not text.attrs
    for a, b, field in (("", "", low), ("1x", "", low), ("1", "x", high), ("3", "2", high)):
        low.value, high.value = a, b
        with expected_error(ValueError):
            filter_inputs("c4", "number", text, low, high)
        assert field.focused and field.attrs["aria-invalid"] == "true"
        assert (low.value, high.value) == (a, b)
    low.value, high.value = "2000", ""
    assert filter_inputs("c4", "number", text, low, high) == {
        "column": "c4",
        "mode": "number",
        "lower": {"kind": "number", "value": 2000},
        "upper": None,
    }
    assert not low.attrs and not high.attrs
    # Pivot missing bounds are omitted, not rewritten to null. This preserves the existing wire shape.
    low.value, high.value = "", "2025-01-01"
    condition = filter_inputs("c3", "date", low, low, high, strip_bounds=False, omit_empty=True)
    assert condition == {"column": "c3", "mode": "date", "upper": {"kind": "date", "value": "2025-01-01"}}
    required("contains", low, low, high, marker, bounds)
    assert low.attrs == {"aria-required": "true"}
    required("contains", low, low, high, marker, bounds, active=False)
    assert marker.hidden and bounds.hidden and not low.attrs
    assert filter_inputs("c3", "blank", low, low, high) == {"column": "c3", "mode": "blank"}
    assert g.table == original
    for raw in ("", "あ" * 8001):
        node = Node(raw)
        with expected_error(ValueError):
            scope["checked_input"](node, lambda: parse_tsv(node.value))
        assert node.focused and node.attrs == {"aria-invalid": "true"} and node.value == raw

    for file, anchors in (
        (
            "native_grid189.cjs",
            ("[native-inline-value-focus]", "[native-grid-value-focus]", "[grid-tsv-parser-focus]"),
        ),
        ("native_batch193.cjs", ("[native-replace-value-focus]", "[native-tsv-value-focus]")),
        ("native_rules201.cjs", ("[native-rule-value-focus]",)),
        (
            "native_data196.cjs",
            (
                "[named-filter-field-focus]",
                "[named-sort-field-focus]",
                "[reader-filter-field-focus]",
                "[named-header-value-focus]",
            ),
        ),
        ("native_pivot197.cjs", ("[pivot-filter-value-focus]",)),
    ):
        script = (Path("tests/e2e") / file).read_text()
        assert all(script.count(anchor) == 1 for anchor in anchors)


def test_native_style_chart_print_action_inputs(expected_error):
    """罫線・色・集計・グラフ・印刷の入力誤りを対象欄に結び付け、訂正前の元値と公開版を変更しない。"""
    import copy

    from packages.frontend.src.web_app.native_borders import border_value
    from packages.frontend.src.web_app.native_format import validate_style
    from packages.model.src import spreadsheet_chart as chart
    from packages.model.src import spreadsheet_export as export
    from packages.model.src import spreadsheet_rules as rules
    from tests.test_spreadsheet_chart import chart_fixture
    from tests.test_spreadsheet_export import book_fixture

    for width in (0, 7, 1.5, True):
        with expected_error(ValueError, match="線幅"):
            border_value("solid", width, "#223366")
    assert border_value("solid", 1, "#223366")["width"] == 1
    assert border_value("solid", 6, "#223366")["width"] == 6
    for field in ("foreground", "background"):
        for raw in ("red", "#12345", "#zzzzzz"):
            with expected_error(ValueError):
                validate_style({field: raw})
            rule = {"kind": "duplicate", field: raw}
            with expected_error(rules.RuleColorError) as error:
                rules.valid_config(rule, "format_rules")
            assert error.value.field == field
        assert validate_style({field: "#223366"}) == {field: "#223366"}
        rules.valid_config({"kind": "duplicate", field: "#223366"}, "format_rules")
    with expected_error(rules.RuleFormatSelectionError):
        rules.valid_config({"kind": "duplicate"}, "format_rules")

    _, book, chart_config, _ = chart_fixture()
    original = copy.deepcopy(book)
    for fixed, default in (
        ({"width": 239}, "width"),
        ({"height": 901}, "height"),
        ({"title": "あ" * 201}, "title"),
        ({"alt": "あ" * 501}, "alt"),
        ({"unit": "あ" * 51}, "unit"),
        ({"x_label": "あ" * 201}, "x_label"),
        ({"y_label": "あ" * 201}, "y_label"),
        ({"x_min": 1}, "x_min"),
        ({"x_max": 1}, "x_max"),
        ({"y_min": float("inf")}, "y_min"),
        ({"y_max": 10**15 + 1}, "y_max"),
        ({"y_min": 2, "y_max": 1}, "y_max"),
        ({"category": chart_config["series"][0]["field"]}, "category"),
        ({"series": chart_config["series"] * 2}, "series-1"),
        ({"kind": "pie", "y_max": 2}, "y_max"),
    ):
        with expected_error(chart.ChartInputError) as error:
            chart.validate(chart_config | fixed)
        assert error.value.field == default
        assert book == original
    second = chart_config["series"][0] | {"field": "other"}
    with expected_error(chart.ChartInputError) as error:
        chart.validate(chart_config | {"kind": "pie", "series": [chart_config["series"][0], second]})
    assert error.value.field == "series-1"
    chart.validate(chart_config | {"width": 1200, "height": 900, "unit": "あ" * 50})
    chart.validate(chart_config | {"kind": "scatter", "x_min": -(10**15), "x_max": 10**15})
    assert book == original

    book, table, sheet, _ = book_fixture()
    projected = export.projection(book, table, sheet, "A1:D7")
    original = copy.deepcopy(projected)
    for columns in ((0, 0), (2, 0), (9,)):
        with expected_error(export.ExportColumnsError):
            export.projection(book, table, sheet, "A1:D7", columns)
    for margin, breaks, field in (
        (4, [], "margin"),
        (31, [], "margin"),
        (12.5, [], "margin"),
        (True, [], "margin"),
        (10, [0], "breaks"),
        (10, [1, 1], "breaks"),
        (10, [3, 2], "breaks"),
        (10, [99], "breaks"),
    ):
        with expected_error(export.PrintInputError) as error:
            export.print_pages(projected, "A4", "portrait", margin, True, breaks, False)
        assert error.value.field == field and projected == original
    merged = projected | {"merges": [(2, 4, 0, 1)]}
    with expected_error(export.PrintInputError) as error:
        export.print_pages(merged, "A4", "portrait", 10, True, [3], False)
    assert error.value.field == "breaks"
    with expected_error(ValueError) as error:
        export.print_pages(projected | {"column_sizes": [1000]}, "A4", "portrait", 10, False, [], False)
    assert not isinstance(error.value, export.PrintInputError)
    assert export.print_pages(projected, "A4", "portrait", 30, True, [3], False)["margin"] == 30
    assert projected == original

    for file, markers in (
        ("native_borders190.cjs", ("[border-width-focus]",)),
        ("native_format192.cjs", ("[format-color-focus]",)),
        ("native_pivot197.cjs", ("[pivot-axis-metric-focus]",)),
        ("native_chart198.cjs", ("[chart-dimension-focus]", "[chart-axis-text-focus]", "[chart-series-focus]")),
        ("native_rules201.cjs", ("[rule-color-retained]", "[rule-format-group-focus]")),
        ("native_export204.cjs", ("[export-print-input-focus]", "[export-column-input-focus]")),
    ):
        script = (Path("tests/e2e") / file).read_text()
        assert all(script.count(marker) == 1 for marker in markers)
