"""Excelで保存し直した合成台帳を文継で再編集し、元の値・配置・部品と照合する。"""

from packages.model.src.office_notes import notes_view
from packages.model.src.office_workspace import opened
from tests import office_excel_returns
from tests.office_feature_checks import sample
from tests.office_fixtures import edit
from tests.office_workbooks import preview


def again(folder):
    def book(name):
        return opened((folder / (name + "-returned.xlsx")).read_bytes(), "xlsx")

    def numbers(b, sheet, area):
        return [int(row[0]) for row in b.projection(sheet, area)]

    def cache(b, index, n):
        root = b.pkg.trees[f"xl/charts/chart{index}.xml"]
        return [int(x.text) for x in root.findall(".//{*}val/{*}numRef/{*}numCache/{*}pt/{*}v")[:n]]

    rows = edit(book("rows"), "table", "旅費明細", "営業\t7月\t1\t500", action="append")
    pivot = edit(book("pivot"), "cell", "C3", 2, type="number")
    charts = edit(book("charts"), "cell", "C3", 2, type="number")
    created = edit(book("native-charts"), "cell", "C3", 75, type="number")
    local = book("local")
    local = edit(local, "query", "H1:I5", cells=preview(local, "H1:I5")["cells"])
    analysis = edit(book("analysis"), "cell", "A1", 650, type="number")
    manual = edit(book("manual"), "recalculate", "-")
    dynamic = book("dynamic")
    notes = notes_view(book("notes"), "表")
    return dict(
        **office_excel_returns.inspect(book),
        total=numbers(rows, "明細", "E7")[0],
        pivot=[numbers(pivot, "集計", r)[0] for r in ("B6", "B15")],
        charts=[cache(charts, i, 2) for i in (1, 2)],
        created=cache(created, 1, 4),
        notes=[[n["kind"], n["target"], n.get("resolved")] for n in notes],
        linked=notes[1]["id"] == notes[2]["parent"],
        local=numbers(local, "集計", "I2:I3"),
        sensitivity=numbers(analysis, "売上", "I2:I3"),
        manual=numbers(manual, "台帳", "B1")[0],
        named=numbers(book("named"), "名簿", "A1:A2"),
        rich=numbers(book("rich"), "本文", "C1")[0],
        independent=numbers(book("native-template"), "旅費", "C1")[0],
        template=numbers(book("template"), "旅費", "C1")[0],
        rules=numbers(book("rules"), "明細", "C1")[0],
        restored=numbers(book("grouped"), "提出用", "B1")[0],
        retained=[dynamic.formulas.get(("計算", k)) for k in ("G1", "I1", "J1", "J2")],
        unsupported=dynamic.pkg.unknown,
    )


def page_matches(key, item):
    pages = item["app"]["pages"]
    count = 2 if key == "portrait" else 1
    return (
        len(pages) == item["preview"] == count
        and pages == item["excel"]["pages"]
        and all(
            page["mm"] == ([210, 297] if count == 2 else [297, 210])
            and page["title"] == 1
            and page["details"] == 40 // count
            for page in pages
        )
        and [int(n) for page in pages for n in page["numbers"]] == list(range(1, 41))
    )


def array_positions(order):
    """配列の起点・展開先・シートを照合し、Excelが s 属性を付けた位置を返す。"""
    if not order:
        return None
    cells = order["chain"]
    first = order["formulas"].get("G1")
    if first not in {"G1:H3", "G1:H1"} or order["formulas"] != {"G1": first, "J1": None, "I1": "I1", "J2": "J2"}:
        return None
    expected = [f"{col}{i}" for col in "GH" for i in range(1, int(first[-1]) + 1)] + ["I1", "J1", "J2"]
    if any(c.get("i") != "1" or "r" not in c for c in cells):
        return None
    anchors = sorted(c["r"] for c in cells if c.get("a") == "1")
    refs = sorted(c["r"] for c in cells if c.get("a") != "1")
    if anchors != ["G1", "I1", "J2"] or refs != sorted(expected):
        return None
    return {i for i, c in enumerate(cells, 1) if c.get("s") == "1"}


def ledger_positions(order):
    """同じ台帳でも Excel が集計の B1 に l と s のいずれを付けるかは保存ごとに変わる。"""
    if (
        not order
        or order.get("cells") != 10002
        or not all(order.get(k) for k in ("formulas", "cache", "references"))
    ):
        return None
    first = {"i": "2", "r": "B1"}
    last = {"i": "3", "r": "B1", "s": "1"}
    if order.get("totals") == [first | {"l": "1"}, last]:
        return {10002}
    if order.get("totals") == [first | {"s": "1"}, last]:
        return {10001, 10002}
    return None


