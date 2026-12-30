"""Excelの系列式、書式、軸とグラフ部品を一緒に編集する。"""

from lxml import etree as xml

from packages.model.src.office_book import as_value, positions
from packages.model.src.office_create import address, bounds, child, quoted
from packages.model.src.office_drawing import current_position, drawing, link_chart, sub
from packages.model.src.office_elements import (
    choice,
    color,
    dimension,
    discard,
    integer,
    limited,
    ordered,
    part_name,
)
from packages.model.src.office_formula import BLANK, Expression
from packages.model.src.office_package import CX, PREFIX, guard, local, q

KINDS = {
    "column": "縦棒",
    "bar": "横棒",
    "stacked": "積み上げ縦棒",
    "stackedBar": "積み上げ横棒",
    "line": "折れ線",
    "area": "面",
    "pie": "円",
    "scatter": "散布図",
    "combo": "縦棒と折れ線・第2軸",
    "doughnut": "ドーナツ",
    "bubble": "バブル",
    "histogram": "ヒストグラム",
    "waterfall": "ウォーターフォール",
}
EXTENDED = ("histogram", "waterfall")
CIRCULAR = ("pie", "doughnut")
POINTS = ("scatter", "bubble")
CHARTS = {k + "Chart": k for k in ("bar", "line", "area", "pie", "doughnut", "scatter", "bubble")}
STRUCTURE = "title autoTitleDeleted pivotFmts view3D floor sideWall backWall plotArea legend plotVisOnly dispBlanksAs showDLblsOverMax extLst".split()
SERIES = "idx order tx spPr invertIfNegative pictureOptions marker explosion dPt dLbls trendline errBars cat val xVal yVal smooth bubbleSize bubble3D shape extLst".split()
AXIS = "axId scaling delete axPos majorGridlines minorGridlines title numFmt majorTickMark minorTickMark tickLblPos spPr txPr crossAx crosses crossesAt crossBetween majorUnit minorUnit dispUnits extLst".split()


def absolute(source, area):
    a, b, c, d = bounds(area, 20000)

    def ref(i, j):
        return "$" + address(i, j).rstrip("0123456789") + "$" + str(i)

    return quoted(source) + ref(a, b) + (":" + ref(c, d) if a != c or b != d else "")


def source_columns(book, sheet, options):
    source = options.get("source", sheet)
    if source not in book.sheets:
        raise ValueError("グラフの参照元を確認してください。")
    top, left, bottom, right = bounds(options["range"], 20000)
    if top == bottom or right == left or right - left > 16:
        raise ValueError("見出し行と項目列を含め、1〜16系列の範囲を指定してください。")
    result = []
    for col in range(left, right + 1):
        name = as_value(book.values.get((source, address(top, col)), BLANK))
        result.append(
            (
                str(name) or f"系列{col - left}",
                absolute(source, address(top + 1, col) + ":" + address(bottom, col)),
            )
        )
    return result


def title_text(node, ns, value):
    title = ordered(node, "title", STRUCTURE)
    discard(title, "tx")
    tx = xml.Element(q(xml.QName(node).namespace, "tx"))
    title.insert(0, tx)
    rich = child(tx, "rich")
    sub(rich, ns, "bodyPr")
    sub(rich, ns, "lstStyle")
    p = sub(rich, ns, "p")
    run = sub(p, ns, "r")
    sub(run, ns, "rPr", lang="ja-JP")
    sub(run, ns, "t").text = limited(value, 500)


def group_type(group):
    kind = CHARTS.get(local(group), "")
    if kind == "bar":
        horizontal = group.find("{*}barDir").get("val") == "bar"
        if group.find("{*}grouping").get("val") == "stacked":
            return "stackedBar" if horizontal else "stacked"
        return "bar" if horizontal else "column"
    return kind


