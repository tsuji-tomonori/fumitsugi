"""統計グラフの名前定義、系列とセル内のスパークライン。"""

from uuid import uuid4

from lxml import etree as xml

from packages.model.src.office_create import child, coords
from packages.model.src.office_drawing import absolute, reference_values, sub
from packages.model.src.office_elements import (
    WORKBOOK,
    WORKSHEET,
    choice,
    color,
    dimension,
    discard,
    integer,
    limited,
    ordered,
)
from packages.model.src.office_package import CX, local, q

X14 = "http://schemas.microsoft.com/office/spreadsheetml/2009/9/main"
XM = "http://schemas.microsoft.com/office/excel/2006/main"
SPARKS = {"line": "折れ線", "column": "縦棒", "stacked": "勝敗", "delete": "解除"}


def defined(book, expr):
    section = ordered(book.pkg.edit(book.pkg.main), "definedNames", WORKBOOK)
    for i in range(len(section) + 1):
        name = f"_xlchart.v1.{i}"
        if (None, name.upper()) not in book.names:
            child(section, "definedName", name=name, hidden="1").text = expr
            book.names[None, name.upper()] = expr
            return name
    raise ValueError("グラフの名前を確保できません。")


def title(book, chart, text):
    a = book.pkg.namespaces["a"]
    item = ordered(chart, "title", ["title", "plotArea", "legend", "extLst"])
    text = limited(text, 500)
    data = item.find("{*}tx/{*}txData")
    if data is not None and data.find("{*}f") is not None:
        raise ValueError("セルを参照するタイトルは参照元を変更してください。")
    # Excelは同じ見出しを表示値と書式付き文字列の両方に保存する。
    for i, run in enumerate(item.findall("{*}txPr//{*}t")):
        run.text = text if i == 0 else ""
    if data is not None:
        ordered(data, "v", ["f", "v"]).text = text
        return
    item.attrib.update({"pos": "t", "align": "ctr", "overlay": "0"})
    discard(item, "tx")
    rich = child(ordered(item, "tx", ["tx", "spPr", "txPr", "extLst"]), "rich")
    sub(rich, a, "bodyPr")
    sub(rich, a, "lstStyle")
    sub(sub(sub(rich, a, "p"), a, "r"), a, "t").text = text


def extended(book, kind, columns, text):
    histogram = kind == "histogram"
    if len(columns) != 2:
        raise ValueError("統計グラフには項目と値の2列を選択してください。")
    root = xml.Element(
        q(CX, "chartSpace"), nsmap={"cx": CX, "a": book.pkg.namespaces["a"], "r": book.pkg.namespaces["r"]}
    )
    data = child(child(root, "chartData"), "data", id=0)
    if not histogram:
        child(child(data, "strDim", type="cat"), "f").text = defined(book, columns[0][1])
    child(child(data, "numDim", type="val"), "f").text = defined(book, columns[1][1])
    chart = child(root, "chart")
    if text:
        title(book, chart, text)
    area = child(chart, "plotArea")
    series = child(
        child(area, "plotAreaRegion"),
        "series",
        layoutId="clusteredColumn" if histogram else "waterfall",
        uniqueId="{" + str(uuid4()).upper() + "}",
    )
    child(series, "dataId", val=0)
    options = child(series, "layoutPr")
    if histogram:
        child(options, "binning", intervalClosed="r")
    else:
        child(options, "subtotals")
    bottom = child(area, "axis", id=0)
    child(bottom, "catScaling", gapWidth="0" if histogram else "0.5")
    child(bottom, "tickLabels")
    left = child(area, "axis", id=1)
    child(left, "valScaling")
    child(left, "majorGridlines")
    child(left, "tickLabels")
    return root


def edit_extended(book, root, sheet, text, opts):
    if opts.keys() - {"series", "unit", "values", "source", "categories"}:
        raise ValueError("統計グラフではタイトル、系列と区間幅を変更できます。")
    chart = root.find("{*}chart")
    if text:
        title(book, chart, text)
    data = root.find("{*}chartData")
    index = integer(opts.get("series", "1"), 1, len(data)) - 1
    for key, tag in (("values", "numDim"), ("categories", "strDim")):
        if key in opts:
            node = data[index].find("{*}" + tag + "/{*}f")
            if node is None:
                raise ValueError("グラフにこの系列がありません。")
            expr = absolute(opts.get("source", sheet), opts[key])
            existing = (
                book.root.find('{*}definedNames/{*}definedName[@name="' + node.text + '"]')
                if node.text.startswith("_xlchart.") and '"' not in node.text
                else None
            )
            if existing is not None and existing.get("hidden") == "1":
                book.pkg.edit(book.pkg.main)
                existing.text = expr
            else:
                node.text = defined(book, expr)
    if "unit" in opts:
        bins = chart.find(".//{*}binning")
        if bins is None:
            raise ValueError("区間幅はヒストグラムで指定してください。")
        discard(bins, "binCount")
        ordered(bins, "binSize", ["binSize", "underflow", "overflow", "extLst"]).set(
            "val", dimension(opts["unit"], 0.0001, 1e12)
        )


