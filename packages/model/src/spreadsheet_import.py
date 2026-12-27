"""表ファイルをネットワークや実行を伴わず、上限付きで新しいセル候補へ変換する。"""

import copy
import csv
import io
import json
import math
import posixpath
import re
import zipfile
from datetime import date, datetime, timedelta
from xml.etree import ElementTree as ET

if __package__:
    from packages.model.src import spreadsheet_formula as formulas
    from packages.model.src import spreadsheet_limits as limits
else:
    import spreadsheet_formula as formulas
    import spreadsheet_limits as limits

MAX_FILE = limits.IMPORT_FILE
MAX_EXPANDED = limits.IMPORT_EXPANDED
MAX_PARTS = limits.IMPORT_PARTS
MAX_ROWS = limits.ROWS
MAX_COLUMNS = limits.COLUMNS
MAX_CELLS = limits.CELLS
MAX_TEXT = limits.CELL_TEXT
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
PKG_REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"
CELL = re.compile(r"([A-Z]{1,3})([1-9][0-9]{0,6})")
NUMBER = re.compile(r"[+-]?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[Ee][+-]?[0-9]{1,3})?")
BLANK = {"kind": "blank", "value": None}
TYPE_CHOICES = ("text", "number", "date", "time", "datetime", "boolean")
FORMATS = {
    0: "standard",
    1: "integer",
    2: "decimal:2",
    3: "group:0",
    4: "group:2",
    9: "percent:0",
    10: "percent:2",
    14: "date",
    15: "date",
    16: "date",
    17: "date",
    18: "time",
    19: "time",
    20: "time",
    21: "time",
    22: "datetime",
    49: "text",
}
BORDERS = {
    "thin": ("solid", 1),
    "medium": ("solid", 2),
    "thick": ("solid", 3),
    "double": ("double", 3),
    "dashed": ("dashed", 1),
    "mediumDashed": ("dashed", 2),
    "dotted": ("dotted", 1),
    "hair": ("solid", 1),
}


def check_raw(raw):
    if not raw or len(raw) > MAX_FILE:
        raise ValueError("ファイルは1〜5,000,000バイト以内にしてください。")


def address(text):
    match = CELL.fullmatch(text)
    if not match:
        raise ValueError("セルはA1形式で指定してください。")
    column = 0
    for char in match[1]:
        column = column * 26 + ord(char) - 64
    row = int(match[2]) - 1
    if row >= 1_048_576 or column > 16384:
        raise ValueError("Excelセル範囲を超えています。")
    return row, column - 1


def label(r, c):
    return formulas.address(r, c)


def rect(raw):
    parts = raw.strip().upper().split(":")
    if len(parts) > 2:
        raise ValueError("範囲はA1またはA1:B2で指定してください。")
    a, b = address(parts[0]), address(parts[-1])
    if a[0] > b[0] or a[1] > b[1]:
        raise ValueError("範囲の前後を確認してください。")
    height, width = b[0] - a[0] + 1, b[1] - a[1] + 1
    if height > MAX_ROWS or width > MAX_COLUMNS or height * width > MAX_CELLS:
        raise ValueError("取込範囲は1,000行・100列・5,000セル以内です。")
    return a[0], b[0], a[1], b[1]


def intersect(a, b):
    return a[0] <= b[1] and b[0] <= a[1] and a[2] <= b[3] and b[2] <= a[3]


def contains(a, b):
    return a[0] <= b[0] <= b[1] <= a[1] and a[2] <= b[2] <= b[3] <= a[3]


def plain(text):
    if not text:
        return dict(BLANK)
    if len(text) > MAX_TEXT:
        raise ValueError("セルは8,000文字以内にしてください。")
    return {"kind": "text", "value": text}


def numeric(text):
    try:
        value = float(text)
    except (ValueError, OverflowError) as exc:
        raise ValueError("数値を変換できません。") from exc
    if not math.isfinite(value) or abs(value) > 10**15:
        raise ValueError("数値は絶対値10^15以内にしてください。")
    return {"kind": "number", "value": int(value) if value.is_integer() else value}


def literal(text, kind):
    if not text or kind == "text":
        return plain(text)
    if kind == "number" and NUMBER.fullmatch(text):
        return numeric(text)
    if kind == "date" and re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return {"kind": "date", "value": date.fromisoformat(text).isoformat()}
    if kind in ("time", "datetime"):
        pattern = r"(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?"
        if kind == "time" and re.fullmatch(pattern, text):
            from datetime import time

            return {"kind": "time", "value": time.fromisoformat(text).isoformat()}
        if kind == "datetime" and re.fullmatch(r"\d{4}-\d{2}-\d{2}T" + pattern, text):
            return {"kind": "datetime", "value": datetime.fromisoformat(text).isoformat()}
    if kind == "boolean" and text.casefold() in ("true", "false"):
        return {"kind": "boolean", "value": text.casefold() == "true"}
    raise ValueError("指定された列型では変換できません。")


