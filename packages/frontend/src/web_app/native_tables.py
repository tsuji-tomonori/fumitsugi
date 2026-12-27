"""表計算を本文の一意な位置へ置く操作。DOMや通信から独立した変換。"""

import copy
import re
from uuid import uuid4

if __package__:
    from .editor import decode_table_cells, encode_table_cell, markdown_emphasis_runs
    from .native_data_model import limit_engine
    from .native_format import MARKDOWN_EMPHASIS, display
else:
    from editor import decode_table_cells, encode_table_cell, markdown_emphasis_runs
    from native_data_model import limit_engine
    from native_format import MARKDOWN_EMPHASIS, display

MARKER = re.compile(r"^<!--表計算:([0-9a-f]{32}/[A-Za-z0-9_-]{1,64})-->$")
CHART_MARKER = re.compile(r"^<!--グラフ:([0-9a-f]{32}/[A-Za-z0-9_-]{1,64})-->$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
SEP = re.compile(r":?-{3,}:?")
NUMBER = re.compile(r"[+-]?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?")


def marker(identifier):
    return f"<!--表計算:{identifier}-->"


def empty_book(document):
    return {"format_version": 1, "document": document, "tables": [], "placements": []}


def active_lines(source):
    """行の位置は元の文字列に対するもの。コードフェンスには手を加えない。"""
    start = 0
    fence = None
    for line in source.splitlines(keepends=True):
        text = line.rstrip("\r\n")
        found = FENCE.match(text)
        active = fence is None and found is None
        if found:
            opening = found[1]
            if fence is None:
                fence = opening
            elif opening[0] == fence[0] and len(opening) >= len(fence) and not text[found.end() :].strip():
                fence = None
        yield start, start + len(text), text, active
        start += len(line)


def split_cells(text):
    return decode_table_cells(text)


def candidates(source):
    """不完全な表を途中まで変換しない。該当箇所だけを元の文字列から切り出す。"""
    lines = list(active_lines(source))
    result, i = [], 0
    while i < len(lines):
        start = i
        if not lines[i][3] or not lines[i][2].startswith("|"):
            i += 1
            continue
        while i < len(lines) and lines[i][3] and lines[i][2].startswith("|"):
            i += 1
        raw = lines[start:i]
        rows = [split_cells(line[2]) for line in raw]
        if (
            len(rows) < 2
            or not rows[0]
            or len(rows[0]) > limit_engine.COLUMNS
            or len(rows) > limit_engine.ROWS + 1
        ):
            continue
        if any(len(row) != len(rows[0]) for row in rows) or not all(SEP.fullmatch(cell) for cell in rows[1]):
            continue
        begin, end = raw[0][0], raw[-1][1]
        result.append(
            {
                "start": begin,
                "end": end,
                "raw": source[begin:end],
                "alignment": rows[1],
                "rows": [rows[0], *rows[2:]],
            }
        )
    return result


def typed_cell(text, numeric):
    if text == "":
        return {"kind": "blank", "value": None}
    if numeric and NUMBER.fullmatch(text):
        if len(text) <= 24:
            value = float(text) if "." in text else int(text)
            if abs(value) <= 10**15:
                return {"kind": "number", "value": value}
    return {"kind": "text", "value": text}


def from_markdown(document, name, candidate, numeric_columns=()):
    rows = candidate["rows"]
    width = len(rows[0])
    # Markdown変換では空セルも配置を維持するため、変換前にシートのセル数を検査する。
    if len(rows) * width > limit_engine.CELLS:
        raise ValueError("1シートのセル数は5,000個以内にしてください。")
    if any(len(text) > limit_engine.CELL_TEXT for row in rows for text in row):
        raise ValueError("セルの文字列は8,000文字以内にしてください。")
    if not all(1 <= column <= width for column in numeric_columns):
        raise ValueError("数値列は表の列範囲内で指定してください。")
    table = new_table(document, name, len(rows), width)
    sheet = table["sheets"][0]
    for index, values in enumerate(rows):
        for column, text in enumerate(values):
            alignment = candidate["alignment"][column]
            left, right = alignment.startswith(":"), alignment.endswith(":")
            align = "center" if left and right else "left" if left else "right" if right else None
            cell = {
                "row": f"r{index + 1}",
                "column": f"c{column + 1}",
                "input": typed_cell(text, index > 0 and column + 1 in numeric_columns),
            }
            if align:
                cell["style"] = {"alignment": align}
            if cell["input"]["kind"] == "text" and markdown_emphasis_runs(text):
                cell.setdefault("style", {})["number_format"] = MARKDOWN_EMPHASIS
            sheet["cells"].append(cell)
    return table


def new_table(document, name, rows, columns):
    if not name.strip():
        raise ValueError("表名を入力してください。")
    if len(name) > 200:
        raise ValueError("表名は200文字以内で入力してください。")
    if not 1 <= rows <= limit_engine.ROWS:
        raise ValueError("行数は1〜1000行です。")
    if not 1 <= columns <= limit_engine.COLUMNS:
        raise ValueError("列数は1〜100列です。")
    return {
        "id": document + "/" + uuid4().hex,
        "name": name.strip(),
        "sheets": [
            {
                "id": "sheet",
                "name": "シート1",
                "rows": [{"id": f"r{i + 1}"} for i in range(rows)],
                "columns": [{"id": f"c{i + 1}"} for i in range(columns)],
                "cells": [],
            }
        ],
    }


def replace_table(source, candidate, table):
    if candidate not in candidates(source):
        raise ValueError("本文が変化しました。表を選び直してください。")
    return source[: candidate["start"]] + marker(table["id"]) + source[candidate["end"] :]


def line_insert(source, position, identifier, chart=False):
    if not source.strip():
        source, position = "## 概要\n", len("## 概要\n")
    if not 0 <= position <= len(source):
        raise ValueError("挿入位置を確認してください。")
    lines = list(active_lines(source))
    for start, end, text, active in lines:
        if start <= position <= end:
            if not active:
                raise ValueError("コードブロックの外に表を置いてください。")
            position = end
            break
    else:
        if lines and not lines[-1][3]:
            raise ValueError("コードブロックの外に表を置いてください。")
    if any(candidate["start"] <= position < candidate["end"] for candidate in candidates(source)):
        raise ValueError("Markdown表の途中には別の表を挿入できません。")
    prefix, suffix = source[:position], source[position:]
    return (
        prefix
        + ("" if prefix.endswith("\n") else "\n")
        + (chart_marker(identifier) if chart else marker(identifier))
        + ("" if not suffix or suffix.startswith("\n") else "\n")
        + suffix
    )


def marker_locations(source):
    return [
        (begin, end, match[1])
        for begin, end, body, active in active_lines(source)
        if active and (match := MARKER.fullmatch(body))
    ]


def chart_marker(identifier):
    return f"<!--グラフ:{identifier}-->"


def chart_locations(source):
    return [
        (begin, end, match[1])
        for begin, end, line, active in active_lines(source)
        if active and (match := CHART_MARKER.fullmatch(line))
    ]


def all_locations(source):
    return sorted(
        [
            *[(begin, end, key, False) for begin, end, key in marker_locations(source)],
            *[(begin, end, key, True) for begin, end, key in chart_locations(source)],
        ]
    )


def change_chart(source, book, identifier, action, position=None):
    result = copy.deepcopy(book)
    charts = result.setdefault("chart_views", [])
    chart = next((c for c in charts if c["id"] == identifier), None)
    matches = [entry for entry in chart_locations(source) if entry[2] == identifier]
    if chart is None or len(matches) != 1:
        raise ValueError("操作するグラフを選び直してください。")
    start, end, _ = matches[0]
    if action == "duplicate":
        clone = copy.deepcopy(chart)
        clone["id"] = book["document"] + "/chart" + uuid4().hex
        charts.append(clone)
        return line_insert(source, end if position is None else position, clone["id"], chart=True), result
    if action == "delete":
        charts.remove(chart)
        result.setdefault("removed_charts", []).append(identifier)
        if len(result["removed_charts"]) > 100:
            raise ValueError("削除記録の上限です。管理者へ確認してください。")
        return source[:start] + source[end:], result
    if action != "move" or position is None or start <= position <= end:
        raise ValueError("移動先を選択してください。")
    return line_insert(
        source[:start] + source[end:],
        position - (end - start) if position > end else position,
        identifier,
        chart=True,
    ), result


def collect(source, book, document):
    if book is None:
        if marker_locations(source) or chart_locations(source):
            raise ValueError("対応する表がありません。表計算の編集画面で再取得してください。")
        return None
    if book.get("format_version") != 1 or book.get("document") != document:
        raise ValueError("表計算の版または文書が異なります。再取得してください。")
    ids = [table["id"] for table in book["tables"]]
    if len(set(ids)) != len(ids) or any(not value.startswith(document + "/") for value in ids):
        raise ValueError("別文書または重複した表です。")
    # コードフェンス内の見出しを節として扱わない。
    sections, heading, body, refs, chart_refs = [], None, [], [], []
    for _, _, line, active in active_lines(source):
        if active and line.startswith("## "):
            if heading is not None:
                sections.append({"heading": heading, "text": "\n".join(body).strip()})
            heading, body = line[3:].strip(), []
        elif heading is None:
            # 既存の原文書式と同じく先頭行を節の見出しにできる。
            heading = line.strip()
        else:
            body.append(line)
            if active and (match := MARKER.fullmatch(line)):
                refs.append({"section": len(sections) + 1, "table": match[1]})
            if active and (match := CHART_MARKER.fullmatch(line)):
                chart_refs.append({"section": len(sections) + 1, "chart": match[1]})
    if heading is not None:
        sections.append({"heading": heading, "text": "\n".join(body).strip()})
    placed = [ref["table"] for ref in refs]
    if sorted(placed) != sorted(ids):
        raise ValueError("表の位置が不足・重複しています。表の移動・削除は専用操作を使ってください。")
    if not sections or any(not item["heading"] or not item["text"] for item in sections):
        raise ValueError("各節に見出し・本文または表を配置してください。")
    chart_ids = [chart["id"] for chart in book.get("chart_views", [])]
    if (
        sorted(chart_ids) != sorted(ref["chart"] for ref in chart_refs)
        or len(set(chart_ids)) != len(chart_ids)
        or any(not key.startswith(document + "/") for key in chart_ids)
    ):
        raise ValueError("グラフの位置が不足・重複しています。専用操作を使ってください。")
    result = {**book, "placements": refs}
    if chart_refs or "chart_placements" in result:
        result["chart_placements"] = chart_refs
    return sections, result


def source_with_markers(sections, book):
    refs = book.get("placements", []) if book else []
    source = []
    for i, section in enumerate(sections, 1):
        text = section["text"]
        existing = {key for _, _, key in marker_locations(text)}
        for ref in refs:
            if ref["section"] == i and ref["table"] not in existing:
                text += ("\n" if text else "") + marker(ref["table"])
        source.append("## " + section["heading"] + "\n" + text)
    return "\n".join(source)


def change_table(source, book, identifier, action, position=None):
    result = copy.deepcopy(book)
    table = next((row for row in result["tables"] if row["id"] == identifier), None)
    matches = [item for item in marker_locations(source) if item[2] == identifier]
    if table is None or len(matches) != 1:
        raise ValueError("操作対象の表を選択し直してください。")
    start, end, _ = matches[0]
    if action == "duplicate":
        clone = copy.deepcopy(table)
        clone["id"] = book["document"] + "/" + uuid4().hex
        result["tables"].append(clone)
        return line_insert(source, end if position is None else position, clone["id"]), result
    if action == "delete":
        if any(chart["table"] == identifier for chart in result.get("chart_views", [])):
            raise ValueError("この表を参照するグラフは先に削除してください。")
        result["tables"].remove(table)
        result.setdefault("removed_tables", []).append(identifier)
        if len(result["removed_tables"]) > 100:
            raise ValueError("表の削除記録の上限です。管理者へ確認してください。")
        return source[:start] + source[end:], result
    if action != "move" or position is None or start <= position <= end:
        raise ValueError("移動先を選択してください。")
    without = source[:start] + source[end:]
    return line_insert(without, position - (end - start) if position > end else position, identifier), result


def markdown(table):
    if __package__:
        from .native_merges import Merges
    else:
        from native_merges import Merges

    sheet = table["sheets"][0]
    merges = Merges(sheet)
    cells = {(c["row"], c["column"]): c for c in sheet["cells"]}
    rows = []
    for r, row in enumerate(sheet["rows"]):
        line = []
        for c, col in enumerate(sheet["columns"]):
            cell = cells.get((row["id"], col["id"]), {}) if merges.anchor(r, c) == (r, c) else {}
            text = display(cell)
            line.append(encode_table_cell(text))
        rows.append("|" + "|".join(line) + "|")
    headers = [
        {None: "---", "left": ":---", "center": ":---:", "right": "---:"}.get(
            (cells.get((sheet["rows"][0]["id"], col["id"]), {}).get("style") or {}).get("alignment"), "---"
        )
        for col in sheet["columns"]
    ]
    rows.insert(1, "|" + "|".join(headers) + "|")
    return "\n".join(rows)
