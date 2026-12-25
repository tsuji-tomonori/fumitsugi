"""公開済み表の指定範囲だけを、元の版を一切変更せず出力用の見える値へ射影する。"""

import copy
import csv
import io
import math
import re
import zipfile
from datetime import date, datetime, time
from xml.etree import ElementTree as ET

if __package__:
    from packages.model.src import spreadsheet_chart as charts
    from packages.model.src import spreadsheet_data_table as data
    from packages.model.src import spreadsheet_formula as formulas
    from packages.model.src import spreadsheet_pivot as pivots
    from packages.model.src import spreadsheet_rules as rules
    from packages.model.src.spreadsheet_display import MARKDOWN_EMPHASIS, display
    from packages.model.src.spreadsheet_import import rect
else:
    import spreadsheet_chart as charts
    import spreadsheet_data_table as data
    import spreadsheet_formula as formulas
    import spreadsheet_pivot as pivots
    import spreadsheet_rules as rules
    from spreadsheet_display import MARKDOWN_EMPHASIS, display
    from spreadsheet_import import rect

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
CTS = "http://schemas.openxmlformats.org/package/2006/content-types"
MAIN = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"
BLANK = {"kind": "blank", "value": None}


def get_sheet(book, table_id, sheet_id):
    table = next((v for v in book["tables"] if v["id"] == table_id), None)
    if table is None:
        raise ValueError("表示中の表を選択してください。")
    sheet = next((s for s in table["sheets"] if s["id"] == sheet_id and not s.get("hidden")), None)
    if sheet is None:
        raise ValueError("表示中のシートを選択してください。")
    return table, sheet


def raw_bounds(sheet, item):
    a, b = data.indices(sheet)
    return a[item["first_row"]], a[item["last_row"]], b[item["first_column"]], b[item["last_column"]]


def positions(bounds):
    a, b, c, d = bounds
    return {(r, col) for r in range(a, b + 1) for col in range(c, d + 1)}


class ExportColumnsError(ValueError):
    pass


def visible_coords(sheet, bounds, columns=None):
    a, b, c, d = bounds
    if b >= len(sheet["rows"]) or d >= len(sheet["columns"]):
        raise ValueError("出力範囲がシートの外にあります。")
    chosen = list(range(c, d + 1)) if columns is None else list(columns)
    if (
        not chosen
        or len(set(chosen)) != len(chosen)
        or chosen != sorted(chosen)
        or any(type(v) is not int or v < c or v > d for v in chosen)
    ):
        raise ExportColumnsError("出力対象列を範囲内から指定してください。")
    rows = [r for r in data.visible_rows(sheet) if a <= r <= b]
    cols = [v for v in chosen if not sheet["columns"][v].get("hidden")]
    if not rows or not cols:
        raise ValueError("表示されている行・列を一つ以上指定してください。")
    return rows, cols


def formula_for_range(raw, rowmap, colmap):
    if formulas.has_qualified_text(raw):
        raise ValueError("別シート参照")

    def shift(r, c, fr, fc):
        if r not in rowmap or c not in colmap:
            raise ValueError("範囲外・非表示の参照")
        return formulas.address(rowmap[r], colmap[c], fr, fc)

    def range_shift(a, b):
        if not all(
            r in rowmap and c in colmap
            for r, c in positions((min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1])))
        ):
            raise ValueError("範囲内に非表示または未選択の行列があります。")
        return shift(*a) + ":" + shift(*b)

    return formulas.rewrite(raw, shift, range_shift)


def safe_source(sheet, bounds):
    if sheet.get("hidden"):
        return False
    a, b, c, d = bounds
    return set(range(a, b + 1)) <= set(data.visible_rows(sheet)) and not any(
        sheet["columns"][v].get("hidden") for v in range(c, d + 1)
    )


