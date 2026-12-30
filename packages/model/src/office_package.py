"""編集対象の OPC パッケージをメモリ内で検査し、変更した部品だけを差し替える。"""

import posixpath
import re
import time
import zlib
from copy import deepcopy
from hashlib import sha256
from io import BytesIO
from zipfile import ZIP_DEFLATED, ZIP_STORED, BadZipFile, ZipFile, ZipInfo

from lxml import etree as xml

from packages.model.src import spreadsheet_limits

CT = "http://schemas.openxmlformats.org/package/2006/content-types"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
X = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
C = "http://schemas.openxmlformats.org/drawingml/2006/chart"
CX = "http://schemas.microsoft.com/office/drawing/2014/chartex"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
STRICT = "http://purl.oclc.org/ooxml/"
PREFIX = "application/vnd.openxmlformats-officedocument."
SHEET = PREFIX + "spreadsheetml."
WORD = PREFIX + "wordprocessingml."
FORMATS = {
    "xlsx": SHEET + "sheet.main+xml",
    "xltx": SHEET + "template.main+xml",
    "docx": WORD + "document.main+xml",
    "dotx": WORD + "template.main+xml",
    "xlsm": "application/vnd.ms-excel.sheet.macroEnabled.main+xml",
    "xltm": "application/vnd.ms-excel.template.macroEnabled.main+xml",
    "xlsb": "application/vnd.ms-excel.sheet.binary.macroEnabled.main",
    "docm": "application/vnd.ms-word.document.macroEnabled.main+xml",
    "dotm": "application/vnd.ms-word.template.macroEnabledTemplate.main+xml",
}
MARKDOWN = {"section_chars": 8000, "sections": 50, "bytes": 50000}
LIMITS = {
    "bytes": 3_000_000,
    "expanded": 24_000_000,
    "parts": 768,
    "ratio": 250,
    "depth": 80,
    "nodes": 800_000,
    "seconds": 12,
    "sheets": 50,
    "cells": 250_000,
    "formulas": 12_000,
    "paragraphs": 25_000,
    "output": MARKDOWN["bytes"],
}
DECLARATION = re.compile(rb"<!\s*(?:DOCTYPE|ENTITY)|<\?(?!xml\s)", re.IGNORECASE)
UNSAFE = re.compile(
    r"vbaproject|vbadata|macrosheet|intlmacrosheet|dialogsheet|activex|oleobject|/embeddings/|"
    r"attachedtemplate|/control\b|\.bin$|afchunk|externallink|querytable|connections|datamodel|"
    r"/model/|/customui|webextension|/printersettings/.*\.exe|embeddedpackage|customxml|"
    r"digitalsignature|digital-signature|_xmlsignatures|customization|\.vba|macroenabled",
    re.IGNORECASE,
)
RELATIONS = frozenset(
    "officeDocument core-properties extended-properties custom-properties thumbnail worksheet chartsheet "
    "sharedStrings theme styles stylesWithEffects settings webSettings fonts fontTable numbering header "
    "footer footnotes endnotes comments commentsExtended commentsExtensible commentsIds people persons person "
    "threadedComment image hyperlink drawing vmlDrawing chart chartStyle chartColorStyle chartEx "
    "pivotCacheDefinition pivotCacheRecords pivotTable table calcChain metadata sheetMetadata "
    "slicerCache slicer timeline timelineCache diagramData diagramDrawing diagramLayout diagramColors "
    "diagramQuickStyle themeOverride printerSettings glossaryDocument".split()
)
ROOTS = {
    "worksheet": (SHEET + "worksheet+xml", "worksheet"),
    "sharedStrings": (SHEET + "sharedStrings+xml", "sst"),
    "pivotCacheDefinition": (SHEET + "pivotCacheDefinition+xml", "pivotCacheDefinition"),
    "pivotCacheRecords": (SHEET + "pivotCacheRecords+xml", "pivotCacheRecords"),
    "pivotTable": (SHEET + "pivotTable+xml", "pivotTableDefinition"),
    "table": (SHEET + "table+xml", "table"),
    "calcChain": (SHEET + "calcChain+xml", "calcChain"),
    "sheetMetadata": (SHEET + "sheetMetadata+xml", "metadata"),
    "theme": (PREFIX + "theme+xml", "theme"),
    "numbering": (WORD + "numbering+xml", "numbering"),
    "settings": (WORD + "settings+xml", "settings"),
    "fontTable": (WORD + "fontTable+xml", "fonts"),
    "drawing": (PREFIX + "drawing+xml", "wsDr"),
    "chart": (PREFIX + "drawingml.chart+xml", "chartSpace"),
    "chartEx": ("application/vnd.ms-office.chartex+xml", "chartSpace"),
    "diagramDrawing": ("application/vnd.ms-office.drawingml.diagramDrawing+xml", "drawing"),
    "diagramData": (PREFIX + "drawingml.diagramData+xml", "dataModel"),
    "diagramLayout": (PREFIX + "drawingml.diagramLayout+xml", "layoutDef"),
    "diagramQuickStyle": (PREFIX + "drawingml.diagramStyle+xml", "styleDef"),
    "diagramColors": (PREFIX + "drawingml.diagramColors+xml", "colorsDef"),
    "footnotes": (WORD + "footnotes+xml", "footnotes"),
    "endnotes": (WORD + "endnotes+xml", "endnotes"),
    "header": (WORD + "header+xml", "hdr"),
    "footer": (WORD + "footer+xml", "ftr"),
}
EXTENSIONS = frozenset(
    "creationId dataDisplayOptions16 pivotCacheDefinition pivotTableDefinition pivotTableDefinition16 "
    "slicerStyles timelineStyles themeFamily uniqueId workbookPr useLocalDpi sparklineGroups dataValidations "
    "pivotOptions pivotOptions16 showLeaderLines svgBlip dataModelExt "
    "conditionalFormattings slicerList slicerCaches timelineRefs timelineCacheRefs pivotFilter dynamicArrayProperties".split()
)
EXTRA_TYPES = {
    "styles": ((WORD + "styles+xml", "styles"), (SHEET + "styles+xml", "styleSheet")),
    "comments": ((WORD + "comments+xml", "comments"), (SHEET + "comments+xml", "comments")),
}


