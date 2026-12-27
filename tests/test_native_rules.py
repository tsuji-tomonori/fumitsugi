"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""

import copy

from packages.backend.src.spreadsheet import Workbook
from packages.frontend.src.web_app.native_grid import Grid
from packages.frontend.src.web_app.native_tables import new_table
from packages.model.src import spreadsheet_rules as rules
from packages.model.src.spreadsheet_formula import recalculate
from tests.test_native_spreadsheets import approve, create, database, login, payload, submit, view
from tests.test_native_spreadsheets import table_client as table_client

DOC = "a" * 32


def value(kind, raw):
    return {"kind": kind, "value": raw}


def validation(kind, lo=None, hi=None, *, choices=None, expr=None, mode="reject", blank=False):
    return {
        "kind": kind,
        "minimum": lo,
        "maximum": hi,
        "choices": choices or [],
        "formula": expr,
        "mode": mode,
        "allow_blank": blank,
    }


def formatting(
    kind, *, expected=None, operator="eq", formula=None, foreground=None, background=None, icon=None, bar=False
):
    return {
        "kind": kind,
        "value": expected,
        "operator": operator,
        "formula": formula,
        "foreground": foreground,
        "background": background,
        "icon": icon,
        "bar": bar,
    }


def book(grid, doc=DOC):
    return {
        "format_version": 1,
        "document": doc,
        "tables": [grid.table],
        "placements": [{"section": 1, "table": grid.table["id"]}],
    }


