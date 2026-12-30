"""Wordの同じ図を画像と編集対象とに分け、配置と機密範囲を照合する。"""

from base64 import b64decode, b64encode
from copy import deepcopy
from io import BytesIO

from docx import Document
from lxml import etree as xml
from openpyxl import load_workbook
from pypdf import PdfReader

from packages.model.src import office_media as m
from packages.model.src import office_raster as raster
from packages.model.src import office_shapes as shapes
from packages.model.src import office_word_chart as wc
from packages.model.src.office_create import document
from packages.model.src.office_package import ROOTS, Package, R, q
from packages.model.src.office_pdf import render
from packages.model.src.office_workspace import inspect, opened, project
from tests.office_fixtures import (
    Client,
    edit,
    files,
    graph_policy,
    images_policy,
    modify,
    package,
    png,
    roundtrip,
    shapes_policy,
)


def reopen(d):
    return opened(d.pkg.raw, "docx")


def test_office_477_1_pictures(client, expected_error):
    """行内・四角・外周・上下・背面・前面で画像の差し替えとトリミング、縦横比、回転、説明を編集し、改ページ後のアンカーと固定位置を確認できる。"""
    d = images_policy()
    first = d.view("1:")["illustrations"]
    assert first[0]["alt"] == "新しい説明" and "固定" in first[1]["position"]
    assert len(Document(BytesIO(d.pkg.raw)).inline_shapes) == 1
    assert len({k for k in d.pkg.files if "/media/" in k}) == 6
    frame = m.which(d, "1")
    assert m.graphic(frame).find(".//{*}xfrm").get("rot") == "1800000"
    assert m.graphic(frame).find(".//{*}srcRect").get("t") == "10000"
    preview = b64decode(first[0]["image"].split(",")[1])
    assert preview[24:26] == bytes([8, 6])
    w, h, rgb, alpha = raster.channels(preview)
    assert w * h > 0 and len(rgb) == (3 * w + 1) * h and len(alpha) == (w + 1) * h
    with expected_error(ValueError, match="画素"):
        raster.channels(png())
    with expected_error(ValueError, match="展開"):
        raster.channels(preview[:33])
    with expected_error(ValueError, match="空の画像"):
        m.aspect(b64encode(raster.png(raster.canvas(22, 17))))
    with expected_error(ValueError, match="トリミング"):
        raster.thumbnail("png", png(), 8, 8, 420, (1, 0, 0, 0))

    after = images_policy(after=True)
    assert [m.position(f) for f in m.figures(d)] == [m.position(f) for f in m.figures(after)]
    assert [m.position(f)[0] for f in m.figures(after)] == [
        "inline",
        "square",
        "tight",
        "topAndBottom",
        "behind",
        "front",
    ]
    plans = after.paper("-")["pages"]
    assert [len(p["images"]) for p in plans] == [0, 6]
    assert plans[1]["images"][0][:2] == d.paper("-")["pages"][0]["images"][0][:2]
    assert len(PdfReader(BytesIO(render(plans))).pages) == 2
    d = edit(d, "placement", 1, paragraph=2, width=30, gap=1, ratio=1, wrap="through", x=22, y=15)
    assert "段落2" in d.view("2")["illustrations"][0]["position"]
    assert m.size(m.which(d, 1)) == [30 * m.UNITS, 24 * m.UNITS]
    d = edit(d, "placement", 1, wrap="inline", height=16)
    assert m.position(m.which(d, 1))[0] == "inline" and m.size(m.which(d, 1)) == [20 * m.UNITS, 16 * m.UNITS]
    for opts in ({"crop": "81,0,20,2"}, {"width": "560"}, {"fixed": "2"}, {"paragraph": "99"}):
        with expected_error(ValueError):
            edit(reopen(d), "placement", 1, **opts)
    jpeg = (
        "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcGBQgHBwcJCQgKDBQNDAsLDBkSEw8UHRofHh0aHBwgJC4nICIsIxwcKDcp"
        "LDAxNDQ0Hyc5PTgyPC4zNDL/2wBDAQkJCQwLDBgNDRgyIRwhMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIy"
        "MjIyMjIyMjIyMjIyMjL/wAARCAAhAGMDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAb/xAAUEAEAAAAAAAAAAAAA"
        "AAAAAAAA/8QAFgEBAQEAAAAAAAAAAAAAAAAAAAYH/8QAFBEBAAAAAAAAAAAAAAAAAAAAAP/aAAwDAQACEQMRAD8AiwEy3EAA"
        "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAB//2Q=="
    )
    flow = Client(client)
    flow.load(document([(0, "写真")]), "docx")
    body = dict(name="領収書.jpg", data=jpeg)
    result = flow.change("picture", 1, source=body, options={"width": "60"})
    assert "60 × 20" in result["view"]["illustrations"][0]["position"]
    flow.change("picture", 1, source={"name": "bad.jpg", "data": "YWJj"}, code=422)
    assert "60 × 20" in flow.run("open")["view"]["illustrations"][0]["position"]