def refresh_extended(book, path, tree):
    book.pkg.edit(path)
    for group in tree.find("{*}chartData"):
        lengths = set()
        for dim in group:
            expr = dim.findtext("{*}f")
            if not expr:
                continue
            values = reference_values(book, expr)
            if local(dim) == "numDim" and any(v[0] not in ("number", "blank") for v in values):
                raise ValueError("統計グラフの値は数値を選んでください。")
            lengths.add(len(values))
            discard(dim, "lvl")
        if len(lengths) > 1:
            raise ValueError("統計グラフの系列の長さが異なります。")


def sparkline(book, sheet, target, value, opts):
    coords(target)
    kind = choice(opts["chart"], SPARKS)
    root = book.pkg.edit(book.sheets[sheet])
    groups = root.find(".//" + q(X14, "sparklineGroups"))
    if groups is None:
        ext = child(ordered(root, "extLst", WORKSHEET), "ext", uri="{05C60535-1F16-4fd2-B633-F4F36F0B64E0}")
        groups = xml.SubElement(ext, q(X14, "sparklineGroups"), nsmap={"x14": X14, "xm": XM})
    for group in list(groups):
        for parent in group.findall(q(X14, "sparklines")):
            for entry in list(parent):
                if entry.findtext(q(XM, "sqref")) == target:
                    parent.remove(entry)
            if not len(parent):
                groups.remove(group)
    if kind == "delete":
        if not len(groups):
            for holder in root.findall("{*}extLst"):
                for item in list(holder):
                    if item.find(q(X14, "sparklineGroups")) is groups:
                        holder.remove(item)
        return
    expr = absolute(opts.get("source", sheet), value)
    reference_values(book, expr)
    group = child(groups, "sparklineGroup", type=kind, displayEmptyCellsAs="gap")
    child(group, "colorSeries", rgb="FF" + color(opts.get("color", "007768")))
    spark = child(child(group, "sparklines"), "sparkline")
    sub(spark, XM, "f").text = expr
    sub(spark, XM, "sqref").text = target


def chart_style(pkg, part):
    from packages.model.src.office_elements import part_name

    ns = "http://schemas.microsoft.com/office/drawing/2012/chartStyle"
    a = pkg.namespaces["a"]
    relationship = "http://schemas.microsoft.com/office/2011/relationships/"
    namespaces = {"cs": ns, "a": a}
    palette = xml.Element(q(ns, "colorStyle"), nsmap=namespaces, meth="cycle", id="10")
    for code in ("08776C", "224F83", "CF7624", "804785", "2786AF", "C14751"):
        sub(palette, a, "srgbClr", val=code)
    child(palette, "variation")
    styles = xml.Element(q(ns, "chartStyle"), nsmap=namespaces, id="366")
    roles = """axisTitle categoryAxis chartArea dataLabel dataLabelCallout dataPoint dataPoint3D dataPointLine
        dataPointMarker dataPointMarkerLayout dataPointWireframe dataTable downBar dropLine errorBar floor
        gridlineMajor gridlineMinor hiLoLine leaderLine legend plotArea plotArea3D seriesAxis seriesLine
        title trendline trendlineLabel upBar valueAxis wall""".split()
    for role in roles:
        if role == "dataPointMarkerLayout":
            child(styles, role, symbol="circle", size="6")
            continue
        node = child(styles, role)
        line = child(node, "lnRef", idx=0)
        fill = child(node, "fillRef", idx=0)
        child(node, "effectRef", idx=0)
        sub(child(node, "fontRef", idx="minor"), a, "schemeClr", val="tx1")
        if role in ("dataPoint", "dataPoint3D", "dataPointMarker"):
            child(fill, "styleClr", val="auto")
            sub(sub(child(node, "spPr"), a, "solidFill"), a, "schemeClr", val="phClr")
        elif role in ("categoryAxis", "valueAxis", "gridlineMajor", "dataPointLine"):
            child(line, "styleClr", val="auto")
            rule = sub(child(node, "spPr"), a, "ln", w=9525)
            sub(sub(rule, a, "solidFill"), a, "srgbClr", val="CFDAD8")
        child(node, "defRPr", sz="1400" if role == "title" else "1000")
    pkg.attach(
        part,
        part_name(pkg, "charts/", "style"),
        styles,
        "application/vnd.ms-office.chartstyle+xml",
        relationship + "chartStyle",
    )
    pkg.attach(
        part,
        part_name(pkg, "charts/", "colors"),
        palette,
        "application/vnd.ms-office.chartcolorstyle+xml",
        relationship + "chartColorStyle",
    )
