"""テーブルの名前、構造化参照、列定義と明細をまとめて更新する。"""

import re

from lxml import etree as xml

from packages.model.src.office_arrays import native_formula
from packages.model.src.office_book import positions
from packages.model.src.office_clipboard import literal, parse_rows, restore, snapshot
from packages.model.src.office_create import ADDRESS, address, bounds, child, coords
from packages.model.src.office_elements import WORKSHEET, choice, integer, limited, ordered, part_name
from packages.model.src.office_formula import BLANK, NAME, qualifier, rewrite, tokens
from packages.model.src.office_functions import sort_key
from packages.model.src.office_package import SHEET, guard, local, q

SUBTOTAL = {"average": 101, "countNums": 102, "count": 103, "max": 104, "min": 105, "product": 106, "sum": 109}
ACTIONS = {
    "rename": "テーブル名を変更",
    "column": "列名を変更",
    "formula": "計算列を設定",
    "append": "末尾に明細を追加",
    "delete": "末尾の明細を削除",
    "resize": "範囲を変更",
    "style": "スタイルを変更",
    "total": "集計行を設定",
    "noTotal": "集計行を解除",
}
FORMULAS = tuple(
    "{*}" + tag
    for tag in (
        "f",
        "formula",
        "formula1",
        "formula2",
        "definedName",
        "calculatedColumnFormula",
        "totalsRowFormula",
    )
)


def check_name(book, name):
    if (
        not re.fullmatch(NAME, name)
        or ADDRESS.fullmatch(name.upper())
        or name.casefold() in {"r", "c", "true", "false"}
    ):
        raise ValueError("テーブル名はセル番地や予約語以外の名前にしてください。")
    if name.casefold() in {key.casefold() for key in book.tables} or (None, name.upper()) in book.names:
        raise ValueError("同じ名前が使用されています。")
    return limited(name)


def check_header(text):
    if re.search(r"[\[\]#,@'\r\n]", text):
        raise ValueError("列名に構造化参照の予約文字を使用できません。")
    return limited(text)


def style(table, name):
    if not re.fullmatch(
        r"TableStyle(?:Light(?:[1-9]|1[0-9]|2[01])|Medium(?:[1-9]|1[0-9]|2[0-8])|Dark(?:[1-9]|1[01]))", name
    ):
        raise ValueError("Excelの組み込みテーブルスタイルを指定してください。")
    element = ordered(
        table, "tableStyleInfo", ["autoFilter", "sortState", "tableColumns", "tableStyleInfo", "extLst"]
    )
    element.set("name", name)
    if "showRowStripes" not in element.attrib:
        element.set("showRowStripes", "1")


def check_area(book, sheet, area, own=None):
    top, left, bottom, right = bounds(area)
    if top == bottom:
        raise ValueError("見出しと明細を選択してください。")
    for name, (tab, ref, _, _) in book.tables.items():
        a, b, c, d = bounds(ref)
        if tab == sheet and name != own and not (a > bottom or b > right or c < top or d < left):
            raise ValueError("他のテーブルと重なる範囲です。")
    root = book.pkg.trees[book.sheets[sheet]]
    for node in root.findall("{*}mergeCells/{*}mergeCell"):
        a, b, c, d = bounds(node.attrib["ref"])
        if not (a > bottom or b > right or c < top or d < left):
            raise ValueError("結合セルを含むテーブルは作成できません。")
    return top, left, bottom, right


def create(book, sheet, area, name, opts):
    check_name(book, name)
    pkg = book.pkg
    source = book.sheets[sheet]
    top, left, _, right = check_area(book, sheet, area)
    labels = []
    for c in range(left, right + 1):
        key = sheet, address(top, c)
        item = book.values.get(key, BLANK)
        if key in book.formulas or item[0] != "text":
            raise ValueError("見出しは文字列で入力してください。")
        labels.append(check_header(item[1]))
    if len({name.casefold() for name in labels}) != len(labels):
        raise ValueError("列名が重複しています。")
    idx = 1 + max((int(t.attrib["id"]) for t in pkg.trees.values() if local(t) == "table"), default=0)
    root = xml.Element(
        q(book.x, "table"),
        nsmap={None: book.x},
        id=str(idx),
        name=name,
        displayName=name,
        ref=area,
        totalsRowShown="0",
    )
    child(root, "autoFilter", ref=area)
    cols = child(root, "tableColumns", count=len(labels))
    for i, label in enumerate(labels, 1):
        child(cols, "tableColumn", id=i, name=label)
    style(root, opts.get("style", "TableStyleMedium2"))
    rid = pkg.attach(source, part_name(pkg, "tables/", "table"), root, SHEET + "table+xml", "table")
    parts = ordered(pkg.edit(source), "tableParts", WORKSHEET)
    child(parts, "tablePart").set(book.rid, rid)
    parts.set("count", str(len(parts)))