def art():
    d = images_policy()
    pkg = d.pkg
    pkg.edit(pkg.main)
    svg = b'<svg xmlns="http://www.w3.org/2000/svg" overflow="hidden"><circle r="10"/></svg>'
    path = "word/media/flower.svg"
    rid = pkg.attach(pkg.main, path, xml.fromstring(svg), "image/svg+xml", "image")
    blip = m.graphic(m.which(d, 1)).find(".//{*}blip")
    a = pkg.namespaces["a"]
    ext = xml.SubElement(xml.SubElement(blip, q(a, "extLst")), q(a, "ext"), uri="vector")
    ns = "http://schemas.microsoft.com/office/drawing/2016/SVG/main"
    xml.SubElement(ext, q(ns, "svgBlip")).set(q(R, "embed"), rid)
    shape = m.anchor(d, "2", "図解", {}, (50, 40))
    diagram = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
    m.graphic(shape).set("uri", diagram)
    ids = xml.SubElement(m.graphic(shape), q(diagram, "relIds"))
    for key, tag in [("dm", "Data"), ("lo", "Layout"), ("cs", "Colors"), ("qs", "QuickStyle")]:
        kind = "diagram" + tag
        mime, root = ROOTS[kind]
        rel = pkg.attach(pkg.main, "word/diagrams/" + key + ".xml", xml.Element(q(diagram, root)), mime, kind)
        ids.set(q(R, key), rel)
    pict = xml.SubElement(xml.SubElement(d.paragraph(2), q(d.ns, "r")), q(d.ns, "pict"))
    xml.SubElement(pict, "{urn:schemas-microsoft-com:vml}textpath", string="回議")
    return pkg.save(), path


def test_office_477_2_shapes(client, expected_error):
    """図形・矢印を整列してグループ化し、接続先と図形内の文字書式、重なり順を変更し、SmartArt・WordArt・静的SVGの保持範囲を確認できる。"""
    d = shapes_policy()
    assert "wordShape" in roundtrip(client, d)["commands"]
    assert len(m.figures(d)) == 2 and len(d.paragraphs) == 3
    info = d.view("2")["illustrations"]
    assert [s["shapes"] for s in info] == [3, 2] and "1 → 2" in info[0]["text"]
    assert "照合" in info[0]["text"] and "承認" in info[1]["text"]
    first, second = m.figures(d)
    assert int(first.get("relativeHeight")) > int(second.get("relativeHeight"))
    assert first.find(".//{*}wsp/{*}txbx") is not None
    assert second.find('.//{*}prstGeom[@prst="rightArrow"]') is not None
    assert first.findall(".//{*}wsp/{*}txbx/{*}txbxContent/{*}p/{*}r/{*}rPr/{*}sz")[-1].get(q(d.ns, "val")) == "26"
    d = edit(d, "shapeText", 2, "確認済", item=2, align="right", b=1, east="游明朝")
    d = edit(d, "wordLayer", 1, layer="back")
    assert "確認済" in d.view("1:")["illustrations"][1]["text"]
    assert "図形" in d.paper("-")["source"]
    compatible = shapes_policy(group=False)
    frame = m.which(compatible, 3)
    drawing = frame.getparent()
    mc = "http://schemas.openxmlformats.org/markup-compatibility/2006"
    wrapper = xml.Element(q(mc, "AlternateContent"))
    drawing.addprevious(wrapper)
    xml.SubElement(wrapper, q(mc, "Choice")).append(drawing)
    fallback = xml.SubElement(wrapper, q(mc, "Fallback"))
    with expected_error(ValueError, match="代替図"):
        shapes.adjust_text(compatible, frame, "確認済", {})
    fallback.append(deepcopy(frame.find(".//{*}txbxContent")))
    shapes.adjust_text(compatible, frame, "確認済", {})
    assert [v.text for v in wrapper.iter("{*}t")] == ["確認済", "確認済"]
    d = edit(shapes_policy(group=False), "alignShapes", "2,3", action="left")
    assert m.position(m.which(d, 2))[2] == m.position(m.which(d, 3))[2]
    d = edit(d, "wordShape", 2, "精算", shape="ellipse", rotate=22, width=20)
    assert m.which(d, 4).find(".//{*}xfrm").get("rot") == "1320000"
    for k, t, options in [
        ("alignShapes", "1", {"action": "left"}),
        ("alignShapes", "2,2", {"action": "top"}),
        ("alignShapes", "1,2", {"action": "group"}),
        ("shapeText", 1, {"item": 3}),
        ("wordLayer", 2, {"layer": ""}),
        ("picture", 1, {"action": "replace"}),
        ("placement", 1, {"crop": "0,0,0,0"}),
        ("placement", 1, {"rotate": 20}),
        ("wordShape", 2, {"shape": "straightConnector1", "from": 1}),
    ]:
        with expected_error(ValueError):
            edit(reopen(d), k, t, **options)
    raw, path = art()
    doc = opened(raw, "docx")
    assert set(doc.pkg.counts) == {"変更せず保持・" + x for x in ["静的SVG", "SmartArt", "WordArt"]}
    assert "SmartArt" in doc.view("2")["illustrations"][0]["text"]
    assert "SVG" in doc.view("3")["illustrations"][0]["text"]
    with expected_error(ValueError, match="代替画像"):
        edit(reopen(doc), "picture", 2, b64encode(png()).decode(), action="replace")
    updated = edit(doc, "paragraph", 1, "更新")
    assert {p for p, data in files(raw).items() if updated.pkg.files[p] != data} == {doc.pkg.main}
    for active in (b"<script/>", b'<circle onload="x"/>', b'<circle fill="url(http://invalid)"/>'):
        assert inspect(modify(raw, path, b"<circle", active + b"<circle"), "図.docx")["mode"] == "拒否"
    with expected_error(ValueError, match="SmartArt"):
        opened(modify(raw, doc.pkg.main, b":dm=", b":missing="), "docx")


