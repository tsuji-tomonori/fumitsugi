"""Excel の検索順、行列選択、条件付き集計の参照を扱う。"""

import re
from decimal import Decimal

from packages.model.src import spreadsheet_functions as shared
from packages.model.src.office_create import address, bounds
from packages.model.src.office_functions import array, number
from packages.model.src.spreadsheet_formula import FormulaLimit, fault

NUMERIC = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"


def checked(value):
    if value[0] == "error":
        fault(value[1], "入力値にエラーがあります。")
    return value


def matches(ctx, item, wanted):
    if item[0] == "error" and wanted[0] == "text":
        return shared.criterion(ctx, ("text", item[1]), wanted)
    if item[0] == "text" and wanted[0] in {"number", "text"}:
        value = ctx.string(wanted)
        if match := re.fullmatch(r"(=|<>|<=?|>=?)?(" + NUMERIC + ")", value):
            if match[1] in {None, "="} and re.fullmatch(NUMERIC, item[1]):
                return Decimal(item[1]) == Decimal(match[2])
            return match[1] == "<>"
    return shared.criterion(ctx, item, wanted)


def target(ctx, node, criteria, depth):
    """SUMIF と AVERAGEIF の集計先は、左上から条件範囲と同じ大きさを使う。"""
    if node[0] not in {"cell", "range"}:
        return ctx.argument(node, depth)
    rows = shared.matrix(criteria)
    top, left, _, _ = bounds(node[2])
    try:
        last = address(top + len(rows) - 1, left + len(rows[0]) - 1)
    except ValueError:
        return fault("#REF!", "集計範囲がシートの外に出ます。")
    return ctx.range(ctx.resolve(node[1]), address(top, left) + ":" + last, errors=True)


def coordinates(ctx, nodes, depth, height, width, reference):
    row = int(ctx.numeric(ctx.evaluate(nodes[1], depth + 1)))
    if len(nodes) == 3:
        col = int(ctx.numeric(ctx.evaluate(nodes[2], depth + 1)))
    elif height == 1:
        row, col = 1, row
    elif width == 1:
        col = 1
    elif reference:
        return fault("#REF!", "複数の行と列を含む範囲には列番号も指定してください。")
    else:
        col = 0
    if min(row, col) < 0:
        fault("#VALUE!", "行番号と列番号は0以上にしてください。")
    if row > height or col > width:
        fault("#REF!", "指定した行または列が参照範囲を超えています。")
    return row, col


def index(ctx, nodes, depth):
    source = nodes[0]
    reference = source[0] in {"range", "cell"}
    if reference:
        top, left, bottom, right = bounds(source[2])
        height, width = bottom - top + 1, right - left + 1
        row, col = coordinates(ctx, nodes, depth, height, width, True)
        if row:
            top = bottom = top + row - 1
        if col:
            left = right = left + col - 1
        start = address(top, left)
        sheet = ctx.resolve(source[1])
        if top == bottom and left == right:
            return ctx.cell((sheet, start))
        area = start + ":" + address(bottom, right)
        selected = ctx.range(sheet, area, errors=True)
        selected[1]["intersection"] = ("range", sheet, area)
        return selected
    data = shared.matrix(ctx.evaluate(source, depth + 1))
    row, col = coordinates(ctx, nodes, depth, len(data), len(data[0]), False)
    if row:
        data = [data[row - 1]]
    if col:
        data = [[r[col - 1]] for r in data]
    if len(data) == len(data[0]) == 1:
        return checked(data[0][0])
    selected = array(data)
    selected[1]["intersection"] = None
    return selected


def implicit(ctx, value) -> tuple:
    if value[0] == "range" and "intersection" in value[1]:
        ref = value[1]["intersection"]
        return ctx.intersection(ref, 0) if ref else value[1]["matrix"][0][0]
    return value


def locate(ctx, needle, values, direction):
    if not direction:
        wildcard = needle[0] == "text" and any(c in needle[1] for c in "*?~")
        return shared.lookup_index(ctx, needle, values, 2 if wildcard else 0)
    chosen = None
    previous = None
    for i, item in enumerate(values):
        ctx.spend()
        order = shared.comparison(ctx, item, needle)
        if order is None:
            continue
        if previous is not None and shared.comparison(ctx, previous, item) * direction > 0:
            raise FormulaLimit("近似検索の並び順を確認してください。")
        previous = item
        if order * direction > 0:
            if chosen is None:
                return None
            continue
        if order == 0 and direction < 0:
            return i
        chosen = i
    return chosen


def lookup(ctx, name, nodes, depth):
    if name == "INDEX":
        return index(ctx, nodes, depth)
    args = [ctx.argument(node, depth) for node in nodes]
    needle = checked(args[0])
    if name == "MATCH":
        values = shared.vector(ctx, checked(args[1]))
        mode = ctx.numeric(args[2]) if len(args) == 3 else 1
        pos = locate(ctx, needle, values, mode)
        if pos is not None:
            return number(pos + 1)
    else:
        rows = shared.matrix(checked(args[1]))
        col = int(ctx.numeric(args[2]))
        if col < 1:
            fault("#VALUE!", "列番号は1以上にしてください。")
        if col > len(rows[0]):
            fault("#REF!", "指定した列が参照範囲を超えています。")
        approximate = len(args) < 4 or shared.truth(ctx, checked(args[3]))
        pos = locate(ctx, needle, [r[0] for r in rows], 1 if approximate else 0)
        if pos is not None:
            return checked(rows[pos][col - 1])
    fault("#N/A", "一致する検索値がありません。")