def budgets():
    return {
        "office": LIMITS.copy(),
        "spreadsheet": spreadsheet_limits.capacity(),
        "markdown": MARKDOWN.copy(),
        "attachments": {"count": 5, "encoded_each": 700000, "total": 1000000},
    }


def digest(data):
    return sha256(data).hexdigest()


def q(ns, tag):
    return "{" + ns + "}" + tag


def local(node):
    return xml.QName(node).localname


def serialize(node):
    return xml.tostring(node, encoding="UTF-8", xml_declaration=True, standalone=True)


def archive(files):
    stream = BytesIO()
    with ZipFile(stream, "w") as package:
        for name, value in sorted(files.items()):
            package.writestr(ZipInfo(name), value, compress_type=ZIP_DEFLATED, compresslevel=4)
    data = stream.getvalue()
    if len(data) > LIMITS["bytes"]:
        raise ValueError("編集後の保存容量が上限を超えます。範囲を分けてください。")
    return data


def guard(start):
    if time.monotonic() - start > LIMITS["seconds"]:
        raise ValueError("Officeの処理時間を超えました。原本を分割して再試行してください。")


def unpack(raw, start):
    if not 0 < len(raw) <= LIMITS["bytes"]:
        raise ValueError("Officeの取込容量を確認してください。")
    if not raw.startswith(b"PK\x03\x04"):
        raise ValueError("Officeの圧縮ファイルが壊れています。")
    try:
        with ZipFile(BytesIO(raw)) as package:
            entries = package.infolist()
            if not 1 <= len(entries) <= LIMITS["parts"] or sum(x.file_size for x in entries) > LIMITS["expanded"]:
                raise ValueError("部品数または展開量が上限を超えます。")
            names = set()
            files = {}
            for item in entries:
                name = item.filename
                if (
                    item.flag_bits & 1
                    or item.compress_type not in {ZIP_DEFLATED, ZIP_STORED}
                    or item.file_size > max(1, item.compress_size) * LIMITS["ratio"]
                ):
                    raise ValueError("暗号化または未対応の圧縮形式・圧縮率です。")
                if (
                    name != item.orig_filename
                    or len(name) > 256
                    or name.casefold() in names
                    or re.search(r"[%\\:?#\x00-\x1f]", name)
                    or any(p in {"", ".", ".."} for p in name.rstrip("/").split("/"))
                ):
                    raise ValueError("不正または重複した部品名です。")
                names.add(name.casefold())
                if not item.is_dir():
                    data = package.read(item)
                    if len(data) != item.file_size:
                        raise ValueError("部品の展開量が一致しません。")
                    files[name] = data
                guard(start)
            return files
    except (BadZipFile, zlib.error, RuntimeError, EOFError, OSError, UnicodeError) as exc:
        raise ValueError("Officeの圧縮ファイルが壊れています。") from exc