def sheet_model(name, height, width):
    return {
        "id": "sheet",
        "name": name[:200],
        "rows": [{"id": f"r{i + 1}"} for i in range(height)],
        "columns": [{"id": f"c{i + 1}"} for i in range(width)],
        "cells": [],
    }


def normalized_book_bytes(book):
    """保存既定値を含めた既存表と取込表のUTF-8バイト見積。保存側も厳密に再検証する。"""
    normal = copy.deepcopy(book)
    for chart in normal.get("chart_views", []):
        for key in ("range", "named", "pivot", "x_min", "x_max", "y_min", "y_max"):
            chart.setdefault(key, None)
        for key, default in (
            ("orientation", "columns"),
            ("scope", "all"),
            ("x_label", ""),
            ("y_label", ""),
            ("unit", ""),
            ("legend", True),
            ("labels", True),
            ("width", 640),
            ("height", 360),
        ):
            chart.setdefault(key, default)
    for table in normal["tables"]:
        for sheet in table["sheets"]:
            for axis in ("rows", "columns"):
                sheet[axis] = [{"size": None, "frozen": False, **v} for v in sheet[axis]]
            for key in ("merges", "pivots", "charts"):
                sheet.setdefault(key, [])
            for cell in sheet["cells"]:
                for key in ("formula", "result", "style"):
                    cell.setdefault(key, None)
                if cell["style"] is not None:
                    cell["style"] = {
                        "number_format": None,
                        "alignment": None,
                        "background": None,
                        "foreground": None,
                        "bold": False,
                        "borders": {},
                        **cell["style"],
                    }
    return len(json.dumps(normal, ensure_ascii=False, separators=(",", ":")).encode())


def normalized_import_bytes(sheet):
    """輸入する1表の保存既定値と最大名長を含む見積。"""
    document = "a" * 32
    identifier = document + "/" + "b" * 32
    book = {
        "format_version": 1,
        "document": document,
        "tables": [{"id": identifier, "name": "表" * 200, "sheets": [sheet]}],
        "placements": [{"section": 1, "table": identifier}],
    }
    return normalized_book_bytes(book)


def candidate(sheet, issues, blocked=False):
    if normalized_import_bytes(sheet) > limits.WORKBOOK_BYTES:
        issues.append(f"正規化した表計算データが保存上限{limits.WORKBOOK_BYTES // 1000} KBを超えるため取込不可")
        blocked = True
    return {"sheet": sheet, "issues": issues, "blocked": blocked}


class CsvEncodingError(ValueError):
    """CSVの厳密デコード失敗。内容・構文の不正とは別に扱う。"""


def csv_rows(raw, encoding, delimiter):
    check_raw(raw)
    if encoding not in ("utf-8-sig", "cp932") or delimiter not in (",", "\t", ";"):
        raise ValueError("CSVの文字コードと区切りを選択してください。")
    try:
        text = raw.decode(encoding, errors="strict")
        if "\x00" in text:
            raise ValueError("CSVにNUL文字が含まれます。")
        reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
        rows = []
        for row in reader:
            rows.append(row)
            if len(rows) > MAX_ROWS or len(row) > MAX_COLUMNS:
                raise ValueError("CSVの行列数が上限を超えています。")
        if not rows or not rows[0] or any(len(r) != len(rows[0]) for r in rows):
            raise ValueError("CSVの列数が揃っていません。")
        if len(rows) * len(rows[0]) > MAX_CELLS:
            raise ValueError("CSVは5,000セル以内です。")
        return rows
    except UnicodeError as exc:
        raise CsvEncodingError("CSVの文字コードまたは引用符を確認してください。") from exc
    except csv.Error as exc:
        raise ValueError("CSVの文字コードまたは引用符を確認してください。") from exc