def table_part(book, sheet, name):
    for path in book.pkg.targets(book.sheets[sheet], "table"):
        if book.pkg.trees[path].attrib["displayName"] == name:
            return path
    raise ValueError("選択シートのテーブル名を確認してください。")


def formula_parts(book):
    for path, root in book.pkg.trees.items():
        for node in root.iter(*FORMULAS):
            if node.text:
                yield path, node, node.text
        guard(book.pkg.start)


def revise_structure(expr, table, new_name, old_header, new_header, own):
    if "[" not in expr:
        return expr
    if new_name:
        return rewrite(expr, table=(table, new_name))
    chunks = []
    previous = 0
    for kind, text, start, end in tokens(expr):
        chunks.append(expr[previous:start])
        before, _, parts = text.partition("[")
        if kind == "table" and (before.casefold() == table.casefold() or not before and own):
            text = (
                before
                + "["
                + re.sub(
                    r"(?:(?<=\[)|(?<=@)|^)" + re.escape(old_header) + r"(?=\])",
                    lambda _: new_header,
                    parts,
                    flags=re.I,
                )
            )
        chunks.append(text)
        previous = end
    return "".join(chunks) + expr[previous:]


def rename(book, sheet, table, value, index):
    name = table.attrib["displayName"]
    part = table_part(book, sheet, name)
    heading = replacement = new_name = ""
    if index is not None:
        columns = table.find("{*}tableColumns")
        heading = columns[index].attrib["name"]
        replacement = check_header(value)
        if any(n.get("name").casefold() == replacement.casefold() for n in columns):
            raise ValueError("この列名は既に使用されています。")
        columns[index].set("name", replacement)
        top, left, _, _ = bounds(table.attrib["ref"])
        book.put((sheet, address(top, left + index)), replacement, "text")
    else:
        new_name = check_name(book, value)
        for root_path, tree in book.pkg.trees.items():
            for ref in tree.iter("{*}worksheetSource"):
                if ref.get("name") == name:
                    book.pkg.edit(root_path)
                    ref.set("name", new_name)
        table.attrib.update({"name": new_name, "displayName": new_name})
    for path, node, text in formula_parts(book):
        own = path == part
        if path == book.sheets[sheet] and local(node.getparent()) == "c":
            a, b, c, d = bounds(table.attrib["ref"])
            row, col = coords(node.getparent().attrib["r"])
            own = a <= row <= c and b <= col <= d
        changed = revise_structure(text, name, new_name, heading, replacement, own)
        if changed != text:
            book.pkg.edit(path)
            node.text = changed


def extend_range(expr, sheet, shape, bottom, local_sheet):
    if ":" not in expr or not re.search(r"\d:\$?[A-Z]", expr, re.I):
        return expr
    top, left, end, right = shape
    parts = tokens(expr)
    values = []
    previous = 0
    for i, (kind, text, start, stop) in enumerate(parts):
        values.append(expr[previous:start])
        if kind == "cell" and i >= 2 and parts[i - 1][1] == ":" and parts[i - 2][0] == "cell":
            tab = qualifier(parts[i - 3][1]) if i >= 3 and parts[i - 3][0] == "qualifier" else local_sheet
            a, b = coords(parts[i - 2][1])
            c, d = coords(text)
            if tab == sheet and a in {top, top + 1} and c == end and left <= b <= d <= right:
                text = re.sub(r"[0-9]+$", str(bottom), text)
        values.append(text)
        previous = stop
    return "".join(values) + expr[previous:]


