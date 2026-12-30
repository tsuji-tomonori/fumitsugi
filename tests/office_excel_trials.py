"""実際のExcelでピボット・図・表・メモと感度表を変更し、印刷結果を読み取る。"""

import re
from io import BytesIO
from xml.etree import ElementTree
from zipfile import ZipFile

from pypdf import PdfReader

from packages.model.src import office_chart, office_pdf, office_print
from packages.model.src.office_workspace import opened, project
from tests import office_desktop as native
from tests import office_fixtures as fixtures
from tests.office_excel_checks import again, check_excel
from tests.office_fixtures import edit
from tests.office_oracle import fingerprint
from tests.office_workbooks import secondary, template


def inputs(folder):
    def book(stem):
        return opened((folder / (stem + ".xlsx")).read_bytes(), "xlsx")

    charts = edit(book("charts"), "table", "Travel", "営業\t6月\t1\t500", action="append")
    charts = edit(charts, "drawing", 2, "H4:J7", "提出用", alt="新しい説明", layer="front")
    charts = edit(charts, "chart", 1, "旅費集計", "提出用", unit=500, color="1155AA", labels=1)
    rows = edit(fixtures.sales_row(fixtures.table_sample()), "filter", "旅費明細", filter="all")
    return {
        "pivot-update": edit(book("pivot"), "cell", "D4", 1000, type="number"),
        "months-update": edit(book("months"), "cell", "C4", 4, type="number"),
        "groups-update": edit(book("groups"), "cell", "C4", 4, type="number"),
        "charts-edit": charts,
        "native-charts": fixtures.chart_book(),
        "rows": rows,
        "notes": fixtures.notes_book(),
        "print": fixtures.print_book(),
        "analysis": fixtures.analysis_book(),
    }


def pdf(raw):
    observations = []
    for page in PdfReader(BytesIO(raw)).pages:
        text = re.sub(r"\s+", "", page.extract_text())
        observations.append(
            dict(
                mm=[round(float(d) * 25.4 / 72) for d in (page.mediabox.width, page.mediabox.height)],
                title=text.count("旅費見出し"),
                details=text.count("旅費明細"),
                numbers=re.findall("旅費明細([0-9]{2})", text),
            )
        )
    return dict(pages=observations, hash=fingerprint(raw))


def compare(folder, book, suffix="excel"):
    result = {}
    for sheet, key in [("縦", "portrait"), ("横", "landscape")]:
        preview = office_print.preview(book, sheet, "-")
        result[key] = dict(
            preview=len(preview["pages"]),
            app=pdf(office_pdf.render(preview["pages"])),
            excel=pdf((folder / (key + "-" + suffix + ".pdf")).read_bytes()),
        )
    return result


def array_order(path):
    with ZipFile(path) as book:
        sheet = ElementTree.fromstring(book.read("xl/worksheets/sheet1.xml"))
        chain = ElementTree.fromstring(book.read("xl/calcChain.xml"))
    return dict(
        formulas={
            c.attrib["r"]: f.get("ref")
            for c in sheet.findall(".//{*}c")
            if (f := c.find("{*}f")) is not None and f.text
        },
        chain=[dict(c.attrib) for c in chain],
    )


def chart_details(book):
    shapes = office_chart.illustrations(book, "集計")
    return [
        shapes[0]["chart"],
        shapes[11]["title"],
        shapes[12]["title"],
        shapes[14]["position"],
        shapes[14]["alt"],
    ]


