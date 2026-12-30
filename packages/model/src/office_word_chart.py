"""本文中のグラフとその系列の元になる内部ブックを一緒に更新する。"""

import json
import re
from decimal import Decimal

from lxml import etree as xml

from packages.model.src import office_chart as charts
from packages.model.src import office_media as media
from packages.model.src import office_raster as art
from packages.model.src.office_book import Book
from packages.model.src.office_create import address, child, workbook
from packages.model.src.office_elements import choice, part_name
from packages.model.src.office_embedded import MIME
from packages.model.src.office_package import CT, PREFIX, Package, digest, local, q

KINDS = {key: charts.KINDS[key] for key in ("column", "bar", "stacked", "line", "area", "pie", "doughnut")}
SOURCE = "系列"
MODES = {"editable": "グラフと表計算を編集できる形で追加", "image": "静止画として追加（縦棒・1系列）"}


def values(text):
    rows = [r.split("\t") for r in text.replace("\r\n", "\n").rstrip("\n").split("\n")]
    if not 2 <= len(rows) <= 501 or not 2 <= len(rows[0]) <= 17 or any(len(r) != len(rows[0]) for r in rows):
        raise ValueError("1〜500件の項目と値を見出し付きのタブ区切りで指定してください。")
    data: list[list] = [rows[0]]
    for row in rows[1:]:
        if any(not re.fullmatch(r"[+-]?\d{1,14}(?:\.\d{1,6})?", s) for s in row[1:]):
            raise ValueError("グラフの値は数値を指定してください。")
        data.append([row[0], *(Decimal(v) for v in row[1:])])
    return data


def preview(doc, target, value, opts):
    rows = values(value)
    mode = choice(opts.get("mode", "editable"), MODES)
    if mode == "image":
        if len(rows[0]) != 2 or len(rows) > 31 or opts.get("chart", "column") != "column":
            raise ValueError("静止画は縦棒の1系列、30項目以内に絞ってください。")
        source = "画像だけを保存し、元データ・数式・系列は残しません。番号は入力順です。"
    else:
        source = "見出しと入力した全件を内部ブックに保存します。配布用にはグラフと元データを含めません。"
    key = digest(json.dumps([digest(doc.pkg.raw), target, value, mode, opts.get("chart", "column")]).encode())
    return {"source": source + f"\n{len(rows) - 1}項目・{len(rows[0]) - 1}系列\n" + value, "cells": key}


def static(rows):
    width = max(520, (len(rows) - 1) * 70 + 40)
    picture = art.canvas(width, 320)
    xml.SubElement(picture, "rect", width=str(width), height="320", fill="#FFFFFF")
    numbers = [float(row[1]) for row in rows[1:]]
    maximum = max(0.0, *numbers)
    minimum = min(0.0, *numbers)
    scale = 225 / (maximum - minimum or 1)
    zero = round(40 + scale * maximum)
    xml.SubElement(picture, "path", {"d": f"M15 {zero} H{width - 15}", "stroke": "#647080", "stroke-width": "2"})
    step = (width - 40) / len(numbers)
    for i, n in enumerate(numbers):
        x = round(20 + (i + 0.5) * step)
        end = round(zero - n * scale)
        xml.SubElement(
            picture,
            "rect",
            x=str(x - 19),
            y=str(min(zero, end)),
            width="38",
            height=str(max(1, abs(zero - end))),
            fill="#126E68" if n >= 0 else "#B32A48",
        )
        art.caption(picture, f"{n:.6g}", x, end + (-13 if n >= 0 else 13), 12, "#182C42")
        art.caption(picture, str(i + 1), x, 298, 14, "#182C42")
    return art.encoded(picture)


def cache(book, tree):
    for series in tree.iter("{*}ser"):
        counts = set()
        for expr in series.iter("{*}f"):
            ref = expr.getparent()
            n = charts.reference_cache(book, ref, None)
            if local(ref.getparent()) in {"cat", "val", "xVal", "yVal"}:
                counts.add(n)
        if len(counts) > 1:
            raise ValueError("グラフの項目と系列数を確認してください。")