def resize(book, sheet, table, last):
    area = table.attrib["ref"]
    top, left, bottom, right = bounds(area)
    total = int(table.get("totalsRowCount", "0"))
    if last <= top:
        raise ValueError("明細を1行以上残してください。")
    start = address(top, left) + ":"
    new_area = start + address(last + total, right)
    check_area(book, sheet, new_area, table.attrib["displayName"])
    shape = top, left, bottom - total, right
    sheets = {p: s for s, p in book.sheets.items()}
    for path, node, text in formula_parts(book):
        updated = extend_range(text, sheet, shape, last, sheets.get(path))
        if updated != text:
            book.pkg.edit(path)
            node.text = updated
    for path, root in book.pkg.trees.items():
        for source in root.iter("{*}worksheetSource"):
            if source.get("sheet") == sheet and source.get("ref") == area:
                book.pkg.edit(path)
                source.set("ref", start + address(last, right))
    page = book.pkg.edit(book.sheets[sheet])
    for node in page.iter("{*}dataValidation", "{*}conditionalFormatting"):
        if "sqref" in node.attrib:
            node.set("sqref", extend_range(node.attrib["sqref"], sheet, shape, last, sheet))
    table.set("ref", new_area)
    auto = table.find("{*}autoFilter")
    if auto is not None:
        auto.set("ref", start + address(last, right))


def ensure_free(book, sheet, row, left, right):
    for col in range(left, right + 1):
        key = sheet, address(row, col)
        if key in book.values or key in book.formulas:
            raise ValueError("表を広げる先に値または式があります。")


def clear_row(book, sheet, row, left, right):
    for c in range(left, right + 1):
        book.put((sheet, address(row, c)), "", "blank")
        book.pkg.inputs.discard((sheet, address(row, c)))


def totals(book, sheet, table, column, method):
    top, left, bottom, right = bounds(table.attrib["ref"])
    has_total = int(table.get("totalsRowCount", "0"))
    columns = table.findall("{*}tableColumns/{*}tableColumn")
    if not method:
        if not has_total:
            raise ValueError("集計行がありません。")
        for field in columns:
            field.attrib.pop("totalsRowFunction", None)
            field.attrib.pop("totalsRowLabel", None)
            for element in field.findall("{*}totalsRowFormula"):
                field.remove(element)
        clear_row(book, sheet, bottom, left, right)
        table.set("totalsRowCount", "0")
        table.set("totalsRowShown", "0")
        table.set("ref", address(top, left) + ":" + address(bottom - 1, right))
        return
    choice(method, SUBTOTAL)
    if not has_total:
        bottom += 1
        ensure_free(book, sheet, bottom, left, right)
        check_area(book, sheet, address(top, left) + ":" + address(bottom, right), table.attrib["displayName"])
        table.set("totalsRowCount", "1")
        table.set("totalsRowShown", "1")
        table.set("ref", address(top, left) + ":" + address(bottom, right))
        if column != 0:
            columns[0].set("totalsRowLabel", "合計")
            book.put((sheet, address(bottom, left)), "合計", "text")
    item = columns[column]
    item.attrib.pop("totalsRowLabel", None)
    item.set("totalsRowFunction", method)
    reference = table.attrib["displayName"] + "[" + item.attrib["name"] + "]"
    book.put((sheet, address(bottom, column + left)), f"=SUBTOTAL({SUBTOTAL[method]},{reference})", "formula")


def calculate(book, sheet, table, index, source):
    top, left, bottom, _ = bounds(table.attrib["ref"])
    field = table.find("{*}tableColumns")[index]
    expr, _ = native_formula(source.removeprefix("="), table.attrib["displayName"])
    formula = ordered(
        field, "calculatedColumnFormula", ["calculatedColumnFormula", "totalsRowFormula", "xmlColumnPr", "extLst"]
    )
    formula.text = expr
    for i in range(top + 1, bottom + 1 - int(table.get("totalsRowCount", "0"))):
        book.put((sheet, address(i, left + index)), "=" + rewrite(expr, shift=(i - top - 1, 0)), "formula")


def move_total(book, sheet, table, destination):
    if table.get("totalsRowCount") != "1":
        return
    _, left, bottom, right = bounds(table.attrib["ref"])
    for col in range(left, right + 1):
        old = sheet, address(bottom, col)
        restore(book, (sheet, address(destination, col)), snapshot(book, old), "all")
    clear_row(book, sheet, bottom, left, right)