def test_native_validation_boundaries_and_atomicity(expected_error):
    """上下限0/1/99/100・小数・空欄・貼付違反を拒否し、修正・警告・型別規則を独立に扱う。"""
    g = Grid(new_table(DOC, "数量", 4, 4))
    g.select(0, 0)
    g.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 99)))
    assert "A1" in rules.warnings(g.sheet)
    for invalid in ("0", "100", "1.5", ""):
        before = copy.deepcopy(g.sheet)
        with expected_error(ValueError, match="A1"):
            g.write(invalid, kind="number")
        assert g.sheet == before
    for accepted in ("1", "99"):
        g.write(accepted, kind="number")
        assert not rules.violations(g.sheet)
    g.select(0, 1)
    g.rule_set("validation_rules", validation("number", value("number", 0.5), value("number", 2.5), mode="warn"))
    g.write("3.5", kind="number")
    assert "警告" in rules.warnings(g.sheet)
    g.write("1.5", kind="number")
    g.select(1, 0)
    g.rule_set("validation_rules", validation("list", choices=[value("text", "申請"), value("number", 1)]))
    with expected_error(ValueError, match="A2"):
        g.write("1")
    g.write("1", kind="number")
    g.write("申請")
    g.select(1, 1)
    g.rule_set("validation_rules", validation("date", value("date", "20240201"), value("date", "2024-02-29")))
    g.write("2024-02-28", kind="date")
    with expected_error(ValueError, match="B2"):
        g.write("2024-03-01", kind="date")
    g.select(2, 0)
    g.rule_set("validation_rules", validation("length", value("number", 1), value("number", 2), blank=True))
    g.write("😀😀")
    with expected_error(ValueError, match="A3"):
        g.write("😀😀😀")
    g.clear()
    g.select(2, 1)
    g.rule_set("validation_rules", validation("formula", expr="=B3>0"))
    g.write("1", kind="number")
    with expected_error(ValueError, match="B3"):
        g.write("0", kind="number")
    g.select(0, 0)
    before = copy.deepcopy(g.sheet)
    from packages.frontend.src.web_app.native_batch import parse_tsv

    with expected_error(ValueError, match="A1"):
        g.paste_range(parse_tsv("100\t2"), "all")
    assert g.sheet == before
    rules.require_valid(g.sheet)
    # 規則更新はIDを維持し、存在しない規則や上限超過を拒否する。
    g.select(0, 0)
    rule = g.sheet["validation_rules"][0]
    identifier = rule["id"]
    g.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 101)), identifier)
    assert g.sheet["validation_rules"][0]["id"] == identifier
    g.write("101", kind="number")
    assert g.cell()["input"]["value"] == 101
    before = copy.deepcopy(g.table)
    with expected_error(ValueError, match="規則の種類"):
        g.rule_set("unknown", {})
    with expected_error(ValueError, match="解除する規則"):
        g.rule_remove("validation_rules", "missing")
    g.rule_move("validation_rules", identifier, -1)
    assert g.table == before
    limited = Grid(new_table(DOC, "規則上限", 5, 5))
    for i in range(20):
        limited.select(i // 5, i % 5)
        limited.rule_set("validation_rules", validation("length", value("number", 0), value("number", 5)))
    before = copy.deepcopy(limited.table)
    with expected_error(ValueError, match="20件"):
        limited.rule_set("validation_rules", validation("length", value("number", 0), value("number", 5)))
    assert limited.table == before
    limited.sheet_add("規則なし")
    limited.choose_sheet(0)
    before = copy.deepcopy(limited.table)
    with expected_error(ValueError, match="規則・保護"):
        limited.sheet_delete()
    assert limited.table == before


def test_native_conditional_format_order_and_protection(expected_error):
    """値・重複・空欄・式の表示上書き、データバーと保護解除、消去・貼付を原子拒否する。"""
    g = Grid(new_table(DOC, "予算", 4, 4))
    g.select(0, 0)
    g.write("100", kind="number")
    g.format({"background": "#112233", "foreground": "#ffffff"})
    g.select(1, 0)
    g.write("100", kind="number")
    g.select(2, 0)
    g.write("200", kind="number")
    g.select(0, 0)
    g.select(2, 0, True)
    first = g.rule_set(
        "format_rules",
        formatting("value", expected=value("number", 99), operator="gt", background="#ff0000", bar=True),
    )
    second = g.rule_set("format_rules", formatting("duplicate", background="#00ff00", icon="warning"))
    observed = rules.appearance(g.sheet)
    assert observed[(0, 0)] == {"background": "#00ff00", "icon": "warning", "bar": 50.0}
    assert observed[(2, 0)] == {"background": "#ff0000", "bar": 100.0}
    g.rule_move("format_rules", second, -1)
    assert rules.appearance(g.sheet)[(0, 0)]["background"] == "#ff0000"
    g.rule_remove("format_rules", first)
    g.rule_remove("format_rules", second)
    assert rules.appearance(g.sheet) == {}
    assert g.cell(0, 0)["style"]["background"] == "#112233"
    g.select(3, 0)
    g.rule_set("format_rules", formatting("blank", icon="dot"))
    assert rules.appearance(g.sheet)[(3, 0)] == {"icon": "dot"}
    g.select(0, 0)
    g.select(2, 0, True)
    g.rule_set("format_rules", formatting("formula", formula="=A1>150", foreground="#334455"))
    assert rules.appearance(g.sheet)[(2, 0)]["foreground"] == "#334455"
    g.select(0, 1)
    g.write("=A1*2", kind="formula")
    lock = g.rule_set("protections", {})
    assert rules.protected_cells(g.sheet) == {(0, 1)}
    before = copy.deepcopy(g.sheet)
    with expected_error(ValueError, match="保護"):
        g.write("0", kind="number")
    assert g.sheet == before
    g.select(0, 0)
    g.select(0, 1, True)
    with expected_error(ValueError, match="保護"):
        g.clear()
    assert g.sheet == before
    g.select(0, 0)
    from packages.frontend.src.web_app.native_batch import parse_tsv

    with expected_error(ValueError, match="保護"):
        g.paste_range(parse_tsv("8\t9"), "all")
    assert g.sheet == before
    # 許可された元セルの変更に伴う保護された式の計算結果は更新できる。
    g.write("50", kind="number")
    assert g.cell(0, 1)["result"]["value"] == 100
    g.rule_remove("protections", lock)
    g.select(0, 1)
    g.write("0", kind="number")
    assert g.cell()["input"]["value"] == 0 and lock in g.sheet["removed_rules"]


def test_native_rules_http_reject_warn_and_explicit_unlock(table_client, monkeypatch, tmp_path):
    """サーバーでも未解除の式改変・規則欠落・範囲違反を拒否し、編集権限による解除と警告の新版を保存する。"""
    c = table_client
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    doc = create(c)
    g = Grid(new_table(doc["id"], "規則あり", 3, 3))
    g.select(0, 0)
    g.write("1", kind="number")
    g.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 99)))
    g.select(0, 1)
    g.write("=A1*2", kind="formula")
    lock = g.rule_set("protections", {})
    g.select(1, 0)
    g.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 99), mode="warn"))
    g.write("100", kind="number")
    g.select(0, 0)
    g.rule_set(
        "format_rules", formatting("value", expected=value("number", 0), operator="gt", foreground="#334455")
    )
    raw = book(g, doc["id"])
    result = submit(c, doc, payload(doc, raw))
    assert result.status_code == 201, result.text
    doc = approve(c, result.json())
    old = doc["published"]
    old_bytes = (tmp_path / "objects" / old).read_bytes()
    original = view(c, doc).json()["spreadsheet"]
    initial = database()
    route = "/api/documents/" + doc["id"] + "/personal-draft"

    def rejected(candidate, reason):
        response = submit(c, doc, payload(doc, candidate))
        assert response.status_code == 422, response.text
        assert reason in response.text
        draft = c.put(
            route,
            json={
                "title": "合成",
                "text": "## 明細",
                "expected": doc["sequence"],
                "generation": 0,
                "spreadsheet": candidate,
            },
        )
        assert draft.status_code == 422, draft.text
        assert database() == initial

    changed = copy.deepcopy(original)
    sheet = changed["tables"][0]["sheets"][0]
    sheet["cells"][0]["input"]["value"] = 100
    changed["tables"][0]["sheets"][0] = recalculate(sheet)[0]
    rejected(changed, "A1")
    changed = copy.deepcopy(original)
    sheet = changed["tables"][0]["sheets"][0]
    sheet["cells"][1]["formula"] = "=2*10"
    changed["tables"][0]["sheets"][0] = recalculate(sheet)[0]
    rejected(changed, "保護")
    changed = copy.deepcopy(original)
    changed["tables"][0]["sheets"][0].pop("protections")
    rejected(changed, "解除")
    newer = copy.deepcopy(original)
    sheet = newer["tables"][0]["sheets"][0]
    sheet["protections"] = []
    sheet["removed_rules"] = [lock]
    sheet["cells"][1]["formula"] = "=3*10"
    newer["tables"][0]["sheets"][0] = recalculate(sheet)[0]
    login("reader")
    assert submit(c, doc, payload(doc, newer)).status_code == 403
    login("owner")
    pending = submit(c, doc, payload(doc, newer))
    assert pending.status_code == 201, pending.text
    assert view(c, doc).json()["spreadsheet"] == original
    doc = approve(c, pending.json())
    assert view(c, doc).json()["spreadsheet"]["tables"][0]["sheets"][0]["removed_rules"] == [lock]
    assert (tmp_path / "objects" / old).read_bytes() == old_bytes


