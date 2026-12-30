"""大量データ、オフラインの外部参照、校閲と言語処理を合成データで確認する。"""

import json
from xml.etree import ElementTree
from zipfile import ZipFile

from openpyxl import load_workbook

from packages.model.src.office_create import document
from packages.model.src.office_workspace import inspect, opened
from packages.tools.ci import office_report
from tests import office_desktop as native
from tests import office_fixtures as samples
from tests import office_workbooks
from tests.office_excel_checks import ledger_positions, sdk_differences
from tests.office_fixtures import Client, edit
from tests.office_journeys import download, isolated
from tests.office_oracle import fingerprint
from tests.test_office_document import policy

DOCUMENTS = ("long", "markup", "ruby-edit", "merged", "replaced", "proofread")


def books(folder, record):
    original = samples.ledger()
    (folder / "large-original.xlsx").write_bytes(original)
    book = edit(opened(original, "xlsx"), "cell", "A1", 4, "明細", type="number")
    record["total"] = int(book.projection("提出用", "B1")[0][0])
    (folder / "large.xlsx").write_bytes(book.pkg.raw)
    table = office_workbooks.tables()
    text = "番号\t金額\n001\t=2+2\n002\t-150"
    preview = office_workbooks.preview(table, "明細", text, "replaceTable")
    manual = edit(table, "replaceTable", "明細", text, cells=preview["cells"])
    (folder / "literal.xlsx").write_bytes(manual.pkg.raw)


def compare(client):
    data = document([(1, "規程"), (0, "3営業日前。証憑は領収書。"), (0, "月末")])
    c = Client(client, approval=True)
    c.load(data, "docx")
    c.actor("writer")
    c.change("comment", "1", "用語を確認")
    for label, old, value in [("総務", "3営業日", "5営業日"), ("経理", "領収書", "利用明細")]:
        draft = opened(data, "docx")
        draft.review.author = label
        review = edit(draft, "propose", 2, value, old=old)
        source = c.source(review.pkg.raw, "docx")
        delta = c.run("analyze", source=source, change={"kind": "compare", "target": "*"})["analysis"]
        c.change("compare", "*", source=source, options={"cells": delta["cells"]})
    assert c.run("open")["history"][-1]["actor"] == "writer" and not c.doc.get("published")
    c.actor("owner")
    return download(c, "editable")


def replace_all(client, record):
    data = document([(1, "見出し"), (0, "ＡbC　ｶﾞｲﾄﾞ"), (2, "申請"), (1, "見出し"), (0, "abc がいど"), (2, "申請")])
    c = Client(client)
    c.load(data, "docx")
    opts = dict(old="abc がいど^p申請", case="1", width="1", kana="1")
    change = dict(kind="replace", target="*", value="旅費^p明細", options=opts)
    preview = c.run("analyze", change=change)["analysis"]
    record["count"] = preview["count"]
    opts.update(count=str(preview["count"]), cells=preview["cells"])
    revised = c.run("edit", change=change)["view"]
    before = c.run("undo")["view"]
    record["undone"] = [r["text"] for r in before["rows"]]
    assert c.run("redo")["view"] == revised
    return download(c, "editable")


def proofread(client, record):
    data = edit(samples.text_policy(), "paragraph", 5, "おねがします。手続。をを領収書　Word223")
    c = Client(client)
    c.load(data.pkg.raw, "docx")
    term = "領収書\t領収証"

    def check():
        return c.run("analyze", change=dict(kind="proofread", target="4:5", value=term))["analysis"]

    detail = check()
    record["suggestions"] = [i["kind"] for i in detail["suggestions"]]
    key = detail["suggestions"][1]["key"]
    c.change("proofChange", "5", term, options=dict(scope="4:5", key=key, action="apply"))
    record["remaining"] = len(check()["suggestions"])
    return download(c, "editable")


def ruby(client, record):
    c = Client(client)
    c.load(samples.japanese_policy().pkg.raw, "docx")
    c.change("ruby", 3, "ぶんけい", options={"action": "edit", "base": "文系"})
    record["ruby"] = []
    for action in ("undo", "redo"):
        part = c.run(action)["view"]["rows"][2]["segments"][0]
        record["ruby"].append([part["text"], part["ruby"]])
    return download(c, "editable")


def documents(folder, record):
    raw = samples.pages()
    (folder / "long-original.docx").write_bytes(raw)
    large = edit(opened(raw, "docx"), "paragraph", 2, "先頭の修正")
    record["pages"] = len(large.paper("-")["pages"])
    (folder / "long.docx").write_bytes(large.pkg.raw)
    before = opened(policy(), "docx")
    source = before.markdown("1:")["source"]
    revised = source.replace("# 規程", "## 出張規程").replace("**5日**以内", "**7日**_以内_~~原則~~")
    marked = edit(before, "markdown", "1:", revised)
    assert revised == marked.markdown("1:")["source"]
    record["markdown"] = revised
    (folder / "markup.docx").write_bytes(marked.pkg.raw)
    with isolated() as client:
        (folder / "merged.docx").write_bytes(compare(client))
        (folder / "ruby-edit.docx").write_bytes(ruby(client, record))
        (folder / "replaced.docx").write_bytes(replace_all(client, record))
        (folder / "proofread.docx").write_bytes(proofread(client, record))


