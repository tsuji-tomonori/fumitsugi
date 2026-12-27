"""独立に組み立てた表計算ファイルから、取込の安全性・型・保存境界を測定する。"""

from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
OFFICE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE_REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CONTENT = "http://schemas.openxmlformats.org/package/2006/content-types"


def xml(name, body, namespace=MAIN, **attrs):
    other = "".join(f' {key}="{value}"' for key, value in attrs.items())
    return f'<?xml version="1.0" encoding="UTF-8"?><{name} xmlns="{namespace}"{other}>{body}</{name}>'


def sample_parts():
    # Excel serial 45351 = 2024-02-29 (1900 epoch with fictitious day 60 handled).
    sheet = xml(
        "worksheet",
        '<dimension ref="A1:E5"/>'
        '<cols><col min="2" max="2" width="22.5" customWidth="1"/></cols>'
        "<sheetData>"
        '<row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="inlineStr"><is><t>金額</t></is></c>'
        '<c r="C1" t="inlineStr"><is><t>日付</t></is></c><c r="D1" t="inlineStr"><is><t>確認</t></is></c></row>'
        '<row r="2"><c r="A2" t="s"><v>1</v></c><c r="B2" s="1"><v>12</v></c>'
        '<c r="C2" s="2"><v>45351</v></c><c r="D2" t="b"><v>1</v></c></row>'
        '<row r="3"><c r="A3" t="inlineStr"><is><t>別紙</t></is></c><c r="B3" s="1"><v>30</v></c>'
        '<c r="C3" s="3"><v>7</v></c><c r="D3" t="b"><v>0</v></c></row>'
        '<row r="4"><c r="A4" t="inlineStr"><is><t>合計</t></is></c><c r="B4"><f>SUM(B2:B3)</f><v>42</v></c></row>'
        '<row r="5"><c r="A5" t="inlineStr"><is><t>結合</t></is></c></row>'
        '</sheetData><mergeCells count="1"><mergeCell ref="A5:B5"/></mergeCells>',
    )
    second = xml(
        "worksheet",
        '<sheetData><row r="1"><c r="A1" t="inlineStr"><is><t>別シートのみ9983</t></is></c></row></sheetData>',
    )
    return {
        "[Content_Types].xml": xml(
            "Types",
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
            '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
            '<Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
            '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
            '<Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>',
            CONTENT,
        ),
        "_rels/.rels": xml(
            "Relationships",
            f'<Relationship Id="rId1" Type="{OFFICE_REL}/officeDocument" Target="xl/workbook.xml"/>',
            PACKAGE_REL,
        ),
        "xl/workbook.xml": xml(
            "workbook",
            '<sheets><sheet name="原表" sheetId="1" r:id="rId1"/><sheet name="別表" sheetId="2" r:id="rId2"/></sheets>',
        ).replace(f'xmlns="{MAIN}"', f'xmlns="{MAIN}" xmlns:r="{OFFICE_REL}"', 1),
        "xl/_rels/workbook.xml.rels": xml(
            "Relationships",
            f'<Relationship Id="rId1" Type="{OFFICE_REL}/worksheet" Target="worksheets/sheet1.xml"/>'
            f'<Relationship Id="rId2" Type="{OFFICE_REL}/worksheet" Target="worksheets/sheet2.xml"/>'
            f'<Relationship Id="rId3" Type="{OFFICE_REL}/styles" Target="styles.xml"/>'
            f'<Relationship Id="rId4" Type="{OFFICE_REL}/sharedStrings" Target="sharedStrings.xml"/>',
            PACKAGE_REL,
        ),
        "xl/worksheets/sheet1.xml": sheet,
        "xl/worksheets/sheet2.xml": second,
        "xl/sharedStrings.xml": xml(
            "sst", "<si><t>識別ID</t></si><si><t>0012</t></si>", count="2", uniqueCount="2"
        ),
        "xl/styles.xml": xml(
            "styleSheet",
            '<numFmts count="1"><numFmt numFmtId="164" formatCode="00000"/></numFmts>'
            '<fonts count="1"><font><sz val="11"/><name val="Calibri"/></font></fonts>'
            '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>'
            '<borders count="2"><border><left/><right/><top/><bottom/><diagonal/></border>'
            '<border><left style="thin"><color rgb="FF112233"/></left><right/><top/><bottom/><diagonal/></border></borders>'
            '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
            '<cellXfs count="4"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
            '<xf numFmtId="0" fontId="0" fillId="0" borderId="1" applyBorder="1" xfId="0"/>'
            '<xf numFmtId="14" fontId="0" fillId="0" borderId="0" applyNumberFormat="1" xfId="0"/>'
            '<xf numFmtId="164" fontId="0" fillId="0" borderId="0" applyNumberFormat="1" xfId="0"/></cellXfs>',
        ),
    }


def xlsx(parts=None):
    output = BytesIO()
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for filename, data in (parts or sample_parts()).items():
            archive.writestr(filename, data)
    return output.getvalue()