def chart_scope(table, sheet, chart, selected):
    if chart.get("sheet") != sheet["id"]:
        return False
    if chart.get("pivot"):
        pivot = next((p for p in sheet.get("pivot_views", []) if p["id"] == chart["pivot"]), None)
        if not pivot:
            return False
        source = pivots.source_sheet(sheet, pivot, table)
        if source["id"] != sheet["id"]:
            return False
        bounds = pivots.source_bounds(sheet, pivot, table)
    else:
        source = sheet
        bounds = (
            data.bounds(sheet, data.table(sheet, chart["named"]))
            if chart.get("named")
            else raw_bounds(sheet, chart["range"])
        )
    return safe_source(source, bounds) and positions(bounds) <= selected


def border_at(source, r, c, side):
    opposite = {
        "top": (-1, 0, "bottom"),
        "left": (0, -1, "right"),
        "right": (0, 1, "left"),
        "bottom": (1, 0, "top"),
    }

    def stored(row, col, key):
        return (source.get((row, col), {}).get("style") or {}).get("borders", {}).get(key)

    own = stored(r, c, side)
    if side not in opposite:
        return own
    dr, dc, key = opposite[side]
    neighbor = stored(r + dr, c + dc, key)
    return (neighbor or own) if side in ("top", "left") else (own or neighbor)


def excel_sheet_name(name):
    cleaned = re.sub(r"[\\/*?:\[\]\x00-\x1f\ud800-\udfff\ufffe\uffff]", "_", name).strip("'")[:31]
    return cleaned or "表"


