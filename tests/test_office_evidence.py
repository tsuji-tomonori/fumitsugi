import json
from datetime import datetime
from pathlib import Path

from packages.model.src.office_workspace import opened
from tests import office_journeys as journeys
from tests import office_oracle as oracle
from tests.office_corruption import corrupt, regulation
from tests.office_fixtures import Client, edit, pivot_book

MEASURED = Path("tests/office_evidence")


def test_office_459_1_business_journeys(client):
    """旅費台帳と規程を無編集で戻し、部分編集後の承認版と新規作成した版をExcel・Wordで再編集し、通常保存したファイルを取り込める。"""
    from packages.model.src.office_catalog import catalog
    from tests.office_browser_trials import check_browser
    from tests.office_release_trials import check_release

    browser = json.loads((MEASURED / "browser.json").read_text())["observations"]
    assert list(check_browser(browser)) == browser["checks"]
    assert len(browser["checks"]) == 3 and all(check["success"] for check in browser["checks"])
    assert len(browser["files"]) == 10 and browser["source"]["wordSaved"] == ["source.docx"]
    assert all(row["alerts"] and not row["readOnly"] for row in browser["desktop"]["normalOpen"])
    for fmt in ("xlsx", "docx"):
        shown = browser["publish"][fmt]
        commands = catalog(fmt == "xlsx")["commands"]
        assert shown["commands"] == len(commands)
        assert shown["fields"] == sum(len(command["options"]) for command in commands.values())

    release = json.loads((MEASURED / "release.json").read_text())["observations"]
    assert list(check_release(release)) == release["checks"]
    assert len(release["files"]) == 10 and release["sdk"]["validations"].keys() == release["files"].keys()
    assert len(release["checks"]) == 23 and all(row["success"] for row in release["checks"])
    assert release["source"]["wordSaved"] == ["source.docx"]
    assert len(release["desktop"]["normalOpen"]) == 8
    assert release["desktop"]["detail"] == [6500, 6500, 50, 70, "合成メモ"]
    for fmt in ("xlsx", "docx"):
        versions = release[fmt]["versions"]
        assert versions["initial"] == versions["waiting"] == versions["rejected"]
        assert versions["latest"]["distribution"] != versions["back"]["distribution"]
        assert versions["back"]["distribution"] == versions["initial"]["distribution"]
        assert release[fmt]["revoked"]["denied"]["distribution"] == 404
        assert release[fmt]["revoked"]["search"] == release[fmt]["revoked"]["citations"] == 0

    doc = edit(opened(regulation(), "docx"), "comment", "4", "期限の見直し")
    proposed = edit(doc, "propose", "4", "5営業日", old="3営業日")
    for source, fmt in [(pivot_book().pkg.raw, "xlsx"), (proposed.pkg.raw, "docx")]:
        clean, raw, report = journeys.prepare(Client(client, approval=True), source, fmt)
        assert clean != raw and report["partial"]["fixed"] < report["unmodified"]["fixed"]
    receipt = json.loads((MEASURED / "journeys.json").read_text())
    assert receipt["kind"] == "実機" and receipt["system"] == "Windows"
    data = receipt["observations"]
    proof = data["review"]
    for name in ["source", "unmodified", "review", "created"]:
        row = data[name]
        assert datetime.fromisoformat(row["utc"]).tzinfo and row["version"] and row["product"]
        assert row["excelFont"] and row["wordFont"] and row["language"] == "ja-jp"
        assert row["Word"]["language"] == row["Excel"]["language"] == 1041
        assert row["Word"]["build"] and row["Excel"]["build"]
        modes = {"OpenAndRepair=False"} if name == "source" else {"xlNormalLoad", "OpenAndRepair=False"}
        assert {r["mode"] for r in row["normalOpen"]} == modes
        assert all(r["alerts"] for r in row["normalOpen"])
        assert not any(r["readOnly"] for r in row["normalOpen"])
    assert data["source"]["wordSaved"] == ["source.docx"]
    assert proof["wordSaved"] == ["returned.docx"]
    assert data["created"]["wordSaved"] == ["reverse.docx"]
    assert len(set(data["files"].values())) == 12 and all(
        len(bytes.fromhex(x)) == 32 for x in data["files"].values()
    )
    assert data["source"]["initial"] == [6500, 3500, 6500] and data["source"]["changes"] == [2, 1, 1, 1]
    assert data["unmodified"]["originalBook"] == [6500, 1, 1] and data["unmodified"]["originalPolicy"] == [4, 2, 1]
    assert proof["beforeRefresh"] == [7000, 7000] and proof["afterRefresh"] == [7000, 4000, 7000, 7000]
    assert proof["chartFormula"] and proof["chart"] == [4000, 3000] and proof["restored"] == [6500, 6500, 3500]
    assert (
        proof["pivotTables"] == 2
        and proof["pivotCaches"] == 1
        and data["xlsx"]["reimport"]["pivot"] == [6500, 6500]
    )
    assert proof["wordPages"] == proof["finalPages"] == 4 and proof["wordUpdated"] and proof["wordAccepted"]
    assert (
        proof["wordComments"] == 2 and proof["wordReplies"] == proof["wordFootnotes"] == proof["wordImages"] == 1
    )
    assert proof["wordSections"] == 3 and proof["wordRevisions"] == 0
    assert data["docx"]["reimport"]["toc"] == {"申請期限": 3, "別表": 4, "補足": 4}
    assert data["created"]["excelBefore"] == [3, 3000] and data["created"]["excelAfter"] == [4, 4000, 500]
    assert data["created"]["wordAfter"] == [2, 1, 1] and data["reverse"]["accepted"] == 2
    assert data["reverse"]["values"] == [4000, 500]