def csv_preview(raw, encoding, delimiter, header, types):
    rows = csv_rows(raw, encoding, delimiter)
    width = len(rows[0])
    if len(types) != width or any(t not in TYPE_CHOICES for t in types):
        raise ValueError("全列の型を選択してください。")
    sheet = sheet_model("CSV", len(rows), width)
    issues = []
    for r, row in enumerate(rows):
        for c, text in enumerate(row):
            kind = "text" if header and r == 0 else types[c]
            # CSVは式を評価しない。= / @ / 算術らしい文字は常に文字列として保持する。
            fallback = kind != "text" and (
                text.startswith(("=", "@")) or (text.startswith(("+", "-")) and not NUMBER.fullmatch(text))
            )
            if fallback:
                value = plain(text)
            else:
                try:
                    value = literal(text, kind)
                except ValueError:
                    value = plain(text)
                    fallback = True
            if fallback:
                issues.append(f"{label(r, c)}: 列型 {kind} から文字列へ保持")
            if value["kind"] != "blank":
                sheet["cells"].append({"row": f"r{r + 1}", "column": f"c{c + 1}", "input": value})
    if header and len(rows) > 1:
        names = [v.strip().casefold() for v in rows[0]]
        if all(names) and len(set(names)) == len(names):
            sheet["data_tables"] = [
                {
                    "id": "imported_data",
                    "name": "取込明細",
                    "range": {
                        "first_row": "r1",
                        "last_row": f"r{len(rows)}",
                        "first_column": "c1",
                        "last_column": f"c{width}",
                    },
                    "filters": [],
                }
            ]
        else:
            issues.append("1行目: 空欄・重複見出しのため明細テーブル化せずセル値を保持")
    return candidate(sheet, issues)