def projection(
    book,
    table_id,
    sheet_id,
    range_text,
    columns=None,
    *,
    preserve_formulas=True,
    include_pivots=False,
    include_charts=False,
):
    table, sheet = get_sheet(book, table_id, sheet_id)
    bounds = rect(range_text)
    rows, cols = visible_coords(sheet, bounds, columns)
    selected = {(r, c) for r in rows for c in cols}
    rowmap = {v: i for i, v in enumerate(rows)}
    colmap = {v: i for i, v in enumerate(cols)}
    issues = []
    if excel_sheet_name(sheet["name"]) != sheet["name"]:
        issues.append("Excelのシート名を31文字以内・使用可能な文字へ変換")
    excluded = len(positions(bounds) - selected)
    if excluded:
        issues.append(f"非表示・未選択セル {excluded}件を除外")
    source = data.cells(sheet)
    overlay = rules.appearance(sheet)
    merged = []
    covered = set()
    for m in sheet.get("merges", []):
        area = raw_bounds(sheet, m)
        members = positions(area)
        if not members & selected:
            continue
        anchor = (area[0], area[2])
        covered |= members - {anchor}
        if members <= selected:
            merged.append((rowmap[area[0]], rowmap[area[1]], colmap[area[2]], colmap[area[3]]))
        else:
            issues.append(f"{formulas.address(*anchor)}: 範囲外/非表示を含む結合を解除、見える起点値のみ")
    result_pivots = {}
    for p in sheet.get("pivot_views", []):
        try:
            source_sheet = pivots.source_sheet(sheet, p, table)
            source_bounds = pivots.source_bounds(sheet, p, table)
            observed = pivots.compute(sheet, p, table)
            output = pivots.output(sheet, p, observed, table=table)
        except (ValueError, KeyError) as exc:
            issues.append(f"集計 {p['id']}: {exc}、除外")
            continue
        if not selected & output.keys():
            continue
        if not include_pivots or not safe_source(source_sheet, source_bounds):
            issues.append(f"集計 {p['id']}: 未選択または非表示原明細を含むため除外")
            continue
        result_pivots.update(output)
        issues.append(f"集計 {p['id']}: 編集できる集計定義ではなく表示済み集計値のみ")
    cells_out = {}
    for old in sorted(selected):
        if old in covered:
            continue
        r, c = old
        item = copy.deepcopy(source.get(old, {}))
        pivot = result_pivots.get(old)
        if pivot:
            item = {
                "input": {"kind": "blank", "value": None}
                if pivot.get("empty")
                else {"kind": pivot["kind"], "value": pivot["value"]}
            }
            if pivot.get("ratio"):
                item["style"] = {"number_format": "percent:2"}
        edges = {
            side: value
            for side in ("top", "right", "bottom", "left", "diagonal_up", "diagonal_down")
            if (value := border_at(source, r, c, side))
        }
        if not item and not edges:
            continue
        cell = {"input": copy.deepcopy(item.get("result") or item.get("input") or BLANK)}
        if item.get("style"):
            cell["style"] = copy.deepcopy(item["style"])
            # Formula results and non-text values never become Markdown by projecting a frozen value.
            if cell["style"].get("number_format") == MARKDOWN_EMPHASIS and (
                item.get("formula") or cell["input"]["kind"] != "text"
            ):
                cell["style"].pop("number_format", None)
        if edges:
            cell.setdefault("style", {})["borders"] = copy.deepcopy(edges)
        if effect := overlay.get(old):
            cell.setdefault("style", {}).update(
                {k: v for k, v in effect.items() if k in ("background", "foreground")}
            )
        if item.get("formula"):
            addr = formulas.address(r, c)
            if (
                preserve_formulas
                and formulas.managed(sheet)
                and item.get("result", {}).get("kind") != "error"
                and not formulas.has_clock_formula({"cells": [item]})
            ):
                try:
                    cell["formula"] = formula_for_range(item["formula"], rowmap, colmap)
                except (ValueError, formulas.FormulaProblem) as exc:
                    issues.append(f"{addr}: {exc}。表示済み値に固定")
            else:
                issues.append(f"{addr}: 数式は表示済み値に固定")
        cells_out[(rowmap[r], colmap[c])] = cell
    chart_images = []
    for chart in book.get("chart_views", []):
        if chart["table"] != table_id or chart["sheet"] != sheet_id:
            continue
        if not include_charts or not chart_scope(table, sheet, chart, selected):
            issues.append(f"グラフ {chart['title']}: 選択範囲外/非表示原明細または未選択のため除外")
            continue
        observed = charts.observation(book, chart)
        if observed.get("error"):
            issues.append(f"グラフ {chart['title']}: {observed['error']}、除外")
            continue
        chart_images.append(
            {"id": chart["id"], "title": chart["title"], "alt": chart["alt"], "geometry": observed["geometry"]}
        )
        issues.append(f"グラフ {chart['title']}: 編集可能な定義でなく画像")
    if any(
        sheet.get(g)
        for g in ("validation_rules", "format_rules", "protections", "data_tables", "pivots", "charts")
    ):
        issues.append("入力規則・保護・条件書式・明細定義等は出力せず、見えるセル書式/値のみ")
    if any(
        (v.get("style") or {}).get(k) is not None
        for v in cells_out.values()
        for k in ("zero", "negative", "orientation")
    ):
        issues.append("ゼロ・負数の特別表示や向きはExcelの標準表示へ変換")
    if any((v.get("style") or {}).get("number_format") == MARKDOWN_EMPHASIS for v in cells_out.values()):
        issues.append(
            "Excel・CSVではMarkdown強調の表示を再現せず、元の文字列を保持します。印刷では表示を保持します。"
        )
    if any(v.get("style", {}).get("borders") for v in cells_out.values()):
        for cell in cells_out.values():
            borders = (cell.get("style") or {}).get("borders", {})
            if any(v["width"] > 3 for v in borders.values()) or (
                borders.get("diagonal_up")
                and borders.get("diagonal_down")
                and borders["diagonal_up"] != borders["diagonal_down"]
            ):
                issues.append("Excel非対応の一部罫線幅・対角線は近い線種に変換")
                break
    return {
        "table": table["name"],
        "sheet": sheet["name"],
        "table_id": table_id,
        "sheet_id": sheet_id,
        "range": range_text,
        "rows": rows,
        "columns": cols,
        "row_sizes": [sheet["rows"][r].get("size") for r in rows],
        "column_sizes": [sheet["columns"][c].get("size") for c in cols],
        "cells": cells_out,
        "merges": merged,
        "charts": chart_images,
        "issues": issues,
    }


