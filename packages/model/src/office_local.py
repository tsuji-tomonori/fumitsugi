"""Excelテーブルだけを参照する変換手順を、利用者が確認した範囲に再適用する。"""

import json
import operator
import re
from decimal import Decimal

from packages.model.src.office_book import as_value, input_value, positions
from packages.model.src.office_changes import timestamp
from packages.model.src.office_clipboard import literal, parse_rows
from packages.model.src.office_create import custom_property
from packages.model.src.office_formula import BLANK
from packages.model.src.office_package import digest, guard
from packages.model.src.office_tables import check_area

COMPARISONS = {
    "=": operator.eq,
    "<>": operator.ne,
    ">": operator.gt,
    "<": operator.lt,
    ">=": operator.ge,
    "<=": operator.le,
}
TYPES = {"文字": "text", "数値": "number", "真偽": "boolean"}
EXAMPLE = "元,明細　追加,追加表　結合,部署,番号　列,部名,金額　数値,金額　抽出,金額,>,0　集計,部名,金額,合計"


def read_table(book, name):
    if name not in book.tables:
        raise ValueError("指定したローカル表がありません。外部表は更新できません。")
    sheet, ref, headers, total = book.tables[name]
    grid = positions(ref)
    if len(set(headers)) != len(headers) or total not in {0, 1} or len(grid) <= total + 1:
        raise ValueError("表の見出し・集計行・明細を確認してください。")
    rows = []
    for line in grid[1 : len(grid) - total]:
        if any(book.hidden_position((sheet, c)) for c in line):
            raise ValueError("非表示の行・列はローカル表に使えません。")
        items = [book.calc.cell((sheet, c)) for c in line]
        if any(v[0] not in {"text", "number", "boolean", "blank"} for v in items):
            raise ValueError("集計元にエラーか扱えない型があります。")
        rows.append(dict(zip(headers, items, strict=True)))
    return headers, rows


def join(headers, rows, column, other):
    names, records = other
    if column not in headers or set(names).intersection(headers) != {column}:
        raise ValueError("結合キー以外の列名は別の名前にしてください。")
    index = {row[column]: row for row in records}
    if len(index) != len(records) or BLANK in index:
        raise ValueError("結合先のキーが空欄または重複しています。")
    if any(row[column] not in index for row in rows):
        raise ValueError("結合先に一致するレコードがありません。")
    fields = [*headers, *(x for x in names if x != column)]
    if len(fields) * len(rows) > 5000:
        raise ValueError("結合結果が5,000セルを超えます。")
    return fields, [row | index[row[column]] for row in rows]


def group(rows, by, field, operation):
    groups: dict[tuple, list[Decimal]] = {}
    if by == field or operation not in {"合計", "件数", "平均"}:
        raise ValueError("集計はキーと対象列、合計・件数・平均を指定してください。")
    for row in rows:
        kind, v = row[field]
        if kind != "number" and operation != "件数":
            raise ValueError("合計と平均の対象を数値型に変換してください。")
        groups.setdefault(row[by], []).append(v)
    results = []
    for key, values in groups.items():
        result = (
            Decimal(len(values))
            if operation == "件数"
            else sum(values, Decimal()) / (len(values) if operation == "平均" else 1)
        )
        results.append({by: key, field: ("number", result)})
    return [by, field], results


def transform(book, headers, rows, step):
    op, *args = step
    if op == "追加" and len(args) == 1:
        names, extra = read_table(book, args[0])
        if set(names) != set(headers):
            raise ValueError("追加先と追加元の列名が異なります。")
        return headers, rows + extra
    if op == "結合" and len(args) == 2:
        return join(headers, rows, args[1], read_table(book, args[0]))
    if op == "列" and args and set(args) <= set(headers) and len(set(args)) == len(args):
        return args, [{k: row[k] for k in args} for row in rows]
    if op in TYPES and len(args) == 1 and args[0] in headers:
        field = args[0]
        for row in rows:
            row[field] = input_value(as_value(row[field]), TYPES[op])
        return headers, rows
    if op == "抽出" and len(args) == 3 and args[0] in headers and args[1] in COMPARISONS:
        column, compare, text = args
        check = COMPARISONS[compare]
        return headers, [
            r for r in rows if r[column] != BLANK and check(r[column][1], input_value(text, r[column][0])[1])
        ]
    if op == "集計" and len(args) == 3 and set(args[:2]) <= set(headers):
        return group(rows, *args)
    raise ValueError("操作名・列名と項目数を確認してください。")