def sdk_differences(records, order=None):
    font = (
        "Sch_UnexpectedElementContentExpectingComplex",
        "/xl/styles.xml",
        "/x:styleSheet[1]/x:fonts[1]/x:font[1]",
    )

    def graph(n):
        return {
            (code, f"/xl/charts/chart{n}.xml", "/c:chartSpace[1]/c:chart[1]/c:extLst[1]/c:ext[1]")
            for code in ("Sch_UndeclaredAttribute", "Sch_InvalidElementContentExpectingComplex")
        }

    def fallback(n):
        return (
            "Sem_UniqueAttributeValue",
            "/xl/drawings/drawing1.xml",
            f"/xdr:wsDr[1]/xdr:twoCellAnchor[{n}]/mc:AlternateContent[1]/mc:Fallback[1]/xdr:sp[1]/xdr:nvSpPr[1]/xdr:cNvPr[1]",
        )

    def chain(n):
        return ("Sem_MissingIndexedElement", "/xl/calcChain.xml", f"/x:calcChain[1]/x:c[{n}]")

    prior = {
        "source.xlsx": graph(1),
        "charts.xlsx": graph(1) | graph(2) | {fallback(2)},
        "pivot.xlsx": graph(1) | {fallback(2)},
        "openpyxl.xlsx": {font},
        "large-original.xlsx": {font},
        "source.xltx": {font},
        "xl-native.xlsx": {chain(2)},
        "native-charts-returned.xlsx": {fallback(13)},
    }
    for original, names in [
        ("pivot.xlsx", "pivot-update pivot-returned"),
        ("source.xlsx", "months groups months-update groups-update"),
        ("charts.xlsx", "charts-edit charts-returned"),
        ("openpyxl.xlsx", "rows named grouped append trim"),
        ("large-original.xlsx", "large"),
        ("source.xltx", "template"),
        ("native-charts-returned.xlsx", "bars-returned bars-app line-app bars-final line-final"),
        ("xl-native.xlsx", "analysis-returned"),
    ]:
        for stem in names.split():
            prior[stem + ".xlsx"] = prior[original]
    for file, report in records.items():
        if file in {"array-control.xlsx", "dynamic-returned.xlsx", "baseline.xlsx", "recalculated.xlsx"}:
            if file in {"baseline.xlsx", "recalculated.xlsx"}:
                positions = ledger_positions((order or {}).get(file.removesuffix(".xlsx")))
            else:
                positions = array_positions((order or {}).get(file))
            if positions is None:
                yield file
                continue
            prior[file] = {chain(n) for n in positions}
        hits = {(r["id"], r["part"], r["position"]) for r in report["locations"]}
        if len(hits) != report["count"] or hits != prior.get(file, set()):
            yield file