def style_series(book, series, kind, options):
    a = book.pkg.namespaces["a"]
    if "color" in options:
        props = ordered(series, "spPr", SERIES)
        if kind in ("line", "scatter"):
            props = ordered(
                props, "ln", ["xfrm", "prstGeom", "solidFill", "gradFill", "ln", "effectLst", "extLst"], ns=a
            )
        for tag in ("solidFill", "noFill", "gradFill", "pattFill", "blipFill"):
            discard(props, tag)
        solid = ordered(
            props,
            "solidFill",
            ["xfrm", "prstGeom", "solidFill", "ln", "prstDash", "headEnd", "tailEnd", "effectLst", "extLst"],
            ns=a,
        )
        sub(solid, a, "srgbClr", val=color(options["color"]))
    if "labels" in options:
        labels = ordered(series, "dLbls", SERIES)
        label = ordered(
            labels,
            "showVal",
            "dLbl delete numFmt spPr txPr dLblPos showLegendKey showVal showCatName showSerName showPercent showBubbleSize separator showLeaderLines leaderLines extLst".split(),
        )
        label.set("val", str(integer(options["labels"], 0, 1)))
    if "trend" in options:
        discard(series, "trendline")
        if options["trend"] != "none":
            if kind in CIRCULAR or kind.startswith("stacked"):
                raise ValueError("このグラフで近似曲線は使用できません。")
            node = ordered(series, "trendline", SERIES)
            child(
                node,
                "trendlineType",
                val=choice(options["trend"], ("linear", "exp", "log", "poly", "power", "movingAvg")),
            )
    if "error" in options:
        discard(series, "errBars")
        if options["error"] != "0":
            if kind in CIRCULAR:
                raise ValueError("円とドーナツに誤差範囲はありません。")
            node = ordered(series, "errBars", SERIES)
            if kind in POINTS:
                child(node, "errDir", val="y")
            child(node, "errBarType", val="both")
            child(node, "errValType", val="fixedVal")
            child(node, "val", val=dimension(options["error"], 0, 1e12))


def data_ref(series, tag, formula, text=False):
    discard(series, tag)
    parent = ordered(series, tag, SERIES)
    child(child(parent, "strRef" if text else "numRef"), "f").text = formula


def series_set(book, area, kind, columns, start, axis_ids, options):
    tag = "bar" if kind in ("bar", "column", "stacked", "stackedBar") else kind
    group = child(area, tag + "Chart")
    if tag == "bar":
        child(group, "barDir", val="bar" if kind in ("bar", "stackedBar") else "col")
        child(group, "grouping", val="stacked" if kind.startswith("stacked") else "clustered")
    elif kind in ("area", "line"):
        child(group, "grouping", val="standard")
    elif kind == "scatter":
        child(group, "scatterStyle", val="marker")
    if kind in CIRCULAR:
        child(group, "varyColors", val=1)
    for i, (name, ref) in enumerate(columns[1:]):
        series = child(group, "ser")
        child(series, "idx", val=start + i)
        child(series, "order", val=start + i)
        child(child(series, "tx"), "v").text = name
        if kind == "scatter":
            child(child(series, "marker"), "symbol", val="circle")
        style_series(book, series, kind, options)
        data_ref(series, "xVal" if kind in POINTS else "cat", columns[0][1], kind not in POINTS)
        data_ref(series, "yVal" if kind in POINTS else "val", ref)
        if kind == "bubble":
            data_ref(series, "bubbleSize", columns[2][1])
            break
    if kind == "doughnut":
        child(group, "holeSize", val=55)
    if kind.startswith("stacked"):
        child(group, "overlap", val=100)
    if kind not in CIRCULAR:
        for idx in axis_ids:
            child(group, "axId", val=idx)


def axis_pair(area, kind, ids, secondary=False):
    horizontal = kind in ("bar", "stackedBar")
    for i in range(2):
        axis = child(area, "valAx" if i or kind in POINTS else "catAx")
        child(axis, "axId", val=ids[i])
        child(child(axis, "scaling"), "orientation", val="minMax")
        child(axis, "delete", val=int(secondary and not i))
        child(
            axis, "axPos", val=("t" if secondary else "b") if i == int(horizontal) else ("r" if secondary else "l")
        )
        if i and not secondary:
            child(axis, "majorGridlines")
        child(axis, "crossAx", val=ids[1 - i])
        child(axis, "crosses", val="max" if secondary else "autoZero")


