"""合成宛先の列・行・版と出力先頭ページから末尾までを照合する。"""

from base64 import b64decode, b64encode
from io import BytesIO

from docx import Document
from openpyxl import Workbook
from pypdf import PdfReader

from packages.backend.src.wiki import Wiki
from packages.model.src import office_merge as merge
from packages.model.src import office_recipients as rows
from packages.model.src import office_references as refs
from packages.model.src import office_template
from packages.model.src.office_create import blank, child, document, word_text, workbook
from packages.model.src.office_package import LIMITS
from packages.model.src.office_workspace import opened
from tests.office_fixtures import Client, edit, export, files, roundtrip
from tests.office_forms import ADDRESS, RECIPIENTS, SELECTED, letters, mail_rows

VISIBLE = ["田中秋 先生", "佐藤冬 様", "佐藤春 様"]
CSV = dict(name="宛先.csv", data=b64encode(RECIPIENTS.encode("utf-8-sig")).decode())


def request(flow, options, source=None, *, confirmed=False, code=200, mapping=merge.EXAMPLE):
    change = dict(kind="mailMerge", target="*", value=mapping, options=options)
    result = flow.run("analyze", code=code, change=change, source=source, consent=confirmed)
    if code != 200:
        assert "analysis" not in result and "file" not in str(result)
        return result["detail"]
    return result["analysis"]


def address_table(key):
    table = key + "/customers"
    data = mail_rows()
    sheet = dict(
        id="contacts",
        name="出席者",
        rows=[{"id": "r" + str(i)} for i in range(len(data))],
        columns=[{"id": "c" + str(c)} for c in range(len(data[0]))],
        cells=[
            dict(row=f"r{i}", column=f"c{c}", input=dict(kind="text", value=v))
            for i, row in enumerate(data)
            for c, v in enumerate(row)
            if v
        ],
    )
    sheet["columns"][-1]["hidden"] = True
    return dict(
        document=key,
        format_version=1,
        tables=[dict(id=table, name="宛先一覧", sheets=[sheet])],
        placements=[dict(section=1, table=table)],
    )


def native_source(flow):
    doc = flow.post("/api/documents", flow.settings, 201)
    key = doc["id"]
    payload = dict(
        expected=doc["sequence"],
        title="宛先の公開版",
        sections=[dict(heading="住所録", text="")],
        spreadsheet=address_table(key),
    )
    return flow.post("/api/documents/" + key + "/revisions", payload, 201)


