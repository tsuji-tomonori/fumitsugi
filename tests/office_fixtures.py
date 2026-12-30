"""実機の原本を使わずに別のライブラリで作る回帰検体。"""

from io import BytesIO
from struct import pack
from zipfile import ZIP_DEFLATED, ZipFile
from zlib import compress, crc32

from docx import Document
from docx.enum.text import WD_BREAK
from docx.shared import Cm
from lxml import etree as xml
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table


def files(raw):
    with ZipFile(BytesIO(raw)) as z:
        return {k: z.read(k) for k in z.namelist()}


def package(parts):
    buf = BytesIO()
    with ZipFile(buf, "w", ZIP_DEFLATED) as z:
        for name, data in parts.items():
            z.writestr(name, data)
    return buf.getvalue()


def pack_document(doc):
    buf = BytesIO()
    doc.save(buf)
    parts = files(buf.getvalue())
    for key in list(parts):
        if key.startswith("customXml/"):
            del parts[key]
        if key in {"word/_rels/document.xml.rels", "[Content_Types].xml"}:
            node = xml.fromstring(parts[key])
            for ref in list(node):
                if "customXml" in " ".join(ref.attrib.values()):
                    node.remove(ref)
            parts[key] = xml.tostring(node, encoding="UTF-8")
    return package(parts)


def png(seed=1):
    def block(kind, data):
        return pack(">I", len(data)) + kind + data + pack(">I", crc32(kind + data))

    return (
        b"\x89PNG\r\n\x1a\n"
        + block(b"IHDR", pack(">IIBBBBB", 8, 8, 8, 2, 0, 0, 0))
        + block(b"IDAT", compress((b"\0" + bytes((seed, 100, 150)) * 8) * 8))
        + block(b"IEND", b"")
    )


def pages(total=100):
    doc = Document()
    doc.core_properties.author = "包装部品の非公開目印"
    for i in range(total):
        if i:
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        doc.add_heading(f"第{i + 1}章　旅費精算", level=1)
        for j in range(6):
            doc.add_paragraph(
                f"{i + 1}ページの確認項目{j + 1}。" + "上限を確認し、領収書を添えて申請してください。" * 3
            )
        if i % 5 == 0:
            doc.add_picture(BytesIO(png(i + 1)), width=Cm(1))
        if i % 10 == 0:
            table = doc.add_table(rows=2, cols=2)
            for cell, text in zip(table._cells, ["部署", "金額", "営業", "7000"], strict=True):
                cell.text = text
    return pack_document(doc)


def with_chart(page, start, end):
    chart = BarChart()
    chart.title = "部署別"
    chart.add_data(Reference(page, min_col=2, min_row=start, max_row=end))
    chart.set_categories(Reference(page, min_col=1, min_row=start, max_row=end))
    page.add_chart(chart, "C4")


def export(book):
    buf = BytesIO()
    book.save(buf)
    return buf.getvalue()


def ledger(count=10000, *, sparse=False):
    book = Workbook()
    page = book.active
    page.title = "明細"
    summary = book.create_sheet("集計")
    submit = book.create_sheet("提出用")
    for i in range(1, count + 1):
        page.append([i, *([None] * 18 if sparse else [i + j for j in range(1, 19)]), f"=A{i}+1"])
    summary.append(["合計", f"=SUM(明細!T1:T{count})"])
    submit.append(["合計", "=集計!B1"])
    with_chart(submit, 1, 1)
    return export(book)