def csv_safe(value):
    """数値の負号は保持し、文字列先頭の式注入・制御文字を安全なテキストにする。"""
    raw = value.get("value")
    if raw is None:
        return ""
    if isinstance(raw, str) and "\x00" in raw:
        raise ValueError("NULを含む値はCSVに安全に出力できません。範囲を変更してください。")
    if value["kind"] == "text" and (
        re.match(r"^[\s\x00-\x1f\ufeff\u200b]*[=+@\-＝＋－＠]", raw) or raw.startswith(("\t", "\r", "\n"))
    ):
        return "'" + raw
    if value["kind"] == "boolean":
        return "TRUE" if raw else "FALSE"
    return str(raw)


def csv_bytes(projected, encoding, delimiter):
    if encoding not in ("utf-8-sig", "cp932") or delimiter not in (",", "\t", ";"):
        raise ValueError("CSVの文字コード・区切りを選択してください。")
    target = io.StringIO(newline="")
    writer = csv.writer(target, delimiter=delimiter, lineterminator="\r\n")
    for r in range(len(projected["rows"])):
        writer.writerow(
            [
                csv_safe(projected["cells"].get((r, c), {}).get("input", BLANK))
                for c in range(len(projected["columns"]))
            ]
        )
    try:
        return target.getvalue().encode(encoding, errors="strict")
    except UnicodeError as exc:
        raise ValueError("選択した文字コードで表せない文字があります。UTF-8を選択してください。") from exc


def elt(parent, tag, attrs=None, text=None):
    out = ET.SubElement(parent, tag, {k: str(v) for k, v in (attrs or {}).items()})
    if text is not None:
        out.text = str(text)
    return out


def xml_bytes(root):
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def excel_format(code):
    if not code or code == "standard":
        return None
    if code == "text":
        return "@"
    if code == "integer":
        return "0"
    if code in ("date", "time", "datetime"):
        return {"date": "yyyy-mm-dd", "time": "hh:mm:ss", "datetime": "yyyy-mm-dd hh:mm:ss"}[code]
    pieces = code.split(":")
    if pieces[0] in ("decimal", "group", "percent", "currency") and pieces[-1].isdigit():
        precision = int(pieces[-1])
        if not 0 <= precision <= 6:
            return None
        decimals = "" + ("." + "0" * precision if precision else "")
        if pieces[0] == "currency" and len(pieces) == 3 and pieces[1] in ("JPY", "USD", "EUR", "GBP"):
            return {"JPY": "¥", "USD": "$", "EUR": "€", "GBP": "£"}[pieces[1]] + "#,##0" + decimals
        if pieces[0] == "group":
            return "#,##0" + decimals
        if pieces[0] == "percent":
            return "0" + decimals + "%"
        return "0" + decimals
    return None


def rgb(value):
    if value and re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        return "FF" + value[1:].upper()
    return None


def border_style(item):
    line = item["line"]
    width = item["width"]
    if line == "solid":
        return "thin" if width == 1 else "medium" if width == 2 else "thick"
    if line == "dashed":
        return "dashed" if width == 1 else "mediumDashed"
    return line if line in ("double", "dotted") else "thin"