def test_native_rule_invalid_combinations_and_formula_fail_closed(expected_error, monkeypatch):
    """型の排他・境界、無効式と時刻依存、範囲・ID・結合の欠陥を明示拒否する。"""
    g = Grid(new_table(DOC, "規則境界", 5, 5))
    checks = [
        validation("formula", expr=None),
        validation("formula", expr="=A1+"),
        validation("formula", expr="=NOW()>0"),
        validation("integer", value("number", 1), value("number", 99), expr="=A1>0"),
        validation("list"),
        validation("list", choices=[value("blank", None)]),
        validation("list", choices=[value("text", "同一"), value("text", "同一")]),
        validation("integer", value("number", 1), value("number", 99), choices=[value("number", 1)]),
        validation("date", value("number", 1), value("number", 9)),
        validation("number", value("number", 10), value("number", 1)),
        validation("integer", value("number", 1.5), value("number", 9)),
        validation("length", value("number", 0), value("number", 8001)),
        validation("formula", value("number", 1), value("number", 9), expr="=A1>0"),
    ]
    for item in checks:
        before = copy.deepcopy(g.sheet)
        with expected_error(ValueError):
            g.rule_set("validation_rules", item)
        assert g.sheet == before
    exact = "=A1>0" + " " * (2000 - len("=A1>0"))
    rules.valid_config(validation("formula", expr=exact), "validation_rules")
    with expected_error(ValueError, match="2,000文字"):
        rules.valid_config(validation("formula", expr=exact + " "), "validation_rules")
    for item in (
        formatting("value", foreground="#112233"),
        formatting("duplicate", expected=value("number", 1), icon="warning"),
        formatting("value", expected=value("blank", None), icon="warning"),
        formatting("blank", background="#bad"),
        formatting("blank"),
    ):
        with expected_error(ValueError):
            g.rule_set("format_rules", item)
    rule = {"id": "x", "range": rules.range_for(g.sheet, (0, 0, 0, 0))}
    unknown = copy.deepcopy(rule)
    unknown["range"]["first_row"] = "missing"
    with expected_error(ValueError, match="存在"):
        rules.positions(g.sheet, unknown)
    invalid = copy.deepcopy(rule)
    invalid["range"]["first_row"] = "r2"
    with expected_error(ValueError, match="長方形"):
        rules.positions(g.sheet, invalid)
    sheet = copy.deepcopy(g.sheet)
    sheet["protections"] = [rule, rule]
    with expected_error(ValueError, match="重複"):
        rules.validate(sheet)
    sheet["protections"] = [rule]
    sheet["removed_rules"] = ["x"]
    with expected_error(ValueError, match="再利用"):
        rules.validate(sheet)
    sheet["removed_rules"] = []
    sheet["merges"] = [rules.range_for(sheet, (0, 1, 0, 1))]
    with expected_error(ValueError, match="結合"):
        rules.validate(sheet)
    huge = Grid(new_table(DOC, "大きい範囲", 1000, 20)).sheet
    with expected_error(ValueError, match="5,000"):
        rules.bounds(huge, {"range": rules.range_for(huge, (0, 500, 0, 19))})
    rect = rules.range_for(huge, (0, 249, 0, 19))
    huge["protections"] = [{"id": str(i), "range": rect} for i in range(5)]
    with expected_error(ValueError, match="20,000"):
        rules.validate(huge)
    g.select(0, 0)
    g.write("1", kind="number")
    g.rule_set("validation_rules", validation("formula", expr="=A1/0>1"))
    assert rules.warnings(g.sheet)
    with expected_error(ValueError, match="A1"):
        rules.require_valid(g.sheet)

    from packages.model.src import spreadsheet_formula as formula

    now = [100.0]
    if hasattr(monkeypatch, "set_deadline_clock"):
        monkeypatch.set_deadline_clock(formula, now)
    else:
        monkeypatch.setattr(formula, "monotonic", lambda: now[0])
    for expression in ("=A1>0", "=A1/0>1"):
        rule = g.sheet["validation_rules"][0] | {"formula": expression}
        calc = rules.RuleCalculator(g.sheet)
        original = calc.evaluate

        def expire(tree, depth=0):
            try:
                return original(tree, depth)
            finally:
                now[0] = 105.0

        with monkeypatch.context() as m:
            if hasattr(m, "observe_rule_deadline_after"):
                m.observe_rule_deadline_after(calc, now, 105.0)
            else:
                m.setattr(calc, "evaluate", expire)
            with expected_error(formula.FormulaLimit, match="計算時間"):
                rules.expression(calc, g.sheet, rule, (0, 0))
        now[0] = 100.0


