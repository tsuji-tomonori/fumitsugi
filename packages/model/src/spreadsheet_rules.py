"""入力規則・条件書式・保護を、保存したセルの値と範囲から同じ方法で評価する。"""

import re
from collections import Counter
from datetime import date, datetime, time
from decimal import DecimalException

if __package__:
    from packages.model.src import spreadsheet_data_table as data
    from packages.model.src import spreadsheet_formula as formula
else:
    import spreadsheet_data_table as data
    import spreadsheet_formula as formula

GROUPS = ("validation_rules", "format_rules", "protections")
MAX_SCOPE = 5000
CONDITION_ERRORS = (formula.FormulaProblem, DecimalException)


def bounds(sheet, rule):
    rows, cols = data.indices(sheet)
    ref = rule["range"]
    try:
        r1, r2, c1, c2 = (
            rows[ref["first_row"]],
            rows[ref["last_row"]],
            cols[ref["first_column"]],
            cols[ref["last_column"]],
        )
    except KeyError as exc:
        raise ValueError("規則の範囲が存在しません。") from exc
    if r1 > r2 or c1 > c2 or (r2 - r1 + 1) * (c2 - c1 + 1) > MAX_SCOPE:
        raise ValueError("規則の範囲は5,000セル以内の長方形を選択してください。")
    return r1, r2, c1, c2


def positions(sheet, rule):
    r1, r2, c1, c2 = bounds(sheet, rule)
    return [(r, c) for r in range(r1, r2 + 1) for c in range(c1, c2 + 1)]


def range_for(sheet, rectangle):
    r1, r2, c1, c2 = rectangle
    return dict(
        first_row=sheet["rows"][r1]["id"],
        last_row=sheet["rows"][r2]["id"],
        first_column=sheet["columns"][c1]["id"],
        last_column=sheet["columns"][c2]["id"],
    )


def label(sheet, rule):
    r1, r2, c1, c2 = bounds(sheet, rule)
    return data.cell_address(r1, c1) + ":" + data.cell_address(r2, c2)


def stable_keys(sheet, rule):
    return {(sheet["rows"][r]["id"], sheet["columns"][c]["id"]) for r, c in positions(sheet, rule)}


def protected_cells(sheet):
    return {p for rule in sheet.get("protections", []) for p in positions(sheet, rule)}


def warn(kind):
    return {
        "list": "指定した選択肢から入力してください。",
        "integer": "範囲内の整数を入力してください。",
        "number": "範囲内の数値を入力してください。",
        "date": "範囲内の日付を入力してください。",
        "length": "指定した文字数の文字列を入力してください。",
        "formula": "数式の条件を満たす値へ修正してください。",
    }[kind]


class RuleColorError(ValueError):
    def __init__(self, field):
        super().__init__("色は#RRGGBBで指定してください。")
        self.field = field


class RuleFormatSelectionError(ValueError):
    pass


def valid_config(rule, group):
    if group == "protections":
        return
    kind = rule["kind"]
    expr = rule.get("formula")
    if kind == "formula":
        if not expr or len(expr) > 2000 or not expr.startswith("="):
            raise ValueError("条件の数式は=で始まり2,000文字以内です。")
        try:
            formula.Parser(expr).parse()
        except (formula.FormulaProblem, formula.FormulaLimit) as exc:
            raise ValueError("条件の数式を確認してください。") from exc
        if formula.has_qualified_text(expr):
            raise ValueError("入力規則・条件書式は同じシートのセルを参照してください。")
        if formula.has_clock_formula({"cells": [{"formula": expr}]}):
            raise ValueError("入力規則・条件書式に時刻依存の数式は使えません。")
    elif expr is not None:
        raise ValueError("数式条件のときだけ数式を指定できます。")
    if group == "validation_rules":
        choices = rule.get("choices", [])
        lo, hi = rule.get("minimum"), rule.get("maximum")
        if kind == "list":
            if (
                not choices
                or any(v["kind"] in ("error", "blank") for v in choices)
                or len({(v["kind"], v["value"]) for v in choices}) != len(choices)
            ):
                raise ValueError("重複のない選択肢を設定してください。")
        elif choices:
            raise ValueError("選択肢の規則でだけ候補を指定できます。")
        if kind in ("integer", "number", "date", "length"):
            field = "date" if kind == "date" else "number"
            if lo is None or hi is None or lo["kind"] != field or hi["kind"] != field or ordered(lo) > ordered(hi):
                raise ValueError("下限と上限を同じ型で順に指定してください。")
            if kind in ("integer", "length") and any(int(v["value"]) != v["value"] for v in (lo, hi)):
                raise ValueError("整数の下限・上限を指定してください。")
            if kind == "length" and not 0 <= lo["value"] <= hi["value"] <= 8000:
                raise ValueError("文字数の範囲は0〜8,000です。")
        elif lo is not None or hi is not None:
            raise ValueError("範囲を検査する規則でだけ上下限を指定できます。")
    else:
        value = rule.get("value")
        if (kind == "value") != (value is not None) or (kind == "value" and value["kind"] in ("blank", "error")):
            raise ValueError("値の条件には比較する値を指定してください。")
        for key in ("foreground", "background"):
            if rule.get(key) is not None and not re.fullmatch(r"#[0-9a-fA-F]{6}", rule[key]):
                raise RuleColorError(key)
        if not any(rule.get(k) for k in ("foreground", "background", "icon", "bar")):
            raise RuleFormatSelectionError("条件に適用する書式を指定してください。")


