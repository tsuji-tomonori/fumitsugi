"""宛先の列と差し込みフィールドを、実データの出力前に照合する。"""

import base64

from components.controls import edit_button, view_button
from components.office_view import add, node, option, value
from components.ui import browser, t


def published(doc):
    table = doc.get("spreadsheet")
    if not table and (doc.get("office") or {}).get("format") != "xlsx":
        return
    with t.details():
        t.summary("差し込み印刷の宛先に使う版と表")
        t.p("文書ID　" + doc["document"])
        t.p("公開版ID　" + doc["id"])
        if table:
            for row in table["tables"]:
                t.p(
                    row["name"]
                    + "　表示シート　"
                    + "、".join(s["name"] for s in row["sheets"] if not s.get("hidden"))
                )
        if (doc.get("office") or {}).get("format") == "xlsx":
            t.p("Excel配布版のシート名は「公開範囲」です。")


def controls(editor):
    with t.div(id="office-mail", hidden=True):
        t.p("公開版のID・表名は文書の閲覧画面で確認できます。非表示の行列は使いません。メールは送信しません。")
        with t.div(id="office-mail-local"):
            t.label("宛先ファイル（CSV または .xlsx）", for_="office-mail-file")
            t.input(id="office-mail-file", type="file", accept=".csv,.xlsx")
        view_button("宛先の列と項目を確認", t, id="office-check-fields", on_click=editor.action("columns"))
        t.div(id="office-mappings")
        with t.details():
            t.summary("列との対応・条件の書き方")
            t.p("列名だけならそのまま差し込みます。表示は文字、郵便、日付、金額、敬称、条件から選べます。")
            t.p("敬称には空欄のときに使う語を指定します。条件は照合する値、一致した場合、その他の順で指定します。")
            t.pre(id="office-map-example")


def output(editor):
    edit_button(
        "確認した宛先の印刷物を取得",
        t,
        on_click=editor.action("mail-export"),
        id="office-mail-export",
        hidden=True,
    )


def fields():
    kind = value("option-type")
    node("mail-local").hidden = kind not in {"csv", "xlsx"}
    node("mappings").replaceChildren()
    for name, kinds in [
        ("document", {"native", "published"}),
        ("version", {"native", "published"}),
        ("table", {"native"}),
        ("sheet", {"native", "xlsx", "published"}),
        ("area", {"native", "xlsx", "published"}),
        ("encoding", {"csv"}),
    ]:
        item = node("option-" + name)
        item.parentElement.hidden = kind not in kinds
        item.disabled = kind not in kinds
    if kind == "published" and not value("option-sheet"):
        node("option-sheet").value = "公開範囲"


def select(kind, op):
    node("mail").hidden = kind != "mailMerge"
    node("mail-export").hidden = True
    node("mail-file").value = ""
    node("pdf").hidden = kind == "mailMerge"
    if kind == "mailMerge":
        fields()
        node("map-example").textContent = op["example"]
        node("value").placeholder = op["example"]
        node("value").rows = 6
    if kind == "mergeFields":
        node("value").placeholder = op["example"]
        node("value").rows = 7


def assign(data):
    parent = node("mappings")
    parent.replaceChildren()
    add(parent, "p", f"見出しの次から {data['rows']}件。表示方法は下の対応欄で指定できます。")
    for i, name in enumerate(data["fields"]):
        line = add(parent, "div", style="office-proof")
        label = add(line, "label", name)
        field = add(line, "select")
        field.id = "office-map-" + str(i)
        field.dataset.merge = name
        label.htmlFor = field.id
        option(field, "", "列を選択")
        for header in data["headers"]:
            option(field, header, header)
        if name in data["headers"]:
            field.value = name
    update()


def update():
    prior = {}
    for row in value("value").splitlines():
        key, sep, rest = row.partition("=")
        if sep:
            prior[key.strip()] = rest
    result = []
    for select in node("mappings").querySelectorAll("select"):
        key = str(select.dataset.merge)
        raw = prior.get(key, "")
        previous, sep, fmt = raw.partition("|")
        if not select.value and previous and any(str(v.value) == previous for v in select.options):
            select.value = previous
        result.append(key + "=" + str(select.value) + sep + fmt)
    node("value").value = "\n".join(result)


def changed(item):
    if value("operation") != "mailMerge":
        return
    node("mail-export").hidden = True
    if item.id == "office-option-type":
        fields()
    elif item.getAttribute("data-merge"):
        update()
    elif item.id in {
        "office-target",
        "office-mail-file",
        "office-option-document",
        "office-option-version",
        "office-option-sheet",
        "office-option-table",
        "office-option-area",
        "office-option-encoding",
    }:
        node("mappings").replaceChildren()


async def attach(payload):
    if value("option-type") not in {"xlsx", "csv"}:
        return
    file = node("mail-file").files.item(0)
    maximum = 500000 if value("option-type") == "csv" else 3000000
    if not file or not 0 < file.size <= maximum:
        raise ValueError(f"宛先ファイルを {maximum:,} バイト以内で選択してください。")
    raw = browser.Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
    payload["source"] = {"name": str(file.name), "data": base64.b64encode(raw).decode()}