def parse(data, start, remaining):
    if b"\0" in data or DECLARATION.search(data):
        raise ValueError("外部定義・実体・処理命令または非対応の文字コードを含むXMLです。")
    if data.count(b"<") - data.count(b"</") > remaining + 1024:
        raise ValueError("XMLの要素数が上限を超えます。")
    parser = xml.XMLParser(
        encoding="UTF-8", resolve_entities=False, no_network=True, load_dtd=False, collect_ids=False
    )
    try:
        for offset in range(0, len(data), 65536):
            parser.feed(data[offset : offset + 65536])
            guard(start)
        root = parser.close()
    except xml.XMLSyntaxError as exc:
        raise ValueError("部品のXMLが壊れています。") from exc
    if root.getroottree().docinfo.doctype:
        raise ValueError("文書型宣言は処理できません。")
    remaining -= int(root.xpath("count(descendant-or-self::*)"))
    if remaining < 0 or root.xpath("boolean(" + "/*" * (LIMITS["depth"] + 1) + ")"):
        raise ValueError("XMLの要素数または深さが上限を超えます。")
    guard(start)
    return root, remaining


def content_types(root, files):
    if root.tag != q(CT, "Types"):
        raise ValueError("部品の型一覧を確認してください。")
    defaults, overrides = {}, {}
    for item in root.iterchildren("*"):
        value = item.get("ContentType")
        if item.tag == q(CT, "Override"):
            key = item.get("PartName", "").removeprefix("/")
            if key not in files or key in overrides or not value or not item.get("PartName", "").startswith("/"):
                raise ValueError("部品の型指定が重複または不一致です。")
            overrides[key] = value
        elif item.tag == q(CT, "Default"):
            key = item.get("Extension", "").lower()
            if not key or key in defaults or not value:
                raise ValueError("既定の部品型が不正です。")
            defaults[key] = value
        else:
            raise ValueError("部品の型宣言を解釈できません。")
    result = {}
    for name in files:
        if name == "[Content_Types].xml":
            continue
        value = overrides.get(name, defaults.get(name.rsplit(".", 1)[-1].lower()))
        if not value or name.endswith(".rels") != (
            value == "application/vnd.openxmlformats-package.relationships+xml"
        ):
            raise ValueError("部品の型が未定義または不一致です。")
        result[name] = value
    return result


def relation_file(source):
    if not source:
        return "_rels/.rels"
    folder, file = posixpath.split(source)
    return posixpath.join(folder, "_rels", file + ".rels")


def resolve(source, target):
    if not target or re.search(r"[\\%:#?\x00-\x1f]|//", target):
        raise ValueError("関連先の指定が不正です。")
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), target)).removeprefix("/")
    if resolved.startswith("../") or resolved == ".." or resolved.endswith(".rels"):
        raise ValueError("関連先が文書の範囲外です。")
    return resolved


def format_hint(raw):
    if raw.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"):
        for stream, fmt in [
            ("EncryptedPackage", "encrypted"),
            ("WordDocument", "doc"),
            ("Workbook", "xls"),
            ("Book", "xls"),
        ]:
            if stream.encode("utf-16-le") in raw:
                return fmt
        return "ole"
    if raw.startswith(b"{\\rtf"):
        return "rtf"
    if b"\x00" not in raw[:4096] and not raw.startswith(b"PK") and re.search(rb"[,;\t]", raw[:4096]):
        return "csv"
    return "unknown"