def validate(sheet):
    ids = set()
    total = 0
    for group in GROUPS:
        for rule in sheet.get(group, []):
            if rule["id"] in ids:
                raise ValueError("同じ規則IDが重複しています。")
            ids.add(rule["id"])
            valid_config(rule, group)
            ps = set(positions(sheet, rule))
            total += len(ps)
            if total > 20000:
                raise ValueError("シート全体の規則対象は合計20,000セル以内です。")
            # 結合の非起点へ独立した入力・保護規則を付けない。
            for merge in sheet.get("merges", []):
                covered = set(positions(sheet, {"range": merge}))
                if ps & covered and not covered <= ps:
                    raise ValueError("結合範囲全体を選択して規則を設定してください。")
    removed = sheet.get("removed_rules", [])
    if len(set(removed)) != len(removed) or ids & set(removed):
        raise ValueError("解除済みの規則IDは再利用できません。")


def check_transition(before, after):
    """隠れた削除・移動・未解除の保護セル更新を、安定した行列IDで拒否する。"""
    if not before:
        return
    old = {r["id"]: (group, r) for group in GROUPS for r in before.get(group, [])}
    if not old and not before.get("removed_rules"):
        return
    new = {r["id"]: (group, r) for group in GROUPS for r in after.get(group, [])}
    removed = set(after.get("removed_rules", []))
    if not set(before.get("removed_rules", [])) <= removed or set(old) - set(new) - removed:
        raise ValueError("規則を解除する操作で明示してから変更してください。")
    old_cells = {(c["row"], c["column"]): c for c in before["cells"]}
    new_cells = {(c["row"], c["column"]): c for c in after["cells"]}
    for key, (group, rule) in old.items():
        if key in removed:
            continue
        new_group, current = new[key]
        if new_group != group:
            raise ValueError("規則の種類を変更するには解除して作成してください。")
        if current["range"] == rule["range"] and stable_keys(before, rule) != stable_keys(after, current):
            raise ValueError("行列操作で規則の対象が変わります。規則を編集してから操作してください。")
        if group == "protections":
            keys = stable_keys(before, rule)
            if current != rule or keys != stable_keys(after, current):
                raise ValueError("保護範囲を変更するには先に明示解除してください。")
            for cell in keys:
                a, b = old_cells.get(cell, {}), new_cells.get(cell, {})
                if (data.literal(a), a.get("formula")) != (data.literal(b), b.get("formula")):
                    raise ValueError("保護セルの値や数式を変更できません。解除してから操作してください。")


def expression(calculator, sheet, rule, pos):
    r1, _, c1, _ = bounds(sheet, rule)
    try:
        adjusted = formula.copied_formula(rule["formula"], (r1, c1), pos, sheet)
        kind, result = calculator.evaluate(formula.Parser(adjusted).parse())
    except CONDITION_ERRORS:
        calculator.check_time()
        return False
    calculator.check_time()
    return kind == "boolean" and result is True


def accepts(rule, value, calculator, sheet, pos):
    if value["kind"] == "blank":
        return rule["allow_blank"]
    kind = rule["kind"]
    if kind == "formula":
        return expression(calculator, sheet, rule, pos)
    if kind == "list":
        return value in rule["choices"]
    v = value["value"]
    lo, hi = rule["minimum"]["value"], rule["maximum"]["value"]
    if kind == "length":
        return value["kind"] == "text" and lo <= len(v) <= hi
    if kind == "date":
        return value["kind"] == "date" and ordered(rule["minimum"]) <= ordered(value) <= ordered(rule["maximum"])
    return value["kind"] == "number" and (kind != "integer" or int(v) == v) and lo <= v <= hi


