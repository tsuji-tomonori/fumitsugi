"""入力規則と条件付き書式を起点からの相対参照で評価する。"""

from collections import Counter

from lxml import etree as xml

from packages.model.src import spreadsheet_functions as shared
from packages.model.src.office_create import address, bounds, child, coords
from packages.model.src.office_elements import WORKSHEET, choice, integer, limited, ordered
from packages.model.src.office_formula import BLANK, comparison, number, rewrite, scalar, tokens
from packages.model.src.office_package import guard, q
from packages.model.src.office_styles import STYLE_ORDER, register, rgb, shade, style_sheet, styles_of

OPERATORS = {
    "between": "範囲内",
    "notBetween": "範囲外",
    "equal": "等しい",
    "notEqual": "異なる",
    "greaterThan": "超過",
    "lessThan": "未満",
    "greaterThanOrEqual": "以上",
    "lessThanOrEqual": "以下",
}
VALIDATION = {
    "whole": "整数",
    "decimal": "小数",
    "list": "リスト",
    "date": "日付",
    "time": "時刻",
    "textLength": "文字数",
    "custom": "ユーザー設定",
    "remove": "解除",
}
FORMATS = {
    "cellIs": "セルの値",
    "expression": "数式",
    "colorScale": "色尺度",
    "dataBar": "データバー",
    "iconSet": "アイコン",
    "duplicateValues": "重複値",
    "uniqueValues": "一意の値",
    "top10": "上位・下位",
    "remove": "解除",
}


def contains(area, ref):
    row, col = coords(ref)
    for part in area.split():
        top, left, bottom, right = bounds(part, 1048576 * 16384)
        if top <= row <= bottom and left <= col <= right:
            return True
    return False


def test_bound(item, rule, first, second):
    op = choice(rule.get("operator", "between"), OPERATORS)
    delta = comparison(item, first)
    if op in {"between", "notBetween"}:
        end = comparison(item, second)
        return (delta * end <= 0) == (op == "between")
    return {
        "equal": delta == 0,
        "notEqual": delta != 0,
        "greaterThan": delta > 0,
        "lessThan": delta < 0,
        "greaterThanOrEqual": delta >= 0,
        "lessThanOrEqual": delta <= 0,
    }[op]


def shifted(book, key, area, formula):
    if not formula:
        raise ValueError("判定に必要な式がありません。")
    r, c = coords(key[1])
    top, left, _, _ = bounds(area.split()[0], 1048576 * 16384)
    expr = rewrite(formula.removeprefix("="), shift=(r - top, c - left))
    previous = book.calc.position
    book.calc.position = key
    try:
        return book.calc.compute(expr)
    finally:
        book.calc.position = previous


def validation(book, key, rule):
    area = rule.attrib["sqref"]
    kind = rule.get("type", "none")
    actual = book.calc.cell(key)
    if kind == "none" or actual == BLANK and rule.get("allowBlank") in ("true", "1"):
        return True
    first = shifted(book, key, area, rule.findtext("{*}formula1"))
    if kind == "list":
        options = (
            shared.flatten([first])
            if first[0] == "range"
            else [("text", x) for x in book.calc.string(first).split(",")]
        )
        return any(book.calc.string(actual).casefold() == book.calc.string(v).casefold() for v in options)
    if kind == "custom":
        return bool(book.calc.numeric(first))
    if kind == "textLength":
        actual = number(len(book.calc.string(actual)))
    elif kind not in {"date", "time", "decimal", "whole"} or actual[0] != "number":
        return False
    if kind == "whole" and actual[1] != int(actual[1]):
        return False
    second = rule.findtext("{*}formula2")
    last = shifted(book, key, area, second) if second else None
    if last is None and rule.get("operator", "between") in ("between", "notBetween"):
        raise ValueError("入力規則の上限がありません。")
    return test_bound(actual, rule, scalar(first), scalar(last) if last is not None else BLANK)


def rules_for(book, sheet):
    root = book.pkg.trees[book.sheets[sheet]]
    return root.findall("{*}dataValidations/{*}dataValidation")


def validate_inputs(book, allow_warning):
    if not book.pkg.inputs:
        return
    by_sheet = {}
    for key in book.pkg.inputs:
        if key[0] not in by_sheet:
            root = book.pkg.trees[book.sheets[key[0]]]
            if root.find("{*}extLst/{*}ext/{*}dataValidations") is not None:
                raise ValueError("拡張入力規則の判定はExcelで確認してください。")
            by_sheet[key[0]] = rules_for(book, key[0])
        for rule in by_sheet[key[0]]:
            if not contains(rule.attrib["sqref"], key[1]) or validation(book, key, rule):
                continue
            style = rule.get("errorStyle", "stop")
            if style in {"warning", "information"} and allow_warning:
                continue
            info = rule.get("error", "入力規則に合いません。")
            tip = "警告を確認して再入力してください。" if style != "stop" else ""
            raise ValueError("!".join(key) + " の入力規則　" + info + tip)
        guard(book.pkg.start)
    book.pkg.inputs.clear()