def test_native_rule_scope_comparison_and_transition_boundaries(expected_error):
    """日付等の型を比較し、範囲移動・保護変更・旧解除履歴消失の負例と依存式の入力拒否を検証する。"""
    assert rules.comparison(value("date", "20240201"), value("date", "2024-02-01"), "eq")
    assert rules.comparison(value("time", "12:01"), value("time", "12:00:59"), "gt")
    assert rules.comparison(value("datetime", "2024-02-01T12:01"), value("datetime", "2024-02-01T12:01:00"), "ge")
    assert rules.comparison(value("number", 1), value("number", 2), "ne")
    assert rules.comparison(value("number", 1), value("number", 2), "lt")
    assert rules.comparison(value("number", 1), value("number", 1), "le")
    assert not rules.comparison(value("number", 1), value("text", "1"), "eq")
    assert not rules.comparison(value("boolean", False), value("boolean", True), "lt")
    assert rules.comparison(value("boolean", True), value("boolean", True), "eq")
    g = Grid(new_table(DOC, "範囲", 4, 4))
    g.select(0, 0)
    g.write("0", kind="number")
    g.rule_set("format_rules", formatting("value", expected=value("number", 0), bar=True))
    assert rules.appearance(g.sheet)[(0, 0)]["bar"] == 0
    g.select(0, 0)
    g.select(1, 0, True)
    lock = g.rule_set("protections", {})
    before = copy.deepcopy(g.sheet)
    changed = copy.deepcopy(before)
    changed["protections"][0]["range"]["last_row"] = "r3"
    with expected_error(ValueError, match="保護範囲"):
        rules.check_transition(before, changed)
    changed = copy.deepcopy(before)
    changed["rows"].insert(1, {"id": "between"})
    with expected_error(ValueError, match="対象"):
        rules.check_transition(before, changed)
    changed = copy.deepcopy(before)
    replaced = changed.pop("protections")[0]
    changed["format_rules"].append(replaced)
    with expected_error(ValueError, match="種類"):
        rules.check_transition(before, changed)
    g.rule_remove("protections", lock)
    changed = copy.deepcopy(g.sheet)
    changed.pop("removed_rules")
    with expected_error(ValueError, match="解除"):
        rules.check_transition(g.sheet, changed)
    g.select(0, 0)
    g.write("1", kind="number")
    g.select(0, 1)
    g.write("1", kind="number")
    g.rule_set("validation_rules", validation("formula", expr="=$A$1>0"))
    g.select(0, 0)
    with expected_error(ValueError, match="B1"):
        g.write("0", kind="number")
    assert g.cell()["input"]["value"] == 1


def test_native_rule_workbook_schema_roundtrip():
    """型付き規則・保護・解除のHTTP正本を旧版の空欄省略と同じ版に保存する。"""
    g = Grid(new_table(DOC, "保存", 3, 3))
    plain = Workbook.model_validate(book(g)).model_dump()
    assert "validation_rules" not in plain["tables"][0]["sheets"][0]
    g.write("1", kind="number")
    g.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 99)))
    g.rule_set("format_rules", formatting("value", expected=value("number", 0), operator="gt", bar=True))
    lock = g.rule_set("protections", {})
    g.rule_remove("protections", lock)
    saved = Workbook.model_validate(book(g)).model_dump()
    sheet = saved["tables"][0]["sheets"][0]
    assert (
        sheet["validation_rules"] == g.sheet["validation_rules"]
        and sheet["format_rules"] == g.sheet["format_rules"]
    )
    assert sheet["removed_rules"] == [lock]
    assert Workbook.model_validate(saved).model_dump() == saved
