"""形式、部品の参照、取込限界、非実行と公開範囲を合成した原本で照合する。"""

import json
import time
from io import BytesIO

from docx import Document
from openpyxl import load_workbook

from packages.model.src import office_package as opc
from packages.model.src.office_compatibility import MODES, OPERATIONS
from packages.model.src.office_create import blank, document, workbook
from packages.model.src.office_workspace import inspect, opened, project, status
from packages.tools.ci.office_report import TARGET, condition, grade, identity
from tests.office_fixtures import (
    Client,
    edit,
    files,
    inspection_report,
    modify,
    pack_document,
    package,
    roundtrip,
    travel,
    workbook_variant,
)

MAIN = "xl/workbook.xml"
RELS = "xl/_rels/workbook.xml.rels"
SHEET = "xl/worksheets/sheet1.xml"
TYPES = "[Content_Types].xml"


def strict(raw):
    parts = files(raw)
    changes = (
        (opc.X, "spreadsheetml/main"),
        (opc.W, "wordprocessingml/main"),
        (opc.R, "officeDocument/relationships"),
    )
    for name, data in parts.items():
        for old, new in changes:
            data = data.replace(old.encode(), (opc.STRICT + new).encode())
        parts[name] = data
    return package(parts)


def test_office_455_1_evidence(client, expected_error):
    """形式、規格、部品、操作、実機の製品・ビルド・言語を区別し、合成試験だけや新しい部品は未検証と表示する。"""
    assert len(MODES) == 5 and set(OPERATIONS) == {"取込", "表示", "作成", "編集", "出力", "再取込"}
    environment = TARGET | {"build": "検査用1"}
    assert inspection_report(client, blank("xlsx"))["standard"] == "Transitional"
    rows = [identity("xlsx", "Strict", "worksheet", op, environment) for op in OPERATIONS]
    complete = [
        row | {"mode": "編集可能", "source": "実機", "success": True, "evidence": "検査用"} for row in rows
    ]
    key = rows[3]
    assert grade(key, complete) == "編集可能"
    assert grade(key, complete[:-1]) == "未検証"
    for label in ("evidence", "id", "probe"):
        split = [*complete[:-1], complete[-1] | {label: "別の検体"}]
        assert grade(key, split) == "未検証"
    assert grade(key, [row | {"source": "代替ソフト"} for row in complete]) == "未検証", (
        "[office-desktop] 代替ソフトだけで編集可能にしない"
    )
    assert grade(key, complete[:-1] + [complete[-1] | {"success": False}]) == "未検証"
    assert grade(key, [complete[0] | {"success": False}, *complete]) == "未検証"
    assert grade(key, [complete[0] | {"mode": "拒否"}, *complete]) == "未検証"
    for name, value in (
        ("part", "新規部品"),
        ("build", "別ビルド"),
        ("standard", "Transitional"),
        ("language", "en-US"),
        ("format", "xltx"),
        ("edition", ""),
    ):
        assert grade(key | {name: value}, complete) == "未検証"
    for mode in MODES[1:]:
        assert grade(key, [row | {"mode": mode} for row in complete]) == mode
    assert grade(key, [row | {"mode": "完全互換"} for row in complete]) == "未検証"
    assert {condition(i, n) for i in range(455, 483) for n in (1, 2, 3)} == {f"PUB-{i}" for i in range(455, 539)}
    with expected_error(ValueError, match="受入条件"):
        condition(483, 1)
    with expected_error(ValueError, match="規格"):
        identity("xlsx", "未指定", "worksheet", "表示", environment)
    for fmt, app in (("xlsx", "Excel"), ("docx", "Word")):
        raw = blank(fmt)
        normal = inspect(raw, "通常." + fmt)
        converted = inspect(strict(raw), "規格." + fmt)
        assert normal["standard"] == "Transitional" and converted["standard"] == "Strict"
        assert normal["operations"] == list(OPERATIONS)
        assert normal["application"] == app and normal["fingerprint"] != converted["fingerprint"]
        assert normal["parts_by_type"] == converted["parts_by_type"]
        assert all(row["mode"] == "未検証" for row in normal["parts_by_type"])