def test_office_477_3_chart_book(client, expected_error):
    """Wordのグラフと埋め込み元を同じ版で更新し、内部ブックの権限を確認して静止画と編集用を選び、外部自動更新と配布先への流出を防ぐ。"""
    d = graph_policy(after=False)
    before = wc.data(d, 1)
    graph, path, _ = wc.source(d, 1)
    initial = d.pkg.raw
    assert before["chart"]["series"][0]["values"] == ["2000", "3500"]
    d = edit(d, "wordSeries", 1, 4000, cell="B3")
    output = d.pkg.raw
    measured = wc.data(d, 1)
    assert before["digest"] != measured["digest"]
    assert [s["values"] for s in measured["chart"]["series"]] == [["2000", "4000"], ["3000", "1000"]]
    assert {k for k, v in files(initial).items() if d.pkg.files[k] != v} == {path, graph}
    assert load_workbook(BytesIO(d.pkg.files[path])).active["B3"].value == 4000
    assert d.pkg.trees[graph].find(".//{*}dTable") is not None
    assert b"4000" not in b"".join(files(project(d, None, "1:")[0]).values())
    for changed in [
        modify(output, graph, b'autoUpdate val="0"', b'autoUpdate val="1"'),
        modify(output, graph, b"externalData", b"orphan"),
        modify(
            output,
            "word/charts/_rels/chart1.xml.rels",
            b'Target="../embeddings/',
            b'TargetMode="External" Target="https://test.invalid/',
        ),
        modify(output, graph, b"r:id=", b"r:other="),
    ]:
        assert inspect(changed, "図.docx")["mode"] == "拒否"
    data = files(output)
    data[path] = b"PKbroken"
    with expected_error(ValueError):
        opened(package(data), "docx")
    data[path] = modify(
        d.pkg.files[path], "xl/worksheets/sheet1.xml", b"</sheetData>", b'</sheetData><sheetProtection sheet="1"/>'
    )
    assert Package(package(data), "docx").locked
    flow = Client(client)
    loaded = flow.load(initial, "docx")
    assert loaded["view"]["illustrations"][0]["embedded"]
    command = dict(kind="chartData", target="1")
    flow.actor("writer")
    assert "交通費" not in str(flow.run("open")["view"])
    assert flow.run("analyze", 403, change=command)["detail"]
    flow.change("wordSeries", 1, "6000", options={"cell": "B3"}, code=403)
    flow.actor("owner")
    assert "3500" in flow.run("analyze", change=command)["analysis"]["source"]
    flow.change("wordSeries", 1, "=2*2000", options={"cell": "B3", "type": "formula"})
    assert "4000" in flow.run("analyze", change=command)["analysis"]["source"]
    data = "月\t明細\n四月\t25\n五月\t-5"
    create = dict(kind="wordChart", target="3", value=data, options={"mode": "image"})
    confirm = flow.run("analyze", change=create)["analysis"]
    assert "残しません" in confirm["source"]
    flow.change("wordChart", 3, data, options={"mode": "image"}, code=422)
    flow.change("wordChart", 3, data, options={"cells": confirm["cells"], "mode": "image"})
    saved = opened(b64decode(flow.run("editable")["file"]["data"]), "docx")
    assert len(saved.pkg.embedded) == 1 and len(saved.view("3")["illustrations"]) == 1
    assert saved.view("3")["illustrations"][0]["image"].startswith("data:image/png;")
    assert "明細" not in str(saved.view("1:"))
    for text in ["月", "月\t値\n五月\t=WEB", "月\t値\t値2\n五月\t1\t2"]:
        with expected_error(ValueError):
            wc.preview(saved, "3", text, {"mode": "image"})
    with expected_error(ValueError, match="円グラフ"):
        opts = dict(chart="pie", dataTable="1")
        edit(saved, "wordChart", "3", data, **opts, cells=wc.preview(saved, "3", data, opts)["cells"])