class ExcelStyles:
    def __init__(self):
        self.root = ET.Element("styleSheet", {"xmlns": NS})
        self.num = elt(self.root, "numFmts")
        self.fonts = elt(self.root, "fonts")
        self.fills = elt(self.root, "fills")
        self.borders = elt(self.root, "borders")
        self.base = elt(self.root, "cellStyleXfs")
        self.xfs = elt(self.root, "cellXfs")
        elt(self.fonts, "font")
        for kind in ("none", "gray125"):
            elt(elt(self.fills, "fill"), "patternFill", {"patternType": kind})
        elt(self.borders, "border")
        elt(self.base, "xf", {"numFmtId": 0, "fontId": 0, "fillId": 0, "borderId": 0})
        elt(self.xfs, "xf", {"numFmtId": 0, "fontId": 0, "fillId": 0, "borderId": 0, "xfId": 0})
        self.cache = {}
        self.num_ids = {}

    def key(self, style, value):
        if not style and value["kind"] not in ("date", "time", "datetime"):
            return 0
        style = style or {}
        code = style.get("number_format") or (
            value["kind"] if value["kind"] in ("date", "time", "datetime") else "standard"
        )
        key = repr(sorted(style.items())) + "|" + code
        if key in self.cache:
            return self.cache[key]
        num_id = 0
        if fmt := excel_format(code):
            if fmt not in self.num_ids:
                self.num_ids[fmt] = 164 + len(self.num_ids)
                elt(self.num, "numFmt", {"numFmtId": self.num_ids[fmt], "formatCode": fmt})
            num_id = self.num_ids[fmt]
        font_id = 0
        if any(
            style.get(v)
            for v in ("foreground", "font_size", "bold", "italic", "underline", "strikethrough", "font")
        ):
            font_id = len(self.fonts)
            font = elt(self.fonts, "font")
            for prop, tag in (("bold", "b"), ("italic", "i"), ("underline", "u"), ("strikethrough", "strike")):
                if style.get(prop):
                    elt(font, tag)
            if val := rgb(style.get("foreground")):
                elt(font, "color", {"rgb": val})
            if style.get("font_size"):
                elt(font, "sz", {"val": style["font_size"]})
            if style.get("font"):
                elt(
                    font,
                    "name",
                    {"val": {"sans": "Arial", "serif": "Times New Roman", "mono": "Courier New"}[style["font"]]},
                )
        fill_id = 0
        if val := rgb(style.get("background")):
            fill_id = len(self.fills)
            fill = elt(elt(self.fills, "fill"), "patternFill", {"patternType": "solid"})
            elt(fill, "fgColor", {"rgb": val})
        border_id = 0
        if edges := style.get("borders"):
            border_id = len(self.borders)
            attrs = {
                k: "1" for k, s in (("diagonalUp", "diagonal_up"), ("diagonalDown", "diagonal_down")) if s in edges
            }
            border = elt(self.borders, "border", attrs)
            for side in ("left", "right", "top", "bottom", "diagonal"):
                value = (
                    edges.get(side)
                    if side != "diagonal"
                    else edges.get("diagonal_up") or edges.get("diagonal_down")
                )
                if value:
                    part = elt(border, side, {"style": border_style(value)})
                    if val := rgb(value["color"]):
                        elt(part, "color", {"rgb": val})
                else:
                    elt(border, side)
        attrs = {"numFmtId": num_id, "fontId": font_id, "fillId": fill_id, "borderId": border_id, "xfId": 0}
        for id_, prop in ((num_id, "NumberFormat"), (font_id, "Font"), (fill_id, "Fill"), (border_id, "Border")):
            if id_:
                attrs["apply" + prop] = "1"
        align = {}
        if style.get("alignment"):
            align["horizontal"] = style["alignment"]
        if style.get("vertical"):
            align["vertical"] = "center" if style["vertical"] == "middle" else style["vertical"]
        if style.get("wrap"):
            align["wrapText"] = "1"
        if style.get("indent"):
            align["indent"] = style["indent"]
        if align:
            attrs["applyAlignment"] = "1"
        index = len(self.xfs)
        xf = elt(self.xfs, "xf", attrs)
        if align:
            elt(xf, "alignment", align)
        self.cache[key] = index
        return index

    def bytes(self):
        for node in (self.num, self.fonts, self.fills, self.borders, self.base, self.xfs):
            node.set("count", str(len(node)))
        return xml_bytes(self.root)