def test_office_455_2_format_detection(client, expected_error):
    """取込時に拡張子と実際の形式を照合し、通常形式・ひな形・旧形式・マクロ付き・他形式ごとに原本保管と変換の可否を確認できる。"""
    ole = bytes.fromhex("D0CF11E0A1B11AE1")
    variants = {
        "doc": ole + "WordDocument".encode("utf-16le"),
        "xls": ole + "Workbook".encode("utf-16le"),
        "ole": ole,
        "csv": b"item,price\nA,7000",
        "rtf": b"{\\rtf1 test}",
        "ods": package({"mimetype": b"application/vnd.oasis.opendocument.spreadsheet"}),
        "odt": package({"mimetype": b"application/vnd.oasis.opendocument.text"}),
        "unknown": package({"text": b"sample"}),
    }
    assert inspection_report(client, variants["xls"], "xlsx")["format"] == "xls"
    for fmt in opc.FORMATS:
        source = blank("xlsx" if fmt.startswith("x") else "docx")
        variants[fmt] = workbook_variant(source, fmt)
    for fmt, raw in variants.items():
        info = inspect(raw, "取込." + fmt.upper())
        assert info["format"] == fmt
        assert info["original"] == (fmt in {"xlsx", "docx", "xltx", "dotx"})
        if fmt in ("xltx", "dotx"):
            assert "別の下書き" in info["guidance"]
        elif not info["original"]:
            assert info["mode"] == "拒否" and "原本を端末に保管" in info["guidance"]
        assert "拡張子と内容" in inspect(raw, "別形式.pdf")["guidance"]
    assert opc.format_hint(ole + "Book".encode("utf-16le")) == "xls"
    assert opc.format_hint(b"hello") == "unknown"
    with expected_error(ValueError, match="暗号化"):
        inspect(ole + "EncryptedPackage".encode("utf-16le"), "暗号化.docx")
    with expected_error(ValueError, match="主部品"):
        inspect(modify(blank("xlsx"), TYPES, opc.FORMATS["xlsx"].encode(), b"application/xml"), "主部品.xlsx")


def test_office_455_3_preserved_extensions(client, expected_error):
    """未検証の拡張がある部品と計算できないセルを件数・位置付きで検出し、無編集の再取得で原本と関連先を保ち、整合しない編集を止める。"""
    source = workbook({"明細": [[42]]})
    extra = b'<extLst><ext uri="unknown"><new xmlns="urn:unobserved"/></ext></extLst>'
    raw = modify(source, SHEET, b"</worksheet>", extra + b"</worksheet>")
    result = inspect(raw, "確認.xlsx")
    assert result["counts"] == {"未検証・未検証の拡張要素": 1}
    assert result["findings"][0]["position"] == SHEET and result["mode"] == "変更せず保持"
    held = opened(raw, "xlsx")
    assert roundtrip(client, held)["report"]["unknown"]
    assert held.pkg.save() == raw and held.pkg.links["xl/workbook.xml"]["rId1"] == ("worksheet", SHEET)
    with expected_error(ValueError, match="未検証"):
        edit(held, "cell", "A1", "99", type="number")
    with expected_error(ValueError, match="公開できない"):
        project(held, "明細", "A1")
    uncalculated = modify(source, SHEET, b"<v>42", b"<f>_xlfn.UNTESTED(9)</f><v>42")
    book = opened(uncalculated, "xlsx")
    record = status(book, "明細", "A1")
    assert record["report"]["findings"][0]["position"] == "明細!A1"
    assert record["view"]["rows"][0][0]["value"] == "42"
    with expected_error(ValueError, match="未計算"):
        project(book, "明細", "A1")
    assert book.pkg.save() == uncalculated