def check_ledger(rounds):
    from tests.office_excel_checks import sdk_differences
    from tests.office_round_trials import check_round

    def finding(*indices):
        return dict(
            count=len(indices),
            locations=[
                dict(
                    id="Sem_MissingIndexedElement", part="/xl/calcChain.xml", position=f"/x:calcChain[1]/x:c[{n}]"
                )
                for n in indices
            ],
        )

    returned = rounds["returned"]
    for name, trace in returned["order"].items():
        filename = name + ".xlsx"
        first = {"i": "2", "r": "B1"}
        last = {"i": "3", "r": "B1", "s": "1"}
        one = {name: trace | {"totals": [first | {"l": "1"}, last]}}
        two = {name: trace | {"totals": [first | {"s": "1"}, last]}}
        for order, expected, other in [
            (one, finding(10002), finding(10001, 10002)),
            (two, finding(10001, 10002), finding(10002)),
        ]:
            assert not list(sdk_differences({filename: expected}, order))
            for result in [other, finding(10000), finding(), finding(10002, 10002)]:
                assert list(sdk_differences({filename: result}, order)) == [filename]
        for broken in [
            dict(cells=10001),
            dict(references=False),
            dict(cache=False),
            dict(formulas=False),
            dict(totals=[first | {"s": "1"}, last | {"r": "B2"}]),
            dict(totals=[last, first]),
            dict(totals=[first | {"s": "1"}, last | {"i": "2"}]),
        ]:
            damaged = returned["order"] | {name: trace | broken}
            assert not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"]
            assert list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename]


def check_reimport(record, checks, cases):
    from copy import deepcopy

    for issue, ac, path, wrong in cases:
        observed = deepcopy(record)
        target = observed
        for key in path[:-1]:
            target = target[key]
        target[path[-1]] = wrong
        damaged = [(r["issue"], r["ac"]) for r in checks(observed) if not r["success"] and r["issue"] != 463]
        assert damaged == [(issue, ac)], path


