"""ExcelとCSVの純変換を実バイトの合成原本と独立の期待値で照合する。"""

import io
import zipfile
from hashlib import sha256

from packages.model.src import spreadsheet_import as imp

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
CTS = "http://schemas.openxmlformats.org/package/2006/content-types"
MAIN = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"


def package(sheet=None, additions=None, omit=()):
    parts = {
        "[Content_Types].xml": f'<Types xmlns="{CTS}"><Override PartName="/xl/workbook.xml" ContentType="{MAIN}"/></Types>',
        "_rels/.rels": f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" Type="{REL}/officeDocument" Target="xl/workbook.xml"/></Relationships>',
        "xl/workbook.xml": f'<workbook xmlns="{NS}" xmlns:r="{REL}"><sheets><sheet name="明細 1" sheetId="1" r:id="rId1"/><sheet name="別シート" sheetId="2" r:id="rId2"/></sheets></workbook>',
        "xl/_rels/workbook.xml.rels": f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" Type="{REL}/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="{REL}/worksheet" Target="worksheets/sheet2.xml"/></Relationships>',
        "xl/styles.xml": f'<styleSheet xmlns="{NS}"><fonts count="1"><font/></fonts><fills count="1"><fill/></fills><borders count="2"><border/><border><bottom style="thin"><color rgb="FF112233"/></bottom><right style="double"><color rgb="FF445566"/></right></border></borders><cellXfs count="4"><xf numFmtId="0"/><xf numFmtId="14"/><xf numFmtId="4" borderId="1"/><xf numFmtId="999"/></cellXfs></styleSheet>',
        "xl/sharedStrings.xml": f'<sst xmlns="{NS}"><si><t>識別子</t></si><si><r><t>00</t></r><r><t>1</t></r></si></sst>',
        "xl/worksheets/sheet1.xml": sheet
        or f'''<worksheet xmlns="{NS}" xmlns:r="{REL}">
        <dimension ref="A1:D4"/><cols><col min="1" max="1" width="16"/></cols><sheetData>
        <row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="inlineStr"><is><t>金額</t></is></c><c r="C1" t="inlineStr"><is><t>日付</t></is></c></row>
        <row r="2"><c r="A2" t="s"><v>1</v></c><c r="B2" s="2"><v>12.5</v></c><c r="C2" s="1"><v>45292</v></c><c r="D2" t="b"><v>1</v></c></row>
        <row r="3"><c r="A3" t="inlineStr"><is><t>値</t></is></c><c r="B3"><v>17.5</v></c><c r="C3"><f>SUM(B2:B3)</f><v>30</v></c><c r="D3"><f>UNSUPPORTED(B2)</f><v>77</v></c></row>
        <row r="4"><c r="A4" t="inlineStr"><is><t>結合</t></is></c><c r="C4" s="3"><v>5</v></c><c r="D4"><f>D3*2</f><v>154</v></c></row>
        </sheetData><mergeCells><mergeCell ref="A4:B4"/></mergeCells><drawing r:id="draw"/></worksheet>''',
        "xl/worksheets/sheet2.xml": f'<worksheet xmlns="{NS}"><dimension ref="A1"/><sheetData><row r="1"><c r="A1"><v>99</v></c></row></sheetData></worksheet>',
        "xl/worksheets/_rels/sheet1.xml.rels": f'<Relationships xmlns="{PKG}"><Relationship Id="draw" Type="{REL}/drawing" Target="../drawings/drawing1.xml"/></Relationships>',
        "xl/drawings/drawing1.xml": '<xdr:wsDr xmlns:xdr="http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"><xdr:twoCellAnchor><xdr:from><xdr:col>3</xdr:col><xdr:row>1</xdr:row></xdr:from></xdr:twoCellAnchor></xdr:wsDr>',
    }
    parts.update(additions or {})
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", zipfile.ZIP_STORED) as output:
        for name, value in parts.items():
            if name not in omit:
                item = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
                output.writestr(item, value)
    return stream.getvalue()