def create(doc, target, value, opts):
    result = preview(doc, target, value, opts)
    if opts.get("cells") != result["cells"]:
        raise ValueError("グラフと保存するデータを先に確認してください。")
    rows = values(value)
    if opts.get("mode") == "image":
        media.add_picture(
            doc, target, static(rows), {"name": "グラフ画像", "width": "120", "height": "65", **opts}
        )
        return
    kind = choice(opts.get("chart", "column"), KINDS)
    pkg = doc.pkg
    if pkg.strict:
        raise ValueError("Strictの内部ブックの新規作成は未検証です。")
    frame = media.anchor(doc, target, "グラフ", opts, (128, 75))
    book = Book(Package(workbook({SOURCE: rows}), "xlsx"))
    book.evaluate(explicit=True)
    columns = charts.source_columns(book, SOURCE, {"range": "A1:" + address(len(rows), len(rows[0]))})
    tree = charts.chart_tree(book, kind, columns, opts.get("title", ""), opts)
    for col, series in enumerate(tree.iter("{*}ser"), 2):
        text = media.get(series, "tx")
        text.clear()
        child(child(text, "strRef"), "f").text = charts.absolute(SOURCE, address(1, col))
    if opts.get("dataTable") == "1":
        if kind in charts.CIRCULAR:
            raise ValueError("円グラフに表を重ねることはできません。")
        table = child(tree.find("{*}chart/{*}plotArea"), "dTable")
        for key in ("showHorzBorder", "showVertBorder", "showOutline", "showKeys"):
            child(table, key, val="1")
    cache(book, tree)
    chart = part_name(pkg, "charts/", "chart")
    rid = pkg.attach(pkg.main, chart, tree, PREFIX + "drawingml.chart+xml", "chart")
    data = media.graphic(frame)
    data.set("uri", pkg.namespaces["c"])
    node = xml.SubElement(data, q(pkg.namespaces["c"], "chart"), nsmap={"c": pkg.namespaces["c"]})
    node.set(q(pkg.namespaces["r"], "id"), rid)
    path = part_name(pkg, "embeddings/", "Data", "xlsx")
    pkg.files[path] = book.pkg.raw
    pkg.types[path] = MIME
    xml.SubElement(pkg.edit("[Content_Types].xml"), q(CT, "Override"), PartName="/" + path, ContentType=MIME)
    holder = child(tree, "externalData")
    holder.set(q(pkg.namespaces["r"], "id"), pkg.link(chart, path, "package"))
    child(holder, "autoUpdate", val="0")


def source(doc, target):
    pkg = doc.pkg
    frame = media.which(doc, target)
    key = q(pkg.namespaces["r"], "id")
    tag = media.get(media.graphic(frame), "chart")
    chart = pkg.links[pkg.main][tag.get(key)][1]
    links = pkg.targets(chart, "package")
    if len(links) != 1 or links[0] not in pkg.embedded:
        raise ValueError("内部ブックのあるグラフを指定してください。")
    path = links[0]
    return chart, path, Book(Package(pkg.files[path], "xlsx"))


def data(doc, target):
    chart, path, book = source(doc, target)
    book.evaluate(explicit=True)
    plot: dict = charts.preview(book, doc.pkg.trees[chart])
    lines = [f"{plot['chart']}　{plot['title']}　内部ブック {len(book.sheets)}シート"]
    for series in plot["series"]:
        lines.append(f"{series['name']}　{series['ref']}　" + ", ".join(series["values"]))
    return {"chart": plot, "source": "\n".join(lines), "digest": digest(doc.pkg.files[path])}


def update(doc, target, value, opts, edit_book):
    chart, path, book = source(doc, target)
    doc.pkg.edit(chart)
    sheet = opts.get("sheet") or next(iter(book.sheets))
    edited = edit_book(
        book,
        sheet,
        {"kind": "cell", "target": opts["cell"], "value": value, "options": {"type": opts.get("type", "number")}},
    )
    tree = doc.pkg.trees[chart]
    cache(edited, tree)
    doc.pkg.files[path] = edited.pkg.raw