def general(book, chart, options, title):
    a = book.pkg.namespaces["a"]
    if title:
        title_text(chart, a, title)
        ordered(chart, "autoTitleDeleted", STRUCTURE).set("val", "0")
    if "legend" in options:
        location = choice(options["legend"], ("none", "l", "r", "t", "b", "tr"))
        if location == "none":
            discard(chart, "legend")
        else:
            legend = ordered(chart, "legend", STRUCTURE)
            ordered(legend, "legendPos", "legendPos legendEntry layout overlay spPr txPr extLst".split()).set(
                "val", location
            )
    if "blank" in options:
        ordered(chart, "dispBlanksAs", STRUCTURE).set("val", choice(options["blank"], ("gap", "zero", "span")))
    if {"max", "min", "unit", "axisTitle"} & options.keys():
        axes = chart.findall("{*}plotArea/{*}valAx")
        axis = axes[integer(options.get("axis", str(len(axes))), 1, len(axes)) - 1]
        for key in ("max", "min"):
            if key in options:
                scaling = ordered(axis, "scaling", AXIS)
                ordered(scaling, key, ["logBase", "orientation", "max", "min", "extLst"]).set(
                    "val", dimension(options[key], -1e15, 1e15)
                )
        if "unit" in options:
            ordered(axis, "majorUnit", AXIS).set("val", dimension(options["unit"], 0.000001, 1e15))
        if "axisTitle" in options:
            ordered(axis, "title", AXIS)
            title_text(axis, a, options["axisTitle"])


def chart_tree(book, kind, columns, title, opts):
    if kind == "combo" and len(columns) < 3 or kind == "bubble" and len(columns) != 3:
        raise ValueError("複合グラフ・バブルには項目、値、別の値の3列を指定してください。")
    if kind == "pie" and len(columns) != 2:
        raise ValueError("円グラフは1系列を選んでください。")
    c, a = book.pkg.namespaces["c"], book.pkg.namespaces["a"]
    root = xml.Element(q(c, "chartSpace"), nsmap={"c": c, "a": a, "r": book.pkg.namespaces["r"]})
    child(root, "date1904", val=int(book.since1904))
    child(root, "lang", val="ja-JP")
    chart = child(root, "chart")
    area = child(chart, "plotArea")
    child(area, "layout")
    ids = [2201, 2202]
    if kind == "combo":
        series_set(book, area, "column", columns[:-1], 0, ids, opts)
        series_set(book, area, "line", [columns[0], columns[-1]], len(columns) - 2, [2203, 2204], {})
        axis_pair(area, "column", ids)
        axis_pair(area, "line", [2203, 2204], True)
    else:
        series_set(book, area, kind, columns, 0, ids, opts)
        if kind not in CIRCULAR:
            axis_pair(area, kind, ids)
    child(chart, "plotVisOnly", val=1)
    general(book, chart, opts, title)
    return root


def create(book, sheet, area, value, opts):
    from packages.model.src.office_chartx import chart_style, extended

    kind = choice(opts["chart"], KINDS)
    columns = source_columns(book, sheet, opts)
    pkg = book.pkg
    path, root = drawing(book, sheet)
    if kind in EXTENDED:
        tree = extended(book, kind, columns, value)
        part = part_name(pkg, "charts/", "chartEx")
        rid = pkg.attach(
            path,
            part,
            tree,
            "application/vnd.ms-office.chartex+xml",
            "http://schemas.microsoft.com/office/2014/relationships/chartEx",
        )
        chart_style(pkg, part)
    else:
        tree = chart_tree(book, kind, columns, value, opts)
        part = part_name(pkg, "charts/", "chart")
        rid = pkg.attach(path, part, tree, PREFIX + "drawingml.chart+xml", "chart")
    link_chart(book, root, area, value or KINDS[kind], rid, xml.QName(tree).namespace, opts)


def chart_at(book, sheet, index):
    path = book.pkg.targets(book.sheets[sheet], "drawing")[0]
    root = book.pkg.trees[path]
    element = root[integer(index, 1, len(root)) - 1].find(".//{*}chart")
    if element is None:
        raise ValueError("グラフの図番号を指定してください。")
    return book.pkg.links[path][element.attrib[book.rid]][1]


