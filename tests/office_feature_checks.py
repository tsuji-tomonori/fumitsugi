"""実機・独立読取・文継から得た値を、検体別に固定した期待値と比較する。"""

from packages.model.src import (
    office_bibliography,
    office_equation,
    office_footnotes,
    office_form,
    office_typography,
    office_word_chart,
)
from packages.model.src.office_workspace import opened
from tests import office_word_returns
from tests.office_fixtures import edit


def sample(issue, ac, name, success, parts="officeDocument", *, editable=False, fmt="docx", mode="未検証"):
    return dict(
        issue=issue,
        ac=ac,
        name=name,
        success=bool(success),
        format=fmt,
        parts=parts.split(),
        operations=["取込", "表示", "編集", "出力", "再取込"] if editable else ["表示", "出力"],
        mode="編集可能" if editable else mode,
        standard="Transitional",
    )


def word_returned(folder, outputs):
    documents = {key: opened((folder / (key + "-returned.docx")).read_bytes(), "docx") for key in outputs}
    assert not any(d.pkg.locked or d.pkg.unknown for d in documents.values())
    form = documents["form"]
    grid = documents["drawings"].view("1:")["illustrations"]
    controls = {
        key: [r["value"] for r in office_form.describe(documents[key])["controls"]]
        for key in ("controls", "filled", "instance")
    }
    reverted = edit(documents["track"], "reject", "*")
    formulas = office_equation.describe(documents["equations"], documents["equations"].lines)
    return dict(
        **office_word_returns.inspect(documents),
        documents=len(documents),
        style=office_typography.inspect(documents["fonts"], "1", {"span": "1:2"})["format"]["size"],
        tableSum=form.lines[max(form.lines) - 3],
        figures=[r["text"] for r in grid],
        alternative=documents["images"].view("1:")["illustrations"][0]["alt"],
        graph=[s["values"] for s in office_word_chart.data(documents["graph"], 1)["chart"]["series"]],
        tracked=[len(documents[k].review.changes) for k in ("track", "choice")],
        rejected=reverted.lines[2],
        controls=controls,
        notes=[item["text"] for item, _, _ in office_footnotes.entries(documents["note"])],
        sourceStyles=[office_bibliography.describe(documents[key])["style"] for key in ("cite", "cite-index")],
        matrix=formulas[-1]["formula"],
        outline=documents["outline"].lines[2],
        exception=documents["readonly"].lines[2],
        receiver=documents["mail-letter"].lines[2],
        template=documents["mail-template"].lines[2],
        pasted=documents["text"].lines[7],
        art=documents["artcheck"].lines[3],
    )