def security_packages():
    """Small, synthetic real ZIPs; a declared expansion limit needs no huge decompressed payload."""
    import struct

    result = {
        "external": package(
            additions={
                "_rels/.rels": f'<Relationships xmlns="{PKG}"><Relationship Id="r" Type="{REL}/officeDocument" Target="https://example.invalid/x" TargetMode="External"/></Relationships>'
            }
        ),
        "macro": package(
            additions={
                "[Content_Types].xml": f'<Types xmlns="{CTS}"><Override PartName="/xl/workbook.xml" ContentType="macroEnabled"/></Types>'
            }
        ),
        "traversal": package(additions={"../escape": "x"}),
        "unknown": package(
            f'<worksheet xmlns="{NS}"><dimension ref="A1:B1"/><sheetData><row r="1">'
            '<c r="A1"><f>UNKNOWN()</f></c><c r="B1"><v>7</v></c></row></sheetData></worksheet>'
        ),
    }
    # Modify only the central directory's stated uncompressed size, never allocate that size.
    raw = bytearray(package())
    central = raw.find(b"PK\x01\x02")
    struct.pack_into("<I", raw, central + 24, imp.MAX_EXPANDED + 1)
    result["expanded"] = bytes(raw)
    # Keep ZIP headers/CRC intact and change one byte of the stored first member.
    raw = bytearray(package())
    local = raw.find(b"PK\x03\x04")
    name_length, extra_length = struct.unpack_from("<HH", raw, local + 26)
    raw[local + 30 + name_length + extra_length] ^= 1
    result["crc"] = bytes(raw)
    return result


def lookup(sheet, r, c):
    return next(v for v in sheet["cells"] if v["row"] == f"r{r}" and v["column"] == f"c{c}")


def test_spreadsheet_import_csv_encodings_typed_literals(expected_error):
    """UTF-8 BOMとCP932で同じ値を保ち、式に見える文字を評価せず、デコード不一致と構文不正を区別する。"""
    source = '識別子,備考,日付,金額\r\n001,"改行\nカンマ,あり",2024-02-29,30\r\n002,=1+2,2026-01-02,=-3\r\n'
    values = []
    for encoding in ("utf-8-sig", "cp932"):
        raw = source.encode(encoding)
        digest = sha256(raw).hexdigest()
        preview = imp.csv_preview(raw, encoding, ",", True, ["number", "text", "date", "number"])
        assert not preview["blocked"]
        assert len(preview["issues"]) == 3
        with expected_error(ValueError, match="同意"):
            imp.accepted(preview, False)
        sheet = imp.accepted(preview, True)
        assert lookup(sheet, 2, 1)["input"] == {"kind": "text", "value": "001"}
        assert lookup(sheet, 2, 2)["input"]["value"] == "改行\nカンマ,あり"
        assert lookup(sheet, 2, 3)["input"] == {"kind": "date", "value": "2024-02-29"}
        assert lookup(sheet, 2, 4)["input"] == {"kind": "number", "value": 30}
        assert lookup(sheet, 3, 2)["input"]["value"] == "=1+2"
        assert lookup(sheet, 3, 4)["input"]["kind"] == "text"
        assert not any(c.get("formula") for c in sheet["cells"])
        assert sha256(raw).hexdigest() == digest
        values.append(sheet)
    assert values[0] == values[1]
    assert imp.csv_rows(b"a\tb\n1\t2", "utf-8-sig", "\t") == [["a", "b"], ["1", "2"]]
    with expected_error(imp.CsvEncodingError, match="CSVの文字コードまたは引用符"):
        imp.csv_rows(b"\xff", "utf-8-sig", ",")
    try:
        imp.csv_rows(b'a,b\n"abc', "utf-8-sig", ",")
    except ValueError as error:
        assert type(error) is ValueError
        assert str(error) == "CSVの文字コードまたは引用符を確認してください。"
    else:
        raise AssertionError("破損した引用符を受け入れた")
    for raw in (b'a,b\n"abc', b"a,b\n1", b"x\x00", b"\xff", b"a\n" + b"1\n" * 1001):
        with expected_error(ValueError):
            imp.csv_rows(raw, "utf-8-sig", ",")