def travel():
    book = Workbook()
    page = book.active
    page.title = "明細"
    page.append(["部署", "月", "数量", "単価", "金額"])
    page.append(["営業", "4月", 2, 1000, "=C2*D2"])
    page.append(["開発", "4月", 1, 3000, "=C3*D3"])
    page.append(["営業", "5月", 3, 500, "=C4*D4"])
    page["C4"].comment = Comment("原本だけのメモ", "合成の作成者")
    page["E4"].number_format = "#,##0"
    page.add_table(Table(displayName="Travel", ref="A1:E4"))
    page.freeze_panes = "A2"
    page.sheet_properties.tabColor = "107D74"
    page.column_dimensions["A"].width = 18
    page.row_dimensions[1].height = 21
    page.print_title_rows = "1:1"
    page.print_area = "A1:E4"
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="99", showErrorMessage=True)
    dv.error = "数量の範囲は1から99です。"
    dv.add("C2:C4")
    page.add_data_validation(dv)
    page.conditional_formatting.add(
        "E2:E4", CellIsRule(operator="greaterThan", formula=["1900"], fill=PatternFill("solid", fgColor="FFFF00"))
    )
    book.create_sheet("集計")
    submit = book.create_sheet("提出用")
    submit.append(["合計", "=SUM(明細!E2:E4)"])
    submit.append(["営業", "=SUMIF(明細!A2:A4,A2,明細!E2:E4)"])
    submit.append(["開発", "=SUMIF(明細!A2:A4,A3,明細!E2:E4)"])
    with_chart(submit, 2, 3)
    return export(book)


def modify(raw, name, old, new):
    parts = files(raw)
    if old not in parts[name]:
        raise ValueError("検体に変更箇所がありません。")
    parts[name] = parts[name].replace(old, new)
    return package(parts)


def edit(model, kind, target, value="", sheet=None, **opts):
    from packages.model.src.office_workspace import changed

    args = dict(kind=kind, target=str(target), value=str(value), options={k: str(v) for k, v in opts.items()})
    return changed(model, sheet or (next(iter(model.sheets)) if model.pkg.xlsx else None), args)


def workbook_variant(raw, fmt):
    from packages.model.src.office_package import FORMATS

    return modify(
        raw,
        "[Content_Types].xml",
        FORMATS["xlsx" if fmt.startswith("x") else "docx"].encode(),
        FORMATS[fmt].encode(),
    )


class Client:
    def __init__(self, client, *, approval=False):
        self.client = client
        self.actor("owner")
        self.roster = dict(
            name="合成の出張部門", kind="プロジェクト", leaders=["owner", "approver"], members=["writer"]
        )
        self.group = self.post("/api/groups", self.roster, 201)
        self.settings = dict(project=self.group["id"], steps=["person/approver"] if approval else [])
        self.doc = self.post("/api/documents", self.settings, 201)
        self.path = "/api/documents/" + self.doc["id"]
        self.generation = 0

    def actor(self, name):
        from packages.backend.src.api import app, principal

        app.dependency_overrides[principal] = lambda: (name, False)

    def post(self, path, body, code=200):
        response = self.client.post(path, json=body)
        assert response.status_code == code, (path, code, response.status_code, response.text[:500])
        return response.json()

    def run(self, action, code=200, **kwargs):
        from uuid import uuid4

        request = {"action": action, "generation": self.generation, "retry_id": uuid4().hex} | kwargs
        response = self.post(self.path + "/office", request, code)
        if code == 200 and action != "distribution":
            self.generation = response["generation"]
        return response

    def source(self, raw, fmt):
        import base64

        source = dict(data=base64.b64encode(raw).decode(), name="合成." + fmt)
        report = self.run("inspect", source=source)["report"]
        return source | {"fingerprint": report.get("fingerprint")}

    def load(self, raw, fmt="xlsx", code=200):
        return self.run("import", code, source=self.source(raw, fmt), consent=True)

    def change(self, kind, target, value="", sheet=None, code=200, options=None, **kwargs):
        data = dict(kind=kind, target=str(target), value=str(value), options=options or {})
        return self.run("edit", code, sheet=sheet, change=data, **kwargs)

    def cell(self, ref, value, sheet="Sheet1", kind="number", **options):
        return self.change("cell", ref, value, sheet=sheet, options={"type": kind}, **options)

    def prepare(self, sheet, area):
        return self.run("preview", sheet=sheet, area=area)["preview"]["binding"] | {"consent": True}

    def submit(self, record, code=201):
        data = dict(
            expected=self.doc["sequence"],
            title="出張の手引き",
            sections=[dict(heading="案内", text="精算手順を確認します。")],
        )
        if record:
            data["office"] = record
        result = self.post(self.path + "/revisions", data, code)
        if code == 201:
            self.doc = result
        return result

    def vote(self, accept=True, code=200):
        self.actor("approver")
        data = dict(expected=self.doc["sequence"], revision=self.doc["draft"], accept=accept, reason="合成の判定")
        result = self.post(self.path + "/votes", data, code)
        self.actor("owner")
        if code == 200:
            self.doc = result
        return result