def check_revisions(excel, word):
    from tests.office_excel_checks import check_excel
    from tests.office_feature_checks import check_word

    check_reimport(
        excel,
        check_excel,
        [
            (464, 1, ("returned", "style", 1), False),
            (464, 2, ("returned", "allowed", 3), True),
            (465, 2, ("returned", "filters", 1, 1), 7000),
            (466, 3, ("returned", "caches", 0, 1, 1), 7700),
            (467, 1, ("reopened", "first", "bars", 1), "訪問件数訪問件数"),
            (467, 1, ("reopened", "final", "line", 2), "営業経費"),
            (467, 3, ("reopened", "final", "line", 3), "Q6:S8"),
            (467, 3, ("reopened", "images", 1), "画像の変更"),
            (468, 1, ("returned", "leftMM", 0), 18),
            (468, 3, ("reprinted", "portrait", "app", "pages", 0, "title"), 0),
            (470, 2, ("returned", "monitors", 1), "売上!I3　2000"),
        ],
    )
    check_reimport(
        word,
        check_word,
        [
            (472, 1, ("returned", "format", "size"), 11.5),
            (472, 2, ("returned", "format", "after"), "180"),
            (473, 1, ("returned", "japanese", "spacing"), True),
            (473, 2, ("returned", "japanese", "ruby", 1), ""),
            (474, 1, ("returned", "layout", "top"), 70.85),
            (474, 2, ("returned", "layout", "watermark"), ""),
            (474, 3, ("returned", "layout", "kept"), False),
            (475, 1, ("returned", "outlineInfo", "titles", 0), "第1章"),
            (475, 2, ("returned", "outlineInfo", "targets", 0), "総則"),
            (475, 3, ("returned", "outlineInfo", "contents", 0), "第1章 旅費"),
            (476, 2, ("returned", "cells", "split", 1), ""),
            (476, 3, ("returned", "cells", "heading"), False),
            (478, 1, ("returned", "accepted", "comments", 0, 1), False),
            (478, 2, ("returned", "accepted", "pending"), 1),
            (479, 2, ("returned", "citations", 1, 0), " [1, p. 12]"),
            (480, 3, ("returned", "pastedStyle", 1), False),
            (481, 3, ("returned", "exceptions"), []),
            (482, 1, ("returned", "regenerated", 1), "説明会のご案内"),
            (482, 2, ("returned", "mail", "mail-label", "names", 0), "田中秋 先生"),
            (482, 3, ("returned", "mail", "mail-letter", "external"), True),
        ],
    )