def test_spreadsheet_import_xlsx_styles_formula_and_loss(expected_error):
    """実xlsxのシート選択・範囲、値・日付・書式・結合・罫線・寸法と対応式を復元し、未対応は明示する。"""
    raw = package()
    digest = sha256(raw).hexdigest()
    parsed = imp.Xlsx(raw)
    assert list(parsed.sheets) == ["明細 1", "別シート"]
    assert parsed.suggested("明細 1") == "A1:D4"
    preview = parsed.preview("明細 1", "A1:D4")
    assert not preview["blocked"]
    issues = "\n".join(preview["issues"])
    assert "D3" in issues and "C4" in issues and "D2" in issues and "グラフ" in issues
    with expected_error(ValueError):
        imp.accepted(preview, False)
    sheet = imp.accepted(preview, True)
    assert lookup(sheet, 2, 1)["input"]["value"] == "001"
    assert lookup(sheet, 2, 2)["style"] == {
        "number_format": "group:2",
        "borders": {
            "bottom": {"color": "#112233", "line": "solid", "width": 1},
            "right": {"color": "#445566", "line": "double", "width": 3},
        },
    }
    assert lookup(sheet, 2, 2)["input"]["value"] == 12.5
    assert lookup(sheet, 2, 3)["input"] == {"kind": "date", "value": "2024-01-01"}
    assert lookup(sheet, 3, 3)["formula"] == "=SUM(B2:B3)" and lookup(sheet, 3, 3)["result"]["value"] == 30
    assert lookup(sheet, 3, 4)["input"]["value"] == 77 and "formula" not in lookup(sheet, 3, 4)
    assert lookup(sheet, 4, 4)["formula"] == "=D3*2" and lookup(sheet, 4, 4)["result"]["value"] == 154
    assert sheet["merges"] == [{"first_row": "r4", "last_row": "r4", "first_column": "c1", "last_column": "c2"}]
    assert sheet["columns"][0]["size"] == 117
    assert lookup(imp.accepted(parsed.preview("別シート", "A1"), True), 1, 1)["input"]["value"] == 99
    partial = parsed.preview("明細 1", "B2:C3")
    shifted = imp.accepted(partial, True)
    assert lookup(shifted, 2, 2)["formula"] == "=SUM(A1:A2)"
    assert lookup(shifted, 2, 2)["result"]["value"] == 30
    assert sha256(raw).hexdigest() == digest
    # 選択範囲の外に結合が延びる場合は暗黙の欠落ではなく警告する。
    subset = parsed.preview("明細 1", "A4:A4")
    assert any("選択範囲外を含む結合" in issue for issue in subset["issues"])
    with expected_error(ValueError, match="同意"):
        imp.accepted(subset, False)
    assert lookup(imp.accepted(subset, True), 1, 1)["input"]["value"] == "結合"
    # 幅・高さの上限外は警告、非表示が全行または全列なら拒否する。
    wide = f'<worksheet xmlns="{NS}"><cols><col min="1" max="1" width="999"/></cols><sheetData><row r="1" ht="9999"><c r="A1"><v>5</v></c></row></sheetData></worksheet>'
    parsed = imp.Xlsx(package(wide))
    preview = parsed.preview("明細 1", "A1")
    assert any("幅の上限外" in issue for issue in preview["issues"])
    assert any("高さの上限外" in issue for issue in preview["issues"])
    assert lookup(imp.accepted(preview, True), 1, 1)["input"]["value"] == 5
    for invalid in (
        wide.replace('width="999"', 'hidden="1"'),
        wide.replace('ht="9999"', 'hidden="1"'),
        wide.replace('min="1"', 'min="0"'),
    ):
        with expected_error(ValueError):
            imp.Xlsx(package(invalid)).preview("明細 1", "A1")
    with expected_error(ValueError, match="シートを選択"):
        parsed.preview("存在しないシート", "A1")


