"""製品の読取・計算・組版から独立した、合成した旅費台帳と出張規程の検査。"""

import posixpath
from hashlib import sha256
from io import BytesIO
from xml.etree import ElementTree as xml
from zipfile import ZipFile

from docx import Document
from openpyxl import load_workbook
from pypdf import PdfReader

R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
BINDING = {"[Content_Types].xml", "_rels/.rels", "docProps/custom.xml"}
CHANGED = {
    "xlsx": {
        "xl/workbook.xml",
        "xl/worksheets/sheet1.xml",
        "xl/worksheets/sheet2.xml",
        "xl/worksheets/sheet3.xml",
        "xl/charts/chart1.xml",
        "xl/pivotTables/pivotTable1.xml",
        "xl/pivotTables/pivotTable2.xml",
        "xl/pivotCache/pivotCacheDefinition1.xml",
        "xl/pivotCache/pivotCacheRecords1.xml",
    },
    "docx": {
        "word/document.xml",
        "word/comments.xml",
        "word/commentsIds.xml",
        "word/commentsExtended.xml",
        "word/commentsExtensible.xml",
        "word/people.xml",
        "word/_rels/document.xml.rels",
    },
}


def read(raw):
    with ZipFile(BytesIO(raw)) as z:
        if len(z.namelist()) != len(set(z.namelist())) or z.testzip() is not None:
            raise ValueError("検体のZIPに重複または破損があります。")
        return {name: z.read(name) for name in z.namelist()}


def graph(data):
    manifest = xml.fromstring(data["[Content_Types].xml"])
    types = {n.attrib["PartName"][1:]: n.attrib["ContentType"] for n in manifest if "PartName" in n.attrib}
    defaults = {n.attrib["Extension"]: n.attrib["ContentType"] for n in manifest if "Extension" in n.attrib}
    errors = []
    for name in types.keys() - data.keys():
        errors.append("型宣言/" + name)
    edges = {}
    for name, raw in data.items():
        if name == "[Content_Types].xml":
            continue
        if not types.get(name, defaults.get(name.rpartition(".")[2])):
            errors.append("未宣言/" + name)
        if not name.endswith(".rels"):
            continue
        parent, leaf = posixpath.split(name[:-5])
        base = posixpath.dirname(parent)
        part = posixpath.join(base, leaf)
        if part and part not in data:
            errors.append("関連元/" + name)
        for link in xml.fromstring(raw):
            identifier = link.attrib["Id"]
            target = link.attrib["Target"]
            if link.get("TargetMode") != "External":
                target = posixpath.normpath(posixpath.join(base, target)).lstrip("/")
                if target not in data:
                    errors.append(f"関連先/{name}#{identifier}")
            if (part, identifier) in edges:
                errors.append(f"重複/{name}#{identifier}")
            edges[part, identifier] = (link.attrib["Type"], target)
    for name, raw in data.items():
        if not name.endswith((".xml", ".vml")):
            continue
        for n in xml.fromstring(raw).iter():
            for attr, identifier in n.attrib.items():
                if attr.startswith(R) and identifier and (name, identifier) not in edges:
                    errors.append(f"参照/{name}#{identifier}")
    return edges, sorted(set(errors))


def preserved(before, after, fmt, *, edit):
    src, out = read(before), read(after)
    old, issues = graph(src)
    current, errors = graph(out)
    assert not issues and not errors, issues + errors
    all_parts = set(src) | set(out)
    changed = {name for name in all_parts if src.get(name) != out.get(name)}
    allowed = BINDING | (CHANGED[fmt] if edit else set())
    assert changed <= allowed, sorted(changed - allowed)
    assert not (src.keys() - out.keys())
    assert not (old.items() - current.items())
    for _, target in set(current.values()) - set(old.values()):
        assert target in allowed
    return {
        "parts": len(all_parts),
        "changed": sorted(changed),
        "fixed": len(all_parts - changed),
        "relations": len(current),
    }


