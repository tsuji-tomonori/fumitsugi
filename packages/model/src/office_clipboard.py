"""一括貼付、連続データ、並べ替えで使う変更前のセルと行。"""

import csv
import re
from copy import deepcopy
from io import StringIO

from packages.model.src.office_book import as_value, positions
from packages.model.src.office_create import address, bounds, coords
from packages.model.src.office_elements import choice
from packages.model.src.office_formula import BLANK, number, rewrite, string
from packages.model.src.office_package import guard
from packages.model.src.office_paste import excel_table
from packages.model.src.office_styles import format_cells, merge

PASTE = {
    "values": "値だけ",
    "all": "書式・数式・結合を含む",
    "formulas": "数式と値",
    "formats": "書式だけ",
    "add": "加算",
    "subtract": "減算",
    "multiply": "乗算",
    "divide": "除算",
}
ARITHMETIC = {"add": "+", "subtract": "-", "multiply": "*", "divide": "/"}


def literal(text, allow_formula=False):
    if not text:
        return "blank", ""
    if text.startswith("'"):
        return "text", text[1:]
    if allow_formula and text.startswith("="):
        return "formula", text
    if re.fullmatch(r"[+-]?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?", text) and sum(c.isdecimal() for c in text) <= 15:
        return "number", text
    return "text", text


def parse_rows(text, delimiter="\t"):
    if len(delimiter) != 1 or not text or len(text) > 32767:
        raise ValueError("区切り文字と貼り付ける内容を確認してください。")
    try:
        data = list(csv.reader(StringIO(text), delimiter=delimiter, strict=True))
    except csv.Error as exc:
        raise ValueError("区切り文字か引用符を確認してください。") from exc
    width = max(len(row) for row in data)
    if not width or len(data) * width > 5000:
        raise ValueError("貼り付けるセル数を確認してください。")
    return [row + [""] * (width - len(row)) for row in data]


def snapshot(book, key):
    original = book.cells.get(key)
    item = book.calc.cell(key)
    return {
        "item": item,
        "formula": book.formulas.get(key),
        "origin": key[1],
        "style": original.get("s") if original is not None else None,
        "rich": deepcopy(original) if original is not None and original.get("t") in ("inlineStr", "s") else None,
    }


def source_grid(book, sheet, opts, value, mode):
    area = opts.get("source")
    if area:
        source = opts.get("sheet", sheet)
        if source not in book.sheets:
            raise ValueError("コピー元のシートがありません。")
        book.evaluate(explicit=True)
        return [
            [
                snapshot(book, (source, ref))
                for ref in row
                if not opts.get("visible") or not book.hidden_position((source, ref))
            ]
            for row in positions(area)
        ]
    if mode == "formats":
        raise ValueError("書式のコピー元を指定してください。")
    result = []
    for row in parse_rows(value):
        line = []
        for part in row:
            kind, text = literal(part, mode in {"all", "formulas"})
            item = number(text) if kind == "number" else BLANK if kind == "blank" else string(text)
            line.append(dict(item=item, formula=text[1:] if kind == "formula" else None, style=None, rich=None))
        result.append(line)
    return result


def restore(book, key, sample, mode, skip=False):
    item = sample["item"]
    if skip and item == BLANK:
        return
    if mode != "formats":
        formula = sample["formula"]
        if mode in ARITHMETIC:
            current = book.calc.cell(key)
            item = book.calc.binary(ARITHMETIC[mode], current, item)
        if mode in {"all", "formulas"} and formula:
            if "origin" in sample:
                row, col = coords(sample["origin"])
                r, c = coords(key[1])
                formula = rewrite(formula, shift=(r - row, c - col))
            book.put(key, "=" + formula, "formula")
        elif item[0] in ("boolean", "text", "blank", "number"):
            book.put(key, as_value(item), item[0])
        else:
            raise ValueError("貼り付ける値の型を確認してください。")
    if mode in {"formats", "all"} and "origin" in sample:
        cell = book.ensure_cell(key)
        if sample["style"] is None:
            cell.attrib.pop("s", None)
        else:
            cell.set("s", sample["style"])
        if mode == "all" and sample["rich"] is not None:
            source = sample["rich"]
            cell.set("t", source.attrib["t"])
            for node in list(cell):
                cell.remove(node)
            for item_node in source:
                cell.append(deepcopy(item_node))