def replay(folder):
    inputs = ["large-original.xlsx", "large.xlsx", "literal.xlsx", *[n + ".docx" for n in DOCUMENTS]]
    outputs = ["baseline.xlsx", "recalculated.xlsx", "linked.xlsx", *[n + "-return.docx" for n in DOCUMENTS]]
    return native.desktop(folder, "office_round.ps1", ["Test-LongBook", "Test-LongDocuments"], inputs, outputs)


def ledger_cells(path, cache):
    book = load_workbook(path, read_only=True, data_only=cache, keep_links=False)
    try:
        if book.sheetnames != ["明細", "集計", "提出用"]:
            return False
        column = book["明細"].iter_rows(min_col=20, max_col=20, values_only=True)
        values = [cell for (cell,) in column]
        summaries = [book[name]["B1"].value for name in ("集計", "提出用")]
        if cache:
            return values == list(range(2, 10002)) and summaries == [50015000, 50015000]
        return values == [f"=A{i}+1" for i in range(1, 10001)] and summaries == [
            "=SUM(明細!T1:T10000)",
            "=集計!B1",
        ]
    finally:
        book.close()


def order(path):
    with ZipFile(path) as source:
        cells = ElementTree.fromstring(source.read("xl/calcChain.xml"))
    references = [(cell.get("i"), cell.get("r")) for cell in cells]
    expected = [("1", "T" + str(row)) for row in range(1, 10001)] + [("2", "B1"), ("3", "B1")]
    return dict(
        cells=len(cells),
        formulas=ledger_cells(path, False),
        cache=ledger_cells(path, True),
        references=sorted(references) == sorted(expected),
        totals=[dict(node.attrib) for node in cells[-2:]],
    )


def returned(folder):
    docs = {name: opened((folder / (name + "-return.docx")).read_bytes(), "docx") for name in DOCUMENTS}
    assert not any(w.pkg.locked or w.pkg.unknown for w in docs.values())
    part = docs["ruby-edit"].view("3")["rows"][0]["segments"][0]
    workbook = opened((folder / "recalculated.xlsx").read_bytes(), "xlsx")
    calc = int(workbook.projection("提出用", "B1")[0][0])
    limits = inspect((folder / "linked.xlsx").read_bytes(), "外部.xlsx", sheet="1", area="B1")
    links = [row for row in limits["dependencies"] if row["kind"] == "外部ブック"]
    return dict(
        order={name: order(folder / (name + ".xlsx")) for name in ("baseline", "recalculated")},
        total=calc,
        external=[limits["mode"], limits["locked"], limits["original"], "amount.xlsx" in str(limits)],
        positions=sorted(p for row in links for p in row["destinations"]),
        stopped=bool(links) and all(r["refresh"] == "更新停止" for r in links),
        cached=limits["sample"],
        long=docs["long"].lines[2],
        markup=docs["markup"].markdown("1:2")["source"],
        ruby=[part["text"], part["ruby"]],
        merged=docs["merged"].lines[2],
        replaced=list(docs["replaced"].lines.values()),
        proofread=[docs["proofread"].lines[i] for i in (5, 6)],
    )