def excel_serial(value):
    kind = value["kind"]
    raw = value["value"]
    if kind == "time":
        t = time.fromisoformat(raw)
        return (t.hour * 3600 + t.minute * 60 + t.second) / 86400
    dt = datetime.fromisoformat(raw) if kind == "datetime" else datetime.combine(date.fromisoformat(raw), time())
    days = (dt - datetime(1899, 12, 31)).total_seconds() / 86400
    return days + 1 if days >= 60 else days


def add_excel_value(node, cell, styles):
    value = cell.get("input", BLANK)
    raw = value["value"]
    kind = value["kind"]
    style = styles.key(cell.get("style"), value)
    if style:
        node.set("s", str(style))
    formula = cell.get("formula")
    for text in (formula, raw):
        if isinstance(text, str) and re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", text):
            raise ValueError("Excel XMLで表現できない制御文字があります。範囲を変更してください。")
    if formula:
        elt(node, "f", text=formula[1:])
    if raw is None:
        return
    if kind == "text":
        if formula:
            node.set("t", "str")
            elt(node, "v", text=raw)
        else:
            node.set("t", "inlineStr")
            elt(elt(node, "is"), "t", {"xml:space": "preserve"}, raw)
    elif kind == "boolean":
        node.set("t", "b")
        elt(node, "v", text="1" if raw else "0")
    elif kind == "error":
        node.set("t", "e")
        elt(node, "v", text=raw)
    elif kind in ("date", "datetime") and not formula:
        node.set("t", "d")
        elt(
            node,
            "v",
            text=date.fromisoformat(raw).isoformat()
            if kind == "date"
            else datetime.fromisoformat(raw).isoformat(),
        )
    elif kind in ("date", "time", "datetime"):
        elt(node, "v", text=excel_serial(value))
    else:
        elt(node, "v", text=raw)


def xlsx_bytes(projected):
    styles = ExcelStyles()
    title = excel_sheet_name(projected["sheet"])
    root = ET.Element("worksheet", {"xmlns": NS})
    rows = len(projected["rows"])
    cols = len(projected["columns"])
    elt(root, "dimension", {"ref": "A1:" + formulas.address(rows - 1, cols - 1)})
    columns = elt(root, "cols")
    for i, size in enumerate(projected["column_sizes"], 1):
        if size:
            elt(columns, "col", {"min": i, "max": i, "width": max(0, (size - 5) / 7), "customWidth": 1})
    body = elt(root, "sheetData")
    for r in range(rows):
        attrs = {"r": r + 1}
        if size := projected["row_sizes"][r]:
            attrs.update(ht=size * 0.75, customHeight=1)
        row = elt(body, "row", attrs)
        for c in range(cols):
            cell = projected["cells"].get((r, c))
            if cell is not None:
                add_excel_value(elt(row, "c", {"r": formulas.address(r, c)}), cell, styles)
    if projected["merges"]:
        merges = elt(root, "mergeCells", {"count": len(projected["merges"])})
        for a, b, c, d in projected["merges"]:
            elt(merges, "mergeCell", {"ref": formulas.address(a, c) + ":" + formulas.address(b, d)})
    workbook = ET.Element("workbook", {"xmlns": NS, "xmlns:r": REL})
    elt(elt(workbook, "sheets"), "sheet", {"name": title, "sheetId": "1", "r:id": "rId1"})
    content = ET.Element("Types", {"xmlns": CTS})
    for ext, content_type in (
        ("rels", "application/vnd.openxmlformats-package.relationships+xml"),
        ("xml", "application/xml"),
    ):
        elt(content, "Default", {"Extension": ext, "ContentType": content_type})
    for name, mime in (
        ("/xl/workbook.xml", MAIN),
        ("/xl/worksheets/sheet1.xml", "application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"),
        ("/xl/styles.xml", "application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"),
    ):
        elt(content, "Override", {"PartName": name, "ContentType": mime})
    rootrels = ET.Element("Relationships", {"xmlns": PKG})
    elt(rootrels, "Relationship", {"Id": "rId1", "Type": REL + "/officeDocument", "Target": "xl/workbook.xml"})
    rels = ET.Element("Relationships", {"xmlns": PKG})
    elt(rels, "Relationship", {"Id": "rId1", "Type": REL + "/worksheet", "Target": "worksheets/sheet1.xml"})
    elt(rels, "Relationship", {"Id": "rId2", "Type": REL + "/styles", "Target": "styles.xml"})
    parts = {
        "[Content_Types].xml": xml_bytes(content),
        "_rels/.rels": xml_bytes(rootrels),
        "xl/workbook.xml": xml_bytes(workbook),
        "xl/_rels/workbook.xml.rels": xml_bytes(rels),
        "xl/worksheets/sheet1.xml": xml_bytes(root),
        "xl/styles.xml": styles.bytes(),
    }
    stream = io.BytesIO()
    # Stored zip keeps decompression ratio bounded even for large repetitive documents.
    with zipfile.ZipFile(stream, "w", zipfile.ZIP_STORED) as output:
        for name, raw in parts.items():
            output.writestr(zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0)), raw)
    return stream.getvalue()