def table_sample():
    from packages.model.src.office_workspace import opened

    book = opened(travel(), "xlsx")
    book = edit(book, "table", "Travel", "=[@数量]*[@単価]", action="formula", column=5)
    book = edit(book, "table", "Travel", "旅費明細", action="rename")
    book = edit(book, "table", "旅費明細", "個数", action="column", column=3)
    return edit(book, "table", "旅費明細", action="total", column=5)


def sales_row(book):
    book = edit(book, "filter", "旅費明細", "営業", filter="value", column=1)
    return edit(book, "table", "旅費明細", "営業\t6月\t1\t500", action="append")


def pivot_book(dates=False):
    from packages.model.src.office_workspace import changed, opened

    source = travel()
    if dates:
        from openpyxl import load_workbook

        book = load_workbook(BytesIO(source))
        for row, day in enumerate(("日付", 46113, 46114, 46143), 1):
            book.active.cell(row, 6, day)
            if row > 1:
                book.active.cell(row, 6).number_format = "yyyy/mm/dd"
        book.active.tables["Travel"].ref = "A1:F4"
        book.active.tables["Travel"].autoFilter.ref = "A1:F4"
        from openpyxl.worksheet.table import TableColumn

        book.active.tables["Travel"].tableColumns.append(TableColumn(id=6, name="日付"))
        source = export(book)
    model = opened(source, "xlsx")
    for target, axis in (("A3", 1), ("A12", 2)):
        opts = dict(area="Travel", row=str(axis), value="5")
        model = changed(model, "集計", dict(kind="newPivot", target=target, value="", options=opts))
    return model


def chart_book():
    from base64 import b64encode

    from packages.model.src.office_chart import KINDS
    from packages.model.src.office_create import workbook
    from packages.model.src.office_workspace import opened

    grid = {"集計": [["月", "金額", "営業"], [1, 100, 60], [2, 150, 30], [3, 180, 150], [4, 300, 50]]}
    p = opened(workbook(grid), "xlsx")
    for i, kind in enumerate(KINDS):
        row = 1 + 13 * i
        data = "A1:C5" if kind in ("combo", "bubble", "column") else "A1:B5"
        p = edit(p, "newChart", f"D{row}:M{row + 11}", KINDS[kind], chart=kind, range=data, alt="旅費")
    p = edit(
        p,
        "chart",
        1,
        "月別の売上",
        color="EF1043",
        legend="r",
        unit="50",
        min="0",
        max=500,
        labels=1,
        axisTitle="金額",
        trend="linear",
        error="10",
        blank="gap",
    )
    p = edit(p, "spark", "A7", "B2:B5", chart="column")
    p = edit(p, "shape", "N1:P4", "出張", shape="textbox", alt="旅費の案内", fill="E5F2FC")
    return edit(p, "shape", "N6:P8", b64encode(png()).decode(), shape="picture", alt="明細画像")


def print_book():
    from packages.model.src.office_create import workbook
    from packages.model.src.office_workspace import opened

    grid = [["旅費見出し", "番号", "金額"]] + [
        ["旅費明細" + str(i).zfill(2), str(i).zfill(4), i * 100] for i in range(1, 41)
    ]
    b = opened(workbook({"縦": grid, "横": grid}), "xlsx")
    for tab in ("縦", "横"):
        b = edit(b, "format", "A1:C41", "", tab, name="Yu Gothic", sz=10)
        opts = dict(scale=100, rowBreaks="21") if tab == "縦" else dict(pagesWide=1, pagesTall=1)
        b = edit(
            b,
            "print",
            "A1:C41",
            "",
            tab,
            paper="A4",
            orientation="portrait" if tab == "縦" else "landscape",
            margins="18,18,17,17,8,8",
            repeatRows="1:1",
            header="旅費の集計",
            footer="&P / &N",
            horizontalCentered=1,
            gridLines=1,
            **opts,
        )
    return b