def test_office_459_2_oracle():
    """式の値化、型・キャッシュ・図・参照先・番号・コメント・改ページの欠損を個別に位置まで判別できる。"""
    from tests.office_excel_checks import check_excel, sdk_differences
    from tests.office_feature_checks import check_word
    from tests.office_round_trials import DOCUMENTS, check_round

    rounds = json.loads((MEASURED / "round.json").read_text())["observations"]
    assert list(check_round(rounds)) == rounds["checks"]
    assert len(rounds["checks"]) == 12 and all(row["success"] for row in rounds["checks"])
    assert len(rounds["files"]) == 19 and len(rounds["desktop"]["normalOpen"]) == 9
    assert rounds["desktop"]["wordSaved"] == [name + "-return.docx" for name in DOCUMENTS]
    before = rounds["sdk"]["validations"]
    assert before["large-original.xlsx"] == before["large.xlsx"]
    assert rounds["returned"]["total"] == rounds["desktop"]["control"] == 50015000
    assert rounds["desktop"]["pages"] == 100
    order = rounds["returned"]["order"]
    assert not list(sdk_differences(before, order))
    assert set(sdk_differences(before)) == {"baseline.xlsx", "recalculated.xlsx"}
    assert list(sdk_differences(before | {"large.xlsx": before["baseline.xlsx"]}, order)) == ["large.xlsx"]
    check_ledger(rounds)
    assert rounds["qualification"]["実機"]["target"] == "未測定"

    excel = json.loads((MEASURED / "excel.json").read_text())["observations"]
    assert list(check_excel(excel)) == excel["checks"] and len(excel["files"]) == 52
    assert len(excel["checks"]) == 28 and [(r["issue"], r["ac"]) for r in excel["checks"] if not r["success"]] == [
        (463, 2),
        (463, 3),
    ]
    assert excel["books"]["expanded"] == ["#NAME?"] * 5 and excel["returned"]["unsupported"]
    assert excel["returned"]["retained"] == [
        "_xlfn.SEQUENCE(A3,2,1,2)",
        "SUM(_xlfn.ANCHORARRAY(G1))",
        "_xlfn.LET(n,10,n+1)",
        "_xlfn.LAMBDA(_xlpm.y,_xlpm.y*2)(5)",
    ]
    validations = excel["sdk"]["validations"]
    orders = excel["order"]
    assert set(orders) == {"dynamic-returned.xlsx", "array-control.xlsx"}
    assert not list(sdk_differences(validations, orders))
    assert set(sdk_differences(validations)) == set(orders)
    assert list(sdk_differences(validations | {"rules.xlsx": validations["openpyxl.xlsx"]}, orders)) == [
        "rules.xlsx"
    ]
    for file, trace in orders.items():
        cells = trace["chain"]
        assert trace["formulas"]["G1"] == "G1:H3" and len(cells) == 12
        for broken in [cells[:-1], [cells[0] | {"i": "2"}, *cells[1:]], [cells[0] | {"r": "Z999"}, *cells[1:]]]:
            corrupted = orders | {file: trace | {"chain": broken}}
            assert list(sdk_differences(validations, corrupted)) == [file]
        invalid = validations[file]["locations"] + [dict(id="unknown", part="/xl/calcChain.xml", position="/")]
        assert list(sdk_differences({file: dict(count=len(invalid), locations=invalid)}, orders)) == [file]
    assert all(
        v["count"] == 0
        for k, v in validations.items()
        if k in {"rules.xlsx", "rich.xlsx", "print.xlsx", "analysis.xlsx"}
    )
    new_charts = excel["reopened"]["desktop"]
    assert len(new_charts["normalOpen"]) == 2 and new_charts["Excel"]["language"] == 1041
    for key in ("bars-returned", "bars-app", "line-app", "bars-final", "line-final"):
        assert validations[key + ".xlsx"] == validations["native-charts-returned.xlsx"]
    assert list(sdk_differences(validations | {"bars-final.xlsx": validations["charts.xlsx"]}, orders)) == [
        "bars-final.xlsx"
    ]
    assert len(excel["books"]["normalOpen"]) == 11 and len(excel["desktop"]["normalOpen"]) == 9
    for name in ("desktop", "books"):
        assert excel[name]["Excel"]["language"] == 1041 and excel[name]["excelFont"] and excel[name]["version"]
        assert all(r["alerts"] and not r["readOnly"] for r in excel[name]["normalOpen"])
    measured = json.loads((MEASURED / "word.json").read_text())["observations"]
    assert measured["art"]["wordSaved"] == ["art-returned.docx"]
    saved = measured["art"]["wordSaved"] + measured["desktop"]["wordSaved"]
    assert len(saved) == 26 and set(saved) == {n for n in measured["files"] if n.endswith("-returned.docx")}
    assert len(measured["desktop"]["normalOpen"]) == 28
    assert all(row["alerts"] and not row["readOnly"] for row in measured["desktop"]["normalOpen"])
    assert list(check_word(measured)) == measured["checks"]
    assert len(measured["checks"]) == 33 and all(row["success"] for row in measured["checks"])
    assert len(measured["files"]) == 55
    check_revisions(excel, measured)
    assert measured["printComparison"]["countsMatch"]
    assert measured["printComparison"]["pdfPages"] == {"japanese": 2, "section": 4, "form": 3}
    book = edit(pivot_book(), "cell", "C4", 4, type="number").pkg.raw
    assert not oracle.book(book, 4)
    for fault, where in {
        "value": "式/明細!E4",
        "cache": "ピボットキャッシュ/明細!C4",
        "picture": "図/xl/drawings/drawing1.xml#1",
        "type": "型/明細!E4",
        "relation": "関連先/xl/drawings/_rels/drawing1.xml.rels#rId1",
    }.items():
        assert oracle.book(corrupt(book, fault), 4) == [where]
    doc = edit(opened(regulation(), "docx"), "numbering", "3", headings="1")
    doc = edit(doc, "comment", "4", "期限の見直し")
    doc = edit(doc, "propose", "4", "5営業日", old="3営業日")
    doc = edit(doc, "reply", "0", "採用")
    raw = edit(doc, "accept", "*").pkg.raw
    expected = oracle.policy(raw)
    assert not oracle.policy_changes(expected, raw)
    for fault, where in {
        "number": "段落番号/word/document.xml/P3/ilvl",
        "comment": "コメント/word/comments.xml#0",
        "pages": "改ページ/word/document.xml/P2",
    }.items():
        assert oracle.policy_changes(expected, corrupt(raw, fault)) == [where]
    receipt = json.loads((MEASURED / "journeys.json").read_text())["observations"]
    sdk = receipt["sdk"]["validations"]
    source = sdk["source.xlsx"]
    assert sdk.keys() == receipt["files"].keys() and source["count"] == 2
    assert {r["id"] for r in source["locations"]} == {
        "Sch_UndeclaredAttribute",
        "Sch_InvalidElementContentExpectingComplex",
    }
    for row in source["locations"]:
        assert (
            row["part"] == "/xl/charts/chart1.xml"
            and row["position"] == "/c:chartSpace[1]/c:chart[1]/c:extLst[1]/c:ext[1]"
        )
    for name, entry in sdk.items():
        if name in {"source.xlsx", "unchanged.xlsx", "edited.xlsx", "returned.xlsx"}:
            assert entry == source
        else:
            assert entry["count"] == 0