def test_office_456_1_limits(client, expected_error, monkeypatch):
    """部品名と型、関連元と参照先、展開量、件数、深さ、圧縮率と処理期限の検査で壊れた原本や上限超過の確定を防ぐ。"""
    raw = blank("xlsx")
    assert inspection_report(client, raw[:40], code=422)
    pieces = files(raw)
    now = time.monotonic()
    for limit, needed in (
        ("bytes", len(raw)),
        ("parts", len(pieces)),
        ("expanded", sum(map(len, pieces.values()))),
    ):
        with monkeypatch.context() as mp:
            mp.setitem(opc.LIMITS, limit, needed + 1)
            assert opc.unpack(raw, now) == pieces
            mp.setitem(opc.LIMITS, limit, needed)
            assert opc.unpack(raw, now) == pieces
            mp.setitem(opc.LIMITS, limit, needed - 1)
            with expected_error(ValueError, match="容量|展開量"):
                opc.unpack(raw, now)
    for bad in (
        b"",
        b"PK\x03\x04",
        b"broken",
        raw[:-50],
        package({"one": b"", "ONE": b""}),
        package({"../path": b"bad"}),
        package({"compressed": b"a" * 40000}),
    ):
        with expected_error(ValueError, match="容量|圧縮|部品名"):
            opc.unpack(bad, now)
    depth = opc.LIMITS["depth"]
    assert opc.local(opc.parse(b"<a>" * depth + b"</a>" * depth, now, depth)[0]) == "a"
    for bad in (
        b"<a/><b/>",
        b"<a>" * (depth + 1) + b"</a>" * (depth + 1),
        b"<!DOCTYPE a><a/>",
        b"<?command?><a/>",
        b"\x00",
        b"<a/>" * 2000,
    ):
        with expected_error(ValueError, match="XML"):
            opc.parse(bad, now, depth + 1)
    with expected_error(ValueError, match="要素数"):
        opc.parse(b"<a><b/></a>", now, 1)
    with expected_error(ValueError, match="処理時間"):
        opc.unpack(raw, now - opc.LIMITS["seconds"] - 1)
    with expected_error(ValueError, match="保存容量"):
        too_large(monkeypatch)
    with expected_error(ValueError, match="取込容量"):
        opc.identify(b"", "file.xlsx")
    for name, old, new, error in (
        (TYPES, b'PartName="/xl/', b'PartName="/QQ/', "型指定"),
        (TYPES, b"<Types ", b"<types ", "XML"),
        (TYPES, b"Default", b"Unexpected", "型宣言"),
        (TYPES, b'Extension="xml"', b'Extension="rels"', "部品型"),
        (TYPES, b"relationships+xml", b"other+xml", "未定義"),
        (TYPES, b"worksheet+xml", b"sharedStrings+xml", "部品型"),
        (MAIN, b"rId1", b"rId8", "関連ID"),
        (MAIN, opc.X.encode(), b"urn:other", "名前空間"),
        (RELS, b"sheet1.xml", b"none.xml", "見つかりません"),
        (RELS, b"worksheets/sheet1.xml", b"../../file", "範囲外"),
        (RELS, b"worksheets/sheet1.xml", b"file:private", "不正"),
        (RELS, b"rId1", b"", "重複"),
        (RELS, b"/worksheet", b"/hyperlink", "参照先"),
        (RELS, opc.REL.encode(), b"urn:other", "宣言が不正"),
        ("_rels/.rels", b'officeDocument"', b'missing"', "主部品"),
        (SHEET, opc.X.encode(), (opc.STRICT + "spreadsheetml/main").encode(), "混在"),
    ):
        with expected_error(ValueError, match=error):
            opened(modify(raw, name, old, new), "xlsx")
    with expected_error(ValueError, match="型宣言"):
        opc.Package(package({"sheet": b""}), "xlsx")
    with expected_error(ValueError, match="関連元"):
        opc.Package(package(pieces | {"xl/_rels/lost.xml.rels": pieces[RELS]}), "xlsx")
    with expected_error(ValueError, match="編集形式|主部品"):
        opc.Package(raw, "docx")


def too_large(monkeypatch):
    with monkeypatch.context() as mp:
        mp.setitem(opc.LIMITS, "bytes", 10)
        opc.archive({"a": b""})