def evaluate_steps(book, recipe):
    if not recipe or len(recipe) > 2048 or len(recipe.splitlines()) > 32:
        raise ValueError("1〜32行、2,048文字以内で変換手順を指定してください。")
    steps = [[s.strip() for s in line.split(",")] for line in recipe.splitlines()]
    if len(steps[0]) != 2 or steps[0][0] != "元":
        raise ValueError("最初の行を「元,テーブル名」としてください。")
    if any(step[0] not in {"追加", "結合", "列", "抽出", "集計", *TYPES} for step in steps[1:]) or re.search(
        r"(?i)://|\\|(?:password|user id|uid|pwd|token)\s*=|[\[\]!]|\b(?:web|file|sql)\.", recipe
    ):
        raise ValueError("外部依存または未対応の手順があります。接続・M・DAX は実行できません。")
    book.evaluate(explicit=True)
    headers, rows = read_table(book, steps[0][1])
    for i, step in enumerate(steps[1:], 2):
        try:
            headers, rows = transform(book, headers, rows, step)
        except ValueError as exc:
            raise ValueError(f"{i}行目で中止しました。{exc}") from exc
        if len(headers) * len(rows) > 5000:
            raise ValueError("中間結果が5,000セルを超えます。")
        guard(book.pkg.start)
    return [[("text", h) for h in headers], *[[row[h] for h in headers] for row in rows]]


def replacement(book, sheet, name, text):
    if name not in book.tables or book.tables[name][0] != sheet:
        raise ValueError("現在のシートにあるテーブル名を指定してください。")
    _, ref, headers, total = book.tables[name]
    grid = positions(ref)
    content = parse_rows(text)
    if content[0] != headers or len(content) != len(grid) - total:
        raise ValueError("既存の見出しと同じ列名・行数のタブ区切りの明細を指定してください。")
    data = []
    for line in content[1:]:
        row = []
        for item in line:
            kind, value = literal(item)
            row.append(input_value(value, kind))
        data.append(row)
    return grid[1 : len(grid) - total], data


def prepare(book, sheet, change, *, preview):
    target, text, opts = (change[n] for n in ("target", "value", "options"))
    key = "FumitsugiQuery_" + digest((sheet + "!" + target).encode())[:24]
    last = "未適用"
    recipe = ""
    try:
        if sheet in book.hidden_sheets or book.pkg.locked or book.pkg.unknown:
            raise ValueError("非表示シートまたは未検証の依存があります。")
        if change["kind"] == "replaceTable":
            grid, data = replacement(book, sheet, target, text)
        else:
            grid = positions(target)
            check_area(book, sheet, target)
            previous = custom_property(book.pkg, key)
            if previous:
                saved = json.loads(previous)
                if (
                    not isinstance(saved, dict)
                    or not isinstance(saved.get("steps"), str)
                    or not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", str(saved.get("at", "")))
                ):
                    raise ValueError("保存した手順を確認してください。")
                last = saved["at"]
                recipe = saved["steps"]
            recipe = text or recipe
            data = evaluate_steps(book, recipe)
            if len(data) > len(grid) or len(data[0]) != len(grid[0]):
                raise ValueError(f"出力範囲には{len(data[0])}列、{len(data)}行以上が必要です。")
        if any((sheet, c) in book.formulas or book.hidden_position((sheet, c)) for line in grid for c in line):
            raise ValueError("出力先の非表示セルや数式は上書きできません。")
    except ValueError as exc:
        raise ValueError(f"出力先 {sheet}!{target} の変更を中止しました。{exc}") from exc
    matrix = [[as_value(v) for v in row] for row in data]
    checksum = digest(json.dumps([digest(book.pkg.raw), sheet, target, recipe, text, matrix]).encode())
    if preview:
        summary = f"{sheet}!{target}　{len(data)}行を出力、残り{len(grid) - len(data)}行を消去　前回更新 {last}\n"
        return {
            "cells": checksum,
            "source": summary
            + (recipe + "\n" if recipe else "")
            + "\n".join("\t".join(r) for r in matrix)[:32768],
        }
    if opts.get("cells") != checksum:
        raise ValueError("出力範囲と結果を再確認してください。")
    for i, line in enumerate(grid):
        for j, c in enumerate(line):
            item = data[i][j] if i < len(data) else BLANK
            book.put((sheet, c), as_value(item), item[0])
        guard(book.pkg.start)
    if recipe:
        custom_property(book.pkg, key, json.dumps({"at": timestamp(), "steps": recipe}, ensure_ascii=False))
    return None