def check_word(observations):
    p = observations["desktop"]
    q = observations["returned"]
    page = observations["printComparison"]
    valid = observations["sdk"]["validations"]
    yield sample(
        459,
        2,
        "Wordの入力・編集結果と再保存ファイルの構造",
        valid.keys() == observations["files"].keys() and not any(row["count"] for row in valid.values()),
    )
    yield sample(
        471,
        1,
        "Wordで保存した文書25件の再取込",
        q["documents"] == 25
        and p["Word"]["language"] == 1041
        and len(set(p["wordSaved"])) == q["documents"]
        and q["pasted"] == "経費確認改訂済"
        and p["lines"][6] == "経費照合改訂済",
        editable=True,
    )
    yield sample(
        471,
        3,
        "本文追記後もSmartArt、WordArt、SVGの図版を保持",
        p["artShapes"] == [2, 1] and p["smart"] == "経理" and p["effect"] == "旅費" and q["art"] == "追記",
        "drawing",
        mode="変更せず保持",
    )
    style = q["format"]
    yield sample(
        472,
        1,
        "和欧フォントと複合書式",
        p["character"] == ["游明朝", "Calibri", 11.5, -1, -1, 3, -1, -1, 2, 7]
        and p["revisedFormat"][0] == style["size"] == 14
        and [style[k] for k in ("eastAsia", "ascii", "b", "i", "u", "strike", "vertAlign", "spacing", "highlight")]
        == ["游明朝", "Calibri", True, True, "double", True, "superscript", "40", "yellow"],
        "officeDocument",
        editable=True,
    )
    yield sample(
        472,
        2,
        "字下げ、段落間隔と行送り",
        p["paragraph"][:7] == [3, 20, -10, 12, 6, 9, 18]
        and p["paragraph"][-1] >= 2
        and p["revisedFormat"][1] == 12
        and [style[k] for k in ("jc", "left", "hanging", "right", "before", "after", "line", "lineRule")]
        == ["both", "400", "200", "240", "120", "240", "360", "exact"],
        editable=True,
    )
    yield sample(
        472,
        3,
        "見出しの一括変更と直接指定",
        p["styles"] == ["条見出し"] * 2 and p["sizes"] == [[16, 13], [18, 13]] and q["style"] == 18,
        "styles",
        editable=True,
    )
    positions = {r["position"]: r["distance_mm"] for r in page["positions"]}
    ja = q["japanese"]
    layout = q["layout"]
    before, after = p["pageSetup"][:3], p["pageSetup"][3:]
    changed = {
        (473, 1): p["spacing"][::2] == [-1, 0, 2] and ja["spacing"] is False and ja["pages"] == 2,
        (473, 2): p["spacing"][1:4:2] == [3, 1]
        and ja["marks"] == ["dot", "circle"]
        and ja["vertical"]
        and ja["ruby"] == ["文継", "ふみつぎ"],
        (474, 1): abs(before[0] - 70.85) < 0.1
        and abs(after[0] - 76.55) < 0.1
        and abs(layout["top"] - after[0]) < 0.1
        and layout["sizes"] == [[595, 842]] * 3 + [[842, 595]],
        (474, 2): before[1] == "出張規程"
        and after[1] == "旅費規程"
        and layout["body"][-2:] == ["旅費規程", "1 / 4"]
        and layout["ending"] == ["横別表", "偶数 2"]
        and layout["watermark"] == "確認中",
        (474, 3): before[2] == 0
        and after[2:] == [-1, 4]
        and layout["kept"]
        and layout["pages"] == 4
        and "五日前に申請" in layout["body"],
    }
    for issue, ac, name, labels in [
        (473, 1, "横書きの括弧と和欧間隔", ("括弧", "和欧")),
        (473, 2, "縦書き通知のルビ、縦中横、圏点", ("社名", "日付", "圏点")),
        (474, 1, "表紙・本文・別表の用紙と向き", ("表紙", "横別表")),
        (474, 2, "ヘッダー・フッター・透かし・偶数ページ", ("ヘッダー", "フッター", "透かし", "偶数ページ")),
        (474, 3, "WordとPDFの見出し・本文の位置", ("見出し", "本文")),
    ]:
        delta = max(positions[k] for k in labels)
        yield sample(
            issue,
            ac,
            f"{name}（最大差 {delta:g} mm）",
            page["countsMatch"] and delta <= 2 and page["sectionLayout"][0] == 3 and changed[issue, ac],
            editable=True,
        )
    outline = q["outlineInfo"]
    yield sample(
        475,
        1,
        "多段階番号と再開始",
        p["outlineLabels"] == ["第1章", "第1条", "第2章", "第1条", "(1)", "ア"]
        and outline["titles"] == ["第3章", "第1条", "第4章", "第1条", "(1)", "ア"],
        "numbering",
        editable=True,
    )
    yield sample(
        475,
        2,
        "移動した章のブックマークとリンク",
        p["links"] == ["Travel"]
        and p["outlineBookmark"] == ["旅費", 2]
        and outline["targets"] == ["出張旅費"]
        and outline["references"] == ["申請書は出張旅費", "申請ページ2", "番号第3章"],
        editable=True,
    )
    yield sample(
        475,
        3,
        "目次・図表目次・索引の更新",
        p["outlineTables"][:3] == [1] * 3
        and p["beforeContents"].strip() == p["afterContents"].strip()
        and p["afterContents"].splitlines()[0] == "第1章 旅費\t2"
        and p["references"][:3] == ["旅費", "2", "第1章"]
        and p["revisedRefs"][:3] == ["出張旅費", "2", "第3章"]
        and q["outline"] == "第3章 出張旅費\t2"
        and p["revisedContents"].strip().splitlines() == outline["contents"],
        editable=True,
    )
    yield sample(
        476,
        1,
        "表の行追加と合計の再計算",
        p["formRows"] == 28
        and p["formTotal"] == "325"
        and p["formAfter"] == [29, "330"]
        and q["tableSum"] == "330",
        editable=True,
    )
    cells = q["cells"]
    yield sample(
        476,
        2,
        "結合セルの幅と表スタイル、分割後の再編集",
        p["formStyle"]
        and abs(sum(p["formGrid"][1:]) - p["formGrid"][0]) < 0.1
        and abs(sum(p["splitWidths"][1:]) - p["splitWidths"][0]) < 0.1
        and [round(x * 20) for x in p["splitWidths"][1:]] == cells["widths"][-2:] == [2211, 2211]
        and cells["split"] == ["東京で会議に出席", "済"]
        and cells["changed"] == "校正済",
        editable=True,
    )
    rows = page["tablePositions"]
    yield sample(
        476,
        3,
        "3ページ帳票の26行と見出し行",
        p["formPages"] == 3
        and p["formHeading"] == -1
        and cells["heading"]
        and cells["pages"] == 3
        and cells["rows"] == 29
        and cells["merged"] == [[0, 0, 1, 0], [0, 1, 0, 2]]
        and cells["nested"] == 2
        and cells["sumField"] == ["=SUM(ABOVE)"]
        and len(rows) == 26
        and all(r["wordPage"] == r["pdfPage"] and max(r["anchor_mm"], r["ink_mm"]) <= 2 for r in rows),
        editable=True,
    )
    a, b = p["images"], p["images-after"]
    yield sample(
        477,
        1,
        "行内画像の代替テキストと折返し5種の位置",
        a["inline"] == b["inline"] == 1
        and len(a["floating"]) == 5
        and [r[2:] for r in a["floating"]] == [r[2:] for r in b["floating"]]
        and a["pages"] == 1
        and b["pages"] == 2
        and q["alternative"] == "再確認",
        "image",
        editable=True,
    )
    yield sample(
        477,
        2,
        "接続線、グループとテキストボックス",
        p["connector"] == [-1, -1]
        and p["members"] == 2
        and p["inBox"] == ["照合\r", 13]
        and "確認済" in q["figures"][0]
        and "可決" in q["figures"][1],
        "drawing",
        editable=True,
    )
    yield sample(
        477,
        3,
        "埋め込み元の更新と系列の再取込",
        not p["linked"]
        and p["graphCell"] == 4000
        and p["seriesAfter"] == [2000, 4500]
        and q["graph"] == [["2000", "4500"], ["3000", "1000"]],
        "chart",
        editable=True,
    )
    yield sample(
        478,
        1,
        "一部採用した変更とコメント対象",
        p["trackScope"] == p["choiceScope"] == "5営業日"
        and p["accepted"] == [0, "締切日を確認", "5営業日"]
        and q["accepted"]["comments"] == [["締切日を確認", True, False]],
        "comments",
        editable=True,
    )
    yield sample(
        478,
        2,
        "変更8件の採否と復元",
        p["trackKinds"] == [2, 1, 2, 1, 14, 3, 15, 1]
        and p["choiceKinds"] == [3]
        and p["trackEnd"][-1] == 0
        and q["tracked"] == [8, 1]
        and "3営業日" in q["rejected"]
        and q["accepted"]["pending"] == 0
        and q["accepted"]["lines"] == ["申請は5営業日前まで", "交通費は領収書を添付", "大阪", "4000"],
        editable=True,
    )
    yield sample(
        479,
        1,
        "脚注の再採番と本文の再編集",
        p["note-beforeReference"] == "2"
        and p["noteReference"] == "1"
        and q["notes"][0] == "領収書の添付を確認"
        and p["noteEndnote"] == "補足資料",
        "footnotes",
        editable=True,
    )
    yield sample(
        479,
        2,
        "APA・IEEEで2か所の引用と文献一覧を更新",
        q["sourceStyles"] == ["APA", "IEEE"]
        and all(
            p[key + "Sources"] == 1
            and "12" in p[key + "Text"][0]
            and "18" in p[key + "Text"][1]
            and "旅費" in p[key + "Text"][2]
            and "14" in p[key + "Revised"]
            and p[key + "Revised"] == q["citations"][i][0]
            and p[key + "Text"][1] == q["citations"][i][1]
            for i, key in enumerate(("cite", "cite-index"))
        ),
        editable=True,
    )
    yield sample(
        479,
        3,
        "9式のうち行列の要素を再編集",
        p["equations"] == 9 and q["matrix"] == ["matrix", [["1", "2"], ["9", "4"]]],
        editable=True,
    )
    yield sample(
        480,
        3,
        "書式の引継ぎとテキスト貼付",
        p["pasted"] == [-1, -1, -1, 1, 14, 1]
        and p["destination"] == [-1, 0]
        and p["levels"] == [1, 10, 2, 10, 10, 3, 10, 10, 10]
        and p["lines"][6] == "経費照合改訂済"
        and q["pasted"] == "経費確認改訂済"
        and q["pastedStyle"] == [True, True, True, "single", 14, "center"],
        editable=True,
    )
    yield sample(
        481,
        1,
        "WordのDOTXから2件を作成し、一方だけの記入と原本を照合",
        p["templateCount"] == 7
        and p["templateVersion"] == "7.2"
        and p["templateProtection"] == 2
        and p["templateEdited"] == "独立した申請書"
        and p["secondWaiting"]
        and p["templateUnchanged"],
        fmt="dotx",
        mode="変更せず保持",
    )
    yield sample(
        481,
        1,
        "文継で作ったDOCXの入力欄と保護をWordで再編集",
        p["waiting"]
        and p["instanceProtection"] == 2
        and q["controls"]["instance"][:4] == ["申請者丙", "", "0", "2026-12-31"],
        editable=True,
    )
    yield sample(
        481,
        2,
        "7種の入力欄と繰返し明細",
        p["controls"]["types"] == [1, 0, 8, 6, 4, 2, 9]
        and p["controls"]["rows"] == 1
        and p["filled"]["rows"] == 2
        and q["controls"]["controls"][:5] == ["申請者乙", "", "0", "2026-12-30", "海外"],
        editable=True,
    )
    yield sample(
        481,
        3,
        "例外範囲と編集制限4種",
        p["readonly"]["exceptions"] == 1
        and p["readonly"]["protected"] == 0
        and q["exception"] == "新申請書"
        and q["restricted"] == ["readOnly", "forms", "forms"]
        and q["exceptions"] == [2]
        and [p[k]["protection"] for k in ("tracked", "comments", "filled", "readonly")] == [0, 1, 2, 3],
        "settings",
        mode="変更せず保持",
    )
    yield sample(
        482,
        1,
        "差し込み用の列と並び順",
        len(p["fields"]) == 7
        and "«宛名»" in q["template"]
        and p["mail-template"]["revised"] == "研修会のご案内"
        and q["regenerated"]
        == [
            "田中秋 先生",
            "研修会のご案内",
            "参加費　4,500円",
            "佐藤冬 様",
            "研修会のご案内",
            "参加費　2,700円",
            "佐藤春 様",
            "研修会のご案内",
            "参加費　3,500円",
        ],
        editable=True,
    )
    yield sample(
        482,
        2,
        "ラベル・封筒のページ寸法と宛先",
        all(
            abs(a - b) < 1
            for name, expected in (("mail-label", (255, 156)), ("mail-envelope", (666, 340)))
            for a, b in zip(p[name]["size"], expected, strict=True)
        )
        and p["mail-label"]["rows"] == p["mail-envelope"]["rows"]
        and q["mail"]["mail-label"]["sizes"] == [[255, 156]] * 3
        and q["mail"]["mail-envelope"]["sizes"] == [[666, 340]] * 3
        and all(
            item["names"] == ["田中夏 先生", "佐藤冬 様", "佐藤春 様"]
            and item["addresses"]
            == ["〒001-0001　北海道小樽市", "〒012-3456　秋田県横手市", "〒003-0012　北海道札幌市"]
            for item in q["mail"].values()
        ),
        editable=True,
    )
    yield sample(
        482,
        3,
        "3件分の確定文書に接続や差し込み命令を残さない",
        all(
            p[name]["pages"] == 3
            and not p[name]["fields"]
            and not p[name]["state"]
            and not q["mail"][name]["fields"]
            and not q["mail"][name]["external"]
            and not q["mail"][name]["leak"]
            and p[name]["revised"] == q["receiver"] == "田中夏 先生"
            and not any("秘密" in r[1] or "除外" in r[1] for r in p[name]["rows"])
            for name in ("mail-letter", "mail-envelope", "mail-label")
        ),
        editable=True,
    )