def notes_book():
    from packages.model.src.office_create import workbook
    from packages.model.src.office_workspace import opened

    p = opened(workbook({"表": [["所属", "値"], ["営業", 1200], ["開発", 500]], "集計": [["総務"]]}), "xlsx")
    p = edit(p, "note", "B2", "金額確認", action="note")
    p = edit(p, "note", "A3", "旅費", action="thread")
    p = edit(p, "note", "A3", "承認予定", action="reply")
    p = edit(p, "note", "A3", action="resolve")
    p = edit(p, "sort", "A2:B3", "2")
    p = edit(p, "moveRange", "A2:B3", "C2")
    return edit(p, "link", "A1", "C3")


def analysis_book():
    from packages.model.src.office_create import workbook
    from packages.model.src.office_workspace import opened

    book = opened(workbook({"売上": [[500], [3]], "確認": [[]]}), "xlsx")
    book = edit(book, "cell", "A3", "=A1*A2", type="formula")
    book = edit(book, "cell", "A1", "=売上!A3+100", type="formula", sheet="確認")
    book = edit(book, "scenario", "標準", "A1,A2", action="save")
    book = edit(book, "goal", "A3", 2000, input="A2")
    book = edit(book, "scenario", "増加", "A1,A2", action="save")
    book = edit(book, "scenario", "標準", action="restore")
    book = edit(book, "sensitivity", "D1", "A3", row="A1", rowValues="500,700", column="A2", columnValues="3,4")
    book = edit(book, "sensitivity", "H1", "A3", column="A2", columnValues="3,4")
    book = edit(book, "sensitivity", "D6", "A3", row="A1", rowValues="500,700")
    book = edit(book, "watch", "A3", action="add")
    return edit(book, "watch", "A1", sheet="確認", action="add")


def type_policy():
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(
        document(
            [(1, "出張の原則"), (0, "5営業日前に申請します。"), (1, "旅費の精算"), (0, "経理へ提出します。")]
        ),
        "docx",
    )
    d = edit(
        d, "style", "TitleRule", "条見出し", action="create", type="paragraph", basedOn="Heading1", next="Normal"
    )
    for i in (1, 3):
        d = edit(d, "style", i, "TitleRule", action="apply", type="paragraph")
    d = edit(d, "font", "Heading1", action="style", size=16, east="游ゴシック", latin="Arial", color="204070")
    d = edit(d, "font", 3, span="1:2", color="AA3300", size=13)
    d = edit(
        d,
        "paragraphFormat",
        "2:4",
        align="both",
        left=20,
        right=12,
        before=6,
        after=9,
        hanging=10,
        lineRule="exact",
        line=18,
        tabs="72/left/dot,144/right/hyphen",
    )
    return edit(
        d,
        "font",
        2,
        span="1:4",
        east="游明朝",
        latin="Calibri",
        size=11.5,
        color="003399",
        b=1,
        i=1,
        u="double",
        strike=1,
        highlight="yellow",
        vertAlign="superscript",
        spacing=2,
        shading="CCFFEE",
        border="dashed",
        borderSize=6,
        borderColor="FF2200",
    )


def japanese_policy():
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(
        document(
            [
                (0, "申請期間は「出張日まで」です。"),
                (0, "本社とTokyo本部に通知します。"),
                (0, "文継株式会社"),
                (0, "12月30日"),
                (0, "全員に通知します"),
            ]
        ),
        "docx",
    )
    d = edit(d, "sectionBreak", 2, **{"break": "nextPage"})
    d = edit(d, "pageSetup", 2, direction="tbRl", orientation="landscape")
    d = edit(d, "font", "Normal", action="style", east="游明朝", latin="Calibri", size="10.5")
    d = edit(d, "pageGrid", 1, lines=36, chars=40)
    d = edit(
        d, "japanese", "1:5", kinsoku=1, overflowPunct=1, autoSpaceDE=1, autoSpaceDN=1, wordWrap=0, snapToGrid=1
    )
    d = edit(d, "ruby", 3, "ふみつぎ", span="1:2")
    d = edit(d, "eastAsian", 4, span="1:2", vertical=1)
    d = edit(d, "eastAsian", 4, span="4:5", vertical=1)
    d = edit(d, "eastAsian", 5, span="1:2", em="circle", width=90)
    return edit(d, "eastAsian", 5, span="4:5", combine=1, brackets="round")