def chart_roundtrip(folder):
    def book(name):
        return opened((folder / (name + ".xlsx")).read_bytes(), "xlsx")

    def image(b):
        return fingerprint(b.pkg.files["xl/media/image1.png"])

    first, last = {}, {}
    images = [image(book("native-charts"))]
    entries = {"bars": "bars-returned", "line": "native-charts-returned"}
    inputs = [key + "-app.xlsx" for key in entries]
    outputs = [key + "-final.xlsx" for key in entries]
    for key, source in entries.items():
        model = book(source)
        first[key] = chart_details(model)
        images.append(image(model))
        model = edit(model, "chart", 12, "度数分布")
        model = edit(model, "chart", 13, "旅費増減")
        model = edit(model, "drawing", 15, "O7:Q9", alt="追記明細")
        images.append(image(model))
        (folder / (key + "-app.xlsx")).write_bytes(model.pkg.raw)
    result = native.desktop(folder, "office_review.ps1", ["Test-ReopenedCharts", ""], inputs, outputs)
    for key in entries:
        model = book(key + "-final")
        last[key] = chart_details(model)
        images.append(image(model))
    return dict(desktop=result, first=first, final=last, images=images), [*inputs, *outputs]


def excel(folder):
    source = native.desktop(folder, "office_source.ps1", ["New-TravelWorkbook", ""], [], ["source.xlsx"])
    cases = ["pivot.xlsx", "groups.xlsx", "months.xlsx", "charts.xlsx", "xl-native.xlsx"]
    original = native.desktop(folder, "office_review.ps1", ["New-ExcelExamples", ""], ["source.xlsx"], cases)
    objects = inputs(folder)
    samples = {k + ".xlsx": v.pkg.raw for k, v in objects.items()}
    for name, content in samples.items():
        (folder / name).write_bytes(content)
    returned = [
        n + "-returned.xlsx"
        for n in ["rows", "pivot", "charts", "native-charts", "notes", "analysis", "print", "bars"]
    ]
    desktop = native.desktop(
        folder,
        "office_review.ps1",
        ["Test-ExcelFeatures", ""],
        list(samples),
        [*returned, "portrait-excel.pdf", "landscape-excel.pdf", "portrait-updated.pdf", "landscape-updated.pdf"],
    )
    charts, revised = chart_roundtrip(folder)
    more, extra = additional(folder)
    (folder / "openpyxl.xlsx").write_bytes(fixtures.travel())
    names = ["source.xlsx", "source.xltx", "openpyxl.xlsx", *cases, *samples, *returned, *extra, *revised]
    sdk = native.desktop(folder, "office_validate.ps1", [], names, [])
    result = dict(
        source=source,
        original=original,
        desktop=desktop,
        reopened=charts,
        books=more,
        sdk=sdk,
        order={name: array_order(folder / name) for name in ("array-control.xlsx", "dynamic-returned.xlsx")},
        returned=again(folder),
        printComparison=compare(folder, opened(samples["print.xlsx"], "xlsx")),
        reprinted=compare(folder, opened((folder / "print-returned.xlsx").read_bytes(), "xlsx"), "updated"),
        files={n: fingerprint((folder / n).read_bytes()) for n in names},
    )
    result["checks"] = list(check_excel(result))
    return result


def additional(folder):
    raw = template()
    (folder / "source.xltx").write_bytes(raw)
    models = secondary(raw)
    files = [name + ".xlsx" for name in models]
    outputs = [name + "-returned.xlsx" for name in models]
    for name, book in models.items():
        (folder / (name + ".xlsx")).write_bytes(book.pkg.raw)
    base = fixtures.pivot_book()
    appended = edit(base, "table", "Travel", "人事\t6月\t2\t350", action="append")
    trimmed = edit(appended, "table", "Travel", action="delete")
    selection, _ = project(trimmed, "集計", "B6")
    for name, data in (("append", appended.pkg.raw), ("trim", trimmed.pkg.raw), ("selection", selection)):
        files.append(name + ".xlsx")
        (folder / (name + ".xlsx")).write_bytes(data)
    outputs.extend(
        ["native-template-returned.xlsx", "array-control.xlsx", "append-returned.xlsx", "trim-returned.xlsx"]
    )
    desktop = native.desktop(folder, "office_excel.ps1", ["Test-ExcelBooks", ""], [*files, "source.xltx"], outputs)
    return desktop, [*files, *outputs]