def test_office_482_1_recipients(client, monkeypatch, expected_error):
    """文継の表とExcelの公開版、手元のExcel・CSVから見える列を対応付け、抽出・整列・重複・空欄と郵便番号の先頭ゼロ、日付・金額の表示を確認できる。"""
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    monkeypatch.delenv("FUMITSUGI_SOURCE_SHA", raising=False)
    flow = Client(client)
    doc, batch = letters()
    flow.load(doc.pkg.raw, "docx")
    options = dict(type="csv", **SELECTED)
    check = request(flow, options | dict(columns="1"), CSV)
    assert check["headers"] == mail_rows()[0] and check["rows"] == 5
    assert check["fields"] == ["郵便", "住所", "宛名", "敬称", "参加日", "会場", "会費"]
    before = request(flow, options, CSV)
    assert before["pages"] == batch.preview["pages"]
    assert before["records"] == [4, 2, 1] and before["duplicates"] == [5] and before["blanks"] == ["2（敬称）"]
    assert all(text in before["source"] for text in [*VISIBLE, "012-3456", "2026年12月24日", "2,700円"])
    assert all(text not in str(before) for text in ["秘密", "住所除外", "除外氏名"])
    assert request(flow, options | dict(duplicates="keep"), CSV)["records"] == [4, 2, 1, 5]
    assert "重複" in request(flow, options | dict(duplicates="stop"), CSV, code=422)
    assert request(flow, dict(type="csv", records="1,4"), CSV)["records"] == [1, 4]
    shift_jis = CSV | dict(data=b64encode(RECIPIENTS.encode("cp932")).decode())
    assert request(flow, options | dict(encoding="cp932"), shift_jis)["pages"] == before["pages"]
    assert "文字コード" in request(flow, options, shift_jis, code=422)
    book = Workbook()
    sheet = book.active
    sheet.title = "出席者"
    for row in mail_rows():
        sheet.append(row)
    sheet["C2"] = 30012
    sheet.column_dimensions["I"].hidden = True
    sheet.row_dimensions[4].hidden = True
    source = dict(name="案内.xlsx", data=b64encode(export(book)).decode())
    settings = dict(type="xlsx", sheet="出席者", area="A1:I6", **SELECTED)
    assert "内線" not in request(flow, settings | dict(columns="1"), source)["headers"]
    actual = request(flow, settings, source)
    assert actual["records"] == [3, 2, 1] and actual["pages"] == before["pages"]
    sheet.row_dimensions[1].hidden = True
    with expected_error(ValueError, match="列見出し"):
        rows.excel_rows(opened(export(book), "xlsx"), settings)
    assert "指定" in request(flow, settings | dict(sheet=""), source, code=422)
    assert "形式" in request(flow, settings, CSV, code=422)
    native = native_source(flow)
    config = dict(
        type="native",
        document=native["id"],
        version=native["published"],
        area="A1:I6",
        sheet="出席者",
        table="宛先一覧",
        **SELECTED,
    )
    columns = request(flow, config | dict(columns="1"))
    assert columns["headers"] == mail_rows()[0][:-1]
    assert request(flow, config)["pages"] == before["pages"]
    assert "一意" in request(flow, config | dict(table="不明"), code=422)
    assert "同時" in request(flow, config, CSV, code=422)
    assert "変わり" in request(flow, config | dict(version="4" * 32), code=409)
    assert "配布用" in request(flow, config | dict(type="published"), code=422)
    book_flow = Client(client)
    book_flow.load(workbook({"出席者": mail_rows()}))
    published = book_flow.submit(book_flow.prepare("出席者", "A1:H6"))
    excel_settings = dict(
        type="published",
        document=published["id"],
        version=published["published"],
        area="A1:H6",
        sheet="公開範囲",
        **SELECTED,
    )
    result = request(flow, excel_settings)
    assert result["pages"] == before["pages"] and published["published"] in result["source"]
    assert "文継の表" in request(flow, excel_settings | dict(type="native"), code=422)
    assert "列" in request(flow, excel_settings | dict(area="A1:I6"), code=422, mapping="宛名=内線")
    assert "文書ID" in request(flow, excel_settings | dict(document="他"), code=422)
    for bad in [dict(records="1,1"), dict(records="6"), dict(sort="不明"), dict(where="選択", equals="不在")]:
        with expected_error(ValueError):
            rows.selection(rows.table(mail_rows())[1], bad)
    for malformed in [[["列"]], [["a", "a"], ["b", "c"]], [["a"], ["b", "c"]], [["a"], ["\n"]]]:
        with expected_error(ValueError):
            rows.table(malformed)
    for malformed in [b"", b"x" * 500001, b"a\n" * 502, b'"unterminated']:
        with expected_error(ValueError):
            rows.csv_rows(malformed, "utf-8-sig")