def verify_scope(report, baseline, claims, monkeypatch):
    records, _ = report.measurements(baseline)
    assert len(records) == sum(report.TRIALS.values()) == 113
    assert all(row["usable"] and not row["target"] for row in records)
    assert report.inputs("browser") != report.inputs()
    expected = {n: "合格" for n in claims}
    dummy = [
        row
        | dict(
            target=True,
            success=True,
            evidence="microsoft365/" + row["evidence"],
            environment={"edition": "検査用", "build": "1"},
        )
        for row in records
    ]

    def trial(rows):
        combined = records + rows
        report.check_scope(combined)
        with monkeypatch.context() as scope:
            scope.setattr(report, "measurements", lambda _: (combined, []))
            return report.assemble(claims, expected, baseline)

    assert trial(dummy)["complete"]
    figures = [r for r in dummy if r["id"] == report.condition(467, 3)]
    assert [r["parts"] for r in figures] == [["drawing"], ["image"]]
    for absent, substitute in ((figures[0], figures[1]), (figures[1], figures[0])):
        repeated = trial([substitute if row is absent else row for row in dummy])
        assert not repeated["complete"] and repeated["totals"]["target"]["未測定"] == 1
    for name in ["xltx", "dotx"]:
        partial = trial([row for row in dummy if row["format"] != name])
        assert not partial["complete"] and partial["totals"]["target"]["未測定"] == 1
    before, rest = dummy[0], dummy[1:]
    for change in [
        {"environment": {"edition": "検査用", "build": "2"}},
        {"appBuild": "別のビルド"},
        {"target": False},
        {"comparison": dummy[1]["comparison"]},
    ]:
        split = trial([before | change, *rest])
        assert not split["complete"] and split["totals"]["target"]["未測定"] == 1
    failed = trial([before | {"success": False}, *rest])
    assert not failed["complete"] and failed["totals"]["target"]["不合格"] == 1
    assert not trial([before, *dummy])["complete"]
    assert not trial([row | {"appBuild": "別のビルド"} if row["id"] == before["id"] else row for row in dummy])[
        "complete"
    ]


