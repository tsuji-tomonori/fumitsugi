"""シートとテーブルの抽出条件を、手作業で隠した行と分離する。"""

from datetime import date
from decimal import Decimal

from lxml import etree as xml

from packages.model.src.office_create import address, bounds, child, quoted
from packages.model.src.office_elements import WORKBOOK, WORKSHEET, choice, integer, ordered
from packages.model.src.office_formula import BLANK
from packages.model.src.office_functions import from_serial, sort_key
from packages.model.src.office_package import guard, local, q
from packages.model.src.office_styles import STYLE_ORDER, appearance, register, rgb, shade, style_sheet, styles_of

FILTERS = {
    "value": "値の一覧",
    "blank": "空欄",
    "date": "年月日",
    "top": "上位件数",
    "bottom": "下位件数",
    "color": "塗りつぶし色",
    "clear": "列の解除",
    "all": "すべて解除",
}
MARK = "_FumitsugiManualRows"


def sources(book, sheet):
    pkg = book.pkg
    path = book.sheets[sheet]
    for name in [path, *pkg.targets(path, "table")]:
        root = pkg.trees[name]
        holder = root.find("{*}autoFilter")
        if holder is not None and holder.find("{*}filterColumn") is not None:
            yield name, holder


def date_match(book, item, parts):
    if item[0] == "number":
        iso = from_serial(item[1], book.since1904)
    elif item[0] == "date":
        iso = item[1][:10]
    else:
        return False
    y, m, d = map(int, iso.split("-"))
    return all(k not in parts or int(parts[k]) == n for k, n in (("year", y), ("month", m), ("day", d)))


def excluded(book, sheet, area, column):
    top, left, bottom, right = bounds(area)
    col = left + integer(column.get("colId"), 0, right - left)
    kind = local(column[0])
    test = column[0]
    cells = {r: book.values.get((sheet, address(r, col)), BLANK) for r in range(top + 1, bottom + 1)}
    if kind == "filters":
        include_blank = test.get("blank") in {"1", "true"}
        selected = {n.attrib["val"].casefold() for n in test.findall("{*}filter")}
        groups = test.findall("{*}dateGroupItem")
        return {
            row
            for row, item in cells.items()
            if not (
                (include_blank and item in (BLANK, ("text", "")))
                or book.calc.string(item).casefold() in selected
                or any(date_match(book, item, n.attrib) for n in groups)
            )
        }
    if kind == "top10":
        reverse = test.get("top", "1") not in {"false", "0"}
        values = sorted([item for item in cells.values() if item[0] == "number"], key=sort_key, reverse=reverse)
        count = int(Decimal(test.attrib["val"]))
        if test.get("percent") in {"true", "1"}:
            count = (count * len(values) + 99) // 100
        allowed = set(values[:count])
        return {row for row, item in cells.items() if item not in allowed}
    if kind == "colorFilter":
        styles = styles_of(book)
        if styles is None:
            raise ValueError("色フィルターの参照先がありません。")
        dxf = styles.find("{*}dxfs")[int(test.attrib["dxfId"])]
        fill = test.get("cellColor", "1") not in {"false", "0"}
        code = rgb(book, dxf.find("{*}fill/{*}patternFill/{*}fgColor" if fill else "{*}font/{*}color"))
        if not code or len(cells) > 20000:
            raise ValueError("色フィルターを確認できません。")
        return {
            r
            for r, item in cells.items()
            if appearance(book, (sheet, address(r, col)), "", item).get("fill" if fill else "color") != code
        }
    raise ValueError("この抽出条件はExcelで再適用してください。")


def filtered_rows(book):
    excluded_rows: set[tuple[str, int]] = set()
    for sheet in book.sheets:
        for _, source in sources(book, sheet):
            area = source.attrib["ref"]
            for column in source.findall("{*}filterColumn"):
                excluded_rows.update((sheet, r) for r in excluded(book, sheet, area, column))
                guard(book.pkg.start)
    return excluded_rows


def load_filters(book):
    try:
        book.filtered = filtered_rows(book)
    except (ValueError, LookupError, ArithmeticError) as error:
        book.pkg.warn(book.pkg.main, str(error) if isinstance(error, ValueError) else "抽出条件を判定できません。")
    book.calc.filtered = book.filtered