def section_policy():
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(document([(1, "表紙"), (1, "出張規程"), (0, "五日前に申請"), (1, "横別表")]), "docx")
    for n in [1, 3]:
        d = edit(d, "sectionBreak", n, **{"break": "nextPage"})
    d = edit(
        d,
        "pageSetup",
        "2",
        paper="A4",
        orientation="portrait",
        columns=2,
        gap=8,
        start=1,
        lines=2,
        pageBorder="double",
        mirror=1,
        even=1,
        top=25,
        bottom=25,
        left=20,
        right=20,
        gutter=5,
    )
    d = edit(d, "pageSetup", "3", paper="A4", orientation="landscape", columns=1)
    d = edit(d, "header", 2, "出張規程", story="header", watermark="確認中")
    d = edit(d, "header", 2, "{PAGE} / {NUMPAGES}", story="footer")
    d = edit(d, "header", 2, "偶数 {PAGE}", story="footer", placement="even")
    return d


def outline_policy(*, refresh=True):
    from packages.model.src.office_create import document
    from packages.model.src.office_field_update import reproduce
    from packages.model.src.office_workspace import opened

    d = opened(
        document(
            [
                (0, "出張規程"),
                (0, ""),
                (0, ""),
                (0, ""),
                (1, "総則"),
                (2, "目的"),
                (3, "対象者"),
                (4, "従業員"),
                (1, "旅費"),
                (2, "日当"),
                (0, "申請書は"),
                (0, ""),
                (0, "申請ページ"),
                (0, "番号"),
                (0, "関連"),
                (0, ""),
            ]
        ),
        "docx",
    )
    d = edit(d, "numbering", "5:10", headings=1)
    d = edit(d, "paragraphFormat", "5", pageBreakBefore=1)
    d = edit(d, "paragraphFormat", "9", pageBreakBefore=1)
    d = edit(d, "bookmark", 9, "Travel")
    d = edit(d, "reference", 11, type="REF", name="Travel")
    d = edit(d, "caption", 12, "旅費明細", name="表", mark="Fee")
    d = edit(d, "reference", 13, type="PAGEREF", name="Travel")
    d = edit(d, "reference", 14, type="NUMBER", name="Travel")
    d = edit(d, "hyperlink", 15, "移動", url="#Travel")
    d = edit(d, "hyperlink", 15, "外部", url="https://example.invalid/policy")
    d = edit(d, "indexEntry", 6, "目的")
    d = edit(d, "contents", 2, type="TOC", level=3)
    d = edit(d, "contents", 3, type="figures")
    d = edit(d, "contents", 4, type="INDEX")
    d = edit(d, "chapter", 9, action="move", before=5)
    if refresh:
        info = reproduce(d, "*", {}, preview=True)
        d = edit(d, "updateFields", "*", cells=info["cells"])
    return d


def form_policy():
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(document([(1, "出張申請書")]), "docx")
    d = edit(d, "pageSetup", 1, paper="A4", top=20, bottom=20, left=20, right=20)
    values = (
        [["部署", "申請金額", "", "用務"], ["", "数量", "単価", "補足"]]
        + [[f"営業{i:02}", str(i), "1000", "東京で会議に出席"] for i in range(1, 26)]
        + [["合計", "", "", ""]]
    )
    d = edit(d, "wordTable", 1, "\n".join("\t".join(r) for r in values))
    d = edit(d, "tableStructure", "1/A1:A2", action="merge")
    d = edit(d, "tableStructure", "1/B1:C1", action="merge")
    d = edit(
        d,
        "tableStyle",
        "1",
        headers=2,
        split=0,
        height=20,
        rule="exact",
        padding="1,2,1,2",
        widths="36,26,28,78",
        valign="center",
        layout="fixed",
    )
    d = edit(
        d,
        "tableStyle",
        "1/A1:D2",
        align="center",
        fill="E0EDF5",
        edges="bottom",
        line="double",
        color="315D82",
        weight=8,
    )
    d = edit(d, "tableText", "1/B28", "=SUM(ABOVE)", action="formula")
    d = edit(d, "wordTable", "1/D6", "経路\t新幹線")
    d = edit(d, "tableText", "1/D7", "出張後は利用した交通手段と区間、会議の結果を記録してください。")
    return d