def test_office_482_2_fields(client, expected_error):
    """案内状・封筒・ラベルの配置、宛名・敬称・条件分岐を指定して、ひな形にはWordフィールドを残し、完成版から接続先・別の宛先・不要な列を除外できる。"""
    for kind, size in [("letter", [210, 297]), ("envelope", [235, 120]), ("label", [90, 55])]:
        template, batch = letters(kind)
        initial = template.pkg.raw
        assert all(f.kind == "MERGEFIELD" for f in refs.fields(template))
        assert len(refs.fields(template)) == (7 if kind == "letter" else 4)
        fmt, raw = batch.export(batch.preview["fingerprint"])
        assert fmt == "docx" and initial == template.pkg.raw
        native = Document(BytesIO(raw))
        section = native.sections[0]
        assert [round(section.page_width.mm), round(section.page_height.mm)] == size
        assert sum(bool(p.paragraph_format.page_break_before) for p in native.paragraphs) == 2
        result = opened(raw, "docx")
        assert result.page_count == 3 and result.fields == set()
        for index, expected in enumerate(VISIBLE, 1):
            texts = [result.lines[i] for i, n in enumerate(result.pages, 1) if n == index]
            assert texts[1] == expected
            assert all(name == expected or name not in str(texts) for name in VISIBLE)
        assert set(files(raw)) == set(files(blank("docx")))
        combined = b"".join(files(raw).values())
        assert all(
            k.encode() not in combined
            for k in ["MERGEFIELD", "mailMerge", "TargetMode", "秘密", "除外氏名", "住所除外"]
        )
    doc, batch = letters()
    assert "mailMerge" in roundtrip(client, doc)["commands"]
    assert [r[5] for r in batch.records] == ["会場　第1会議室", "会場　オンライン", "会場　第1会議室"]
    assert rows.formatted("", "敬称", ["御中"]) == "御中"
    assert rows.formatted("-1.25", "金額", []) == "-1.25円"
    assert rows.formatted("=SUM(A1:A2)", "文字", []) == "=SUM(A1:A2)"
    for value, fmt in [("abc", "郵便"), ("1,5", "金額"), ("2026-10-50", "日付")]:
        with expected_error(ValueError):
            rows.formatted(value, fmt, [])
    for mapping in ["宛名", "宛名=氏名\n宛名=氏名", "宛名=氏名|条件|a|b", "宛名=不在", ""]:
        with expected_error(ValueError):
            rows.mapping(mapping, ["宛名"], ["氏名"])
    for value in ["{{}}", "氏名", "{{氏名}}\n{", "{{宛名}}" + "\n" * 38]:
        with expected_error(ValueError):
            edit(opened(blank("docx"), "docx"), "mergeFields", 1, value)
    with expected_error(ValueError):
        edit(doc, "mergeFields", 1, ADDRESS, action="replace")
    with expected_error(ValueError):
        merge.pattern(opened(blank("docx"), "docx"), "*")
    with expected_error(ValueError):
        merge.pattern(opened(document([(0, "tab\t")]), "docx"), "*")
    with expected_error(ValueError):
        merge.pattern(opened(document([(0, "標題")] * 37), "docx"), "*")
    for lines in [["長" * 40], ["項目"] * 22]:
        with expected_error(ValueError):
            merge.plan("label", lines)
    for value in ["長" * 501, ""]:
        with expected_error(ValueError):
            merge.expand([[(True, "氏名")]], dict(氏名=value))
    plain = opened(document([(0, "本文")]), "docx")
    appended = edit(plain, "mergeFields", 1, "宛先　{{名}}")
    assert merge.pattern(appended, "2")[0] == ["名"]
    native = opened(blank("docx"), "docx")
    p = native.paragraph(1)
    refs.begin(p, 'MERGEFIELD "宛名" ' + r"\* MERGEFORMAT")
    word_text(child(p, "r"), "以前の宛先")
    refs.end(p)
    native.pkg.edit(native.pkg.main)
    earlier = opened(native.pkg.save(), "docx")
    clean, _ = office_template.prepare(earlier, "dotx")
    assert "以前の宛先".encode() not in files(clean)["word/document.xml"]
    assert merge.pattern(earlier, "*")[0] == ["宛名"]
    assert merge.prepare(earlier, "*", mail_rows(), "test", "宛名=氏名", dict(records="2")).records == [["佐藤冬"]]
    field = refs.fields(earlier)[0]
    field.command = "HYPERLINK"
    with expected_error(ValueError):
        merge.field_name(field)


