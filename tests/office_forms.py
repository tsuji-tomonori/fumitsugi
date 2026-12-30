"""入力用と記入済みの版を作り分ける合成申請書。"""

from base64 import b64encode

from packages.model.src import office_form
from packages.model.src.office_create import document
from packages.model.src.office_workspace import opened
from tests.office_fixtures import edit, png


def application(*, filled=False, protect=True, history=False):
    labels = ["申請者", "理由", "確認済", "申請日", "訪問先", "領収書", "明細"]
    d = opened(
        document(
            [(1, "旅費申請書"), (0, "申請日までに記入"), *((0, label + "　") for label in labels), (0, "以上")]
        ),
        "docx",
    )
    for idx, (kind, label) in enumerate(zip(office_form.KINDS, labels, strict=True), 3):
        d = edit(
            d,
            "addControl",
            idx,
            label,
            type=kind,
            required=int(idx in [3, 6]),
            prompt="記入してください",
            list="国内\n海外",
        )
    if history:
        d = edit(d, "comment", 2, "申請者甲の非公開の指摘")
        d = edit(d, "header", 1, "手続要領　第7版", story="header")
    if protect:
        d = edit(d, "restrict", "-", type="forms")
    if filled:
        for idx, val in enumerate(
            ["申請者甲", "取引先を訪問", "1", "2026-12-23", "国内", b64encode(png()).decode(), "旅費\n宿泊"], 1
        ):
            d = edit(d, "controlImage" if idx == 6 else "control", idx, val, b=1, color="AA0033")
    return d


def agreement(kind):
    d = opened(document([(1, "定型文"), (0, "旧規程")]), "docx")
    d = edit(d, "restrict", "2" if kind == "readOnly" else "-", type=kind)
    if kind == "readOnly":
        return edit(d, "paragraph", 2, "旧申請書")
    if kind == "comments":
        return edit(d, "comment", 2, "要確認")
    return edit(d, "propose", 2, "新", old="旧")


RECIPIENTS = """氏名,敬称,郵便番号,住所,日付,金額,区分,選択,内線
佐藤春,様,0030012,北海道札幌市,2026-12-23,3500,本社,対象,秘密1
佐藤冬,,0123456,秋田県横手市,2026-12-24,2700,支社,対象,秘密2
除外氏名,,0340001,住所除外,2026-12-25,3000,支社,除外,秘密3
田中秋,先生,0010001,北海道小樽市,2026-12-26,4500,本社,対象,秘密4
佐藤春,様,0030012,北海道札幌市,2026-12-23,3500,本社,対象,秘密5"""
SELECTED = dict(where="選択", equals="対象", unique="氏名", duplicates="first", sort="日付", order="desc")
ADDRESS = "〒{{郵便}}　{{住所}}\n{{宛名}} {{敬称}}"


def mail_rows():
    return [line.split(",") for line in RECIPIENTS.splitlines()]


def letters(layout="letter", output="docx", bundle="batch"):
    from packages.model.src import office_merge as merge
    from packages.model.src.office_create import blank

    template = merge.LETTER if layout == "letter" else ADDRESS
    doc = edit(opened(blank("docx"), "docx"), "mergeFields", "1", template, action="replace")
    rules = merge.EXAMPLE if layout == "letter" else "\n".join(merge.EXAMPLE.splitlines()[:3])
    batch = merge.prepare(
        doc, "*", mail_rows(), "合成", rules, dict(layout=layout, output=output, bundle=bundle, **SELECTED)
    )
    return doc, batch