def modify(book, sheet, target, value, opts):
    from packages.model.src.office_chartx import edit_extended

    path = chart_at(book, sheet, target)
    root = book.pkg.edit(path)
    if root.tag == q(CX, "chartSpace"):
        edit_extended(book, root, sheet, value, opts)
        return
    chart = root.find("{*}chart")
    series = chart.findall("{*}plotArea/*/{*}ser")
    item = series[integer(opts.get("series", "1"), 1, len(series)) - 1]
    kind = group_type(item.getparent())
    if not kind:
        raise ValueError("この種類のグラフ編集は未検証です。")
    general(book, chart, opts, value)
    style_series(book, item, kind, opts)
    if "label" in opts:
        discard(item, "tx")
        child(ordered(item, "tx", SERIES), "v").text = limited(opts["label"])
    if root.find("{*}pivotSource") is not None and {"categories", "values", "bubbleSize"} & opts.keys():
        raise ValueError("ピボットグラフの系列は集計元から変更してください。")
    for key, tag in (
        ("categories", "xVal" if kind in POINTS else "cat"),
        ("values", "yVal" if kind in POINTS else "val"),
        ("bubbleSize", "bubbleSize"),
    ):
        if key in opts:
            if key == "bubbleSize" and kind != "bubble":
                raise ValueError("バブルの系列を指定してください。")
            formula = absolute(opts.get("source", sheet), opts[key])
            data_ref(item, tag, formula, tag == "cat")


def resolve(book, expr):
    expr = book.names.get((None, expr.upper()), expr)
    node = Expression(expr).parse()
    if node[0] not in ("cell", "range") or node[1] not in book.sheets:
        raise ValueError("系列の参照先が不明です。")
    return node[1], node[2]


def reference_values(book, expr):
    sheet, area = resolve(book, expr)
    return [book.values.get((sheet, cell), BLANK) for row in positions(area, 20000) for cell in row]


def pivot_data(book, tree):
    source = tree.findtext("{*}pivotSource/{*}name")
    if not source:
        return None
    sheet, _, name = source.rpartition("!")
    sheet = sheet.rsplit("]", 1)[-1].strip("'")
    if sheet not in book.sheets:
        raise ValueError("ピボットグラフの参照先を確認してください。")
    for path in book.pkg.targets(book.sheets[sheet], "pivotTable"):
        pivot = book.pkg.trees[path]
        if pivot.get("name") == name:
            position = pivot.find("{*}location")
            top, left, bottom, right = bounds(position.get("ref"))
            return (
                sheet,
                top + int(position.get("firstDataRow")),
                left,
                bottom - int(pivot.get("rowGrandTotals", "1") != "0"),
                right,
            )
    raise ValueError("ピボットグラフの集計元が見つかりません。")


def reference_cache(book, ref, pivot):
    expr = ref.findtext("{*}f")
    kind = local(ref)
    if kind not in {"numRef", "strRef"} or not expr:
        raise ValueError("多段グラフの参照はExcelで更新してください。")
    if pivot and local(ref.getparent()) in ("cat", "val"):
        source, start, _, end, _ = pivot
        _, area = resolve(book, expr)
        _, col, _, _ = bounds(area)
        expr = absolute(source, address(start, col) + ":" + address(end, col))
        ref.find("{*}f").text = expr
    values = reference_values(book, expr)
    if kind == "numRef" and any(item[0] not in {"number", "blank"} for item in values):
        if local(ref.getparent()) != "cat":
            raise ValueError("グラフの数値系列を確認してください。")
        kind = "strRef"
        ref.tag = q(book.pkg.namespaces["c"], kind)
        discard(ref, "numCache")
    tag = kind.replace("Ref", "Cache")
    dest = ordered(ref, tag, ["f", tag, "extLst"])
    discard(dest, "pt")
    discard(dest, "ptCount")
    ordered(dest, "ptCount", ["formatCode", "ptCount", "pt", "extLst"]).set("val", str(len(values)))
    for i, val in enumerate(values):
        if val[0] != "blank":
            point = (
                ordered(dest, "pt", ["formatCode", "ptCount", "pt", "extLst"], multiple=True)
                if dest.find("{*}extLst") is not None
                else child(dest, "pt")
            )
            point.set("idx", str(i))
            child(point, "v").text = as_value(val)
    return len(values)


def refresh_charts(book):
    from packages.model.src.office_chartx import refresh_extended

    for path, tree in list(book.pkg.trees.items()):
        if tree.tag == q(CX, "chartSpace"):
            refresh_extended(book, path, tree)
        elif tree.tag == q(book.pkg.namespaces["c"], "chartSpace"):
            pivot = pivot_data(book, tree)
            for series in tree.iter("{*}ser"):
                lengths = set()
                for formula in series.iter(q(book.pkg.namespaces["c"], "f")):
                    ref = formula.getparent()
                    book.pkg.edit(path, chart_cache=True)
                    n = reference_cache(book, ref, pivot)
                    if local(ref.getparent()) in ("cat", "val", "xVal", "yVal", "bubbleSize"):
                        lengths.add(n)
                if len(lengths) > 1:
                    raise ValueError("項目と系列の長さが異なります。")
            guard(book.pkg.start)