def test_spreadsheet_import_security_bounds_and_no_unknown_cache(expected_error):
    """破損・マクロ・悪意のあるZIP/XML、範囲超過・不明計算値を拒否して一切確定しない。"""
    invalids = [
        b"not zip",
        package(omit=["[Content_Types].xml"]),
        package(omit=["_rels/.rels"]),
        package(additions={"../escape": "x"}),
        package(additions={"xl/vbaProject.bin": "macro"}),
        package(
            additions={"xl/workbook.xml": '<!DOCTYPE workbook SYSTEM "https://example.invalid/x"><workbook/>'}
        ),
        package(
            additions={
                "_rels/.rels": f'<Relationships xmlns="{PKG}"><Relationship Id="r" Type="{REL}/officeDocument" Target="https://example.invalid" TargetMode="External"/></Relationships>'
            }
        ),
    ]
    for raw in invalids:
        with expected_error(ValueError):
            imp.Xlsx(raw)
    cases = security_packages()
    for key, message in (
        ("external", "文書参照が不正"),
        ("macro", "マクロ付き"),
        ("traversal", "安全に展開できない"),
        ("expanded", "展開容量または構成が上限"),
        ("crc", "圧縮データが破損"),
    ):
        with expected_error(ValueError, match=message):
            imp.Xlsx(cases[key])
    blocked = imp.Xlsx(cases["unknown"]).preview("明細 1", "A1:B1")
    assert blocked["blocked"] and "確定値不明" in str(blocked["issues"])
    assert lookup(blocked["sheet"], 1, 1)["input"] == {"kind": "blank", "value": None}
    assert lookup(blocked["sheet"], 1, 2)["input"] == {"kind": "number", "value": 7}
    with expected_error(ValueError, match="取込不可"):
        imp.accepted(blocked, True)
    parsed = imp.Xlsx(package())
    for bounds in ("A1:Z9999999", "A1:Z1000", "B2:A1", "A0", "A1:B2:C3"):
        with expected_error(ValueError):
            parsed.preview("明細 1", bounds)
    with expected_error(ValueError):
        parsed.preview("他の文書", "A1")
    sheet = f'<worksheet xmlns="{NS}"><sheetData><row r="1"><c r="A1"><f>UNKNOWN()</f></c></row></sheetData></worksheet>'
    preview = imp.Xlsx(package(sheet)).preview("明細 1", "A1")
    assert preview["blocked"] and "確定値不明" in str(preview["issues"])
    with expected_error(ValueError):
        imp.accepted(preview, True)
    block = ("a\n" + "長" * 8000 + "\n").encode()
    assert not imp.csv_preview(block * 20, "utf-8-sig", ",", False, ["text"])["blocked"]
    over = imp.csv_preview(block * 21, "utf-8-sig", ",", False, ["text"])
    assert over["blocked"]
    with expected_error(ValueError):
        imp.accepted(over, True)