def append(book, sheet, table, value):
    top, left, bottom, right = bounds(table.attrib["ref"])
    end = bottom - int(table.get("totalsRowCount", "0"))
    ensure_free(book, sheet, bottom + 1, left, right)
    rows = parse_rows(value)
    if len(rows) != 1 or len(rows[0]) > right - left + 1:
        raise ValueError("追記はテーブルの列数以内で1行ずつ指定してください。")
    if end > top:
        move_total(book, sheet, table, bottom + 1)
    for i, field in enumerate(table.find("{*}tableColumns")):
        key = sheet, address(end + 1, left + i)
        previous = sheet, address(end, left + i)
        text = rows[0][i] if i < len(rows[0]) else ""
        formula = field.findtext("{*}calculatedColumnFormula")
        if formula:
            text = "=" + rewrite(formula, shift=(end - top, 0))
        elif not text and previous in book.formulas:
            text = "=" + rewrite(book.formulas[previous], shift=(1, 0))
        elif text.startswith("="):
            text = "'" + text
        kind, item = literal(text, True)
        book.put(key, item, kind)
        if previous in book.cells and book.cells[previous].get("s"):
            book.cells[key].set("s", book.cells[previous].attrib["s"])
    resize(book, sheet, table, end + 1)


def change(book, sheet, name, value, opts):
    table = book.pkg.edit(table_part(book, sheet, name))
    action = choice(opts["action"], ACTIONS)
    top, left, bottom, right = bounds(table.attrib["ref"])
    index = integer(opts.get("column", "1"), 1, right - left + 1) - 1
    if action in {"rename", "column"}:
        rename(book, sheet, table, value, index if action == "column" else None)
    elif action == "style":
        style(table, value)
    elif action == "formula":
        calculate(book, sheet, table, index, value)
    elif action == "append":
        append(book, sheet, table, value)
    elif action == "delete":
        end = bottom - int(table.get("totalsRowCount", "0"))
        from packages.model.src.office_notes import relocate

        relocate(book, sheet, {address(end, c): None for c in range(left, right + 1)})
        if end < bottom:
            relocate(book, sheet, {address(bottom, c): address(end, c) for c in range(left, right + 1)})
        clear_row(book, sheet, end, left, right)
        move_total(book, sheet, table, end)
        resize(book, sheet, table, end - 1)
    elif action == "resize":
        a, b, last, d = bounds(value)
        if (a, b, d) != (top, left, right) or table.get("totalsRowCount") == "1":
            raise ValueError("集計行を外し、明細の最終行を変更してください。")
        resize(book, sheet, table, last)
    else:
        totals(book, sheet, table, index, opts.get("aggregate", "sum") if action == "total" else "")


def sort_column(column):
    return lambda row: sort_key(row[column]["item"])


def reorder(book, sheet, target, value, opts):
    if target in book.tables:
        table = book.pkg.edit(table_part(book, sheet, target))
        a, b, end, d = bounds(table.attrib["ref"])
        end -= int(table.get("totalsRowCount", "0"))
        area = address(a + 1, b) + ":" + address(end, d)
    else:
        table = None
        area = target
    grid = positions(area, 20000)
    fields = [integer(abs(int(spec)), 1, len(grid[0])) * (1 if int(spec) > 0 else -1) for spec in value.split(",")]
    book.evaluate(explicit=True)
    rows = [row for row in grid if not opts.get("visible") or not book.hidden_position((sheet, row[0]))]
    records = [[snapshot(book, (sheet, ref)) for ref in row] for row in rows]
    dedup = opts.get("unique")
    if dedup:
        if opts.get("visible"):
            raise ValueError("重複削除の前に絞り込みを解除してください。")
        used = set()
        keep = []
        for record in records:
            key = tuple(sort_key(record[abs(index) - 1]["item"]) for index in fields)
            if key not in used:
                used.add(key)
                keep.append(record)
        records = keep
    else:
        for field in reversed(fields):
            records.sort(key=sort_column(abs(field) - 1), reverse=field < 0)
    mapping: dict[str, str | None] = {ref: None for row in rows for ref in row}
    for r, row in enumerate(rows):
        if r >= len(records):
            for ref in row:
                book.put((sheet, ref), "", "blank")
                book.pkg.inputs.discard((sheet, ref))
            continue
        for ref, source in zip(row, records[r], strict=True):
            restore(book, (sheet, ref), source, "all")
            mapping[source["origin"]] = ref
        guard(book.pkg.start)
    if dedup and table is not None and len(records) < len(rows):
        bottom = coords(rows[len(records) - 1][0])[0]
        move_total(book, sheet, table, bottom + 1)
        resize(book, sheet, table, bottom)
    return mapping