def check_excel(record):
    def book(issue, ac, title, success, parts="worksheet", **opts):
        return sample(issue, ac, title, success, parts, fmt="xlsx", **opts)

    p = record["desktop"]
    q = record["books"]
    r = record["returned"]
    reopened = record["reopened"]
    rows = p["TravelTable"]
    pivot = p["TravelPivot"]
    groups = p["TravelGroups"]
    chart = p["TravelCharts"]
    created = p["CreatedCharts"]
    analysis = p["TravelAnalysis"]
    results = record["sdk"]["validations"]
    yield book(
        459,
        2,
        "通常読込とSDKの追加指摘",
        results.keys() == record["files"].keys()
        and q["arrayControl"] == [6, 18, 11, 10]
        and not list(sdk_differences(results, record["order"]))
        and all(
            x["mode"] == "xlNormalLoad" and x["alerts"] and not x["readOnly"]
            for machine in (p, q, reopened["desktop"])
            for x in machine["normalOpen"]
        ),
    )
    yield book(
        461,
        1,
        "非表示・アウトライン・固定と再集計",
        q["tabs"] == ["提出用", 2, 7634192]
        and q["layout"][:3] == [True, 1, 21]
        and q["layout"][-2:] == [3, True]
        and q["restored"] == r["restored"] == 6500,
        "worksheet",
        editable=True,
    )
    yield book(
        461,
        2,
        "同名の定義・改名したシートとリンク",
        q["names"] == [2, 5, 10, "'東京''新 駅'!C1"] and q["after"] == [9, 10, 9] and r["named"] == [9, 10],
        editable=True,
    )
    yield book(
        461,
        3,
        "共有文字列のふりがなと部分書式",
        q["rich"] == ["東京", True, False, "トウキョウ", 5] and r["rich"] == 6,
        "sharedStrings",
        mode="変更せず保持",
    )
    yield book(
        462,
        3,
        "手動計算で入力後に旧値を維持してから再計算",
        q["manual"] == [-4135, 24, 24, 22] and r["manual"] == 22,
        editable=True,
    )
    yield book(
        463,
        2,
        "SEQUENCEとスピル参照の再計算",
        q["expanded"][:3] == ["1", "11", "36"] and q["shrunk"] == ["1", "3", "4"] and not r["unsupported"],
        "sheetMetadata",
    )
    yield book(463, 3, "LETとLAMBDAの再計算", q["expanded"][3:] == ["11", "10"])
    yield book(
        464,
        1,
        "ユーザー定義書式、縦書き、斜線",
        "#,##0" in q["format"][0]
        and q["format"][1:] == [-4166, True, "游ゴシック", True, -4119]
        and q["revisedRule"][0]
        and r["style"] == [True, True, True, True, "up"],
        "styles",
        editable=True,
    )
    yield book(
        464,
        2,
        "条件付き書式4件と数量の上下限",
        q["conditions"] == [2, 3, True, 2]
        and rows["valid"] == [False, True, True, False]
        and rows["bounds"] == ["1", "99", "1", "90"]
        and r["allowed"] == [False, True, True, False, True]
        and q["revisedRule"][1:] == ["=A2>1", False, 32768]
        and r["stop"] == ["0"]
        and r["rulesAfter"] == {"bar": 50, "barColor": "#117733", "fill": "#FF0000", "color": "#008000"},
        "worksheet styles",
        editable=True,
    )
    yield book(
        464,
        3,
        "保護されたブックとロック対象外の入力",
        q["protection"] == [True, True, False, True, "0", 2000] and r["template"] == 2500,
        mode="変更せず保持",
    )
    yield book(
        465,
        1,
        "計算列の改名・追記と合計",
        rows["name"] == "旅費明細"
        and rows["rows"] == 4
        and rows["total"] == 7000
        and rows["amountFormula"] == "=[@個数]*[@単価]"
        and rows["renamed"] == "=[@数量]*[@単価]"
        and r["total"] == 7500,
        "table",
        editable=True,
    )
    yield book(
        465,
        2,
        "営業の抽出と解除",
        rows["sales"] == 4000 and rows["cleared"] == 7000 and r["filters"] == [[6, 7000], [5, 4000], [6, 7000]],
        "table",
        editable=True,
    )
    yield book(
        465,
        3,
        "数式と転置した値・結合範囲",
        q["values"] == [2000, 9, 2000, 2, "$G$1:$H$1"] and q["changed"] == [20, 2000] and r["rules"] == 20,
        editable=True,
    )
    yield book(
        466,
        1,
        "ピボットの軸入替と再取込",
        pivot["count"] == 1 and pivot["swapped"] == [1, 2] and r["pivot"] == [6000, 6000],
        "pivotTable pivotCacheDefinition pivotCacheRecords",
        editable=True,
    )
    yield book(
        466,
        2,
        "年月・数値グループと連動先2件・日付フィルター",
        pivot["slicers"] == pivot["linked"] == 2
        and pivot["calculated"] == 1
        and pivot["first"] == [5000, 3000]
        and pivot["after"] == [3000, 3000]
        and groups["groups"][1] == groups["months"][1] == 7000,
        "slicer timeline pivotTable",
        editable=True,
    )
    yield book(
        466,
        3,
        "追記と削除後の再集計・集計値のみの配布",
        q["append"] == [1, 3, 7200, 7200]
        and q["trim"] == [1, 2, 6500, 6500]
        and q["selection"] == [1, 0, 6500]
        and q["appendRevised"] == [7700, 7700]
        and q["trimRevised"] == [7000, 7000]
        and r["caches"] == [[[7700, 7700], [7200, 7200]], [[7000, 7000], [6500, 6500]]],
        "pivotCacheRecords",
        editable=True,
    )
    yield book(
        467,
        1,
        "13種のグラフと第2軸・スパークライン",
        created["types"] == [51, 57, 52, 58, 65, 1, 5, 74, -4111, -4120, 15, 118, 119]
        and created["secondary"] == 2
        and created["spark"] == chart["spark"] == 1
        and chart["extended"] == [118, 119]
        and created["chartEdit"][:2] == ["ヒストグラム", "ウォーターフォール"]
        and created["chartEdit"][3:5] == ["訪問件数", "営業経費"]
        and all(
            reopened["first"][key][:3] == [kind, "訪問件数", "営業経費"]
            and reopened["desktop"][key][:3] == [code, "度数分布", "旅費増減"]
            and reopened["final"][key][:3] == [kind, "利用件数", "旅費増減"]
            for key, kind, code in (("bars", "縦棒", 51), ("line", "折れ線", 4))
        ),
        "chart chartEx",
        editable=True,
    )
    yield book(
        467,
        2,
        "系列・目盛・近似曲線・誤差範囲とピボット連動",
        created["trend"] == 1
        and created["error"]
        and created["after"] == [60, 70, 150, 50]
        and r["created"] == [60, 75, 150, 50]
        and chart["unit"] == 500
        and chart["pivotLinked"]
        and chart["pivotValues"] == chart["values"] == [4000, 3000]
        and r["charts"] == [[4000, 6000], [4000, 6000]],
        "chart",
        editable=True,
    )
    yield book(
        467,
        3,
        "セルに固定した図と代替テキスト",
        chart["alt"] == "新しい説明"
        and chart["position"] == "$H$4"
        and created["alt"] == "明細画像"
        and created["shapes"] == 15
        and created["chartEdit"][2] == "$N$6"
        and created["chartEdit"][5:] == ["$Q$6", "確認済み明細"]
        and all(
            reopened["first"][key][3:] == ["Q6:S8", "確認済み明細"]
            and reopened["desktop"][key][3:] == ["$O$7", "追記明細"]
            and reopened["final"][key][3:] == ["O7:Q9", "追記明細"]
            for key in ("bars", "line")
        ),
        "drawing",
        editable=True,
    )
    yield book(
        467,
        3,
        "図の移動と説明の変更後も画像データを保持",
        len(reopened["images"]) == 7 and len(set(reopened["images"])) == 1,
        "image",
        mode="変更せず保持",
    )
    yield book(
        468,
        1,
        "印刷設定、繰返し見出し、中央揃えとグリッド",
        all(
            p["TravelPrint"][key][:6] == [9, n, "$1:$1", "$A$1:$C$41", True, True]
            and [round(m * 25.4 / 72) for m in p["TravelPrint"][key + "Margins"]] == [18, 22]
            for n, key in enumerate(("portrait", "landscape"), 1)
        )
        and r["leftMM"] == [22, 22],
        editable=True,
    )
    yield book(
        468,
        2,
        "メモ・ブック内リンクとスレッドの保持",
        p["TravelNotes"]["note"] == "金額確認"
        and p["TravelNotes"]["location"] == "'表'!C3"
        and r["notes"]
        == [["note", "D3", None], ["thread", "C2", True], ["reply", "C2", False], ["link", "A1", None]]
        and r["linked"],
        "comments threadedComment hyperlink",
        mode="変更せず保持",
    )
    yield book(
        468,
        3,
        "縦2ページ・横1ページのPDF全40行",
        all(
            page_matches(key, record[stage][key])
            for key in ["portrait", "landscape"]
            for stage in ["printComparison", "reprinted"]
        ),
        editable=True,
    )
    yield book(
        469,
        3,
        "ローカル結合の入力をExcelで変更し、文継で再適用",
        q["local"] == [0, 0, 3000, 3000] and r["local"] == [4000, 3000],
        "table",
        editable=True,
    )
    yield book(
        470,
        1,
        "シナリオと感度表の再計算",
        analysis["regular"] == 1500
        and analysis["scenario"] == [4, 2000, 2800]
        and analysis["sensitivity"] == [2800, 2000, 2100]
        and analysis["revised"] == [1800, 2400]
        and r["sensitivity"] == [1950, 2600],
        editable=True,
    )
    yield book(
        470,
        2,
        "2セルのウォッチに感度表のセルを追加",
        analysis["watchCount"] == 2
        and analysis["newWatchCount"] == 3
        and r["monitors"] == ["売上!A3　1800", "売上!I3　2400", "確認!A1　1900"],
        editable=True,
    )
    yield sample(
        470,
        3,
        "ExcelのXLTXから2件を作成し、一方だけの変更・再取込と原本を照合",
        q["initialAmounts"] == [3, 1500, 3, 1500]
        and q["sourcePrint"] == [2, "$A$1:$C$1", "$B$1"]
        and q["sourceLocks"] == [True, True, False, "0"]
        and q["fromTemplate"] == r["independent"] == 3000
        and q["templateUnchanged"],
        fmt="xltx",
        mode="変更せず保持",
    )
    yield book(
        470,
        3,
        "文継で作ったXLSXの印刷範囲、定義名と入力欄",
        q["print"] == [2, "$A$1:$C$1", "$B$1"] and q["result"] == r["template"] == 2500,
        editable=True,
    )
