"""Word表の文字列変換とセル内の段落・式・表示情報。"""

import json
import re
from decimal import Decimal

from packages.model.src import office_references as ref
from packages.model.src import office_word as w
from packages.model.src import office_word_table as tb
from packages.model.src.office_create import address
from packages.model.src.office_document import edit_text, paragraph_range
from packages.model.src.office_elements import choice, integer
from packages.model.src.office_package import digest, local
from packages.model.src.office_sections import measure

CONVERT = {"plain": "表から文字列へ", "grid": "文字列から表へ"}
NUMERIC = re.compile(
    r"=\s*(SUM|AVERAGE|MIN|MAX|COUNT)\s*\(\s*(LEFT|ABOVE|RIGHT|BELOW)\s*\)(?:\s+\\#\s+[\w.,\"#]+)?", re.I
)


def quantities(grid, tc, side):
    r, c, b, d = grid.rect[tc]
    items = {
        "LEFT": grid.cells[r][:c][::-1],
        "RIGHT": grid.cells[r][d + 1 :],
        "ABOVE": [row[c] for row in grid.cells[:r]][::-1],
        "BELOW": [row[c] for row in grid.cells[b + 1 :]],
    }[side]
    result = []
    for other in dict.fromkeys(items):
        text = tb.cell_text(grid.doc, other).strip()
        if other.find(".//{*}fldChar") is not None or other.find(".//{*}fldSimple") is not None:
            raise ValueError("計算フィールド同士を参照する場合はWordで更新してください。")
        if not re.fullmatch(r"[+-]?\d{1,15}(?:\.\d{1,8})?", text):
            break
        result.append(Decimal(text))
    if not result:
        raise ValueError("指定した方向に連続する数値がありません。")
    return result


def solve(grid, tc, expression):
    match = NUMERIC.fullmatch(expression.strip())
    if not match:
        raise ValueError("SUM・AVERAGE・COUNT・MAX・MIN と ABOVE・BELOW・LEFT・RIGHT を指定してください。")
    numbers = quantities(grid, tc, match[2].upper())
    total = sum(numbers, Decimal(0))
    result = {
        "SUM": total,
        "COUNT": Decimal(len(numbers)),
        "MIN": min(numbers),
        "MAX": max(numbers),
        "AVERAGE": total / len(numbers),
    }[match[1].upper()]
    return format(result.quantize(Decimal("0.00000001")).normalize(), "f")


def update(doc, target, value, opts):
    grid, region = tb.locate(doc, target)
    grid.mutable()
    tc = grid.pick(region)
    kind = choice(opts.get("action", "set"), tb.MODES)
    if kind == "append":
        tc.append(tb.paragraph(doc.ns, value))
        return
    paragraphs = tc.findall("{*}p")
    p = paragraphs[integer(opts.get("paragraph", 1), 1, len(paragraphs)) - 1]
    i = doc.paragraphs.index(p) + 1
    if kind == "refresh":
        found = [f for f in ref.fields(doc) if f.first == i]
        if len(found) != 1 or found[0].locked:
            raise ValueError("段落内の計算フィールドを一つ指定してください。")
        found[0].assign(solve(grid, tc, found[0].command))
        return
    if set(doc.blocks.get(i, ())) - {"block"}:
        raise ValueError("図やフィールドを含まない段落を指定してください。")
    if kind == "formula":
        if doc.lines[i]:
            raise ValueError("空の段落を選んでください。")
        ref.simple(p, value.strip().upper(), solve(grid, tc, value))
    else:
        edit_text(p, doc.lines[i], value)