def test_spreadsheet_import_typed_and_package_boundaries(expected_error):
    """CSVの全型・文字数・区切り・空欄と、Excelの構成・共有文字・XML・未対応書式の境界を照合する。"""
    preview = imp.csv_preview(
        b"time;datetime;bool;number;other\n12:30;2026-01-01T12:30;true;-12;\n25:00;wrong;false;1e3;x",
        "utf-8-sig",
        ";",
        True,
        ["time", "datetime", "boolean", "number", "text"],
    )
    sheet = imp.accepted(preview, True)
    assert lookup(sheet, 2, 1)["input"] == {"kind": "time", "value": "12:30:00"}
    assert lookup(sheet, 2, 2)["input"] == {"kind": "datetime", "value": "2026-01-01T12:30:00"}
    assert lookup(sheet, 2, 3)["input"] == {"kind": "boolean", "value": True}
    assert lookup(sheet, 3, 3)["input"] == {"kind": "boolean", "value": False}
    assert lookup(sheet, 3, 4)["input"] == {"kind": "number", "value": 1000}
    assert len(preview["issues"]) == 2
    assert imp.csv_preview(b"a,a\n1,2", "utf-8-sig", ",", True, ["text", "text"])["issues"]
    for args in (
        (b"", "utf-8-sig", ","),
        (b"a", "wrong", ","),
        (b"a", "utf-8-sig", "|"),
        (b"a," * 101, "utf-8-sig", ","),
        (b",".join([b"x"] * 100) + b"\n" + (b",".join([b"x"] * 100) + b"\n") * 50, "utf-8-sig", ","),
    ):
        with expected_error(ValueError):
            imp.csv_rows(*args)
    with expected_error(ValueError):
        imp.csv_preview(b"a,b", "utf-8-sig", ",", False, ["text"])
    with expected_error(ValueError):
        imp.plain("a" * 8001)
    for value in ("Not a number", "NaN", "1e30"):
        with expected_error(ValueError):
            imp.numeric(value)
    for additions in (
        {
            "[Content_Types].xml": f'<Types xmlns="{CTS}"><Override PartName="/xl/workbook.xml" ContentType="macroEnabled"/></Types>'
        },
        {"[Content_Types].xml": f'<Types xmlns="{CTS}"/>'},
        {"xl/workbook.xml": "<empty/>"},
        {"xl/workbook.xml": "<not-closed>"},
        {"xl/workbook.xml": f'<workbook xmlns="{NS}"/>'},
        {
            "xl/workbook.xml": f'<workbook xmlns="{NS}" xmlns:r="{REL}"><sheets><sheet name="x" r:id="not-there"/></sheets></workbook>'
        },
        {
            "xl/_rels/workbook.xml.rels": f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" Type="{REL}/worksheet" Target="../evil.xml"/></Relationships>'
        },
        {"xl/workbook.xml": ("<workbook/>").encode("utf-16")},
    ):
        with expected_error(ValueError):
            imp.Xlsx(package(additions=additions))
    with expected_error(ValueError):
        imp.Xlsx(package(additions={f"part{i}.xml": "x" for i in range(510)}))
    blank = imp.Xlsx(package(f'<worksheet xmlns="{NS}"><sheetData/></worksheet>'))
    assert blank.suggested("明細 1") == "A1"
    derived = imp.Xlsx(
        package(
            f'<worksheet xmlns="{NS}"><sheetData><row r="3"><c r="B3"><v>3</v></c></row></sheetData></worksheet>'
        )
    )
    assert derived.suggested("明細 1") == "B3:B3"
    with expected_error(ValueError):
        imp.Xlsx(package("<not-worksheet/>")).preview("明細 1", "A1")
    rich = imp.Xlsx(
        package(
            f'<worksheet xmlns="{NS}"><sheetData><row r="1"><c r="A1" t="inlineStr"><is><r><rPr/><t>本文</t></r><rPh><t>ふりがな</t></rPh></is></c></row></sheetData></worksheet>'
        )
    ).preview("明細 1", "A1")
    assert lookup(imp.accepted(rich, True), 1, 1)["input"]["value"] == "本文"
    assert "リッチ文字" in str(rich["issues"])
    bare = imp.Xlsx(package(omit=["xl/styles.xml"]))
    assert bare.style(0) == ({}, [])
    with expected_error(ValueError):
        bare.style(1)
    with expected_error(ValueError):
        bare.style_item("missing", 0)

    # XMLの部品名でなく実ブックの関係参照を使い、旧部品の値を混ぜない。
    with zipfile.ZipFile(io.BytesIO(package())) as source:
        parts = {name: source.read(name).decode() for name in source.namelist()}
    rel_path = "xl/_rels/workbook.xml.rels"
    declared = parts[rel_path].replace(
        "</Relationships>",
        f'<Relationship Id="styles" Type="{REL}/styles" Target="/xl/data/styles.xml"/>'
        f'<Relationship Id="strings" Type="{REL}/sharedStrings" Target="data/strings.xml"/></Relationships>',
    )
    typed_parts = {
        rel_path: declared,
        "xl/data/styles.xml": parts["xl/styles.xml"].replace("FF112233", "FF998877"),
        "xl/data/strings.xml": parts["xl/sharedStrings.xml"].replace("<t>1</t>", "<t>8</t>"),
    }
    alternate = imp.Xlsx(package(additions=typed_parts)).preview("明細 1", "A1:B2")
    restored = imp.accepted(alternate, True)
    assert lookup(restored, 2, 1)["input"] == {"kind": "text", "value": "008"}
    assert lookup(restored, 2, 2)["style"]["borders"]["bottom"]["color"] == "#998877"
    for changed in (
        declared.replace("data/strings.xml", "missing.xml"),
        declared.replace('Target="data/strings.xml"', 'TargetMode="External" Target="data/strings.xml"'),
        declared.replace(REL + "/styles", "urn:wrong/styles"),
        declared.replace(
            "</Relationships>", f'<Relationship Id="dup" Type="{REL}/styles" Target="styles.xml"/></Relationships>'
        ),
    ):
        with expected_error(ValueError, match="部品参照"):
            imp.Xlsx(package(additions={**typed_parts, rel_path: changed}))
    with expected_error(ValueError, match="部品形式"):
        imp.Xlsx(package(additions={**typed_parts, "xl/data/strings.xml": f'<styleSheet xmlns="{NS}"/>'}))