def images_policy(*, after=False):
    import base64

    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(document([(1, "申請フロー"), (0, "先頭"), (0, "重要な注意事項"), (0, "末尾")]), "docx")
    for i, wrap in enumerate(["inline", "square", "tight", "topAndBottom", "behind", "front"]):
        d = edit(
            d,
            "picture",
            3,
            base64.b64encode(png(i)).decode(),
            wrap=wrap,
            name=f"図{i + 1}",
            alt="合成画像",
            x=10 + 30 * (i % 3),
            y=40 + 40 * (i // 3),
            width=15,
            height=12,
            ratio=0,
            fixed=int(i % 2),
        )
    d = edit(
        d,
        "picture",
        1,
        base64.b64encode(png(80)).decode(),
        action="replace",
        alt="新しい説明",
        crop="5,10,15,20",
        rotate=30,
    )
    if not after:
        return d
    d = edit(d, "sectionBreak", 2, **{"break": "page"})
    return d


def shapes_policy(*, group=True):
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(document([(1, "回議"), (0, "経路"), (0, "事前に申請します。")]), "docx")
    d = edit(d, "wordShape", 2, "申請", shape="rect", x=10, y=15, name="申請欄")
    d = edit(d, "wordShape", 2, "確認", shape="textbox", x=72, y=19, name="処理欄", size=14, b=1)
    d = edit(d, "alignShapes", "1,2", action="top")
    d = edit(
        d,
        "wordShape",
        2,
        shape="straightConnector1",
        x=46,
        y=22,
        width=26,
        height=0.1,
        name="手順",
        **{"from": 1, "to": 2},
    )
    d = edit(d, "wordShape", 2, shape="rightArrow", x=24, y=53, width=27, height=10, name="次へ")
    d = edit(d, "wordShape", 2, "承認", shape="roundRect", x=52, y=53, name="承認欄")
    if not group:
        return d
    d = edit(d, "alignShapes", "2,3", action="group", name="承認手順")
    d = edit(d, "shapeText", "1", "照合", item=2, color="935116", size="13")
    d = edit(d, "wordLayer", "1", layer="front")
    return d


def graph_policy(*, after=True):
    from packages.model.src import office_word_chart as wc
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(document([(1, "旅費報告"), (0, "営業の支出"), (0, "注記")]), "docx")
    value = "月\t交通費\t宿泊費\n四月\t2000\t3000\n五月\t3500\t1000"
    opts = dict(title="旅費実績", dataTable="1", alt="月別の旅費", legend="b")
    info = wc.preview(d, "2", value, opts)
    d = edit(d, "wordChart", 2, value, cells=info["cells"], **opts)
    if not after:
        return d
    d = edit(d, "wordSeries", 1, "4000", cell="B3")
    return d


def tracking_policy(*, decide=False):
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(
        document(
            [
                (1, "出張規程"),
                (0, "申請は3営業日前まで"),
                (0, "交通費は領収書を添付"),
                (0, "終章"),
                (0, "振込は月末"),
                (0, "例外"),
                (0, "添付表"),
            ]
        ),
        "docx",
    )
    d = edit(d, "comment", 2, "締切日", span="4:7")
    d = edit(d, "propose", 2, "5営業日", old="3営業日")
    d = edit(d, "propose", 3, "利用明細", old="領収書")
    d = edit(d, "trackFormat", 5, span="4:5", b=1, color="BB1122")
    d = edit(d, "trackMove", 4, span="1:2", to=6)
    d = edit(d, "wordTable", 7, "区間\t運賃\n東京\t2000")
    d = edit(d, "trackRow", "1/A2", "大阪\t4000", action="ins")
    if not decide:
        return d
    d = edit(d, "accept", "P2")
    d = edit(d, "reject", "P3")
    d = edit(d, "reject", "*", category="move")
    d = edit(d, "accept", "*", category="table")
    return d


def note_policy(*, after=True):
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(
        document(
            [
                (1, "原則"),
                (0, "本文1"),
                (0, "本文2"),
                (1, "付則"),
                (0, "本文3"),
                (0, "添付に関する追記"),
                (0, "関連の注"),
            ]
        ),
        "docx",
    )
    d = edit(d, "sectionBreak", 3, **{"break": "nextPage"})
    for i, text in [(2, "精算の起算日"), (3, "領収書の添付"), (5, "組織の例外")]:
        d = edit(d, "footnote", i, text)
    d = edit(d, "footnote", 6, "補足資料", type="endnote")
    d = edit(d, "editFootnote", 2, action="reference", to=7)
    d = edit(d, "noteLayout", 2, "注記欄", type="footnote", restart="eachSect", start=1, separator="text")
    if not after:
        return d
    d = edit(d, "editFootnote", 1, action="move", to=6)
    return d


def citation_policy(*, numbered=False):
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(
        document([(1, "参考資料"), (0, "出張は事前に申請する。"), (0, "精算書を作成する。"), (0, "")]), "docx"
    )
    d = edit(d, "bibliography", "Guide", "旅費の手引", author="総務課", year="2025", pages="10-30", style="APA")
    for i, v in [(2, "12"), (3, "18")]:
        d = edit(d, "cite", i, "Guide", pages=v)
    d = edit(d, "cite", 4, action="list")
    d = edit(d, "bibliography", "Guide", "新しい旅費の手引", author="経理課", year="2026")
    if not numbered:
        return d
    d = edit(d, "bibliography", "-", action="style", style="IEEE")
    return d


def equation_policy():
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    terms = [
        ("frac", "a", "b", ""),
        ("sub", "x", "1", ""),
        ("sup", "y", "", "2"),
        ("both", "α", "i", "2"),
        ("rad", "z", "", ""),
        ("sum", "x", "i=1", "n"),
        ("integral", "x dx", "0", "1"),
        ("text", "α+β=γ", "", ""),
        ("matrix", "1\t2\n3\t4", "", ""),
    ]
    d = opened(document([(0, str(i + 1) + ". ") for i in range(len(terms))]), "docx")
    for i, (kind, value, lower, upper) in enumerate(terms, 1):
        d = edit(d, "equation", i, value, type=kind, lower=lower, upper=upper)
    d = edit(d, "mathPart", 9, "6", item=3)
    return d


def text_policy():
    from packages.model.src.office_create import document
    from packages.model.src.office_workspace import opened

    d = opened(
        document(
            [(1, "規程"), (0, "ｶﾞｲﾄﾞ　ＡbC と カード"), (2, "ｶｰﾄﾞ作成\n締切\t注記"), (0, "手続き"), (0, "ガイド")]
        ),
        "docx",
    )
    for term, value, opts in [
        ("がいど abc", "案内", dict(width="1", kana="1", case="1")),
        ("カード^pかーど", "申請書^p記録", dict(width="1", kana="1")),
        ("^l締?^t注記", "（月末）", dict(wildcard="1")),
    ]:
        p = d.replace("*", term, value, opts, preview=True)
        d = edit(d, "replace", "*", value, old=term, cells=p["cells"], count=p["count"], **opts)
    html = """<style>.excel{display:none}.title{font-family:'游ゴシック';font-size:14pt;color:rgb(127,0,64);text-align:center}</style>
    <div class="excel"><p>非公開</p></div><p class="MsoHeading3">領収書</p>
    <p class="title"><b>経費</b><i>照合</i><s>改訂</s><del>破棄</del><span hidden>除外</span><u>済</u></p>"""
    d = edit(d, "wordPaste", "5", html, mode="source", html=1)
    d = edit(d, "wordPaste", "7", "書式を継承", mode="destination")
    return edit(d, "wordPaste", "8", "文字だけ", mode="plain")


def inspection_report(client, raw, fmt="xlsx", code=200):
    from base64 import b64encode

    result = Client(client).run("inspect", code, source=dict(name="合成." + fmt, data=b64encode(raw).decode()))
    return result["report"] if code == 200 else result["detail"]


def roundtrip(client, model):
    from base64 import b64decode

    from packages.model.src.office_workspace import status

    actor = Client(client)
    raw = model.pkg.raw
    result = actor.load(raw, model.pkg.format)
    assert result["view"]["rows"] == status(model, None, None)["view"]["rows"]
    assert b64decode(actor.run("original")["file"]["data"], validate=True) == raw
    return result