def test_office_459_3_scope(tmp_path, expected_error, monkeypatch):
    """全84条件の実装・画面・操作と合否をたどり、対象版の実機検査が足りないときは未検証として完了を止める。"""
    from packages.tools.ci import office_report as report
    from packages.tools.ci.requirements import main as requirements
    from tests import office_trials
    from tests.office_examples import CASES, OPERATORS, calculator, equivalent, evaluate

    with expected_error(ValueError, match="実機検査の種類"):
        office_trials.run(tmp_path, "未知の検査")
    assert office_trials.identifiers(MEASURED, ["excel.json"]) == {
        "excel.json": oracle.fingerprint((MEASURED / "excel.json").read_bytes())
    }
    requirements(tmp_path)
    claims = json.loads((tmp_path / "requirements.json").read_text())
    baseline = tmp_path / "baseline"
    baseline.mkdir()
    for path in MEASURED.glob("*.json"):
        (baseline / path.name).write_bytes(path.read_bytes())
    data = report.write(tmp_path, claims, baseline)
    assert (tmp_path / "office.json").is_file() and "未検証" in (tmp_path / "office.md").read_text()
    assert len(data["rows"]) == 84 and not data["complete"]
    assert data["totals"]["ci"]["未測定"] == data["totals"]["target"]["分母"] == 84
    assert all(row["guide"] or row["outside"] for row in data["rows"])
    assert all(row["commands"] for row in data["rows"] if row["issue"] >= 461)
    assert data["totals"]["target"]["未測定"] == 84
    for row in data["rows"]:
        if row["issue"] == 463 and row["ac"] == 1:
            assert row["desktop"] == ("不合格" if any(r["usable"] for r in row["observations"]) else "未測定")
    observed = json.loads((MEASURED / "formulas.json").read_text())["observations"]
    assert observed["expressions"] == list(CASES) and observed["operators"] == len(OPERATORS)
    calc = calculator()
    for i, (expr, value) in enumerate(zip(CASES, observed["results"], strict=True), 1):
        actual = evaluate(calc, expr)
        if i in observed["matched"]:
            assert equivalent(value, actual)
        else:
            assert dict(index=i, formula=expr, app=actual, excel=value) in observed["different"]
    assert len(observed["matched"]) == 96 and len(observed["different"]) == 6
    assert {entry["excel"] for entry in observed["different"]} == {"#NAME?"}
    assert {entry["formula"].split("(")[0] for entry in observed["different"]} == {
        "XLOOKUP",
        "XMATCH",
        "TEXTSPLIT",
        "TEXTBEFORE",
        "TEXTAFTER",
    }
    absent = tmp_path / "absent"
    absent.mkdir()
    empty = report.assemble(claims, {}, absent)
    assert empty["totals"]["desktop"]["未測定"] == 84 and not empty["complete"]
    test = data["rows"][0]["test"]

    def case(node, status):
        return f'<testcase><properties><property name="nodeid" value="{node}" /></properties>{status}</testcase>'

    path = tmp_path / "tests.xml"
    path.write_text(
        "<testsuite><testcase/>"
        + case(test + "[1]", "<failure/>")
        + case(test + "[2]", "")
        + case("a", "<skipped/>")
        + case("b", "<error/>")
        + case("c", "")
        + "</testsuite>"
    )
    assert report.junit(path) == {test: "不合格", "a": "未測定", "b": "不合格", "c": "合格"}
    desktop = dict(
        product="Microsoft 365",
        language="ja-JP",
        version="仮の版",
        utc="2026-12-01T00:00:00Z",
        Word=dict(build=1, language=1041),
        wordFont="游明朝",
    )
    probe = dict(
        issue=471,
        ac=1,
        format="docx",
        standard="Transitional",
        parts=["officeDocument", "新部品"],
        operations=["取込", "編集", "出力", "再取込"],
        name="検体",
        success=True,
        mode="編集可能",
        complete=True,
    )
    receipt = dict(
        kind="実機",
        system="Windows",
        suite="fixture",
        code=report.inputs(),
        observations=dict(desktop=desktop, checks=[probe], files={"fixture": "ab" * 32}),
    )
    for kind, valid in (("実機", True), ("代替ソフト", False), ("エミュレーション", False)):
        (absent / "sample.json").write_text(json.dumps(receipt | {"kind": kind}))
        records, samples = report.measurements(absent)
        assert records[0]["target"] is valid and samples[1]["grade"] == "未検証"
        assert (samples[0]["grade"] == "編集可能") is valid
        assert report.outcome(records, True) == "未測定"
    for change, valid in [
        ({"product": "O365BusinessRetail"}, True),
        ({"product": "HomeBusiness2019Retail"}, False),
        ({"language": "en-US"}, False),
        ({"utc": "不正"}, False),
    ]:
        updated = receipt["observations"] | {"desktop": desktop | change}
        (absent / "sample.json").write_text(json.dumps(receipt | {"observations": updated}))
        assert report.measurements(absent)[0][0]["target"] is valid
    target = absent / "microsoft365"
    target.mkdir()
    (target / "sample.json").write_text(json.dumps(receipt))
    native = [r for r in report.measurements(absent)[0] if r["target"]]
    assert len(native) == 1 and native[0]["evidence"] == "microsoft365/sample.json" and not native[0]["complete"]
    (target / "sample.json").write_text(json.dumps(receipt | {"code": "旧版"}))
    assert not report.recorded(desktop["utc"], {"fixture": "識別子"})
    assert report.outcome(report.measurements(absent)[0], True) == "未測定"
    with monkeypatch.context() as local:
        local.chdir(tmp_path)
        out = Path("build/evidence")
        out.mkdir(parents=True)
        (out.parent / "tests.xml").write_bytes(path.read_bytes())
        stale = report.write(out, claims, absent)
        assert stale["totals"]["ci"]["不合格"] == 1 and stale["totals"]["desktop"]["未測定"] == 84
        summary = (out / "office.md").read_text()
        assert "検体［旧記録］" in summary and "検体［未測定］" in summary
    for name in report.TRIALS:
        example = json.loads((baseline / (name + ".json")).read_text())
        with expected_error(ValueError, match="日本語版 Microsoft 365"):
            office_trials.target_build(example)
    with expected_error(ValueError, match="不足"):
        office_trials.target_build(receipt | {"suite": "word"})
    with expected_error(ValueError, match="Windowsの実機"):
        office_trials.target_build(receipt | {"system": "Mac"})
    verify_scope(report, baseline, claims, monkeypatch)

    monkeypatch.setitem(report.IMPLEMENTATION, 455, "missing")
    with expected_error(ValueError, match="実装"):
        report.assemble(claims, {}, absent)