def export_failures(projected, encoding, delimiter):
    """実生成と同じ入口で、選択した形式の出力不能理由を個別に返す。"""
    failures = {}
    for kind, generate in (
        ("xlsx", lambda: xlsx_bytes(projected)),
        ("csv", lambda: csv_bytes(projected, encoding, delimiter)),
    ):
        try:
            generate()
        except ValueError as exc:
            failures[kind] = str(exc)
    return failures


def svg_bytes(chart):
    shape = chart["geometry"]
    root = ET.Element(
        "svg",
        {
            "xmlns": "http://www.w3.org/2000/svg",
            "viewBox": f"0 0 {shape['width']} {shape['height']}",
            "width": str(shape["width"]),
            "height": str(shape["height"]),
            "role": "img",
            "aria-label": chart["alt"],
        },
    )
    elt(root, "title", text=chart["title"])
    for tag, attrs, label in shape["shapes"]:
        if tag not in ("text", "line", "rect", "circle", "path", "polyline", "polygon"):
            raise ValueError("未対応のグラフ描画項目です。")
        if any(k.casefold().startswith("on") or k.casefold() in ("href", "xlink:href", "style") for k in attrs):
            raise ValueError("非対応のグラフ属性です。")
        child = elt(root, tag, attrs, label if tag == "text" else None)
        if label and tag != "text":
            elt(child, "title", text=label)
    return xml_bytes(root)


def text_at(projected, r, c):
    item = projected["cells"].get((r, c), {})
    return display(item) if item else ""


class PrintInputError(ValueError):
    def __init__(self, field, message):
        super().__init__(message)
        self.field = field


def print_pages(projected, paper, orientation, margin, fit, breaks, repeat):
    sizes = {"A4": (210, 297), "A3": (297, 420), "Letter": (216, 279)}
    if (
        paper not in sizes
        or orientation not in ("portrait", "landscape")
        or type(fit) is not bool
        or type(repeat) is not bool
    ):
        raise ValueError("用紙・向き・余白5〜30mm・横幅・見出しを確認してください。")
    if type(margin) is not int or not 5 <= margin <= 30:
        raise PrintInputError("margin", "用紙・向き・余白5〜30mm・横幅・見出しを確認してください。")
    width, height = sizes[paper][:: 1 if orientation == "portrait" else -1]
    width, height = width - margin * 2, height - margin * 2
    rows = len(projected["rows"])
    if rows < 1:
        raise ValueError("改ページは出力順の2行目以降を重複なく指定してください。")
    if any(type(r) is not int or not 1 <= r < rows for r in breaks) or sorted(set(breaks)) != list(breaks):
        raise PrintInputError("breaks", "改ページは出力順の2行目以降を重複なく指定してください。")
    if any(a < cut <= b for a, b, _, _ in projected["merges"] for cut in breaks):
        raise PrintInputError("breaks", "結合セルを横切る改ページは指定できません。")
    if repeat and any(a == 0 and b > 0 for a, b, _, _ in projected["merges"]):
        raise ValueError("見出し行をまたぐ結合は繰り返し対象にできません。")
    px = sum(v or 96 for v in projected["column_sizes"])
    if not fit and px > width * 96 / 25.4:
        raise ValueError("用紙の横幅を超えます。横向き・大きな用紙または横幅に合わせるを指定してください。")
    limits = [0, *breaks, rows]
    pages = []
    for start, end in zip(limits, limits[1:]):
        body = list(range(start, end))
        if repeat and start > 0:
            body.insert(0, 0)
        pages.append(body)
    return {
        "paper": paper,
        "orientation": orientation,
        "margin": margin,
        "width_mm": width,
        "height_mm": height,
        "fit": fit,
        "repeat": repeat,
        "pages": pages,
    }