def book(raw, quantity):
    errors = []

    def check(actual, expected, location):
        if actual != expected:
            errors.append(location)

    data = read(raw)
    _, issues = graph(data)
    if issues:
        return issues
    formulas = load_workbook(BytesIO(raw))
    values = load_workbook(BytesIO(raw), data_only=True)
    check(formulas.sheetnames, ["明細", "集計", "提出用"], "xl/workbook.xml/sheets")
    details = values["明細"]
    actual = formulas["明細"]
    check(actual.tables["Travel"].ref, "A1:E4", "明細/Travel")
    sales = 2000 + 500 * quantity
    total = sales + 3000
    for row, units, price in ((2, 2, 1000), (3, 1, 3000), (4, quantity, 500)):
        for name, value in ((f"C{row}", units), (f"D{row}", price), (f"E{row}", units * price)):
            check(details[name].data_type, "n", "型/明細!" + name)
            if details[name].data_type == "n":
                check(details[name].value, value, "値/明細!" + name)
        check(actual[f"E{row}"].value, f"=C{row}*D{row}", f"式/明細!E{row}")
    for cell, wanted in (("B1", total), ("B2", sales), ("B3", 3000)):
        check(values["提出用"][cell].value, wanted, "計算/提出用!" + cell)
        check(formulas["提出用"][cell].data_type, "f", "式/提出用!" + cell)
    pivots = sorted(formulas["集計"]._pivots, key=lambda table: table.rowFields[0].x)
    check(len(pivots), 2, "集計/ピボット数")
    check(len({p.cacheId for p in pivots}), 1, "集計/キャッシュの共有")
    for i, table in enumerate(pivots):
        check(table.cache.cacheSource.worksheetSource.name, "Travel", f"集計/元表{i + 1}")
        check((table.rowFields[0].x, table.dataFields[0].fld), (i, 4), f"集計/軸{i + 1}")
        check(table.location.ref, ["A3:B6", "A12:B15"][i], f"集計/位置{i + 1}")
    if pivots:
        records = pivots[0].cache.records.r
        check(len(records), 3, "集計/明細数")
        for i, row in enumerate(records, 2):
            for j, col in enumerate("CDE", 2):
                check(
                    row._fields[j].v,
                    details[f"{col}{i}"].value
                    if details[f"{col}{i}"].data_type == "n"
                    else float(details[f"{col}{i}"].value),
                    f"ピボットキャッシュ/明細!{col}{i}",
                )
    for cell, result in (("B6", total), ("B15", total), ("B4", sales)):
        check(values["集計"][cell].value, result, "ピボット結果/集計!" + cell)
    charts = formulas["提出用"]._charts
    if len(charts) != 1:
        errors.append("図/xl/drawings/drawing1.xml#1")
    else:
        series = charts[0].series[0].val.numRef
        check(series.f.replace("'", ""), "提出用!$B$2:$B$3", "グラフ参照/提出用!B2:B3")
        check([p.v for p in series.numCache.pt], [sales, 3000], "グラフの値/提出用!B2:B3")
    return errors


def policy(raw):
    data = read(raw)
    _, issues = graph(data)
    if issues:
        raise ValueError(str(issues))
    doc = Document(BytesIO(raw))
    root = xml.fromstring(data["word/document.xml"])
    info = {
        "節/用紙": [[round(s.page_width.pt), round(s.page_height.pt)] for s in doc.sections],
        "表/セル": [[[c.text for c in row.cells] for row in table.rows] for table in doc.tables],
        "画像/点数": len(doc.inline_shapes),
    }
    for i, p in enumerate(root.iter(W + "p"), 1):
        pos = f"word/document.xml/P{i}"
        info["本文/" + pos] = "".join(n.text or "" for n in p.iter(W + "t"))
        for prop in ("pStyle", "numPr/ilvl", "numPr/numId"):
            value = p.find(W + "pPr/" + W + prop.replace("/", "/" + W))
            if value is not None:
                info[
                    ("スタイル" if prop == "pStyle" else "段落番号") + "/" + pos + "/" + prop.rpartition("/")[2]
                ] = value.get(W + "val")
        breaks = sum(n.get(W + "type") == "page" for n in p.iter(W + "br"))
        if breaks:
            info["改ページ/" + pos] = breaks
    for comment in doc.comments:
        info[f"コメント/word/comments.xml#{comment.comment_id}"] = comment.text
    footnotes = {n.get(W + "id") for n in root.iter(W + "footnoteReference")}
    if footnotes:
        notes = xml.fromstring(data["word/footnotes.xml"])
        for fid in footnotes:
            entry = next(n for n in notes if n.get(W + "id") == fid)
            info["脚注/" + fid] = "".join(n.text or "" for n in entry.iter(W + "t"))
    info["履歴/残数"] = len(list(root.iter(W + "del"))) + len(list(root.iter(W + "ins")))
    info["ページ/明示"] = len(doc.sections) + sum(v for k, v in info.items() if k.startswith("改ページ/"))
    return info


def policy_changes(expected, raw):
    actual = policy(raw)
    diffs = sorted(k for k in expected.keys() | actual.keys() if expected.get(k) != actual.get(k))
    if "ページ/明示" in diffs and any(k.startswith("改ページ/") for k in diffs):
        diffs.remove("ページ/明示")
    return diffs


def printed(raw):
    pdf = PdfReader(BytesIO(raw), strict=True)
    return [[round(float(page.mediabox.width)), round(float(page.mediabox.height))] for page in pdf.pages]


def fingerprint(raw):
    return sha256(raw).hexdigest()