def test_spreadsheet_import_styles_dates_objects_and_formula_boundaries():
    """カスタム表示、色・配置・対角線、1904日付と参照範囲、未対応オブジェクトの位置を確認する。"""
    styles = f'''<styleSheet xmlns="{NS}"><numFmts>
      <numFmt numFmtId="164" formatCode="0.000%"/><numFmt numFmtId="165" formatCode="¥#,##0"/>
      <numFmt numFmtId="166" formatCode="yyyy/mm/dd"/><numFmt numFmtId="167" formatCode="hh:mm"/>
      <numFmt numFmtId="168" formatCode="yyyy-mm-dd hh:mm"/><numFmt numFmtId="169" formatCode="#,##0.000"/>
      </numFmts><fonts><font/><font><b/><i/><u/><strike/><sz val="14"/><color rgb="FFABCDEF"/><name val="特殊"/></font>
        <font><sz val="99"/><color theme="1"/></font></fonts>
      <fills><fill/><fill><patternFill patternType="solid"><fgColor rgb="FF123456"/></patternFill></fill><fill><patternFill patternType="gray125"/></fill></fills>
      <borders><border/><border diagonalUp="1" diagonalDown="1"><diagonal style="dotted"/><top style="medium"/><left style="dashDot"><color theme="1"/></left></border></borders>
      <cellXfs><xf/><xf numFmtId="164" fontId="1" fillId="1" borderId="1"><alignment horizontal="right" vertical="center" wrapText="1" indent="2"/></xf>
      <xf numFmtId="165" fontId="2" fillId="2"><alignment horizontal="justify" vertical="top" indent="11" textRotation="10"/></xf>
      <xf numFmtId="166"/><xf numFmtId="167"/><xf numFmtId="168"/><xf numFmtId="169"/></cellXfs></styleSheet>'''
    sheet = f'''<worksheet xmlns="{NS}" xmlns:r="{REL}"><sheetData>
       <row r="1" ht="18"><c r="A1" s="1"><v>0.25</v></c><c r="B1" s="2"><v>100</v></c><c r="C1" s="3"><v>1.5</v></c><c r="D1" s="4"><v>0.5</v></c><c r="E1" s="5"><v>0.5</v></c></row>
       <row r="2" hidden="1"><c r="A2" s="6"><v>1000.25</v></c><c r="B2" t="d"><v>2026-12-25</v></c><c r="C2" t="str"><v>literal</v></c><c r="D2" t="e"><v>#N/A</v></c><c r="E2" s="4"><v>2</v></c></row>
       <row r="3"><c r="A3"><f t="shared" si="0"/><v>5</v></c><c r="B3"><f>NOW()</f><v>6</v></c><c r="C3"><f>A10</f><v>7</v></c><c r="D3"><f>SUM(A2:B2)</f><v>5</v></c><c r="E3"><f>A1*2</f><v>999</v></c></row>
       </sheetData><mergeCells><mergeCell ref="D4:E4"/></mergeCells><cols><col min="5" max="5" hidden="1" width="3000"/></cols>
       <pivotTableParts><pivotTablePart r:id="piv"/></pivotTableParts><conditionalFormatting sqref="A1:B2"/><drawing r:id="missing"/></worksheet>'''
    wb = f'<workbook xmlns="{NS}" xmlns:r="{REL}"><workbookPr date1904="1"/><sheets><sheet name="明細 1" sheetId="1" r:id="rId1"/></sheets></workbook>'
    rels = f'<Relationships xmlns="{PKG}"><Relationship Id="piv" Type="{REL}/pivotTable" Target="../pivotTables/pivotTable1.xml"/></Relationships>'
    parsed = imp.Xlsx(
        package(
            sheet,
            additions={
                "xl/styles.xml": styles,
                "xl/workbook.xml": wb,
                "xl/worksheets/_rels/sheet1.xml.rels": rels,
                "xl/pivotTables/pivotTable1.xml": f'<pivotTableDefinition xmlns="{NS}"><location ref="A6:C10"/></pivotTableDefinition>',
                "xl/externalLinks/externalLink1.xml": "<ignored/>",
            },
        )
    )
    preview = parsed.preview("明細 1", "A1:E3")
    result = imp.accepted(preview, True)
    assert lookup(result, 1, 1)["style"]["number_format"] == "percent:3"
    assert lookup(result, 1, 1)["style"]["background"] == "#123456"
    assert lookup(result, 1, 1)["style"]["foreground"] == "#abcdef"
    assert lookup(result, 1, 1)["style"]["vertical"] == "middle"
    assert lookup(result, 1, 1)["style"]["borders"]["diagonal_up"]["line"] == "dotted"
    assert lookup(result, 1, 2)["style"]["number_format"] == "currency:JPY:0"
    assert lookup(result, 1, 3)["input"] == {"kind": "datetime", "value": "1904-01-02T12:00:00"}
    assert lookup(result, 1, 4)["input"]["value"] == "12:00:00"
    assert lookup(result, 1, 5)["input"]["value"] == "1904-01-01T12:00:00"
    assert lookup(result, 2, 1)["style"]["number_format"] == "group:3"
    assert lookup(result, 2, 5)["input"]["value"] == 2
    assert lookup(result, 3, 1)["input"]["value"] == 5 and "formula" not in lookup(result, 3, 1)
    assert lookup(result, 3, 2)["input"]["value"] == 6 and "formula" not in lookup(result, 3, 2)
    assert lookup(result, 3, 3)["input"]["value"] == 7 and "formula" not in lookup(result, 3, 3)
    assert result["rows"][0]["size"] == 24
    assert result["rows"][1]["hidden"] and result["columns"][-1]["hidden"]
    evidence = "\n".join(preview["issues"])
    for keyword in (
        "外部リンク",
        "A6:C10",
        "conditionalFormatting",
        "位置不明",
        "再計算値",
        "既定幅",
        "既定色",
        "フォントサイズ",
        "未対応の塗りつぶし",
    ):
        assert keyword in evidence


def test_spreadsheet_import_fixture_exact():
    """ブラウザーのxlsx/CSV原本が単体検査で使う同じ合成バイトであることを確認する。"""
    import base64
    import json
    from pathlib import Path

    data = json.loads(Path("tests/e2e/native_import_fixture.json").read_text())
    assert base64.b64decode(data["xlsx"]) == package()
    assert {key: base64.b64decode(raw) for key, raw in data["security"].items()} == security_packages()
    csv = imp.csv_rows(base64.b64decode(data["utf8"]), "utf-8-sig", ",")
    assert imp.csv_rows(base64.b64decode(data["cp932"]), "cp932", ",") == csv
    assert csv[1][0] == "001" and csv[2][1] == "=1+2"