def encrypted_zip(data):
    """実際には暗号化しない合成のZIPヘッダーフラグで、入口の拒否を調べる。"""
    changed = bytearray(data)
    for signature, flags in ((b"PK\x03\x04", 6), (b"PK\x01\x02", 8)):
        offset = 0
        while (position := changed.find(signature, offset)) >= 0:
            changed[position + flags] |= 1
            offset = position + 4
    return bytes(changed)


def test_tabular_import_contract(client, monkeypatch, tmp_path, expected_error):
    """取込正本のファイル型・安全上限・値変換同意と旧添付の不変性を独立に照合する。"""
    import base64
    import hashlib
    import socket
    import warnings
    from copy import deepcopy

    from packages.backend.src.spreadsheet import Workbook
    from packages.model.src import spreadsheet_import as intake
    from tests.test_http_contracts import db_snapshot
    from tests.test_native_spreadsheets import create, login

    def cell(sheet, row, column):
        return next(c for c in sheet["cells"] if c["row"] == f"r{row}" and c["column"] == f"c{column}")

    def digest(raw):
        return hashlib.sha256(raw).hexdigest()

    def no_network(*_args, **_kwargs):
        raise AssertionError("表ファイルのプレビューは外部接続を行わない")

    csv_text = (
        'ID,備考,金額,日付,確認\r\n0012,"あ,い\n次",12,2024-02-29,true\r\n0007,末尾,=2+3,2024-12-31,false\r\n'
    )
    types = ["text", "text", "number", "date", "boolean"]
    with monkeypatch.context() as isolated:
        isolated.setattr(socket, "socket", no_network)
        good = []
        for codec in ("utf-8-sig", "cp932"):
            raw = csv_text.encode(codec)
            before = digest(raw)
            preview = intake.csv_preview(raw, codec, ",", True, types)
            assert digest(raw) == before
            assert preview["blocked"] is False
            assert not any(c.get("formula") for c in preview["sheet"]["cells"])
            assert any("C3" in why for why in preview["issues"])
            with expected_error(ValueError, match="同意|中止"):
                intake.accepted(preview, False)
            imported = intake.accepted(preview, True)
            assert cell(imported, 2, 1)["input"] == {"kind": "text", "value": "0012"}
            assert cell(imported, 2, 2)["input"] == {"kind": "text", "value": "あ,い\n次"}
            assert cell(imported, 2, 3)["input"] == {"kind": "number", "value": 12}
            assert cell(imported, 2, 4)["input"] == {"kind": "date", "value": "2024-02-29"}
            assert cell(imported, 2, 5)["input"] == {"kind": "boolean", "value": True}
            assert cell(imported, 3, 3)["input"] == {"kind": "text", "value": "=2+3"}
            good.append(imported)
        assert good[0] == good[1]
        for delimiter in ("\t", ";"):
            raw = f'0012{delimiter}"あ{delimiter}い"\n'.encode()
            imported = intake.accepted(intake.csv_preview(raw, "utf-8-sig", delimiter, False, ["text"] * 2), False)
            assert cell(imported, 1, 1)["input"]["value"] == "0012"
            assert cell(imported, 1, 2)["input"]["value"] == f"あ{delimiter}い"
            assert "data_tables" not in imported

        # 上限は公開した整数を独立期待値として固定する。最大寸法と1超過を別々に計測する。
        intake.check_raw(b"x" * 5_000_000)
        with expected_error(ValueError, match="5,000,000"):
            intake.check_raw(b"x" * 5_000_001)
        for raw in (
            b"",
            b"\x00",
            b"\xff",
            b'"unclosed',
            b"a,b\nc",
            b"x\n" * 1001,
            b"," * 100,
            b",,,,\n" * 1001,
            b"," * 99 + b"\n" + (b"," * 99 + b"\n") * 50,
        ):
            with expected_error(ValueError):
                intake.csv_rows(raw, "utf-8-sig", ",")
        assert len(intake.csv_rows(b",,,,\n" * 1000, "utf-8-sig", ",")) == 1000
        assert len(intake.csv_rows(b"," * 99 + b"\n", "utf-8-sig", ",")[0]) == 100
        assert len(intake.csv_rows(b"x\n" * 1000, "utf-8-sig", ",")) == 1000
        with expected_error(ValueError):
            intake.csv_rows(b"x", "latin-1", ",")
        with expected_error(ValueError):
            intake.csv_rows(b"x", "utf-8-sig", "|")
        with expected_error(ValueError):
            intake.csv_preview(b"a,b", "utf-8-sig", ",", False, ["text"])
        with expected_error(ValueError):
            intake.csv_preview(b"a", "utf-8-sig", ",", False, ["unknown"])
        text = "表" * 8000
        maximum = intake.csv_preview(text.encode(), "utf-8-sig", ",", False, ["text"])
        assert cell(maximum["sheet"], 1, 1)["input"]["value"] == text
        with expected_error(ValueError, match="8,000"):
            intake.csv_preview((text + "表").encode(), "utf-8-sig", ",", False, ["text"])

        # 単一インポートの最大正規化サイズを実モデルから独立に構成し、境界の前後を確認する。
        import json

        d = "a" * 32
        identifier = d + "/" + "b" * 32

        def canonical_size(sheet):
            model = Workbook.model_validate(
                {
                    "format_version": 1,
                    "document": d,
                    "tables": [{"id": identifier, "name": "表" * 200, "sheets": [sheet]}],
                    "placements": [{"section": 1, "table": identifier}],
                }
            ).model_dump()
            return len(json.dumps(model, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))

        values = ["x"] * 65
        baseline = intake.csv_preview(",".join(values).encode(), "utf-8-sig", ",", False, ["text"] * 65)
        remaining = 500000 - canonical_size(baseline["sheet"])
        for index in range(len(values)):
            added = min(7999, remaining)
            values[index] += "x" * added
            remaining -= added
        assert remaining == 0
        at_limit = intake.csv_preview(",".join(values).encode(), "utf-8-sig", ",", False, ["text"] * 65)
        assert canonical_size(intake.accepted(at_limit, False)) == 500000
        index = next(i for i, value in enumerate(values) if len(value) < 8000)
        values[index] += "x"
        over_limit = intake.csv_preview(",".join(values).encode(), "utf-8-sig", ",", False, ["text"] * 65)
        with expected_error(ValueError, match="500 KB"):
            canonical_size(over_limit["sheet"])
        assert over_limit["blocked"] and any("500 KB" in why for why in over_limit["issues"])
        with expected_error(ValueError):
            intake.accepted(over_limit, True)

        # 既存表と追加表が個別に収まっても、保存既定値を含む全ブックで拒否する。
        def combined(n, document):
            imported = intake.accepted(
                intake.csv_preview(",".join(["x" * n] * 35).encode(), "utf-8-sig", ",", False, ["text"] * 35),
                False,
            )
            ids = [document + "/one", document + "/two"]
            return {
                "format_version": 1,
                "document": document,
                "tables": [
                    {"id": key, "name": name, "sheets": [deepcopy(imported)]}
                    for key, name in zip(ids, ("一", "二"), strict=True)
                ],
                "placements": [{"section": 1, "table": key} for key in ids],
            }

        fits = combined(6950, d)
        exceeds = combined(7000, d)
        copy_before = deepcopy(exceeds)
        assert (
            intake.normalized_book_bytes(fits)
            == len(Workbook.model_validate(fits).model_dump_json().encode())
            == 497236
        )
        assert len(json.dumps(exceeds, ensure_ascii=False, separators=(",", ":")).encode()) == 495780
        assert intake.normalized_book_bytes(exceeds) == 500736
        with expected_error(ValueError, match="500 KB"):
            Workbook.model_validate(exceeds)
        assert exceeds == copy_before

        # 型が不明な値・先頭ゼロ・不正日付を0/偽へ変換しない。列型の確認を要求する。
        cases = (
            ("number", "0012"),
            ("number", "1000000000000001"),
            ("number", "@SUM(A1)"),
            ("date", "2023-02-29"),
            ("time", "24:00"),
            ("boolean", "yes"),
        )
        for kind, value in cases:
            preview = intake.csv_preview(value.encode(), "utf-8-sig", ",", False, [kind])
            assert preview["issues"] and not preview["blocked"]
            with expected_error(ValueError):
                intake.accepted(preview, False)
            assert cell(intake.accepted(preview, True), 1, 1)["input"] == {"kind": "text", "value": value}
        negative = intake.accepted(
            intake.csv_preview(b"-1000000000000000", "utf-8-sig", ",", False, ["number"]), False
        )
        assert cell(negative, 1, 1)["input"] == {"kind": "number", "value": -(10**15)}

        # 正常なOOXMLを独立に生成し、表示書式・合同セル・値・式をそれぞれ固定値で比較する。
        original = xlsx()
        original_hash = digest(original)
        excel = intake.Xlsx(original)
        assert tuple(excel.sheets) == ("原表", "別表")
        assert excel.suggested("原表") == "A1:E5"
        imported = excel.preview("原表", "A1:E5")
        assert imported["blocked"] is False
        assert any("原表!C3" in issue and "表示形式" in issue for issue in imported["issues"])
        with expected_error(ValueError):
            intake.accepted(imported, False)
        sheet = intake.accepted(imported, True)
        assert cell(sheet, 2, 1)["input"] == {"kind": "text", "value": "0012"}
        assert cell(sheet, 2, 2)["style"]["borders"]["left"] == {"line": "solid", "width": 1, "color": "#112233"}
        assert cell(sheet, 2, 3)["input"] == {"kind": "date", "value": "2024-02-29"}
        assert cell(sheet, 2, 4)["input"] == {"kind": "boolean", "value": True}
        assert cell(sheet, 3, 4)["input"] == {"kind": "boolean", "value": False}
        assert cell(sheet, 4, 2)["formula"] == "=SUM(B2:B3)"
        assert cell(sheet, 4, 2)["result"] == {"kind": "number", "value": 12 + 30}
        assert sheet["columns"][1]["size"] == 162
        assert sheet["merges"] == [
            {"first_row": "r5", "last_row": "r5", "first_column": "c1", "last_column": "c2"}
        ]
        assert digest(original) == original_hash
        secondary = intake.accepted(excel.preview("別表", "A1"), False)
        assert cell(secondary, 1, 1)["input"]["value"] == "別シートのみ9983"
        clipped = intake.accepted(excel.preview("原表", "B2:B4"), False)
        assert cell(clipped, 3, 1)["formula"] == "=SUM(A1:A2)"
        assert cell(clipped, 3, 1)["result"]["value"] == 42
        clipped = excel.preview("原表", "B4")
        assert clipped["issues"] and not clipped["blocked"]
        assert cell(intake.accepted(clipped, True), 1, 1)["input"]["value"] == 42
        assert not cell(intake.accepted(clipped, True), 1, 1).get("formula")

        # 位置のある未対応オブジェクトを黙って消さず、どこが値だけになるか明示する。
        parts = sample_parts()
        parts["xl/worksheets/sheet1.xml"] = (
            parts["xl/worksheets/sheet1.xml"]
            .replace(f'xmlns="{MAIN}"', f'xmlns="{MAIN}" xmlns:r="{OFFICE_REL}"', 1)
            .replace(
                "</worksheet>",
                '<drawing r:id="draw1"/><pivotTableParts count="1">'
                '<pivotTablePart r:id="pivot1"/></pivotTableParts></worksheet>',
            )
        )
        parts["xl/worksheets/_rels/sheet1.xml.rels"] = xml(
            "Relationships",
            f'<Relationship Id="draw1" Type="{OFFICE_REL}/drawing" Target="../drawings/drawing1.xml"/>'
            f'<Relationship Id="pivot1" Type="{OFFICE_REL}/pivotTable" Target="../pivotTables/pivotTable1.xml"/>',
            PACKAGE_REL,
        )
        parts["xl/drawings/drawing1.xml"] = xml(
            "wsDr",
            "<oneCellAnchor><from><col>4</col><row>2</row></from></oneCellAnchor>",
            "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        )
        parts["xl/pivotTables/pivotTable1.xml"] = xml(
            "pivotTableDefinition",
            '<location ref="A10:C15" firstHeaderRow="1" firstDataRow="1" firstDataCol="1"/>',
        )
        parts["[Content_Types].xml"] = parts["[Content_Types].xml"].replace(
            "</Types>",
            '<Override PartName="/xl/drawings/drawing1.xml" ContentType="application/vnd.openxmlformats-officedocument.drawing+xml"/>'
            '<Override PartName="/xl/pivotTables/pivotTable1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.pivotTable+xml"/></Types>',
        )
        proposal = intake.Xlsx(xlsx(parts)).preview("原表", "A1:E5")
        assert any("E3" in issue and "グラフ" in issue for issue in proposal["issues"])
        assert any("A10:C15" in issue and "ピボット" in issue for issue in proposal["issues"])
        with expected_error(ValueError):
            intake.accepted(proposal, False)
        output = intake.accepted(proposal, True)
        assert not output.get("pivot_views") and not output.get("charts")
        assert cell(output, 4, 2)["result"]["value"] == 42

        # 不支持の式に有効キャッシュがない限り、確認の同意でも確定させない。
        for cached in ("<v>77</v>", "", "<v>#REF!</v>"):
            parts = sample_parts()
            f = "<f>UNKNOWN(B2)</f>" + cached
            tag = '<c r="B4" t="e">' if "#REF!" in cached else '<c r="B4">'
            parts["xl/worksheets/sheet1.xml"] = parts["xl/worksheets/sheet1.xml"].replace(
                '<c r="B4"><f>SUM(B2:B3)</f><v>42</v>', tag + f
            )
            proposal = intake.Xlsx(xlsx(parts)).preview("原表", "A1:E5")
            assert any("B4" in issue for issue in proposal["issues"])
            if cached == "<v>77</v>":
                assert not proposal["blocked"]
                with expected_error(ValueError):
                    intake.accepted(proposal, False)
                output = intake.accepted(proposal, True)
                assert cell(output, 4, 2)["input"] == {"kind": "number", "value": 77}
                assert not cell(output, 4, 2).get("formula")
            else:
                assert proposal["blocked"]
                with expected_error(ValueError, match="不明|中止"):
                    intake.accepted(proposal, True)

        # キャッシュが異なる対応式は再計算し、未対応式を既知値化した後も依存式を再計算する。
        parts = sample_parts()
        parts["xl/worksheets/sheet1.xml"] = parts["xl/worksheets/sheet1.xml"].replace(
            "<f>SUM(B2:B3)</f><v>42</v>", "<f>SUM(B2:B3)</f><v>999</v>"
        )
        proposal = intake.Xlsx(xlsx(parts)).preview("原表", "A1:E5")
        assert cell(intake.accepted(proposal, True), 4, 2)["result"]["value"] == 42
        assert any("B4" in why for why in proposal["issues"])
        parts["xl/worksheets/sheet1.xml"] = parts["xl/worksheets/sheet1.xml"].replace(
            '<c r="B4"><f>SUM(B2:B3)</f><v>999</v></c>',
            '<c r="B4"><f>UNKNOWN(B2)</f><v>77</v></c><c r="E4"><f>B4*2</f><v>154</v></c>',
        )
        proposal = intake.Xlsx(xlsx(parts)).preview("原表", "A1:E5")
        assert not proposal["blocked"]
        accepted = intake.accepted(proposal, True)
        assert cell(accepted, 4, 2)["input"] == {"kind": "number", "value": 77}
        assert cell(accepted, 4, 5)["formula"] == "=B4*2"
        assert cell(accepted, 4, 5)["result"] == {"kind": "number", "value": 154}

        # 日付書式のExcel架空日・過大な日数を0にしない。隠れた時刻も失わない。
        for serial, expected in (
            ("60", {"kind": "number", "value": 60}),
            ("45351.5", {"kind": "datetime", "value": "2024-02-29T12:00:00"}),
            ("1000000000000000", {"kind": "number", "value": 10**15}),
        ):
            parts = sample_parts()
            parts["xl/worksheets/sheet1.xml"] = parts["xl/worksheets/sheet1.xml"].replace(
                "<v>45351</v>", f"<v>{serial}</v>"
            )
            proposal = intake.Xlsx(xlsx(parts)).preview("原表", "A1:E5")
            assert any("C2" in issue for issue in proposal["issues"])
            with expected_error(ValueError):
                intake.accepted(proposal, False)
            assert cell(intake.accepted(proposal, True), 2, 3)["input"] == expected

        # リッチ文字列のふりがなを実セル値に混ぜず、保存精度の損失を明示する。
        parts = sample_parts()
        parts["xl/sharedStrings.xml"] = parts["xl/sharedStrings.xml"].replace(
            "<si><t>0012</t></si>",
            '<si><r><rPr><b/></rPr><t>00</t></r><r><t>12</t></r><rPh sb="0" eb="4"><t>非表示ふりがな</t></rPh></si>',
        )
        parts["xl/worksheets/sheet1.xml"] = parts["xl/worksheets/sheet1.xml"].replace(
            "<v>45351</v>", "<v>45351.500005</v>"
        )
        proposal = intake.Xlsx(xlsx(parts)).preview("原表", "A1:E5")
        assert any("A2" in why and "ふりがな" in why for why in proposal["issues"])
        assert any("C2" in why and "秒未満" in why for why in proposal["issues"])
        with expected_error(ValueError):
            intake.accepted(proposal, False)
        output = intake.accepted(proposal, True)
        assert cell(output, 2, 1)["input"] == {"kind": "text", "value": "0012"}
        assert cell(output, 2, 3)["input"] == {"kind": "datetime", "value": "2024-02-29T12:00:00"}

        # XMLとZIPの危険な入口はプレビュー確定前に止める。外部リンクは取得せず明示する。
        for name, content in (
            ("../escape.xml", "<x/>"),
            ("/absolute.xml", "<x/>"),
            ("bad\\path.xml", "<x/>"),
            ("xl/vbaProject.bin", b"synthetic-macro"),
            ("ignored.xml", b"x" * 12_000_001),
            ("ratio.xml", b"x" * 100_000),
        ):
            parts = sample_parts()
            parts[name] = content
            with expected_error(ValueError):
                intake.Xlsx(xlsx(parts))
        for raw in (b"not a zip", original[:-8], encrypted_zip(original)):
            with expected_error(ValueError):
                intake.Xlsx(raw)
        # ZIPの未使用部品もCRC破損を拒む。構成を読み込まないことと完全性は別。
        parts = sample_parts()
        parts["unused.xml"] = "<x/>"
        corrupted = bytearray(xlsx(parts))
        central = corrupted.rfind(b"PK\x01\x02")
        assert central >= 0
        corrupted[central + 16] ^= 1
        with expected_error(ValueError):
            intake.Xlsx(bytes(corrupted))
        # OOXMLの主要manifestとworkbook relationshipがないZIPは表計算形式と認めない。
        for missing in ("[Content_Types].xml", "_rels/.rels", "xl/workbook.xml", "xl/_rels/workbook.xml.rels"):
            parts = sample_parts()
            parts.pop(missing)
            with expected_error(ValueError):
                intake.Xlsx(xlsx(parts))

        # 同じ関係IDを上書き・外部シートへ解決・別XML形式を通常シートとみなす処理を拒否する。
        for relation in (
            f'<Relationship Id="rId1" Type="{OFFICE_REL}/worksheet" Target="worksheets/sheet2.xml"/>',
            f'<Relationship Type="{OFFICE_REL}/worksheet" Target="worksheets/sheet2.xml"/>',
        ):
            parts = sample_parts()
            parts["xl/_rels/workbook.xml.rels"] = parts["xl/_rels/workbook.xml.rels"].replace(
                "</Relationships>", relation + "</Relationships>"
            )
            with expected_error(ValueError):
                intake.Xlsx(xlsx(parts))
        parts = sample_parts()
        parts["xl/_rels/workbook.xml.rels"] = parts["xl/_rels/workbook.xml.rels"].replace(
            'Target="worksheets/sheet1.xml"', 'TargetMode="External" Target="https://example.invalid/sheet.xml"'
        )
        with expected_error(ValueError, match="シート"):
            intake.Xlsx(xlsx(parts))
        parts = sample_parts()
        parts["xl/worksheets/sheet1.xml"] = xml("workbook", "")
        with expected_error(ValueError, match="ワークシート"):
            intake.Xlsx(xlsx(parts)).preview("原表", "A1")

        parts = sample_parts()
        parts["xl/workbook.xml"] = parts["xl/workbook.xml"].replace(
            "<workbook ", '<!DOCTYPE workbook [<!ENTITY e "blocked">]><workbook '
        )
        with expected_error(ValueError, match="実体|定義"):
            intake.Xlsx(xlsx(parts))
        parts["xl/workbook.xml"] = sample_parts()["xl/workbook.xml"].encode("utf-16")
        with expected_error(ValueError, match="文字コード"):
            intake.Xlsx(xlsx(parts))
        duplicate = BytesIO()
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            with ZipFile(duplicate, "w", compression=ZIP_DEFLATED) as archive:
                for name, content in sample_parts().items():
                    archive.writestr(name, content)
                archive.writestr("xl/workbook.xml", sample_parts()["xl/workbook.xml"])
        with expected_error(ValueError, match="構成"):
            intake.Xlsx(duplicate.getvalue())
        parts = sample_parts()
        parts.update({f"unused/{i}.xml": "<x/>" for i in range(512 - len(parts))})
        assert len(parts) == 512 and len(intake.Xlsx(xlsx(parts)).sheets) == 2
        parts["one-more.xml"] = "<x/>"
        with expected_error(ValueError, match="構成"):
            intake.Xlsx(xlsx(parts))
        parts = sample_parts()
        parts["xl/externalLinks/externalLink1.xml"] = "<x/>"
        external = intake.Xlsx(xlsx(parts)).preview("原表", "A1:E5")
        assert any("外部リンク" in issue for issue in external["issues"])
        with expected_error(ValueError):
            intake.accepted(external, False)
        assert cell(intake.accepted(external, True), 4, 2)["result"]["value"] == 42
        for invalid_range in ("A0", "B2:A1", "A1:A1001", "A1:CW1", "A1:CV51", "XFE1", "A1048577"):
            with expected_error(ValueError):
                excel.preview("原表", invalid_range)
        assert len(excel.preview("原表", "A1:E1000")["sheet"]["rows"]) == 1000
        assert len(excel.preview("原表", "A1:CV50")["sheet"]["columns"]) == 100

    # 実際の取込結果を同一文書の本人下書きと新版へ送信し、元xlsx添付の原本を維持する。
    for name in ("BODY_BUCKET", "QUEUE_URL", "ENCODER", "DSQL_HOST"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    login("owner")
    doc = create(client, approval=False)
    url = "/api/documents/" + doc["id"]
    attachments = [{"name": "original.xlsx", "data": base64.b64encode(original).decode()}]
    initial = {
        "title": "原本",
        "expected": doc["sequence"],
        "sections": [{"heading": "明細", "text": "旧版"}],
        "attachments": attachments,
    }
    response = client.post(url + "/revisions", json=initial)
    assert response.status_code == 201
    doc = response.json()
    old_version = doc["published"]
    old_bytes = (tmp_path / "objects" / old_version).read_bytes()
    response = client.get(url + "/attachments/original.xlsx")
    assert response.status_code == 200 and response.content == original
    marker = "<!--表計算:" + doc["id"] + "/imported-->"
    draft = {
        "title": "取込",
        "expected": doc["sequence"],
        "generation": 0,
        "text": "## 明細\n旧版",
        "attachments": attachments,
    }
    response = client.put(url + "/personal-draft", json=draft)
    assert response.status_code == 200
    before_rows = db_snapshot()
    before_objects = {p.name: digest(p.read_bytes()) for p in (tmp_path / "objects").glob("*") if p.is_file()}
    # 破損ファイルのプレビューは保存前に失敗し、既存作業・添付・旧版を維持する。
    with expected_error(ValueError):
        intake.Xlsx(b"broken")
    assert db_snapshot() == before_rows
    assert {
        p.name: digest(p.read_bytes()) for p in (tmp_path / "objects").glob("*") if p.is_file()
    } == before_objects
    table_id = doc["id"] + "/imported"
    workbook = {
        "format_version": 1,
        "document": doc["id"],
        "tables": [{"id": table_id, "name": "取込", "sheets": [deepcopy(sheet)]}],
        "placements": [{"table": table_id, "section": 1}],
    }
    normalized = Workbook.model_validate(workbook).model_dump()
    draft.pop("attachments")
    draft.update(text="## 明細\n" + marker, generation=1, spreadsheet=workbook)
    response = client.put(url + "/personal-draft", json=draft)
    assert response.status_code == 200
    response = client.get(url + "/personal-draft")
    assert response.status_code == 200 and response.json()["draft"]["spreadsheet"] == normalized
    assert response.json()["draft"]["attachments"] == attachments
    assert client.get(url).json()["id"] == old_version
    assert (tmp_path / "objects" / old_version).read_bytes() == old_bytes
    published = {
        "title": "取込",
        "expected": doc["sequence"],
        "sections": [{"heading": "明細", "text": marker}],
        "spreadsheet": workbook,
        "attachments": attachments,
    }
    response = client.post(url + "/revisions", json=published)
    assert response.status_code == 201
    record = response.json()
    # 画面の全ブック計測を直接送信で回避しても、API側が既存版への書込みを拒否する。
    exceeds = combined(7000, doc["id"])
    marks = "\n".join("<!--表計算:" + t["id"] + "-->" for t in exceeds["tables"])
    before_rows = db_snapshot()
    before_objects = {p.name: digest(p.read_bytes()) for p in (tmp_path / "objects").glob("*") if p.is_file()}
    rejected = client.post(
        url + "/revisions",
        json={
            "title": "過大",
            "expected": record["sequence"],
            "sections": [{"heading": "明細", "text": marks}],
            "spreadsheet": exceeds,
        },
    )
    assert rejected.status_code == 422 and "500 KB" in rejected.text
    assert db_snapshot() == before_rows
    assert {
        p.name: digest(p.read_bytes()) for p in (tmp_path / "objects").glob("*") if p.is_file()
    } == before_objects
    login("reader")
    response = client.get(url)
    assert response.status_code == 200 and response.json()["spreadsheet"] == normalized
    response = client.get(url + "/attachments/original.xlsx")
    assert response.status_code == 200 and digest(response.content) == original_hash
    assert (tmp_path / "objects" / old_version).read_bytes() == old_bytes


def test_tabular_import_declared_parts_and_preservation(
    client, monkeypatch, tmp_path, expected_error, record_property
):
    """Excelの宣言された値と書式部品だけを取り込み、部品不整合と不正保存で下書き・原本・公開版を変えない。"""
    import base64
    import hashlib
    import json
    from copy import deepcopy

    from packages.backend.src.spreadsheet import Workbook
    from packages.model.src import spreadsheet_import as intake
    from tests.test_http_contracts import db_snapshot
    from tests.test_native_spreadsheets import create, login

    parts = sample_parts()
    parts["xl/data/values.xml"] = parts["xl/sharedStrings.xml"].replace("0012", "0007")
    parts["xl/data/formats.xml"] = parts["xl/styles.xml"].replace("FF112233", "FF7799AA")
    relation = "xl/_rels/workbook.xml.rels"
    parts[relation] = parts[relation].replace('Target="sharedStrings.xml"', 'Target="data/values.xml"')
    parts[relation] = parts[relation].replace('Target="styles.xml"', 'Target="/xl/data/formats.xml"')
    content = "[Content_Types].xml"
    for path, kind in (("values", "sharedStrings"), ("formats", "styles")):
        parts[content] = parts[content].replace(
            "</Types>",
            f'<Override PartName="/xl/data/{path}.xml" '
            f'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.{kind}+xml"/></Types>',
        )
    original = xlsx(parts)

    def digest(data):
        return hashlib.sha256(data).hexdigest()

    original_hash = digest(original)
    receipt = {"original": original_hash, "cases": []}

    def value(sheet, row, column):
        return next(c for c in sheet["cells"] if c["row"] == f"r{row}" and c["column"] == f"c{column}")

    # 既定名の未参照部品の値でなく、相対・絶対の関係参照を実際のXMLで解決する。
    preview = intake.Xlsx(original).preview("原表", "A1:E5")
    assert not preview["blocked"]
    with expected_error(ValueError, match="同意|中止"):
        intake.accepted(preview, False)
    sheet = intake.accepted(preview, True)
    assert value(sheet, 2, 1)["input"] == {"kind": "text", "value": "0007"}
    assert value(sheet, 2, 2)["style"]["borders"]["left"] == {"line": "solid", "width": 1, "color": "#7799aa"}
    assert value(sheet, 4, 2)["result"] == {"kind": "number", "value": 42}
    assert digest(original) == original_hash

    for name in ("BODY_BUCKET", "QUEUE_URL", "ENCODER", "DSQL_HOST"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    login("owner")
    doc = create(client, approval=False)
    url = "/api/documents/" + doc["id"]
    attachments = [{"name": "original.xlsx", "data": base64.b64encode(original).decode()}]
    old = client.post(
        url + "/revisions",
        json={
            "title": "旧版",
            "expected": doc["sequence"],
            "sections": [{"heading": "明細", "text": "旧本文"}],
            "attachments": attachments,
        },
    )
    assert old.status_code == 201
    doc = old.json()
    old_version = doc["published"]
    draft = {
        "title": "原本",
        "expected": doc["sequence"],
        "generation": 0,
        "text": "## 明細\n旧本文",
        "attachments": attachments,
    }
    assert client.put(url + "/personal-draft", json=draft).status_code == 200

    def state():
        return db_snapshot(), {
            p.name: digest(p.read_bytes()) for p in (tmp_path / "objects").glob("*") if p.is_file()
        }

    before = state()
    for case, replacement in (
        ("missing", 'Target="data/missing.xml"'),
        ("external", 'TargetMode="External" Target="data/values.xml"'),
        ("out-of-root", 'Target="../values.xml"'),
        ("fragment", 'Target="data/values.xml#fragment"'),
        ("escaped", 'Target="data/%76alues.xml"'),
    ):
        payload = dict(parts)
        payload[relation] = payload[relation].replace('Target="data/values.xml"', replacement)
        invalid = xlsx(payload)
        before_hash = digest(invalid)
        with expected_error(ValueError, match="部品参照"):
            intake.Xlsx(invalid)
        assert digest(invalid) == before_hash and state() == before
        receipt["cases"].append([case, before_hash, "refused"])
    for case, payload in (
        (
            "duplicate-relation",
            {
                relation: parts[relation].replace(
                    "</Relationships>",
                    f'<Relationship Id="rId5" Type="{OFFICE_REL}/sharedStrings" '
                    'Target="sharedStrings.xml"/></Relationships>',
                )
            },
        ),
        (
            "wrong-type",
            {
                content: parts[content].replace(
                    '"/xl/data/values.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"',
                    '"/xl/data/values.xml" ContentType="application/xml"',
                )
            },
        ),
        ("wrong-root", {"xl/data/formats.xml": xml("workbook", "")}),
        (
            "duplicate-type",
            {
                content: parts[content].replace(
                    "</Types>",
                    '<Override PartName="/xl/data/values.xml" '
                    'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/></Types>',
                )
            },
        ),
    ):
        invalid = xlsx({**parts, **payload})
        with expected_error(ValueError, match="部品"):
            intake.Xlsx(invalid)
        assert state() == before
        receipt["cases"].append([case, digest(invalid), "refused"])
    # 形式の入替えも確定させない。
    for raw in ("ID,金額\n001,42".encode(), original):
        with expected_error(ValueError):
            if raw == original:
                intake.csv_rows(raw, "utf-8-sig", ",")
            else:
                intake.Xlsx(raw)
        assert state() == before
    table_id = doc["id"] + "/imported"
    marker = "<!--表計算:" + table_id + "-->"
    workbook = {
        "format_version": 1,
        "document": doc["id"],
        "tables": [{"id": table_id, "name": "新規取込", "sheets": [deepcopy(sheet)]}],
        "placements": [{"table": table_id, "section": 1}],
    }
    normalized = Workbook.model_validate(workbook).model_dump()
    draft = {**draft, "generation": 1, "text": "## 明細\n" + marker, "spreadsheet": workbook}
    # プレビューを迂回した不正型・誤った計算結果はAPIでも実際に拒否する。
    for case, key, field in (
        ("type", "input", {"kind": "number", "value": "0007"}),
        ("formula-result", "result", {"kind": "number", "value": 0}),
    ):
        damaged = deepcopy(workbook)
        cell = (
            value(damaged["tables"][0]["sheets"][0], 2, 1)
            if key == "input"
            else value(damaged["tables"][0]["sheets"][0], 4, 2)
        )
        cell[key] = field
        rejected_draft = client.put(url + "/personal-draft", json={**draft, "spreadsheet": damaged})
        rejected_revision = client.post(
            url + "/revisions",
            json={
                "title": "不正",
                "expected": doc["sequence"],
                "sections": [{"heading": "明細", "text": marker}],
                "spreadsheet": damaged,
                "attachments": attachments,
            },
        )
        assert rejected_draft.status_code == rejected_revision.status_code == 422
        assert state() == before
        receipt["cases"].append([case, 422, 422])
    saved = client.put(url + "/personal-draft", json=draft)
    assert saved.status_code == 200
    saved = client.get(url + "/personal-draft")
    assert saved.status_code == 200 and saved.json()["draft"]["spreadsheet"] == normalized
    assert saved.json()["draft"]["attachments"] == attachments
    assert client.get(url).json()["id"] == old_version
    new = client.post(
        url + "/revisions",
        json={
            "title": "新規取込",
            "expected": doc["sequence"],
            "sections": [{"heading": "明細", "text": marker}],
            "spreadsheet": workbook,
            "attachments": attachments,
        },
    )
    assert new.status_code == 201
    login("reader")
    actual = client.get(url)
    assert actual.status_code == 200 and actual.json()["spreadsheet"] == normalized
    assert actual.json()["id"] != old_version
    attachment = client.get(url + "/attachments/original.xlsx")
    assert attachment.status_code == 200 and attachment.content == original
    assert state()[1][old_version] == before[1][old_version]
    receipt["published"] = [old_version, actual.json()["id"]]
    receipt["attachment"] = digest(attachment.content)
    receipt["readback"] = [value(sheet, 2, 1)["input"], value(sheet, 2, 2)["style"], value(sheet, 4, 2)["result"]]
    record_property("import_declared274", json.dumps(receipt, ensure_ascii=False, sort_keys=True))