def identify(raw, name):
    start = time.monotonic()
    if not raw or len(raw) > LIMITS["bytes"]:
        raise ValueError("Officeの取込容量を確認してください。")
    suffix = name.rpartition(".")[2].casefold()
    if raw.startswith(b"PK"):
        files = unpack(raw, start)
        if "mimetype" in files:
            fmt = {
                b"application/vnd.oasis.opendocument.spreadsheet": "ods",
                b"application/vnd.oasis.opendocument.text": "odt",
            }.get(files["mimetype"], "unknown")
        elif "[Content_Types].xml" in files:
            manifest, _ = parse(files["[Content_Types].xml"], start, LIMITS["nodes"])
            values = content_types(manifest, files)
            matches = [key for key, value in FORMATS.items() for part in values if values[part] == value]
            if len(matches) != 1:
                raise ValueError("ブックまたは文書の主部品を一意に特定できません。")
            fmt = matches[0]
        else:
            fmt = "unknown"
    else:
        fmt = format_hint(raw)
    if fmt == "encrypted":
        raise ValueError("暗号化された原本です。所有者に通常形式での保存を依頼してください。")
    if fmt != suffix or fmt not in {"docx", "xlsx", "xltx", "dotx"}:
        reason = "拡張子と内容が異なります。" if fmt != suffix else "編集対象外です。"
        return {
            "format": fmt,
            "mode": "拒否",
            "original": False,
            "guidance": reason
            + " 原本を端末に保管し、マクロや外部接続のない xlsx または docx に別名保存してください。",
        }
    return {"format": fmt, "mode": "未検証", "original": True}