def expression(source):
    value = limited(source.removeprefix("="), 8192)
    tokens(value)
    return value


def edit_validation(book, sheet, area, value, opts):
    root = book.pkg.edit(book.sheets[sheet])
    holder = ordered(root, "dataValidations", WORKSHEET)
    kind = choice(opts["rule"], VALIDATION)
    top, left, bottom, right = bounds(area)
    for rule in list(holder):
        if rule.get("sqref") == area:
            holder.remove(rule)
            continue
        for ref in rule.attrib["sqref"].split():
            a, b, c, d = bounds(ref, 1048576 * 16384)
            if a <= bottom and b <= right and c >= top and d >= left:
                raise ValueError("既存の入力規則の範囲と重なります。")
    if kind != "remove":
        entry = child(
            holder,
            "dataValidation",
            type=kind,
            sqref=area,
            allowBlank=integer(opts.get("blank", "0"), 0, 1),
            showErrorMessage=1,
            showInputMessage=1,
            errorStyle=choice(opts.get("level", "stop"), ("stop", "warning", "information")),
        )
        for key in ("prompt", "error", "promptTitle", "errorTitle"):
            if key in opts:
                entry.set(key, limited(opts[key], 32 if key.endswith("Title") else 255))
        if kind == "list" and value and not value.startswith(("=", '"')):
            value = '"' + limited(value, 253).replace('"', '""') + '"'
        child(entry, "formula1").text = expression(value)
        if kind not in {"list", "custom"}:
            op = choice(opts.get("operator", "between"), OPERATORS)
            entry.set("operator", op)
            if op in {"between", "notBetween"}:
                child(entry, "formula2").text = expression(opts["second"])
    if len(holder):
        holder.set("count", str(len(holder)))
    else:
        root.remove(holder)


def appearance_rule(book, rule, kind, value, opts):
    if kind == "cellIs":
        op = choice(opts.get("operator", "greaterThan"), OPERATORS)
        rule.set("operator", op)
        child(rule, "formula").text = expression(value)
        if op in ("between", "notBetween"):
            child(rule, "formula").text = expression(opts["second"])
    elif kind == "expression":
        child(rule, "formula").text = expression(value)
    elif kind == "top10":
        rule.set("rank", str(integer(value, 1, 1000)))
        rule.set("bottom", str(integer(opts.get("bottom", "0"), 0, 1)))
    fill = opts.get("color", "FFCF9E")
    if kind in {"colorScale", "dataBar", "iconSet"}:
        prop = child(rule, kind)
        if kind == "iconSet":
            prop.set(
                "iconSet", choice(opts.get("icons", "3TrafficLights1"), ("3Arrows", "3Symbols", "3TrafficLights1"))
            )
            for point in (0, 33, 67):
                child(prop, "cfvo", type="percent", val=point)
        else:
            child(prop, "cfvo", type="min")
            child(prop, "cfvo", type="max")
            if kind == "colorScale":
                shade(prop, "color", opts.get("low", "F5F9FF"))
            shade(prop, "color", fill)
    else:
        style = style_sheet(book)
        dxfs = ordered(style, "dxfs", STYLE_ORDER)
        diff = xml.Element(q(book.x, "dxf"))
        pattern = child(child(diff, "fill"), "patternFill")
        shade(pattern, "bgColor", fill)
        rule.set("dxfId", register(dxfs, diff))


def conditional(book, sheet, area, value, opts):
    root = book.pkg.edit(book.sheets[sheet])
    kind = choice(opts["rule"], FORMATS)
    bounds(area)
    priority = integer(opts.get("priority", "1"), 1, 65535)
    for group in list(root.findall("{*}conditionalFormatting")):
        for rule in list(group):
            index = int(rule.attrib["priority"])
            if index == priority and group.get("sqref") == area:
                group.remove(rule)
            elif kind != "remove" and index >= priority:
                rule.set("priority", str(index + 1))
        if not len(group):
            root.remove(group)
    if kind == "remove":
        return
    group = ordered(root, "conditionalFormatting", WORKSHEET, multiple=True)
    group.set("sqref", area)
    rule = child(group, "cfRule", type=kind, priority=priority, stopIfTrue=integer(opts.get("stop", "0"), 0, 1))
    appearance_rule(book, rule, kind, value, opts)


def statistics(book, sheet, area):
    items: list[tuple] = []
    for part in area.split():
        top, left, bottom, right = bounds(part, 20000)
        if len(items) + (bottom - top + 1) * (right - left + 1) > 20000:
            raise ValueError("条件付き書式の判定範囲を絞ってください。")
        items.extend(
            book.calc.cell((sheet, address(r, c))) for r in range(top, bottom + 1) for c in range(left, right + 1)
        )
    nums = sorted(item[1] for item in items if item[0] == "number")
    return Counter(items), nums