def test_office_482_3_delivery(client, expected_error, monkeypatch):
    """選択した3件の対象とページを確認し、DOCX・PDFを一括または個別に取得でき、再実行は重複せず、権限取消・途中失敗時は未完成の成果物を取得できない。"""
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    monkeypatch.delenv("FUMITSUGI_SOURCE_SHA", raising=False)
    flow = Client(client)
    doc, batch = letters()
    flow.load(doc.pkg.raw, "docx")
    with expected_error(ValueError, match="再確認"):
        batch.export("0" * 64)
    for fmt in ("docx", "pdf"):
        for bundle in ("batch", "perRecord"):
            config = dict(type="csv", output=fmt, bundle=bundle, **SELECTED)
            preview = request(flow, config, CSV)
            assert len(preview["pages"]) == 3 and "5件中 3件" in preview["source"]
            check = config | dict(confirm=preview["fingerprint"])
            raw = request(flow, check, CSV, confirmed=True)["file"]
            again = request(flow, check, CSV, confirmed=True)["file"]
            assert raw == again
            result = b64decode(raw["data"])
            members = files(result) if bundle == "perRecord" else {"一括": result}
            assert list(members) == (
                ["001." + fmt, "002." + fmt, "003." + fmt] if bundle == "perRecord" else ["一括"]
            )
            for i, item in enumerate(members.values()):
                if fmt == "docx":
                    d = opened(item, "docx")
                    text = "".join(d.lines.values())
                    count = d.page_count
                else:
                    pages = PdfReader(BytesIO(item)).pages
                    text = "".join(p.extract_text() for p in pages)
                    count = len(pages)
                    for k, page in enumerate(pages):
                        assert VISIBLE[k if bundle == "batch" else i] in page.extract_text()
                assert count == (3 if bundle == "batch" else 1)
                for idx, name in enumerate(VISIBLE):
                    assert text.count(name) == int(bundle == "batch" or idx == i)
                assert "秘密" not in text and "除外" not in text
    assert "再確認" in request(flow, check | dict(records="2"), CSV, confirmed=True, code=409)
    changed = CSV | dict(data=b64encode(RECIPIENTS.replace("3500", "4000").encode()).decode())
    assert "再確認" in request(flow, check, changed, confirmed=True, code=409)
    with monkeypatch.context() as stub:
        called = []
        saved = merge.pdf.render

        def interrupt(pages):
            called.append(len(pages))
            if len(called) == 2:
                raise ValueError("合成出力を中断しました。")
            return saved(pages)

        stub.setattr(merge.pdf, "render", interrupt)
        assert "中断" in request(flow, check, CSV, confirmed=True, code=422)
        assert called == [1, 1]
    with monkeypatch.context() as stub:
        _, separate = letters(bundle="perRecord")
        stub.setitem(LIMITS, "expanded", 5)
        stub.setattr(merge, "word", lambda *args: b"1234")
        with expected_error(ValueError, match="容量"):
            separate.export(separate.preview["fingerprint"])
    native = native_source(flow)
    opts = dict(type="native", document=native["id"], area="A1:I6", sheet="出席者", table="宛先一覧", **SELECTED)
    opts["confirm"] = request(flow, opts)["fingerprint"]
    assert request(flow, opts, confirmed=True)["file"]["name"].endswith(".docx")
    with monkeypatch.context() as stub:
        original = Wiki.visible
        seen = []

        def revoked(wiki, doc):
            if doc["id"] == native["id"]:
                seen.append(doc["id"])
                if len(seen) > 1:
                    return False
            return original(wiki, doc)

        stub.setattr(Wiki, "visible", revoked)
        assert "見つかりません" in request(flow, opts, code=404, confirmed=True)
        assert len(seen) == 2
    with monkeypatch.context() as stub:
        original = Wiki.readable_revision
        calls = []

        def switched(wiki, key, workspace):
            doc, rev = original(wiki, key, workspace)
            if key == native["id"]:
                calls.append(key)
                if len(calls) > 1:
                    rev = rev | dict(id="4" * 32)
            return doc, rev

        stub.setattr(Wiki, "readable_revision", switched)
        assert "変わり" in request(flow, opts, code=409, confirmed=True)
    flow.actor("writer")
    assert "管理者" in request(flow, opts, code=403, confirmed=True)
    flow.actor("owner")
    assert flow.run("open")["generation"] == 1