class Package:
    def __init__(self, raw, fmt):
        from packages.model.src import office_bibliography, office_embedded

        self.start = time.monotonic()
        self.raw = raw
        self.format = fmt
        self.files = unpack(raw, self.start)
        self.elements = {}
        self.trees = {}
        self.dirty = set()
        self.links = {}
        self.findings = []
        self.counts = {}
        self.locked = False
        self.unknown = False
        self.protected = set()
        self.word_parts: set[str] = set()
        self.inputs = set()
        self.xlsx = fmt in {"xlsx", "xltx"}
        self.embedded = set()
        if "[Content_Types].xml" not in self.files:
            raise ValueError("型宣言のないOffice原本です。")
        manifest, remaining = parse(self.files["[Content_Types].xml"], self.start, LIMITS["nodes"])
        self.trees["[Content_Types].xml"] = manifest
        self.elements["[Content_Types].xml"] = LIMITS["nodes"] - remaining
        self.types = content_types(manifest, self.files)
        self.namespaces = {"r": R, "w": W, "x": X, "a": A, "c": C}
        for name, kind in self.types.items():
            if office_embedded.candidate(self, name, kind):
                self.embedded.add(name)
                continue
            if printer_settings(name, kind, self.files[name]):
                self.warn(name, "プリンターの機種別設定", "変更せず保持", "配布用には含めません。")
                continue
            if (UNSAFE.search("/" + name) or UNSAFE.search(kind)) and not office_bibliography.candidate(
                self, name, kind
            ):
                self.warn(
                    name,
                    "実行部品・署名・外部接続または埋め込み",
                    "拒否",
                    "原本を分離し、接続や署名を含まない別ファイルを使ってください。",
                )
            if kind.endswith(("+xml", "/xml", "vmlDrawing")):
                previous = remaining
                tree, remaining = parse(self.files[name], self.start, remaining)
                self.elements[name] = previous - remaining
                self.trees[name] = tree
                self.scan(name, tree)
                if kind == office_embedded.SVG:
                    office_embedded.vet_vector(self, name, tree)
            elif not self.image(name, kind):
                self.warn(name, "未検証のバイナリ部品", "拒否", "通常の画像に差し替えてください。")
        for name in self.types:
            if name.endswith(".rels"):
                self.relationships(name)
        roots = self.targets("", "officeDocument")
        if (
            len(roots) != 1
            or self.types.get(roots[0]) != FORMATS.get(fmt)
            or fmt not in {"xlsx", "xltx", "docx", "dotx"}
        ):
            raise ValueError("主部品の型・形式・関連先が一致しません。")
        self.main = roots[0]
        root = self.trees[self.main]
        self.strict = xml.QName(root).namespace in {
            STRICT + "spreadsheetml/main",
            STRICT + "wordprocessingml/main",
        }
        if self.strict:
            self.namespaces.update(
                r=STRICT + "officeDocument/relationships",
                x=STRICT + "spreadsheetml/main",
                w=STRICT + "wordprocessingml/main",
                c=STRICT + "drawingml/chart",
                a=STRICT + "drawingml/main",
            )
        if root.tag != (q(self.namespaces["x"], "workbook") if self.xlsx else q(self.namespaces["w"], "document")):
            raise ValueError("主部品の名前空間と形式が一致しません。")
        self.verify_links()
        office_bibliography.verify(self)
        office_embedded.verify(self)

    def image(self, name, kind):
        if kind == "image/svg+xml":
            return name in self.trees and self.trees[name].tag == "{http://www.w3.org/2000/svg}svg"
        signatures = {
            "image/png": b"\x89PNG\r\n\x1a\n",
            "image/jpeg": b"\xff\xd8\xff",
            "image/gif": b"GIF8",
            "image/bmp": b"BM",
            "image/x-emf": b"\x01\0\0\0",
        }
        return kind in signatures and self.files[name].startswith(signatures[kind])

    def warn(self, position, reason, mode="未検証", remedy="変更前の原本を利用してください。"):
        self.unknown |= mode == "未検証"
        self.locked |= mode == "拒否"
        key = mode + "・" + reason
        self.counts[key] = self.counts.get(key, 0) + 1
        if len(self.findings) < 150:
            self.findings.append(dict(position=position, reason=reason, mode=mode, remedy=remedy))

    def scan(self, name, tree):
        for mark in tree.iter("{*}relIds", "{*}textpath", "{*}prstTxWarp"):
            if local(mark) == "textpath" and not mark.get("string"):
                continue
            if local(mark) == "prstTxWarp" and mark.get("prst") == "textNoShape":
                continue
            label = "SmartArt" if local(mark) == "relIds" else "WordArt"
            self.warn(name, label, "変更せず保持", "図自体の編集・変換にはOfficeを使用してください。")
        if local(tree) == "chartSpace":
            for group in tree.findall("{*}chart/{*}plotArea/*"):
                if local(group).endswith("Chart") and local(group) not in {
                    "barChart",
                    "pieChart",
                    "scatterChart",
                    "areaChart",
                    "lineChart",
                    "doughnutChart",
                    "bubbleChart",
                }:
                    self.warn(name, "編集未検証のグラフ " + local(group))
            for item in tree.iter(q(CX, "series")):
                if item.get("layoutId") not in {"clusteredColumn", "waterfall"}:
                    self.warn(name, "編集未検証の統計グラフ")
        for ext in tree.iter("{*}ext"):
            if (
                not len(ext)
                and ext.get("uri") == "{CE6537A1-D6FC-4f65-9D91-7224C49458BB}"
                and local(tree) == "chartSpace"
            ):
                continue
            if ext.get("uri") and (
                not len(ext)
                or any(
                    local(child) not in EXTENSIONS
                    or not (xml.QName(child).namespace or "").startswith(
                        ("http://schemas.microsoft.com/office/", "http://schemas.openxmlformats.org/")
                    )
                    for child in ext.iterchildren("*")
                )
            ):
                self.warn(name, "未検証の拡張要素")
        for item in tree.iter(
            "{*}sheetProtection",
            "{*}workbookProtection",
            "{*}documentProtection",
            "{*}writeProtection",
            "{*}protectedRanges",
            "{*}fileSharing",
        ):
            if local(item) == "workbookProtection" and not item.attrib:
                continue
            self.protected.add(name)
            self.warn(name, "保護された部品 " + local(item), "変更せず保持", "保護された操作は停止します。")
        dangerous = (
            "{*}oleObject",
            "{*}externalData",
            "{*}attachedTemplate",
            "{*}altChunk",
            "{*}control",
            "{*}dataBinding",
            "{*}mailMerge",
            "{*}object",
            "{*}webPublishItem",
            "{*}oleObjects",
            "{*}DDE",
            "{*}webExtension",
            "{*}script",
            "{*}connection",
            "{*}queryTable",
            "{*}externalBook",
            "{*}externalReference",
            "{*}modelRelationship",
            "{*}modelTable",
            "{*}DataMashup",
            "{*}measure",
        )
        for node in tree.iter(*dangerous):
            if local(node) == "externalData":
                from packages.model.src import office_embedded

                if office_embedded.internal_chart(self, tree, node):
                    continue
            self.warn(name, "外部処理または埋め込み " + local(node), "拒否")
        for node in tree.iter("{*}cacheSource"):
            if node.get("type") == "external":
                self.warn(name, "外部集計", "拒否")
        for node in tree.iter("{*}instrText", "{*}fldSimple", "{*}fldData"):
            command = node.text or next((v for k, v in node.attrib.items() if k.endswith("}instr")), "")
            if re.search(
                r"(?i)\b(?:DDE(?:AUTO)?|INCLUDETEXT|INCLUDEPICTURE|DATABASE|LINK|MACROBUTTON|AUTOTEXTLIST|IMPORT)\b",
                command,
            ):
                self.warn(name, "外部フィールド", "拒否")
        for node in tree.iter(
            "{*}f", "{*}definedName", "{*}formula", "{*}formula1", "{*}formula2", "{*}calculatedColumnFormula"
        ):
            if external_formula(node.text or ""):
                self.warn(name, "外部参照・マクロ式", "拒否")

    def relationships(self, name):
        source = posixpath.join(posixpath.dirname(posixpath.dirname(name)), posixpath.basename(name)[:-5])
        if relation_file(source) != name or source and source not in self.types:
            raise ValueError("関連元の部品がありません。")
        tree = self.trees[name]
        if tree.tag != q(REL, "Relationships"):
            raise ValueError("関連先の宣言が不正です。")
        links = self.links[source] = {}
        for link in tree.iterchildren("*"):
            identifier = link.get("Id")
            uri = link.get("Type", "")
            target = link.get("Target", "")
            if (
                link.tag != q(REL, "Relationship")
                or not identifier
                or identifier in links
                or not target
                or not uri
            ):
                raise ValueError("関連IDが未定義または重複しています。")
            kind = uri.rsplit("/", 1)[-1]
            if link.get("TargetMode", "Internal") != "Internal":
                if (
                    not self.xlsx
                    and link.get("TargetMode") == "External"
                    and uri in {R + "/hyperlink", STRICT + "officeDocument/relationships/hyperlink"}
                    and web_link(target)
                    and source in self.trees
                    and local(self.trees[source]) == "document"
                ):
                    links[identifier] = ("hyperlink", "")
                    self.warn(
                        name,
                        "外部へのHTTPSリンク",
                        "変更せず保持",
                        "自動接続せず、配布物には表示文字列だけを残します。",
                    )
                    continue
                self.warn(
                    name, "外部リンク・画像・テンプレート", "拒否", "外部依存を解除して取り込み直してください。"
                )
                links[identifier] = ("external", "")
                continue
            part = resolve(source, target)
            if part not in self.types:
                raise ValueError("関連先の部品が見つかりません。")
            if kind in ROOTS or kind in EXTRA_TYPES:
                content, root = EXTRA_TYPES[kind][int(self.xlsx)] if kind in EXTRA_TYPES else ROOTS[kind]
                if self.types[part] != content or part not in self.trees or local(self.trees[part]) != root:
                    raise ValueError("関連先の部品型が一致しません。")
            if kind in {"image", "thumbnail"} and not self.image(part, self.types[part]):
                raise ValueError("関連先の画像と形式が一致しません。")
            if kind == "printerSettings" and not printer_settings(part, self.types[part], self.files[part]):
                raise ValueError("印刷設定の部品型が一致しません。")
            if kind == "package":
                from packages.model.src import office_embedded

                if not office_embedded.relation(self, source, uri, part):
                    self.warn(name, "未検証の埋め込み関連先", "拒否")
            elif not self.xlsx and uri in {R + "/customXml", R + "/customXmlProps"}:
                if not part.startswith("customXml/") or (kind == "customXmlProps") != source.startswith(
                    "customXml/"
                ):
                    self.warn(name, "文書の出典以外のデータ", "拒否")
            elif UNSAFE.search(uri):
                self.warn(name, "実行・接続または署名付きの関連先", "拒否")
            elif kind not in RELATIONS or not uri.startswith(
                ("http://schemas.openxmlformats.org/", "http://schemas.microsoft.com/", STRICT)
            ):
                self.warn(name, "未検証の関連先")
            links[identifier] = (kind, part)

    def targets(self, source, kind):
        return [part for relation, part in self.links.get(source, {}).values() if relation == kind]

    def attach(self, source, name, tree, content_type, relation):
        if name in self.files or name in self.trees:
            raise ValueError("同名の部品があります。")
        manifest = self.edit("[Content_Types].xml")
        xml.SubElement(manifest, q(CT, "Override"), PartName="/" + name, ContentType=content_type)
        self.trees[name] = tree
        self.types[name] = content_type
        self.dirty.add(name)
        return self.link(source, name, relation)

    def link(self, source, name, relation, *, web=False):
        if web:
            if relation != "hyperlink" or self.xlsx or source != self.main or not web_link(name):
                raise ValueError("文書からのHTTPSリンクだけを指定できます。")
        elif name not in self.types:
            raise ValueError("関連先がありません。")
        path = relation_file(source)
        if path not in self.trees:
            self.trees[path] = xml.Element(q(REL, "Relationships"), nsmap={None: REL})
        links = self.links.setdefault(source, {})
        identifier = next("rId" + str(n) for n in range(1, len(links) + 2) if "rId" + str(n) not in links)
        uri = relation if relation.startswith("http://") else self.namespaces["r"] + "/" + relation
        relationship = xml.SubElement(
            self.edit(path),
            q(REL, "Relationship"),
            Id=identifier,
            Type=uri,
            Target=name if web else posixpath.relpath(name, posixpath.dirname(source)),
        )
        if web:
            relationship.set("TargetMode", "External")
        links[identifier] = (uri.rsplit("/", 1)[-1], "" if web else name)
        return identifier

    def attach_image(self, source, name, data, content_type):
        if name in self.files or name in self.types:
            raise ValueError("同名の画像があります。")
        self.files[name] = data
        if not self.image(name, content_type):
            raise ValueError("画像の形式を確認してください。")
        manifest = self.edit("[Content_Types].xml")
        xml.SubElement(manifest, q(CT, "Override"), PartName="/" + name, ContentType=content_type)
        self.types[name] = content_type
        return self.link(source, name, "image")

    def remove_part(self, source, name):
        if (
            self.links.get(name)
            or sum(part == name for refs in self.links.values() for _, part in refs.values()) != 1
        ):
            raise ValueError("関連先を持つ部品または共有部品は削除できません。")
        rels = self.edit(relation_file(source))
        for ref in list(rels):
            if self.links[source][ref.get("Id")][1] == name:
                del self.links[source][ref.get("Id")]
                rels.remove(ref)
        manifest = self.edit("[Content_Types].xml")
        for item in list(manifest):
            if item.get("PartName") == "/" + name:
                manifest.remove(item)
        self.files.pop(name, None)
        self.trees.pop(name, None)
        self.types.pop(name, None)
        self.dirty.discard(name)

    def verify_links(self):
        visited = {""}
        queue = [""]
        while queue:
            for _, target in self.links.get(queue.pop(), {}).values():
                if target not in visited:
                    visited.add(target)
                    queue.append(target)
        for name in self.types:
            if not name.endswith(".rels") and name not in visited:
                self.warn(name, "未参照の部品")
        for name, root in self.trees.items():
            namespace = xml.QName(root).namespace
            expected = self.namespaces
            if (
                namespace
                in {
                    X,
                    W,
                    C,
                    A,
                    STRICT + "spreadsheetml/main",
                    STRICT + "wordprocessingml/main",
                    STRICT + "drawingml/chart",
                    STRICT + "drawingml/main",
                }
                and namespace not in expected.values()
            ):
                raise ValueError("StrictとTransitionalの部品が混在しています。")
            if not re.search(rb":(?:id|embed|link)\s*=", self.files[name]):
                continue
            for ref in root.xpath("//@r:id|//@r:embed|//@r:link", namespaces=expected):
                if ref not in self.links.get(name, {}):
                    raise ValueError("部品の関連IDに対応する参照がありません。")
                relation = self.links[name][ref][0]
                tag = local(ref.getparent())
                if relation == "hyperlink" and tag != "hyperlink":
                    raise ValueError("リンクを別の部品の参照先には指定できません。")
                required = {
                    "sheet": "worksheet",
                    "tablePart": "table",
                    "pivotCache": "pivotCacheDefinition",
                    "blip": "image",
                    "svgBlip": "image",
                    "drawing": "drawing",
                    "chart": "chartEx" if ref.getparent().tag == q(CX, "chart") else "chart",
                    "headerReference": "header",
                    "footerReference": "footer",
                }.get(tag)
                if required and relation not in {required, "external"}:
                    raise ValueError("関連IDと参照先の型が一致しません。")
            guard(self.start)

    def edit(self, name, *, cell_value=False, chart_cache=False):
        limited = self.xlsx and (
            cell_value
            and self.trees[name].tag == q(self.namespaces["x"], "worksheet")
            and self.trees[name].find("{*}protectedRanges") is None
            or chart_cache
            and self.trees[name].tag == q(self.namespaces["c"], "chartSpace")
        )
        if (
            self.locked
            or self.unknown
            or self.main in self.protected
            and (not limited or self.trees[self.main].find("{*}fileSharing") is not None)
            or name in self.protected
            and not limited
            or (not self.xlsx and self.protected and name not in self.word_parts)
        ):
            raise ValueError("保護・危険な部品・未検証の依存があるため変更を中止しました。")
        self.dirty.add(name)
        return self.trees[name]

    def instantiate(self):
        if self.format not in {"xltx", "dotx"} or self.locked or self.unknown or self.dirty:
            raise ValueError("検査済みのひな型を指定してください。")
        if not self.xlsx:
            from packages.model.src import office_template
            from packages.model.src.office_document import Document

            return office_template.prepare(Document(self), "docx")[0], "docx"
        updated = "xlsx"
        manifest = deepcopy(self.trees["[Content_Types].xml"])
        for item in manifest:
            if item.get("PartName") == "/" + self.main:
                item.set("ContentType", FORMATS[updated])
                return archive(self.files | {"[Content_Types].xml": serialize(manifest)}), updated
        raise ValueError("ひな型の種類を確認してください。")

    def save(self):
        if self.locked:
            raise ValueError("危険な部品のある原本は編集用に書き出せません。")
        guard(self.start)
        if not self.dirty:
            return self.raw
        return archive(self.files | {name: serialize(self.trees[name]) for name in self.dirty})

    def saved_values(self, raw):
        # 構造を変えないセル入力では変更した部品を検査し、既存の行索引を使い続ける。
        files = unpack(raw, self.start)
        if files.keys() != self.files.keys() or any(
            files[k] != self.files[k] for k in files if k not in self.dirty
        ):
            raise ValueError("値入力時に対象外の部品が変更されました。")
        remaining = LIMITS["nodes"] - sum(n for k, n in self.elements.items() if k not in self.dirty)
        for name in self.dirty:
            if name not in self.elements or local(self.trees[name]) not in ("worksheet", "workbook", "chartSpace"):
                raise ValueError("セル値以外の部品が変更されました。")
            before = remaining
            root, remaining = parse(files[name], self.start, remaining)
            self.elements[name] = before - remaining
            self.scan(name, root)
        if self.locked or self.unknown:
            raise ValueError("出力前の再検査で未検証の依存を検出しました。")
        self.files = files
        self.expanded = sum(map(len, files.values()))
        self.raw = raw
        self.dirty.clear()

    def report(self):
        return {
            "format": self.format,
            "standard": "Strict" if self.strict else "Transitional",
            "parts": len(self.files),
            "expanded": self.expanded,
            "bytes": len(self.raw),
            "counts": self.counts,
            "findings": self.findings,
            "locked": self.locked,
            "unknown": self.unknown,
            "protected": bool(self.protected),
        }


def web_link(target):
    return len(target) <= 1000 and bool(
        re.fullmatch(
            r"https://(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}(?:/[A-Za-z0-9_./~-]*)?(?:#[A-Za-z0-9_-]+)?",
            target,
        )
    )


def printer_settings(name, kind, data):
    return (
        kind in {SHEET + "printerSettings", WORD + "printerSettings"}
        and re.fullmatch(r"(?:xl|word)/printerSettings/printerSettings[0-9]+\.bin", name)
        and 72 <= len(data) <= 65536
        and int.from_bytes(data[68:70], "little") + int.from_bytes(data[70:72], "little") == len(data)
    )


def external_formula(text):
    if '"' in text:
        text = re.sub(r'"[^"]*"', '""', text)
    return bool(
        re.search(
            r"(?i)\||\[[^\]]*\][^,();!]*!|(?:^|[^A-Z0-9_])(?:EXEC|CALL|REGISTER(?:\.ID)?|RTD|WEBSERVICE|FILTERXML|DDE|HYPERLINK|IMAGE|STOCKHISTORY|CUBE\w*|EVALUATE|RUN|GET\.CELL|SQL\.REQUEST|SOLVER\w*)\s*\(|\.XLA[M]?['!]",
            text,
        )
    )