def test_office_456_2_nonexecution(client, expected_error):
    """実行部品、署名、外部テンプレート、リンク画像、分割した外部フィールドとデータ接続を実行も取得もせずに拒否し、保護された原本を維持する。"""
    raw = blank("xlsx")
    assert not inspection_report(client, package(files(raw) | {"vbaProject.xml": b"<component/>"}))["original"]
    for name in (
        "vbaProject",
        "macroSheet",
        "xl/embeddings/data",
        "activeX",
        "connections",
        "_xmlsignatures/sig",
        "model/model",
        "externalLink",
        "customXml/data",
    ):
        parts = files(raw) | {name + ".xml": b'<component secret="omit-this"/>'}
        unsafe = package(parts)
        pkg = opc.Package(unsafe, "xlsx")
        assert pkg.locked and pkg.unknown
        assert "omit-this" not in json.dumps(inspect(unsafe, "file.xlsx"))
        with expected_error(ValueError, match="危険"):
            pkg.save()
        with expected_error(ValueError, match="危険"):
            opened(unsafe, "xlsx")
    for kind in ("image", "attachedTemplate", "package", "externalLink"):
        rel = f'<Relationship Id="rId2" Type="{opc.R}/{kind}" TargetMode="External" Target="https://example.invalid/omit-this"/>'.encode()
        linked = modify(raw, RELS, b"</Relationships>", rel + b"</Relationships>")
        info = inspect(linked, "file.xlsx")
        assert info["locked"] and "omit-this" not in str(info) and not info["original"]
    for extra in (
        b"<oleObject/>",
        b"<externalData/>",
        b"<control/>",
        b'<f>WEBSERVICE("https://example.invalid/")</f>',
    ):
        marked = modify(raw, SHEET, b"</worksheet>", extra + b"</worksheet>")
        assert inspect(marked, "file.xlsx")["locked"]
    word = blank("docx")
    for field in (
        b"<w:instrText>INCLUDETEXT A</w:instrText>",
        b'<w:fldChar w:fldCharType="begin"/><w:instrText>DD</w:instrText><w:instrText>EAUTO A</w:instrText><w:fldChar w:fldCharType="end"/>',
    ):
        marked = modify(word, "word/document.xml", b"<w:r/>", b"<w:r>" + field + b"</w:r>")
        assert inspect(marked, "doc.docx")["locked"]
        with expected_error(ValueError, match="危険|外部参照"):
            opened(marked, "docx")
    protected = modify(raw, SHEET, b"</worksheet>", b'<sheetProtection sheet="1"/></worksheet>')
    assert inspect(protected, "台帳.xlsx")["protected"]
    book = opened(protected, "xlsx")
    with expected_error(ValueError, match="保護"):
        edit(book, "cell", "A1", "42", type="number")
    assert book.pkg.save() == protected


def test_office_457_2_distribution(client, expected_error):
    """公開対象の可視セルと段落だけから配布ファイルを組み直し、隠し行列、コメント、編集前の文字、作成者、フィールドと未参照部品を残さない。"""
    source = modify(travel(), SHEET, b'<row r="3"', b'<row hidden="1" r="3"')
    model = edit(opened(source, "xlsx"), "cell", "C4", 4, type="number")
    raw, receipt = project(model, "提出用", "B1")
    actor = Client(client)
    actor.load(model.pkg.raw)
    assert actor.run("preview", sheet="提出用", area="B1")["preview"]["sections"] == receipt["sections"]
    assert receipt["sections"] == [{"heading": "Excel 公開範囲", "text": "7000"}]
    assert receipt["selected"] == 1 and len(receipt["excluded_parts"]) >= 3
    saved = load_workbook(BytesIO(raw), data_only=False)
    assert saved.sheetnames == ["公開範囲"] and list(saved.active.values) == [(7000,)]
    assert set(files(raw)) == set(files(blank("xlsx")))
    assert all(
        token not in b"".join(files(raw).values()).decode()
        for token in ("明細", "営業", "合成の作成者", "原本だけのメモ", "SUM")
    )
    assert len(model.projection("明細", "A1:B4")) == 3
    doc = Document()
    doc.core_properties.author = "非公開作成者"
    para = doc.add_paragraph("掲載")
    para.add_run("秘匿文字").font.hidden = True
    doc.add_comment(para.runs[0], text="非公開コメント", author="目印")
    doc.add_paragraph("範囲外")
    original = pack_document(doc)
    word = opened(original, "docx")
    raw, receipt = project(word, None, "1")
    assert receipt["sections"] == [{"heading": "Word 公開範囲", "text": "掲載"}]
    assert Document(BytesIO(raw)).paragraphs[0].text == "掲載"
    assert set(files(raw)) == set(files(blank("docx")))
    assert all(
        token not in b"".join(files(raw).values()).decode()
        for token in ("作成者", "秘匿文字", "目印", "コメント", "範囲外")
    )
    with expected_error(ValueError, match="明示"):
        project(word, None, None)
    with expected_error(ValueError, match="公開できる本文"):
        project(opened(document([(0, "")]), "docx"), None, "1")