class RuleCalculator(formula.Calculator):
    def lookup(self, pos):
        self.check_time()
        pos = self.check(*pos)
        if self.sheet.get("table_formula") and pos in self.formulas:
            result = self.cells[pos].get("result")
            if result is None or result["kind"] == "error":
                formula.fault("#REF!", "シート間の計算結果を確認してください。")
            return result
        return super().lookup(pos)


def violations(sheet):
    values = data.cells(sheet)
    calculator = None
    result = []
    for rule in sheet.get("validation_rules", []):
        if rule["kind"] == "formula" and calculator is None:
            calculator = RuleCalculator(sheet)
        for pos in positions(sheet, rule):
            item = data.visible_value(values.get(pos, {}))
            if not accepts(rule, item, calculator, sheet, pos):
                result.append(
                    {"cell": data.cell_address(*pos), "mode": rule["mode"], "message": warn(rule["kind"])}
                )
    return result


class EditViolation(ValueError):
    """適用される入力規則に対する編集候補の違反。"""


def check_edit(before, after, attempted=()):
    """設定時から残る違反は訂正できるが、新規違反・違反セルへの再入力は拒否する。"""
    if not after.get("validation_rules"):
        return
    previous = {(v["cell"], v["message"]) for v in violations(before) if v["mode"] == "reject"}
    old = {(c["row"], c["column"]): c for c in before["cells"]}
    new = {(c["row"], c["column"]): c for c in after["cells"]}
    rm, cm = data.indices(after)
    changed = {data.cell_address(*p) for p in attempted}
    for r, c in old.keys() | new.keys():
        a, b = old.get((r, c), {}), new.get((r, c), {})
        if (
            r in rm
            and c in cm
            and (data.literal(a), a.get("formula"), a.get("result"))
            != (data.literal(b), b.get("formula"), b.get("result"))
        ):
            changed.add(data.cell_address(rm[r], cm[c]))
    failures = [
        v
        for v in violations(after)
        if v["mode"] == "reject" and (v["cell"] in changed or (v["cell"], v["message"]) not in previous)
    ]
    if failures:
        raise EditViolation("、".join(v["cell"] + " " + v["message"] for v in failures[:5]))


def warnings(sheet):
    return "、".join(
        v["cell"] + " " + ("保存不可: " if v["mode"] == "reject" else "警告: ") + v["message"]
        for v in violations(sheet)[:5]
    )


def require_valid(sheet):
    validate(sheet)
    failures = [v for v in violations(sheet) if v["mode"] == "reject"]
    if sheet.get("format_rules"):
        appearance(sheet)  # 表示時に資源制限を超える規則を保存させない。
    if failures:
        raise ValueError("、".join(v["cell"] + " " + v["message"] for v in failures[:5]))


def ordered(value):
    v = value["value"]
    if value["kind"] == "date":
        return date.fromisoformat(v)
    if value["kind"] == "time":
        return time.fromisoformat(v)
    if value["kind"] == "datetime":
        return datetime.fromisoformat(v)
    return v


def comparison(value, expected, operator):
    if value["kind"] != expected["kind"]:
        return False
    a, b = ordered(value), ordered(expected)
    if operator == "eq":
        return a == b
    if operator == "ne":
        return a != b
    if value["kind"] == "boolean":
        return False
    return {"gt": lambda: a > b, "ge": lambda: a >= b, "lt": lambda: a < b, "le": lambda: a <= b}[operator]()


def appearance(sheet):
    """規則の順序で表示書式を重ねる。保存された基底書式を変更しない。"""
    values = data.cells(sheet)
    calculator = None
    result = {}
    for rule in sheet.get("format_rules", []):
        ps = positions(sheet, rule)
        visible = {p: data.visible_value(values.get(p, {})) for p in ps}
        counts = Counter((v["kind"], v["value"]) for v in visible.values() if v["kind"] != "blank")
        maximum = max((abs(v["value"]) for v in visible.values() if v["kind"] == "number"), default=0)
        kind = rule["kind"]
        if kind == "formula" and calculator is None:
            calculator = RuleCalculator(sheet)
        for pos, value in visible.items():
            matches = (
                value["kind"] == "blank"
                if kind == "blank"
                else counts[(value["kind"], value["value"])] > 1
                if kind == "duplicate"
                else comparison(value, rule["value"], rule["operator"])
                if kind == "value"
                else expression(calculator, sheet, rule, pos)
            )
            if not matches:
                continue
            target = result.setdefault(pos, {})
            for key in ("foreground", "background", "icon"):
                if rule.get(key):
                    target[key] = rule[key]
            if rule.get("bar") and value["kind"] == "number":
                target["bar"] = round(abs(value["value"]) * 100 / maximum, 2) if maximum else 0
    return result