def manual(book, sheet):
    marker = book.names.get((sheet, MARK.upper()), "")
    return {int(span.rsplit("$", 1)[-1]) for span in marker.split(",") if span}


def set_manual(book, sheet, rows):
    root = book.pkg.edit(book.pkg.main)
    index = str(list(book.sheets).index(sheet))
    names = ordered(root, "definedNames", WORKBOOK)
    for entry in list(names):
        if entry.get("localSheetId") == index and entry.get("name") == MARK:
            names.remove(entry)
    if rows:
        expression = ",".join(quoted(sheet) + "$A$" + str(row) for row in sorted(rows))
        if len(expression) > 8192:
            raise ValueError("非表示行の記録が多すぎます。")
        child(names, "definedName", name=MARK, localSheetId=index, hidden=1).text = expression
    if not len(names):
        root.remove(names)


def apply_filters(book, prior):
    current = filtered_rows(book)
    if prior == current:
        return False
    for sheet in {s for s, _ in current ^ prior}:
        kept = manual(book, sheet)
        shadowed = {row for s, row in current & (book.hidden - prior) if s == sheet}
        if shadowed:
            set_manual(book, sheet, kept | shadowed)
            kept.update(shadowed)
        book.pkg.edit(book.sheets[sheet])
        for s, row in current ^ prior:
            if s != sheet:
                continue
            if (s, row) not in book.rows:
                book.ensure_cell((s, address(row, 1)))
            element = book.rows[s, row]
            if (s, row) in current or row in kept:
                element.set("hidden", "1")
            else:
                element.attrib.pop("hidden", None)
        if kept and not any(s == sheet for s, _ in current):
            set_manual(book, sheet, set())
    return True


def find_holder(book, sheet, target):
    pkg = book.pkg
    path = book.sheets[sheet]
    for part in pkg.targets(path, "table"):
        table = pkg.trees[part]
        if table.get("displayName") == target:
            pkg.edit(part)
            holder = ordered(
                table, "autoFilter", ["autoFilter", "sortState", "tableColumns", "tableStyleInfo", "extLst"]
            )
            a, b, c, d = bounds(table.attrib["ref"])
            holder.set("ref", address(a, b) + ":" + address(c - int(table.get("totalsRowCount", "0")), d))
            return holder
    bounds(target)
    holder = ordered(pkg.edit(path), "autoFilter", WORKSHEET)
    if len(holder) and holder.get("ref") != target:
        raise ValueError("現在の抽出を解除してから範囲を変更してください。")
    holder.set("ref", target)
    return holder


def configure(book, sheet, target, value, opts):
    holder = find_holder(book, sheet, target)
    mode = choice(opts["filter"], FILTERS)
    _, left, _, right = bounds(holder.attrib["ref"])
    index = str(integer(opts.get("column", "1"), 1, right - left + 1) - 1)
    for entry in list(holder):
        if local(entry) == "filterColumn" and (entry.get("colId") == index or mode == "all"):
            holder.remove(entry)
    root = book.pkg.edit(book.sheets[sheet])
    prop = ordered(root, "sheetPr", WORKSHEET)
    if mode in {"clear", "all"}:
        if not any(sources(book, sheet)):
            prop.attrib.pop("filterMode", None)
        return
    prop.set("filterMode", "1")
    column = ordered(holder, "filterColumn", ["filterColumn", "sortState", "extLst"], multiple=True)
    column.set("colId", index)
    if mode in {"top", "bottom"}:
        child(column, "top10", top=int(mode == "top"), val=integer(value, 1, 500))
    elif mode == "color":
        diff = xml.Element(q(book.x, "dxf"))
        shade(child(child(diff, "fill"), "patternFill", patternType="solid"), "fgColor", value)
        records = ordered(style_sheet(book), "dxfs", STYLE_ORDER)
        child(column, "colorFilter", dxfId=register(records, diff), cellColor=1)
    else:
        choices = child(column, "filters")
        if mode == "blank":
            choices.set("blank", "1")
        elif mode == "date":
            parts = list(map(int, value.split("-")))
            date(*(parts + [1] * (3 - len(parts))))
            values = dict(zip(["year", "month", "day"], parts, strict=False))
            child(choices, "dateGroupItem", dateTimeGrouping=list(values)[-1], **values)
        else:
            for label in value.split(","):
                child(choices, "filter", val=label)