class Xlsx:
    def __init__(self, raw):
        check_raw(raw)
        try:
            self.file = zipfile.ZipFile(io.BytesIO(raw))
            entries = self.file.infolist()
            names = [i.filename for i in entries]
            if (
                len(entries) > MAX_PARTS
                or len(set(names)) != len(names)
                or sum(i.file_size for i in entries) > MAX_EXPANDED
            ):
                raise ValueError("Excelの展開容量または構成が上限です。")
            if any(
                i.flag_bits & 1
                or i.file_size > MAX_EXPANDED
                or i.file_size > max(i.compress_size, 1) * limits.IMPORT_RATIO
                or i.filename.startswith(("/", "\\"))
                or ".." in i.filename.split("/")
                or "\\" in i.filename
                for i in entries
            ):
                raise ValueError("暗号化または安全に展開できないExcelです。")
            if any("vbaproject" in n.casefold() or n.casefold().endswith((".bin", ".xlsm")) for n in names):
                raise ValueError("マクロまたはバイナリ付きExcelは取込対象外です。")
            if self.file.testzip() is not None:
                raise ValueError("Excelの圧縮データが破損しています。")
            self.names = set(names)
            content = self.xml("[Content_Types].xml")
            if any(
                "macroenabled" in str(item.get("ContentType", "")).casefold()
                or "vba" in str(item.get("ContentType", "")).casefold()
                for item in content
            ):
                raise ValueError("マクロ付きExcelは取込対象外です。")
            content_ns = "{http://schemas.openxmlformats.org/package/2006/content-types}"
            main_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"
            if content.tag != content_ns + "Types" or not any(
                item.get("PartName") == "/xl/workbook.xml" and item.get("ContentType") == main_type
                for item in content.findall(content_ns + "Override")
            ):
                raise ValueError("Excelのパッケージ形式が不正です。")
            rootrels = self.xml("_rels/.rels")
            if not any(
                item.get("Type", "").endswith("/officeDocument")
                and item.get("Target", "").lstrip("/") == "xl/workbook.xml"
                and item.get("TargetMode") != "External"
                for item in rootrels.findall(PKG_REL + "Relationship")
            ):
                raise ValueError("Excelの文書参照が不正です。")
            self.workbook = self.xml("xl/workbook.xml")
            if self.workbook.tag != NS + "workbook":
                raise ValueError("Excelのブック形式が不正です。")
            rels = self.xml("xl/_rels/workbook.xml.rels")
            ordered_links = rels.findall(PKG_REL + "Relationship")
            links = {r.get("Id"): r for r in ordered_links}
            if len(links) != len(ordered_links) or None in links:
                raise ValueError("Excelの関係参照が重複・欠落しています。")
            self.sheets = {}
            skipped = []
            for sheet in self.workbook.findall(NS + "sheets/" + NS + "sheet"):
                rel = links.get(sheet.get(REL + "id"))
                if rel is None or rel.get("TargetMode") == "External":
                    raise ValueError("Excelのシート参照が不正です。")
                if not rel.get("Type", "").endswith("/worksheet"):
                    skipped.append(sheet.get("name", "名称不明"))
                    continue
                target = rel.get("Target", "")
                path = posixpath.normpath(
                    target.lstrip("/") if target.startswith("/") else posixpath.join("xl", target)
                )
                name = sheet.get("name", "")
                if (
                    not name
                    or name in self.sheets
                    or not path.startswith("xl/worksheets/")
                    or path not in self.names
                ):
                    raise ValueError("Excelのシート参照が不正です。")
                self.sheets[name] = path
            if not self.sheets or len(self.sheets) > 100:
                raise ValueError("対象Excelシートを確認してください。")
            self.shared = []
            self.rich_indices = set()
            shared = self.workbook_part(ordered_links, content, "sharedStrings", "sst")
            if shared is not None:
                for item in shared.findall(NS + "si"):
                    if any(v.tag in (NS + "rPr", NS + "rPh") for v in item.iter()):
                        self.rich_indices.add(len(self.shared))
                    self.shared.append(self.rich(item))
                    if len(self.shared) > 100000:
                        raise ValueError("共有文字列の上限を超えています。")
            self.styles = self.workbook_part(ordered_links, content, "styles", "styleSheet")
            prop = self.workbook.find(NS + "workbookPr")
            self.date1904 = prop is not None and prop.get("date1904") in ("1", "true")
            self.warnings = (
                ["外部リンク: 実行・取得せずリンク定義を取り込まない"]
                if any(n.startswith("xl/externalLinks/") for n in names)
                else []
            )
            self.warnings.extend(f"{name}: ワークシート以外のシート定義は取込対象外" for name in skipped)
            # どの部品も解釈しない。実データと同じ場所にある不明なオブジェクトを明示する。
        except (zipfile.BadZipFile, KeyError, RuntimeError, ET.ParseError) as exc:
            raise ValueError("破損・暗号化または未対応のExcelです。") from exc

    def workbook_part(self, links, content, kind, root):
        # 旧来の最小形式にだけ既定名を使う。関係が存在する場合は必ず宣言を優先する。
        related = [item for item in links if item.get("Type", "").endswith("/" + kind)]
        if len(related) > 1:
            raise ValueError("Excelの部品参照が重複しています。")
        path = "xl/" + kind + ".xml"
        if related:
            link = related[0]
            target = link.get("Target", "")
            path = posixpath.normpath(
                target.lstrip("/") if target.startswith("/") else posixpath.join("xl", target)
            )
            if (
                link.get("Type") != REL[1:-1] + "/" + kind
                or link.get("TargetMode", "Internal") != "Internal"
                or not path.startswith("xl/")
                or not path.endswith(".xml")
                or path not in self.names
                or any(char in target for char in ("\\", "?", "#", "%"))
            ):
                raise ValueError("Excelの部品参照が不正です。")
        elif path not in self.names:
            return None
        declarations = [item.get("ContentType") for item in content if item.get("PartName") == "/" + path]
        expected = "application/vnd.openxmlformats-officedocument.spreadsheetml." + kind + "+xml"
        if declarations and declarations != [expected]:
            raise ValueError("Excelの部品形式が不正です。")
        result = self.xml(path)
        if result.tag != NS + root:
            raise ValueError("Excelの部品形式が不正です。")
        return result

    def xml(self, path):
        info = self.file.getinfo(path)
        if info.file_size > MAX_EXPANDED:
            raise ValueError("XMLの容量が上限です。")
        raw = self.file.read(info)
        if len(raw) != info.file_size or re.search(rb"<!\s*(?:DOCTYPE|ENTITY)", raw, re.I):
            raise ValueError("外部定義・実体を含むXMLは取り込めません。")
        # OOXMLはUTF-8。UTF-16等でDTD拒否をすり抜けない。
        if b"\x00" in raw:
            raise ValueError("未対応のXML文字コードです。")
        try:
            return ET.fromstring(raw)
        except ET.ParseError as exc:
            raise ValueError("Excel XMLが破損しています。") from exc

    @staticmethod
    def rich(node):
        text = "".join(t.text or "" for t in node.findall(NS + "t") + node.findall(NS + "r/" + NS + "t"))
        plain(text)
        return text

    def choose(self, name):
        if name not in self.sheets:
            raise ValueError("ファイルに含まれるシートを選択してください。")
        try:
            sheet = self.xml(self.sheets[name])
            if sheet.tag != NS + "worksheet":
                raise ValueError("Excelのワークシート形式が不正です。")
            return sheet
        except (ET.ParseError, zipfile.BadZipFile, KeyError, RuntimeError) as exc:
            raise ValueError("シート内容が破損しています。") from exc

    def suggested(self, name):
        sheet = self.choose(name)
        dim = sheet.find(NS + "dimension")
        if dim is not None and dim.get("ref"):
            return dim.get("ref")
        cells = sheet.findall(NS + "sheetData/" + NS + "row/" + NS + "c")
        if not cells:
            return "A1"
        points = [address(c.get("r", "")) for c in cells]
        return (
            label(min(r for r, _ in points), min(c for _, c in points))
            + ":"
            + label(max(r for r, _ in points), max(c for _, c in points))
        )

    def style_item(self, group, index):
        node = self.styles.find(NS + group) if self.styles is not None else None
        if node is None or not 0 <= index < len(node):
            raise ValueError("Excel書式の参照が不正です。")
        return node[index]

    @staticmethod
    def colour(node):
        raw = node.get("rgb", "") if node is not None else ""
        return "#" + raw[-6:].lower() if re.fullmatch(r"(?:[0-9A-Fa-f]{8}|[0-9A-Fa-f]{6})", raw) else None

    def number_format(self, index):
        if index in FORMATS:
            return FORMATS[index], False
        node = self.styles.find(NS + "numFmts") if self.styles is not None else None
        raw = (
            next((v.get("formatCode", "") for v in node if v.get("numFmtId") == str(index)), "")
            if node is not None
            else ""
        )
        fmt = raw.casefold()
        if fmt == "@":
            return "text", False
        simple = re.fullmatch(r"(#,##0|0)(?:\.(0{1,6}))?(%)?", raw)
        if simple:
            count = len(simple[2] or "")
            return (
                ("percent" if simple[3] else "group" if simple[1] == "#,##0" else "decimal") + ":" + str(count)
            ), False
        money = re.fullmatch(r"([¥$€£])(?:#,##)?0(?:\.(0{1,6}))?", raw)
        if money:
            return "currency:" + {"¥": "JPY", "$": "USD", "€": "EUR", "£": "GBP"}[money[1]] + ":" + str(
                len(money[2] or "")
            ), False
        if fmt in ("yyyy-mm-dd", "yyyy/mm/dd", "yyyy/m/d", "m/d/yy"):
            return "date", False
        if fmt in ("hh:mm:ss", "h:mm", "hh:mm"):
            return "time", False
        if fmt in ("yyyy-mm-dd hh:mm:ss", "yyyy/mm/dd hh:mm", "yyyy-mm-dd hh:mm"):
            return "datetime", False
        return "standard", True

    def style(self, index):
        if self.styles is None:
            if index:
                raise ValueError("Excelの書式が不足しています。")
            return {}, []
        xf = self.style_item("cellXfs", index)
        code, unsupported = self.number_format(int(xf.get("numFmtId", "0")))
        style = {} if code == "standard" else {"number_format": code}
        issues = ["未対応の表示形式: 標準表示"] if unsupported else []
        if int(xf.get("fontId", "0")):
            font = self.style_item("fonts", int(xf.get("fontId")))
            for tag, key in (("b", "bold"), ("i", "italic"), ("u", "underline"), ("strike", "strikethrough")):
                part = font.find(NS + tag)
                if part is not None and part.get("val", "1") not in ("0", "false", "none"):
                    style[key] = True
            size = font.find(NS + "sz")
            if size is not None:
                v = float(size.get("val", "0"))
                if v.is_integer() and 8 <= v <= 40:
                    style["font_size"] = int(v)
                else:
                    issues.append("未対応のフォントサイズ")
            color = font.find(NS + "color")
            if color is not None:
                if value := self.colour(color):
                    style["foreground"] = value
                else:
                    issues.append("テーマ等の文字色: 既定色")
            if (name := font.find(NS + "name")) is not None:
                fontmap = {"Arial": "sans", "Times New Roman": "serif", "Courier New": "mono"}
                value = fontmap.get(name.get("val", ""))
                if value:
                    style["font"] = value
                else:
                    issues.append("固有フォント名: 既定フォント")
        if int(xf.get("fillId", "0")):
            fill = self.style_item("fills", int(xf.get("fillId"))).find(NS + "patternFill")
            if (
                fill is not None
                and fill.get("patternType") == "solid"
                and (value := self.colour(fill.find(NS + "fgColor")))
            ):
                style["background"] = value
            else:
                issues.append("未対応の塗りつぶし")
        if int(xf.get("borderId", "0")):
            border = self.style_item("borders", int(xf.get("borderId")))
            edges = {}
            for side in ("left", "right", "top", "bottom", "diagonal"):
                part = border.find(NS + side)
                if part is None or not part.get("style"):
                    continue
                line = BORDERS.get(part.get("style"))
                color = self.colour(part.find(NS + "color"))
                if not color and part.find(NS + "color") is None:
                    color = "#000000"
                if not line or not color:
                    issues.append(f"未対応の罫線 {side}")
                    continue
                if side == "diagonal":
                    sides = [
                        k
                        for attr, k in (("diagonalUp", "diagonal_up"), ("diagonalDown", "diagonal_down"))
                        if border.get(attr) in ("1", "true")
                    ]
                else:
                    sides = [side]
                for key in sides:
                    edges[key] = {"line": line[0], "width": line[1], "color": color}
            if edges:
                style["borders"] = edges
        align = xf.find(NS + "alignment")
        if align is not None:
            for attr, key, allowed in (
                ("horizontal", "alignment", ("left", "right", "center")),
                ("vertical", "vertical", ("top", "center", "bottom")),
            ):
                value = align.get(attr)
                if value in allowed:
                    style[key] = "middle" if attr == "vertical" and value == "center" else value
                elif value not in (None, "general"):
                    issues.append("未対応の配置 " + attr)
            if align.get("wrapText") in ("1", "true"):
                style["wrap"] = True
            if align.get("textRotation") not in (None, "0"):
                issues.append("未対応の文字回転")
            if align.get("indent"):
                amount = int(align.get("indent"))
                if 0 <= amount <= 10:
                    style["indent"] = amount
                else:
                    issues.append("未対応のインデント")
        return style, issues

    def value(self, cell, style):
        kind = cell.get("t", "n")
        v = cell.find(NS + "v")
        if kind == "inlineStr":
            inline = cell.find(NS + "is")
            return plain(self.rich(inline)) if inline is not None else dict(BLANK)
        if v is None or v.text is None:
            return None
        value = v.text
        if kind == "s":
            index = int(value)
            if not 0 <= index < len(self.shared):
                raise ValueError("共有文字列の参照が不正です。")
            return plain(self.shared[index])
        if kind == "str":
            return plain(value)
        if kind == "b" and value in ("0", "1"):
            return {"kind": "boolean", "value": value == "1"}
        if kind == "e":
            return {"kind": "error", "value": plain(value)["value"]}
        if kind == "d":
            return literal(value, "datetime" if "T" in value else "date")
        if kind != "n":
            raise ValueError("未対応のExcelセル型です。")
        typed = numeric(value)
        fmt = style.get("number_format")
        if fmt not in ("date", "time", "datetime"):
            return typed
        number = typed["value"]
        if fmt == "time":
            if not 0 <= number < 1:
                raise ValueError("24時間を超えるExcel時刻は未対応です。")
            seconds = round(number * 86400)
            if seconds >= 86400:
                raise ValueError("Excel時刻の精度を再現できません。")
            return {
                "kind": "time",
                "value": (datetime(2000, 1, 1) + timedelta(seconds=seconds)).time().isoformat(),
            }
        if number < 0 or not self.date1904 and 60 <= number < 61:
            raise ValueError("実在しないExcel日付は変換できません。")
        base = (
            datetime(1904, 1, 1)
            if self.date1904
            else datetime(1899, 12, 31)
            if number < 60
            else datetime(1899, 12, 30)
        )
        dt = base + timedelta(seconds=round(number * 86400))
        if fmt == "date" and number != int(number):
            return {"kind": "datetime", "value": dt.isoformat()}
        return {"kind": fmt, "value": dt.date().isoformat() if fmt == "date" else dt.isoformat()}

    def objects(self, name, xml):
        warnings = []
        path = self.sheets[name]
        rel_path = posixpath.join(posixpath.dirname(path), "_rels", posixpath.basename(path) + ".rels")
        rels = {}
        if rel_path in self.names:
            rels = {r.get("Id"): r for r in self.xml(rel_path).findall(PKG_REL + "Relationship")}
        for tag, kind in (("drawing", "グラフ・描画"), ("pivotTableParts/" + NS + "pivotTablePart", "ピボット")):
            for item in xml.findall(NS + tag):
                rel = rels.get(item.get(REL + "id"))
                raw = rel.get("Target", "") if rel is not None else ""
                destination = posixpath.normpath(
                    raw.lstrip("/") if raw.startswith("/") else posixpath.join(posixpath.dirname(path), raw)
                )
                if (
                    rel is None
                    or rel.get("TargetMode") == "External"
                    or not destination.startswith("xl/")
                    or destination not in self.names
                ):
                    warnings.append(f"{name}: {kind}の位置不明、定義は取り込まない")
                    continue
                obj = self.xml(destination)
                # 図の起点と集計表の位置だけを読む。グラフの式や外部部品は評価しない。
                positions = []
                if kind == "ピボット":
                    loc = obj.find(NS + "location")
                    if loc is not None and loc.get("ref"):
                        positions.append(loc.get("ref"))
                else:
                    ns = "{http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing}"
                    for anchor in obj:
                        start = anchor.find(ns + "from")
                        if start is not None:
                            try:
                                positions.append(
                                    label(int(start.findtext(ns + "row")), int(start.findtext(ns + "col")))
                                )
                            except (TypeError, ValueError) as exc:
                                raise ValueError("描画位置が不正です。") from exc
                warnings.append(
                    f"{name} {'、'.join(positions) or '位置不明'}: {kind}の定義を取り込まない（セル値だけ）"
                )
        for tag in (
            "conditionalFormatting",
            "dataValidations",
            "sheetProtection",
            "autoFilter",
            "tableParts",
            "hyperlinks",
        ):
            for obj in xml.findall(NS + tag):
                warnings.append(f"{name} {obj.get('sqref') or obj.get('ref') or 'シート全体'}: {tag} は未対応")
        return warnings

    def preview(self, name, range_text):
        area = rect(range_text)
        r0, r1, c0, c1 = area
        xml = self.choose(name)
        sheet = sheet_model(name, r1 - r0 + 1, c1 - c0 + 1)
        issues = [*self.warnings, *self.objects(name, xml)]
        blocked = False
        formulas_pending = {}
        seen = set()
        cells = xml.findall(NS + "sheetData/" + NS + "row/" + NS + "c")
        if len(cells) > MAX_CELLS:
            raise ValueError("Excelシートの実セル数は5,000以内です。")
        for cell in cells:
            location = cell.get("r", "")
            r, c = address(location)
            if (r, c) in seen:
                raise ValueError("Excelセルの位置が重複しています。")
            seen.add((r, c))
            if not r0 <= r <= r1 or not c0 <= c <= c1:
                continue
            style, why = self.style(int(cell.get("s", "0")))
            kind = cell.get("t")
            val = cell.findtext(NS + "v")
            if (
                kind == "s"
                and val is not None
                and int(val) in self.rich_indices
                or kind == "inlineStr"
                and any(v.tag in (NS + "rPr", NS + "rPh") for v in cell.iter())
            ):
                why.append("リッチ文字・ふりがなの書式は未対応、本文文字のみ保持")
            if style.get("number_format") in ("date", "time", "datetime") and kind in (None, "n") and val:
                seconds = float(val) * 86400
                if math.isfinite(seconds) and abs(seconds - round(seconds)) > 1e-6:
                    why.append("秒未満の時刻精度は秒へ丸めて保持")
            try:
                raw = self.value(cell, style)
                if raw and raw["kind"] == "datetime" and style.get("number_format") == "date":
                    why.append("表示は日付、元の時刻は日時型で保持")
            except (OverflowError, ValueError) as exc:
                if style.get("number_format") not in ("date", "time", "datetime"):
                    raise
                raw = self.value(cell, {})
                style.pop("number_format", None)
                why.append(str(exc) + " 数値のまま保持")
            issues.extend(f"{name}!{location}: {message}" for message in why)
            target = {"row": f"r{r - r0 + 1}", "column": f"c{c - c0 + 1}", "input": raw or dict(BLANK)}
            if style:
                target["style"] = style
            f = cell.find(NS + "f")
            if f is not None:
                expression = "=" + (f.text or "")
                try:
                    if (
                        f.get("t", "normal") != "normal"
                        or len(expression) > limits.FORMULA_TEXT
                        or formulas.has_qualified_text(expression)
                    ):
                        raise ValueError("共有・配列・他シート・外部の数式は取込対象外")

                    def shift(row, col, fr, fc):
                        if not r0 <= row <= r1 or not c0 <= col <= c1:
                            raise ValueError("選択範囲外への参照")
                        return formulas.address(row - r0, col - c0, fr, fc)

                    def shift_range(a, b):
                        return shift(*a) + ":" + shift(*b)

                    expression = formulas.rewrite(expression, shift, shift_range)
                    target.update(input=dict(BLANK), formula=expression, result=dict(BLANK))
                    if formulas.has_clock_formula({"cells": [target]}):
                        raise ValueError("現在時刻に依存する数式は取込対象外")
                    formulas_pending[(target["row"], target["column"])] = (raw, location)
                except (ValueError, formulas.FormulaProblem) as exc:
                    target.pop("formula", None)
                    target.pop("result", None)
                    target["input"] = raw or dict(BLANK)
                    missing = raw is None or raw["kind"] in ("blank", "error")
                    blocked |= missing
                    issues.append(
                        f"{name}!{location}: {exc}。"
                        + ("確定値不明、取込不可" if missing else "確定済みセル値のみ")
                    )
            if raw is not None or style or f is not None:
                sheet["cells"].append(target)
        # 結合を完全に含む場合だけ復元し、一部選択は値への変換を明示する。
        merged = []
        for item in xml.findall(NS + "mergeCells/" + NS + "mergeCell"):
            raw = item.get("ref", "")
            target = rect(raw)
            if not intersect(area, target):
                continue
            if not contains(area, target):
                issues.append(f"{name}!{raw}: 選択範囲外を含む結合は解除")
                continue
            if any(intersect(target, other) for other in merged):
                raise ValueError("Excel結合範囲が重複しています。")
            merged.append(target)
            if len(merged) > limits.MERGES:
                raise ValueError("Excel結合数は100以内です。")
            a, b, c, d = target
            sheet.setdefault("merges", []).append(
                {
                    "first_row": f"r{a - r0 + 1}",
                    "last_row": f"r{b - r0 + 1}",
                    "first_column": f"c{c - c0 + 1}",
                    "last_column": f"c{d - c0 + 1}",
                }
            )
        for col in xml.findall(NS + "cols/" + NS + "col"):
            first, last = int(col.get("min", "0")) - 1, int(col.get("max", "0")) - 1
            if not 0 <= first <= last < 16384:
                raise ValueError("Excel列幅の参照が不正です。")
            for c in range(max(first, c0), min(last, c1) + 1):
                item = sheet["columns"][c - c0]
                if col.get("width") is not None:
                    size = round(float(col.get("width")) * 7 + 5)
                    if not 1 <= size <= 2000:
                        issues.append(f"{name}!{label(r0, c)}列: 幅の上限外、既定幅")
                    else:
                        item["size"] = size
                if col.get("hidden") in ("1", "true"):
                    item["hidden"] = True
        for row in xml.findall(NS + "sheetData/" + NS + "row"):
            r = int(row.get("r", "0")) - 1
            if r0 <= r <= r1 and row.get("ht"):
                size = round(float(row.get("ht")) * 4 / 3)
                if 1 <= size <= 2000:
                    sheet["rows"][r - r0]["size"] = size
                else:
                    issues.append(f"{name}!{r + 1}行: 高さの上限外、既定高さ")
            if r0 <= r <= r1 and row.get("hidden") in ("1", "true"):
                sheet["rows"][r - r0]["hidden"] = True
        if all(v.get("hidden") for v in sheet["rows"]) or all(v.get("hidden") for v in sheet["columns"]):
            raise ValueError("表示される行列を一つ以上選択してください。")
        if formulas_pending:
            sheet["calculation_version"] = 1
            # 解析対象外の式は既知キャッシュだけに置き換える。依存先が変わっても再計算する。
            while formulas_pending:
                sheet, _, dependencies = formulas.recalculate(sheet)
                pending_cells = {(cell["row"], cell["column"]): cell for cell in sheet["cells"]}
                errors = {key for key in formulas_pending if pending_cells[key]["result"]["kind"] == "error"}
                if not errors:
                    break
                coords = {(int(r[1:]) - 1, int(c[1:]) - 1): (r, c) for r, c in errors}
                # 上流の未対応式を確定値に置き換えた後、下流を再計算し対応済みの式を残す。
                roots = [
                    key
                    for pos, key in coords.items()
                    if not any(dep in coords for dep in dependencies.get(pos, set()))
                ]
                for key in roots or list(errors):
                    cell = pending_cells[key]
                    cached, loc = formulas_pending.pop(key)
                    missing = cached is None or cached["kind"] in ("blank", "error")
                    blocked |= missing
                    issues.append(
                        f"{name}!{loc}: {cell['result']['value']} 未対応・計算不能。"
                        + ("確定値不明、取込不可" if missing else "確定済みセル値のみ")
                    )
                    cell["input"] = cached or dict(BLANK)
                    cell.pop("formula")
                    cell.pop("result")
            if formulas_pending:
                sheet, _, _ = formulas.recalculate(sheet)
                for cell in sheet["cells"]:
                    key = (cell["row"], cell["column"])
                    if key in formulas_pending:
                        cached, loc = formulas_pending[key]
                        if cached is not None and cached["kind"] != "blank" and cached != cell["result"]:
                            issues.append(f"{name}!{loc}: Excelの保存結果と再計算値が異なるため再計算値を使用")
        return candidate(sheet, issues, blocked)


def accepted(preview, accept_losses):
    if preview["blocked"]:
        raise ValueError(
            "未確定の計算値または保存上限超過のため取込不可です。プレビューの理由を確認し範囲を変更するか中止してください。"
        )
    if preview["issues"] and not accept_losses:
        raise ValueError("未対応項目と値の変換を確認し、同意または中止してください。")
    return preview["sheet"]