def data_points(book, element):
    expr = element.findtext(".//{*}f") or ""
    items = reference_values(book, expr) if expr else []
    return [as_value(item)[:128] for item in items[:40]], expr


def preview(book, tree):
    chart = tree.find("{*}chart")
    title = "".join(chart.find("{*}title").itertext()) if chart.find("{*}title") is not None else ""
    series = []
    pivot = pivot_data(book, tree)
    if tree.tag == q(CX, "chartSpace"):
        layout = chart.find(".//{*}series").get("layoutId")
        kind = {"clusteredColumn": "histogram", "waterfall": "waterfall"}.get(layout, "")
        for row in tree.findall("{*}chartData/{*}data")[:16]:
            numbers = row.find("{*}numDim")
            labels = row.find("{*}strDim")
            vals, ref = data_points(book, numbers)
            categories = data_points(book, labels)[0] if labels is not None else []
            series.append(
                dict(
                    kind=kind,
                    name=title,
                    values=vals,
                    ref=book.names.get((None, ref.upper()), ref),
                    categories=categories,
                )
            )
    else:
        for item in chart.findall("{*}plotArea/*/{*}ser")[:16]:
            group = group_type(item.getparent())
            cat = item.find("{*}xVal" if group in POINTS else "{*}cat")
            vals, ref = data_points(book, item.find("{*}yVal" if group in POINTS else "{*}val"))
            cats, xref = data_points(book, cat) if cat is not None else ([], "")
            if pivot and ref:
                tab, start, _, end, _ = pivot
                _, line = resolve(book, ref)
                _, _, last, _ = bounds(line)
                if last > end:
                    vals, cats = vals[: end - start + 1], cats[: end - start + 1]
            caption = item.findtext("{*}tx/{*}v") or item.findtext("{*}tx/{*}strRef/{*}strCache/{*}pt/{*}v")
            size = data_points(book, item.find("{*}bubbleSize"))[0] if group == "bubble" else []
            series.append(
                dict(
                    kind=group,
                    name=(caption or ref)[:256],
                    values=vals,
                    categories=cats,
                    ref=ref,
                    xref=xref,
                    sizes=size,
                )
            )
        kinds = {x["kind"] for x in series}
        kind = "combo" if len(kinds) > 1 else next(iter(kinds), "")
    return dict(
        chart=KINDS.get(kind, "未検証"),
        title=title[:500],
        series=series,
        pivot=tree.find("{*}pivotSource") is not None,
    )


def illustrations(book, sheet):
    from base64 import b64encode

    pkg = book.pkg
    results = []
    remaining = 240000
    for path in pkg.targets(book.sheets[sheet], "drawing"):
        for i, node in enumerate(pkg.trees[path][:60], 1):
            meta = node.find(".//{*}cNvPr")
            if meta is None:
                continue
            info: dict[str, object] = dict(
                target=str(i),
                name=meta.get("name", "")[:150],
                alt=meta.get("descr", "")[:500],
                anchor=node.get("editAs", local(node)),
                position=current_position(node),
                text="".join(t.text or "" for t in node.findall("{*}sp/{*}txBody/{*}p/{*}r/{*}t"))[:500],
            )
            chart = node.find(".//{*}chart")
            if chart is not None:
                try:
                    art = preview(book, pkg.trees[pkg.links[path][chart.attrib[book.rid]][1]])
                    size = len(str(art).encode("utf-8"))
                    if size < remaining:
                        info.update(art)
                        remaining -= size
                    else:
                        info["chart"] = "表示上限"
                except ValueError, LookupError, AttributeError:
                    info["chart"] = "未検証"
            blip = node.find("{*}pic/{*}blipFill/{*}blip")
            if blip is not None and (rid := blip.get(q(pkg.namespaces["r"], "embed"))):
                name = pkg.links[path][rid][1]
                if pkg.types[name] in {"image/png", "image/jpeg"} and len(pkg.files[name]) * 2 <= remaining:
                    url = "data:" + pkg.types[name] + ";base64," + b64encode(pkg.files[name]).decode()
                    info["image"] = url
                    remaining -= len(url)
            results.append(info)
            guard(pkg.start)
    return results