def probes(data):
    p = data["desktop"]
    r = data["returned"]
    yield dict(
        issue=458,
        ac=2,
        name="明細1万行・20列、式1万件と図の再計算",
        format="xlsx",
        success=p["initial"] == 50015000
        and p["ledger"] == [3, 10000, 20, 10000, 1, 50015003]
        and data["total"] == 50015003
        and p["control"] == p["after"] == r["total"] == 50015000
        and all(ledger_positions(r["order"].get(name)) is not None for name in ("baseline", "recalculated")),
    )
    yield dict(
        issue=458,
        ac=2,
        name="日本語100ページ・表10点・画像20点の再編集",
        format="docx",
        success=p["length"] == [100, 10, 20, True, "先頭の修正"]
        and p["pages"] == data["pages"] == 100
        and r["long"] == "実機の再編集",
    )
    yield dict(
        issue=469,
        ac=1,
        name="Excelで作成した外部参照の影響先と更新停止",
        format="xlsx",
        success=p["external"] == [True, 88]
        and r["positions"] == ["xl/worksheets/sheet1.xml!B1"]
        and r["stopped"]
        and r["external"] == ["拒否", True, False, False],
    )
    yield dict(
        issue=469,
        ac=2,
        name="保存値だけを閲覧し別の表に文字列を差し替え",
        format="xlsx",
        success=r["cached"] == [{"ref": "B1", "value": "88"}] and p["literal"] == ["001", "=2+2", False, -150, 0],
    )
    yield dict(
        issue=471,
        ac=2,
        name="Markdownからの書式変更と表・画像・コメントの保持",
        format="docx",
        success=p["markup"] == [2, "経費は7日以内原則に清算します。", -1, -1, -1, 1, 1, 1]
        and r["markup"] == data["markdown"].partition("\n\n［構造を保持")[0]
        and data["markdown"].count("［構造を保持") == 4,
    )
    yield dict(
        issue=473,
        ac=3,
        name="親文字とルビを同時に変更し取り消しとやり直し",
        format="docx",
        success=data["ruby"] == [["文継", "ふみつぎ"], ["文系", "ぶんけい"]]
        and p["ruby"] == r["ruby"] == data["ruby"][1],
    )
    yield dict(
        issue=478,
        ac=3,
        name="二人の変更提案の統合とWordでの採用",
        format="docx",
        success=p["authors"] == ["外部表示（経理）", "外部表示（総務）"]
        and p["pending"] == [4, 1]
        and p["decision"] == [0, "5営業日前。証憑は利用明細。"]
        and r["merged"] == p["decision"][1],
    )
    yield dict(
        issue=480,
        ac=1,
        name="文字幅・かな・大小文字を区別しない段落横断置換",
        format="docx",
        success=data["count"] == 2
        and data["undone"] == ["見出し", "ＡbC　ｶﾞｲﾄﾞ", "申請", "見出し", "abc がいど", "申請"]
        and p["matches"] == r["replaced"] == ["見出し", "旅費", "明細"] * 2,
    )
    yield dict(
        issue=480,
        ac=2,
        name="校正の再確認と範囲外の同じ語の保持",
        format="docx",
        success=data["suggestions"] == ["重複", "用語辞書", "表記ゆれ", "誤字候補"]
        and data["remaining"] == 3
        and p["correction"] == r["proofread"] == ["おねがします。手続。をを領収証　Word223", "領収書"],
    )


def qualification(folder, data):
    checks = list(probes(data))
    receipt = dict(
        kind="実機",
        suite="round",
        system="Windows",
        code=office_report.inputs(),
        observations={"desktop": data["desktop"], "files": data["files"], "checks": checks},
    )
    path = folder / "checks.json"
    output = {}
    for source in ("実機", "代替ソフト", "エミュレーション"):
        path.write_text(json.dumps(receipt | {"kind": source}))
        rows, _ = office_report.measurements(folder)
        output[source] = dict(
            usable=sum(r["usable"] for r in rows),
            desktop=office_report.outcome(rows, False),
            target=office_report.outcome(rows, True),
            applications=sorted({r["application"] for r in rows}),
            conditions=len({r["id"] for r in rows}),
        )
    return output


def check_round(data):
    yield from probes(data)
    validations = data["sdk"]["validations"]
    for fmt, mode in (("docx", "OpenAndRepair=False"), ("xlsx", "xlNormalLoad")):
        opens = [row for row in data["desktop"]["normalOpen"] if row["name"].endswith("." + fmt)]
        expected = len(DOCUMENTS) if fmt == "docx" else 3
        target = {n: v for n, v in validations.items() if n.endswith("." + fmt)}
        yield dict(
            issue=459,
            ac=2,
            name="大量データ・部分編集・再取込の通常読込とSDK差分",
            format=fmt,
            success=len(opens) == expected
            and all(r["mode"] == mode and r["alerts"] and not r["readOnly"] for r in opens)
            and set(target) == {n for n in data["files"] if n.endswith("." + fmt)}
            and not list(sdk_differences(target, data["returned"]["order"])),
        )
    observed = data["qualification"]
    yield dict(
        issue=459,
        ac=3,
        name="実測した9検体の版・両アプリ・検査種別の区別と部分測定の留保",
        format="xlsx",
        success=all(
            observed[source]
            == dict(usable=9, desktop=grade, target="未測定", applications=["Excel", "Word"], conditions=8)
            for source, grade in (("実機", "合格"), ("代替ソフト", "未測定"), ("エミュレーション", "未測定"))
        ),
    )


def rounds(folder):
    data = {}
    books(folder, data)
    documents(folder, data)
    data["desktop"] = replay(folder)
    data["returned"] = returned(folder)
    names = sorted(p.name for p in folder.iterdir() if p.suffix in {".docx", ".xlsx"})
    data["sdk"] = native.desktop(folder, "office_validate.ps1", [], names, [])
    data["files"] = {n: fingerprint((folder / n).read_bytes()) for n in names}
    data["qualification"] = qualification(folder, data)
    data["checks"] = list(check_round(data))
    return data
