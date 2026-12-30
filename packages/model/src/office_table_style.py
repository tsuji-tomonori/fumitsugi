"""表の寸法、罫線と見出し行の印刷方式を調整する。"""

from packages.model.src import office_word as w
from packages.model.src import office_word_table as tb
from packages.model.src.office_elements import choice, color, integer
from packages.model.src.office_sections import length

ALIGN = {"left": "左", "center": "中央", "right": "右"}
VALIGN = {"top": "上", "center": "中央", "bottom": "下"}
DIRECTION = {"lrTb": "横書き", "tbRl": "縦書き", "btLr": "下から上", "tbRlV": "縦書き・英字も縦"}
LINE = {"single": "実線", "double": "二重", "dotted": "点線", "dashed": "破線", "thick": "太線", "nil": "なし"}
LAYOUT = {"fixed": "幅を固定", "autofit": "自動調整"}
WRAP = {"around": "表を囲む", "none": "なし"}


def borders(props, opts):
    group = w.set_prop(props, "tcBorders", tb.CELL)
    edges = opts.get("edges", "top,left,bottom,right").split(",")
    for edge in edges:
        w.set_prop(
            group,
            choice(edge, tb.EDGES),
            tb.EDGES,
            val=choice(opts.get("line", "single"), LINE),
            sz=integer(opts.get("weight", 6), 2, 96),
            color=color(opts.get("color", "343D46")),
        )


def format_cell(tc, opts):
    prop = tb.props(tc)
    if options := opts.get("padding"):
        pads = options.split(",")
        if len(pads) != 4:
            raise ValueError("上、右、下、左の順で4個の値を入力してください。")
        box = w.set_prop(prop, "tcMar", tb.CELL)
        for edge, value in zip(("top", "right", "bottom", "left"), pads, strict=True):
            w.set_prop(box, edge, tb.EDGES, w=length(value), type="dxa")
    if fill := opts.get("fill"):
        w.set_prop(prop, "shd", tb.CELL, val="clear", fill=color(fill))
    if {"edges", "line", "weight", "color"} & opts.keys():
        borders(prop, opts)
    if valign := opts.get("valign"):
        w.set_prop(prop, "vAlign", tb.CELL, val=choice(valign, VALIGN))
    if direction := opts.get("direction"):
        w.set_prop(prop, "textDirection", tb.CELL, val=choice(direction, DIRECTION))
    if align := opts.get("align"):
        for p in tc.findall("{*}p"):
            w.set_prop(w.properties(p, "pPr"), "jc", w.PPR, val=choice(align, ALIGN))


def layout(doc, grid, prop, opts):
    if key := opts.get("style"):
        if key == "-":
            w.remove(prop.find("{*}tblStyle"))
        else:
            if key not in {"TableGrid", "TableNormal"} and w.attr(doc.styles.get(key), "type") != "table":
                raise ValueError("登録済みの表スタイルを指定してください。")
            w.set_prop(prop, "tblStyle", tb.TABLE, val=key)
    if wrap := opts.get("wrap"):
        if choice(wrap, WRAP) == "none":
            w.remove(prop.find("{*}tblpPr"))
        else:
            pad = length(opts.get("space", 2))
            w.set_prop(
                prop,
                "tblpPr",
                tb.TABLE,
                vertAnchor="text",
                horzAnchor="margin",
                tblpX=length(opts.get("x", 0)),
                tblpY=length(opts.get("y", 0)),
                leftFromText=pad,
                rightFromText=pad,
                topFromText=pad,
                bottomFromText=pad,
            )
    if setting := opts.get("layout"):
        w.set_prop(prop, "tblLayout", tb.TABLE, type=choice(setting, LAYOUT))
        if setting == "autofit":
            w.set_prop(prop, "tblW", tb.TABLE, w=0, type="auto")
    if widths := opts.get("widths"):
        selected = [length(s) for s in widths.split(",")]
        if len(selected) != len(grid.cols) or min(selected) < 40 or sum(selected) > 31680:
            raise ValueError("各列の幅をmmで指定してください。")
        grid.widths = selected
    if opts.get("equal") == "1":
        grid.widths = [sum(grid.widths) // len(grid.widths)] * len(grid.widths)
    if (opts.get("widths") or opts.get("equal") == "1" or opts.get("layout") == "fixed") and opts.get(
        "layout"
    ) != "autofit":
        w.set_prop(prop, "tblW", tb.TABLE, w=sum(grid.widths), type="dxa")


def change(doc, target, opts):
    grid, region = tb.locate(doc, target)
    grid.mutable()
    prop = w.properties(grid.node, "tblPr")
    layout(doc, grid, prop, opts)
    start, _, end, _ = grid.region(region)
    if "/" not in target:
        start, end = 0, len(grid.rows) - 1
    count = integer(opts.get("headers", 0), 0, len(grid.rows))
    if any(a < count <= b for a, _, b, _ in grid.rect.values()):
        raise ValueError("縦結合の途中を見出し行の境目にはできません。")
    for i, row in enumerate(grid.rows):
        if "headers" in opts:
            if i < count:
                w.set_prop(w.properties(row, "trPr"), "tblHeader", tb.ROW, val=None)
            else:
                w.remove(row.find("{*}trPr/{*}tblHeader"))
        if start <= i <= end:
            if "split" in opts:
                if choice(opts["split"], {"1", "0"}) == "0":
                    w.set_prop(w.properties(row, "trPr"), "cantSplit", tb.ROW, val=None)
                else:
                    w.remove(row.find("{*}trPr/{*}cantSplit"))
            if height := opts.get("height"):
                w.set_prop(
                    w.properties(row, "trPr"),
                    "trHeight",
                    tb.ROW,
                    val=length(height),
                    hRule=choice(opts.get("rule", "atLeast"), {"exact", "atLeast", "auto"}),
                )
    for tc in grid.selected(region) if "/" in target else grid.rect:
        format_cell(tc, opts)
    if "widths" in opts or opts.get("equal") == "1":
        grid.sync()