def move_merges(book, source, area, sheet, target, transpose):
    a, b, c, d = bounds(area)
    i, j = coords(target)
    for node in book.pkg.trees[book.sheets[source]].findall("{*}mergeCells/{*}mergeCell"):
        top, left, bottom, right = bounds(node.attrib["ref"])
        if top > c or left > d or bottom < a or right < b:
            continue
        if not (a <= top <= bottom <= c and b <= left <= right <= d):
            raise ValueError("結合範囲の一部だけをコピーできません。")
        if transpose:
            dest = address(i + left - b, j + top - a) + ":" + address(i + right - b, j + bottom - a)
        else:
            dest = address(i + top - a, j + left - b) + ":" + address(i + bottom - a, j + right - b)
        merge(book, sheet, dest, "merge")


def paste(book, sheet, target, value, opts):
    mode = choice(opts.get("mode", "values"), PASTE)
    r, c = coords(target)
    if opts.get("html") and not opts.get("source"):
        for (i, j), (text, formula, styles, h, w) in excel_table(value).items():
            if w == 0:
                continue
            if opts.get("transpose"):
                i, j, h, w = j, i, w, h
            start = address(r + i, c + j)
            if mode != "formats" and (text or formula or not opts.get("skip")):
                allow_formula = mode in {"formulas", "all"}
                kind, content = literal((formula if allow_formula else "") or text, allow_formula)
                item = number(content) if kind == "number" else BLANK if kind == "blank" else string(content)
                sample = dict(item=item, formula=content[1:] if kind == "formula" else None)
                restore(book, (sheet, start), sample, mode)
            if mode in ("all", "formats"):
                if styles:
                    format_cells(book, sheet, start, "", styles)
                if w * h > 1 and mode == "all":
                    merge(book, sheet, start + ":" + address(r + i + h - 1, c + j + w - 1), "merge")
            guard(book.pkg.start)
        return
    data = [row for row in source_grid(book, sheet, opts, value, mode) if row]
    if not data:
        raise ValueError("コピーできる表示セルがありません。")
    if opts.get("transpose"):
        data = [list(row) for row in zip(*data, strict=True)]
    for i, row in enumerate(data):
        for j, item in enumerate(row):
            restore(book, (sheet, address(r + i, c + j)), item, mode, opts.get("skip"))
        guard(book.pkg.start)
    if mode == "all" and opts.get("source") and not opts.get("visible"):
        move_merges(book, opts.get("sheet", sheet), opts["source"], sheet, target, bool(opts.get("transpose")))


def series(book, sheet, area, value, opts):
    start = number(value)
    increment = number(opts.get("step", "1"))
    counter = start
    for row in positions(area):
        for ref in row:
            key = sheet, ref
            if opts.get("visible") and book.hidden_position(key):
                continue
            book.put(key, as_value(counter), "number")
            counter = book.calc.binary("+", counter, increment)


def delimited(book, sheet, area, opts, *, preview):
    from_ref = positions(area)
    if len(from_ref[0]) != 1:
        raise ValueError("区切り位置の対象は1列です。")
    delimiter = opts["delimiter"].replace("\\t", "\t")
    target = opts.get("destination", from_ref[0][0])
    top, left = coords(target)
    data = []
    for row in from_ref:
        text = book.calc.string(book.calc.cell((sheet, row[0])))
        values = parse_rows(text, delimiter) if text else [[""]]
        if len(values) != 1:
            raise ValueError("区切り位置に複数行は指定できません。")
        data.append(values[0])
    total = sum(len(row) for row in data)
    if total > 5000:
        raise ValueError("区切った結果が大きすぎます。")
    if preview:
        return dict(
            source=f"{len(data)}行・{total}セル\n" + "\n".join("\t".join(row) for row in data[:50]), cells=total
        )
    if int(opts["cells"]) != total:
        raise ValueError("分割前に対象件数を再確認してください。")
    for i, parts in enumerate(data):
        for j, part in enumerate(parts):
            key = sheet, address(top + i, left + j)
            if key in book.values and key[1] != from_ref[i][0]:
                raise ValueError("分割先に入力済みのセルがあります。")
            book.put(key, part, "text")
    return {"cells": total}


def suggestions(book, sheet, ref, prefix):
    _, col = coords(ref)
    items: dict[str, None] = {}
    for (tab, position), item in book.values.items():
        if tab != sheet or item[0] != "text" or not item[1].casefold().startswith(prefix.casefold()):
            continue
        if coords(position)[1] == col and not book.hidden_position((tab, position)):
            items[item[1][:255]] = None
            if len(items) == 50:
                break
    return {"source": "入力候補　" + "、".join(items), "values": list(items)}