def dry_run(doc, target, opts, *, preview):
    mode = choice(opts["mode"], CONVERT)
    delimiter = {"tab": "\t", "comma": ",", "space": "　"}[choice(opts.get("separator", "tab"), tb.SEPARATORS)]
    loss = []
    if mode == "plain":
        grid, _ = tb.locate(doc, target)
        grid.mutable()
        if (
            local(grid.node.getparent()) != "body"
            or any(
                local(n)
                in {
                    "drawing",
                    "bookmarkStart",
                    "bookmarkEnd",
                    "pict",
                    "commentReference",
                    "footnoteReference",
                    "hyperlink",
                    "fldChar",
                    "fldSimple",
                    "sdt",
                    "del",
                    "ins",
                }
                for n in grid.node.iter("*")
            )
            or len(list(grid.node.iter("{*}tbl"))) != 1
        ):
            raise ValueError("入れ子・図・参照・校閲を含む表は変換できません。")
        lines = []
        loss.append("表の列幅・行高・見出し・配置・罫線・塗りと文字書式")
        for r, row in enumerate(grid.cells):
            values = []
            for c, tc in enumerate(row):
                text = tb.cell_text(doc, tc)
                if (r, c) != tuple(grid.rect[tc][:2]):
                    loss.append(address(r + 1, c + 1) + " 結合")
                    text = ""
                if "\n" in text or delimiter in text:
                    loss.append(address(r + 1, c + 1) + " 段落・区切り")
                values.append(text.replace("\n", " "))
            lines.append(delimiter.join(values))
        source = "\n".join(lines)
    else:
        indices = paragraph_range(target, len(doc.lines))
        if any(set(doc.blocks.get(i, ())) - {"tab"} for i in indices):
            raise ValueError("参照・表・節などの構造を含む段落は変換できません。")
        source = "\n".join(doc.lines[i] for i in indices)
        if not source.strip():
            raise ValueError("文字のある段落を選択してください。")
        values = tb.rows_of(source, opts)
        size = measure(doc.sections[doc.section_index[indices.start] - 1])
        width = round((size["width"] - size["left"] - size["right"] - size["gutter"]) * 20)
        table = tb.table(doc.ns, values, width)
        loss.extend(
            f"段落{i} 見出し・文字と段落の書式"
            for i in indices
            if doc.paragraph(i).find("{*}pPr") is not None or doc.paragraph(i).find(".//{*}rPr") is not None
        )
    if len(source) > 80000:
        raise ValueError("変換範囲を絞ってください。")
    key = digest(json.dumps([digest(doc.pkg.raw), target, mode, delimiter, loss]).encode())
    if preview:
        return {
            "source": f"Wordの表　{CONVERT[mode]}\n失う書式・構造 {len(loss)}件　"
            + "、".join(loss[:100])
            + "\n"
            + source,
            "cells": key,
            "omitted": len(loss),
        }
    if key != opts.get("cells"):
        raise ValueError("変換の前に欠落する要素を確認してください。")
    doc.pkg.edit(doc.pkg.main)
    if mode == "plain":
        for line in lines:
            grid.node.addprevious(tb.paragraph(doc.ns, line))
        w.remove(grid.node)
    else:
        doc.paragraph(indices.start).addprevious(table)
        for i in indices:
            w.remove(doc.paragraph(i))
        if (following := table.getnext()) is None or local(following) != "p":
            table.addnext(tb.paragraph(doc.ns, ""))
    return None


def describe(doc, indices):
    data = []
    positions = {p: i for i, p in enumerate(doc.paragraphs, 1)}
    for n, tbl in enumerate(doc.tables, 1):
        top = next(tbl.iter("{*}p"), None)
        if top is None:
            continue
        if not any((positions.get(p) in indices) for p in tbl.iter("{*}p")):
            continue
        try:
            grid = tb.Grid(doc, tbl)
        except ValueError as exc:
            data.append({"index": n, "reason": str(exc)})
            continue
        rows = []
        for r, row in enumerate(grid.rows):
            cells = []
            for c, tc in enumerate(grid.cells[r]):
                a, b, y, x = grid.rect[tc]
                if a != r or b != c:
                    continue
                ps = tc.findall("{*}p")
                cells.append(
                    dict(
                        target=str(n) + "/" + address(a + 1, b + 1),
                        rows=y - a + 1,
                        cols=x - b + 1,
                        first=positions.get(ps[0]) if ps else None,
                        value=tb.cell_text(doc, tc)[:240],
                        vertical=tb.val(tc, "textDirection"),
                        shade=w.attr(tc.find("{*}tcPr/{*}shd"), "fill"),
                    )
                )
            if any(positions.get(p) in indices for p in row.iter("{*}p")):
                rows.append(dict(index=r + 1, header=w.on(row.find("{*}trPr/{*}tblHeader")), cells=cells))
        data.append(
            dict(
                index=n, nested=local(tbl.getparent()) == "tc", widths=grid.widths, total=len(grid.rows), rows=rows
            )
        )
        if len(data) >= 30:
            break
    return data