# ChromiumのCSS基準寸法 (96 px = 25.4 mm)。物理ページ端の丸めを安全側に4px確保する。
def printable_height(pages):
    return pages["height_mm"] * 96 / 25.4 - 4


def physical_pages(projected, manual, row_heights, chart_heights, overhead):
    """実測した紙面寸法から行・結合・グラフの欠落なしに手動/自動改ページを確定する。"""

    def measured(value, positive=False):
        return type(value) in (int, float) and math.isfinite(value) and (value > 0 if positive else value >= 0)

    if (
        len(row_heights) != len(projected["rows"])
        or len(chart_heights) != len(projected["charts"])
        or not all(measured(v, True) for v in (*row_heights, *chart_heights))
        or not measured(overhead)
    ):
        raise ValueError("紙面の高さを正しく測定できません。")
    budget = printable_height(manual) - overhead
    if budget <= 0:
        raise ValueError("用紙が小さすぎます。")
    repeat = manual["repeat"]
    locked = {cut for a, b, _, _ in projected["merges"] for cut in range(a + 1, b + 1)}
    groups = []
    for page_no, rows in enumerate(manual["pages"]):
        body = rows[1:] if repeat and page_no > 0 else rows
        page_groups = []
        for r in body:
            if page_groups and r in locked:
                page_groups[-1].append(r)
            else:
                page_groups.append([r])
        groups.append(page_groups)
    pages = []
    heights = []
    chart_pages = []
    for page_groups in groups:
        rows = [] if not repeat or not pages else [0]
        height = sum(row_heights[r] for r in rows)
        for block in page_groups:
            amount = sum(row_heights[r] for r in block)
            has_body = bool(rows) and (not repeat or rows != [0])
            if height + amount > budget and has_body:
                pages.append(rows)
                heights.append(height)
                chart_pages.append([])
                rows = [0] if repeat else []
                height = sum(row_heights[r] for r in rows)
            if height + amount > budget:
                raise ValueError(
                    "1行または結合セルが用紙の高さを超えます。用紙・向き・余白または範囲を変更してください。"
                )
            rows.extend(block)
            height += amount
        if rows:
            pages.append(rows)
            heights.append(height)
            chart_pages.append([])
    for i, amount in enumerate(chart_heights):
        if heights[-1] + amount > budget:
            rows = [0] if repeat else []
            height = sum(row_heights[r] for r in rows)
            if height + amount > budget:
                raise ValueError("グラフが用紙の高さを超えます。用紙・向き・余白または範囲を変更してください。")
            pages.append(rows)
            heights.append(height)
            chart_pages.append([])
        chart_pages[-1].append(i)
        heights[-1] += amount
    actual = [r for i, page in enumerate(pages) for r in (page[1:] if repeat and i else page)]
    if actual != list(range(len(row_heights))) or [v for page in chart_pages for v in page] != list(
        range(len(chart_heights))
    ):
        raise ValueError("紙面の行またはグラフに欠落があります。")
    return manual | {"pages": pages, "chart_pages": chart_pages}