def gradient(book, rule, kind, values, n):
    group = rule.find("{*}" + kind)
    stops = group.findall("{*}cfvo")
    if any(s.get("type") not in ("min", "max", "percent", "num", "percentile") for s in stops):
        raise ValueError("色の境界をExcelで確認してください。")
    low = values[0]
    high = values[-1]
    ratio = float((n - low) / (high - low)) if low < high else 1
    if kind == "iconSet":
        thresholds = [float(n.get("val", "0")) / 100 for n in stops[1:]]
        return {"icon": "▼◆▲"[min(2, sum(ratio >= p for p in thresholds))]}
    colors = [rgb(book, n) for n in group.findall("{*}color")]
    if not all(colors) or not colors:
        raise ValueError("条件付き書式の色を確認できません。")
    if kind == "dataBar":
        return {"bar": round(ratio * 100), "barColor": colors[0]}
    offset = ratio * (len(colors) - 1)
    i = min(int(offset), len(colors) - 2)

    def channel(j):
        a, b = (int(c[j : j + 2], 16) for c in colors[i : i + 2])
        return round(a + (b - a) * (offset - i))

    return {"fill": "#" + "".join(f"{channel(j):02X}" for j in (1, 3, 5))}


def apply_rule(book, key, area, rule, stats):
    kind = rule.attrib["type"]
    item = book.calc.cell(key)
    if kind in {"cellIs", "expression"}:
        args = [shifted(book, key, area, n.text) for n in rule.findall("{*}formula")]
        matched = (
            bool(book.calc.numeric(args[0]))
            if kind == "expression"
            else test_bound(item, rule, args[0], args[1] if len(args) == 2 else BLANK)
        )
    else:
        if area not in stats:
            stats[area] = statistics(book, key[0], area)
        counts, numbers = stats[area]
        if kind in {"duplicateValues", "uniqueValues"}:
            matched = (counts[item] > 1) == (kind == "duplicateValues")
        elif item[0] != "number":
            return None
        elif kind == "top10":
            count = int(rule.attrib["rank"])
            if rule.get("percent") in {"true", "1"}:
                count = (count * len(numbers) + 99) // 100
            rank = min(len(numbers), count)
            matched = (
                item[1] <= numbers[rank - 1] if rule.get("bottom") in {"true", "1"} else item[1] >= numbers[-rank]
            )
        elif kind in {"dataBar", "iconSet", "colorScale"}:
            return gradient(book, rule, kind, numbers, item[1])
        else:
            raise ValueError("Excelで条件付き書式を確認してください。")
    if not matched:
        return None
    if "dxfId" not in rule.attrib:
        return {}
    root = styles_of(book)
    if root is None:
        raise ValueError("条件付き書式の定義がありません。")
    group = root.find("{*}dxfs")[int(rule.attrib["dxfId"])]
    color = rgb(book, group.find("{*}fill/{*}patternFill/{*}bgColor")) or rgb(
        book, group.find("{*}fill/{*}patternFill/{*}fgColor")
    )
    text = rgb(book, group.find("{*}font/{*}color"))
    return {k: v for k, v in {"fill": color, "color": text}.items() if v}


class Rules:
    def __init__(self, book, sheet):
        self.book = book
        self.sheet = sheet
        self.stats = {}
        self.validation = rules_for(book, sheet)
        root = book.pkg.trees[book.sheets[sheet]]
        self.formats = sorted(
            [
                (g.attrib["sqref"], rule)
                for g in root.findall("{*}conditionalFormatting")
                for rule in g.iterchildren("{*}cfRule")
            ],
            key=lambda item: int(item[1].get("priority", "0")),
        )
        if len(self.formats) + len(self.validation) > 2000:
            raise ValueError("このシートの規則が多すぎるため表示できません。")

    def view(self, ref):
        result = {}
        for rule in self.validation:
            if contains(rule.attrib["sqref"], ref):
                result["prompt"] = rule.get("prompt", "") or VALIDATION.get(rule.get("type"), "入力規則")
                if rule.get("type") == "list":
                    value = rule.findtext("{*}formula1", "")
                    if value.startswith('"'):
                        result["suggestions"] = value.strip('"').split(",")[:100]
        for area, rule in self.formats:
            if not contains(area, ref):
                continue
            try:
                current = apply_rule(self.book, (self.sheet, ref), area, rule, self.stats)
            except ValueError, IndexError, TypeError, KeyError, ArithmeticError:
                result["warning"] = "Excelで条件付き書式を確認してください。"
                continue
            if current is not None:
                result = current | result
                if rule.get("stopIfTrue") in {"true", "1"}:
                    break
        guard(self.book.pkg.start)
        return result
