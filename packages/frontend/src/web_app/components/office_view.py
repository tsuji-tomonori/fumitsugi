"""選択範囲のセル、段落、指摘と変換前の差を描画する。"""

import components.office_text as office_text
from components.controls import dom_button
from components.office_charts import gallery
from components.ui import browser, office_limits, t

BLOCKS = {
    "ins": "挿入",
    "del": "削除",
    "moveFrom": "移動元",
    "moveTo": "移動先",
    "commentReference": "コメント",
    "footnoteReference": "脚注",
    "endnoteReference": "文末脚注",
    "field": "フィールド",
    "sectPr": "節区切り",
    "sdt": "入力欄",
    "hyperlink": "リンク",
    "bookmarkStart": "ブックマーク",
    "oMath": "数式",
    "ruby": "ルビ",
    "block": "表・埋め込み",
    "hidden": "非表示部分",
    "pict": "画像",
    "drawing": "図",
    "object": "オブジェクト",
    "tab": "タブ",
    "br": "改行・区切り",
    "cr": "改行",
    "rPrChange": "書式変更",
    "pPrChange": "段落変更",
    "sectPrChange": "節の変更",
}


def node(name):
    return browser.document.getElementById("office-" + name)


def value(name):
    return str(node(name).value)


def add(parent, tag, text="", style=""):
    item = browser.document.createElement(tag)
    item.textContent = text
    if style:
        item.className = style
    parent.appendChild(item)
    return item


def option(parent, key, label):
    add(parent, "option", label).value = key


def details(report):
    panel = node("report")
    panel.replaceChildren()
    summary = report["format"].upper()
    if report.get("standard"):
        summary += f" · {report['standard']} · {report['parts']}部品 · {report['bytes']:,}バイト"
    add(panel, "strong", summary + "　" + report.get("state", ""))
    if guide := report.get("guidance"):
        add(panel, "p", guide)
    if template := report.get("template"):
        add(panel, "pre", template)
    for item in report.get("dependencies", []):
        names = "、".join(item["destinations"]) or "出力先不明"
        last = item.get("last", "記録なし")
        add(panel, "p", f"{item['kind']}　{names}　{item['refresh']}　最終更新 {last}。{item['affects']}")
    if "sample" in report:
        add(
            panel,
            "pre",
            "保存値　" + ("　".join(x["ref"] + " " + x["value"] for x in report["sample"]) or "表示対象なし"),
        )
    if report.get("parts_by_type"):
        info = add(panel, "details")
        add(info, "summary", "部品と実機検証の範囲")
        add(info, "p", report["environment"])
        add(info, "p", "・".join(report["operations"]))
        parts = add(info, "ul")
        for row in report["parts_by_type"]:
            add(parts, "li", f"{row['kind']} {row['count']}件　{row['mode']}")
    if counts := report.get("counts"):
        add(panel, "p", "　".join(f"{reason} {count}件" for reason, count in counts.items()))
        items = add(panel, "ul")
        for item in report["findings"]:
            add(items, "li", f"{item['mode']}　{item['position']}　{item['reason']}　{item['remedy']}")
        if sum(counts.values()) > len(report["findings"]):
            add(panel, "small", "先頭150件を表示しています。")
    elif report.get("standard"):
        add(panel, "p", "取込を妨げる部品は検出されませんでした。実機未検証の機能を含みます。")


def target(parent, row, label, text, kind):
    button = dom_button("view", browser.document)
    button.dataset.officeTarget = row["target"]
    button.dataset.officeKind = kind
    button.setAttribute("aria-label", label)
    button.setAttribute("aria-pressed", "false")
    button.textContent = text
    parent.appendChild(button)
    return button


def decorate(button, cell):
    style = cell.get("style", {})
    if "color" in style:
        button.style.color = style["color"]
    if "fill" in style:
        button.style.backgroundColor = style["fill"]
    if style.get("b"):
        button.style.fontWeight = "700"
    if style.get("i"):
        button.style.fontStyle = "italic"
    if style.get("vertical"):
        button.style.writingMode = "vertical-rl"
    if style.get("wrap"):
        button.style.whiteSpace = "pre-wrap"
    if style.get("shrink"):
        button.style.fontSize = ".78rem"
    if style.get("icon"):
        button.textContent = style["icon"] + " " + cell["text"]
    if "bar" in style:
        button.style.backgroundImage = (
            f"linear-gradient(to right, {style['barColor']}66 {style['bar']}%, transparent 0)"
        )
    if style.get("diagonal"):
        direction = "right top" if style["diagonal"] == "up" else "right bottom"
        button.style.backgroundImage = (
            f"linear-gradient(to {direction}, transparent 49%, currentColor 50%, transparent 51%)"
        )
    if cell["locked"]:
        button.title += "（ロック）"


def grid(container, view):
    table = add(container, "table", style="office-grid")
    add(table, "caption", view["sheet"] + "　" + view["area"])
    header = add(add(table, "thead"), "tr")
    add(header, "th", "行・列")
    for cell in view["rows"][0]:
        add(header, "th", cell["target"].rstrip("0123456789")).scope = "col"
    body = add(table, "tbody")
    for i, row in enumerate(view["rows"]):
        line = add(body, "tr")
        add(line, "th", row[0]["target"].lstrip("ABCDEFGHIJKLMNOPQRSTUVWXYZ")).scope = "row"
        for j, cell in enumerate(row):
            td = add(line, "td")
            shown = cell["text"]
            label = cell["target"] + " " + (shown or "空白")
            button = target(td, cell, label, shown, "cell")
            button.title = cell["formula"] or label
            decorate(button, cell)
            button.tabIndex = -1 if i or j else 0
            button.dataset.row = str(i)
            button.dataset.col = str(j)
            if cell["hidden"]:
                button.classList.add("office-hidden")
                button.title += "（非表示）"
            if cell["formula"]:
                button.classList.add("office-computed")
            if cell["problem"]:
                button.classList.add("office-error")
                button.title = cell["problem"]


def paragraphs(container, view):
    office_text.navigation(node("navigation"), view, add, target)
    page = None
    section = container
    for item in view["rows"]:
        if item["page"] != page:
            page = item["page"]
            section = add(container, "section", style="office-page")
            add(section, "small", f"{page}ページ　{view['layout']}")
        label = "段落" + item["target"]
        button = target(section, item, label, "", "paragraph")
        add(button, "span", item["target"], "office-line")
        if number := item.get("number"):
            prefix = add(button, "strong", number["label"])
            prefix.title = f"リスト{number['list']}　階層{number['level']}"
        style = "office-heading" if item["level"] else "office-text"
        office_text.paragraph(button, item, style, add)
        if item["blocks"]:
            labels = dict.fromkeys(
                BLOCKS.get(k, "構造の変更") for k in item["blocks"] if k not in {"fldChar", "fldSimple"}
            )
            add(button, "small", " · ".join(labels))
    threads = node("threads")
    threads.replaceChildren()
    office_text.tables(threads, view["wordTables"], add, target)
    gallery(threads, view["illustrations"], add, target)
    office_text.references(threads, view, add, target)
    for item in view["footnotes"]:
        title = f"注{item['target']}　段落{item['paragraph']}　{item['label']} {item['number']}"
        target(threads, item, title, title + "　" + item["text"], "editFootnote")
    for kind, items in (("reply", view["comments"]), ("accept", view["changes"])):
        for entry in items:
            if kind == "reply":
                status = "解決済み" if entry["resolved"] else "コメント"
                if not entry["anchored"]:
                    status += "（参照先なし）"
                if entry["replyTo"] is not None:
                    status += f"（{entry['replyTo']}への返信）"
            else:
                status = BLOCKS.get(entry["type"], "表の変更")
            title = f"{status} {entry['id']}　{entry['author']}"
            button = target(threads, {"target": entry["id"]}, title, "", kind)
            add(button, "small", title + "　" + entry["date"][:10])
            add(button, "span", entry["text"])


def draw(result):
    view = result["view"]
    excel = "sheets" in view
    node("excel").hidden = not excel
    node("word").hidden = excel
    node("functions").hidden = not excel
    node("region").value = view["area"]
    panel = node("paper")
    panel.replaceChildren()
    node("threads").replaceChildren()
    if excel:
        node("navigation").hidden = True
        tabs = node("sheet")
        tabs.replaceChildren()
        for sheet in view["sheets"]:
            option(tabs, sheet, sheet + ("（非表示）" if sheet in view["hidden"] else ""))
        tabs.value = view["sheet"]
        summary = (
            f"{len(view['sheets'])}シート · {view['cells']:,}セル · 数式 {view['formulas']:,}件 · "
            f"ピボット {view['pivots']}件 · グラフ {view['charts']}件"
        )
        summary += " · " + ("1904年方式" if view["since1904"] else "1900年方式")
        if view["manual"]:
            summary += " · 手動計算"
        grid(panel, view)
        gallery(node("threads"), view.get("illustrations", []), add, target)
        for entry in view.get("notes", []):
            kind = entry["kind"]
            kind_label = {"note": "メモ", "thread": "コメント", "reply": "返信", "link": "内部リンク"}[kind]
            label = entry["target"] + "　" + kind_label + ("（解決済み）" if entry.get("resolved") else "")
            button = target(node("threads"), entry, label, entry["text"], "link" if kind == "link" else "note")
            if kind != "link":
                button.dataset.officeAction = (
                    "note" if kind == "note" else "reopen" if entry.get("resolved") else "reply"
                )
            add(button, "small", label + "　" + entry.get("author", ""))
    else:
        structure = view["structure"]
        summary = (
            f"{view['count']:,}段落 · {view['chars']:,}文字 · 表 {view['tables']}件 · "
            f"{structure['sections']}節 · スタイル {structure['styles']}件 · "
            f"画像 {structure['relationships'].get('image', 0)}件 · "
            f"コメント {view['threads']}件（未解決 {view['unresolved']}件） · 未処理の変更 {view['pending']}件"
        )
        paragraphs(panel, view)
    node("summary").textContent = summary
    node("history").textContent = "\n".join(
        f"{item['time'][:16].replace('T', ' ')} UTC　{item['actor']}　"
        + ("文書全体" if item["position"] == "*" else item["position"])
        for item in reversed(result["history"])
    )
    for action in ("undo", "redo", "original", "editable"):
        node(action).disabled = not result[action]
    node("publish-area").placeholder = "例　A1:B3" if excel else "例　1:20（1: は末尾まで）"
    details(result["report"])


def parameters(op):
    panel = node("options")
    panel.replaceChildren()
    panel.hidden = False
    node("value").placeholder = ""
    for spec in op["options"]:
        identifier = "office-option-" + spec["key"]
        group = add(panel, "div")
        add(group, "label", spec["label"]).htmlFor = identifier
        if spec["choices"]:
            field = browser.document.createElement("select")
            for key, label in spec["choices"].items():
                option(field, key, label)
        else:
            field = browser.document.createElement(
                "textarea" if spec["key"] == "list" and value("operation") == "addControl" else "input"
            )
            field.placeholder = spec["sample"]
            field.maxLength = 8192
        field.id = identifier
        field.dataset.option = spec["key"]
        group.appendChild(field)
        if value("operation") == "paragraphFormat":
            office_text.ruler(group, spec["key"], spec["label"], add)
    node("target-label").textContent = op["target"]
    node("value-label").textContent = op["value"]
    node("value-box").hidden = not op["value"]
    node("apply").textContent = "結果を確認" if op["analyze"] else "変更を保存"
    confirmations = {
        "mathPicture": "変換後の画像と編集の制限を確認",
        "compare": "文字の差分と競合を確認",
        "wordChart": "グラフに保存するデータを確認",
        "convertTable": "変換内容と失う書式を確認",
        "markdown": "原文と欠落箇所を確認",
        "replace": "置換件数を確認",
        "split": "分割結果を確認",
        "query": "出力範囲と集計結果を確認",
        "updateFields": "更新差分と参照切れを確認",
        "replaceTable": "差し替える明細を確認",
    }
    node("find").hidden = value("operation") not in confirmations
    node("find").textContent = confirmations.get(value("operation"), "結果を確認")
    node("analysis").textContent = ""
    node("substitute").replaceChildren()
    node("substitute").hidden = True
    node("export-template").hidden = True
    node("export-markdown").hidden = True
    node("value").rows = 8 if value("operation") == "markdown" else 2


def limits():
    book, office, text, files = [office_limits[k] for k in ("spreadsheet", "office", "markdown", "attachments")]
    with t.details():
        t.summary("取込・編集・公開の上限")
        t.p(
            f"Office 原本と編集用は各{office['bytes']:,}バイト。展開後{office['expanded']:,}バイト、"
            f"{office['parts']}部品、{office['sheets']}シート、{office['cells']:,}セル、"
            f"数式{office['formulas']:,}件、{office['paragraphs']:,}段落まで。"
            f"圧縮率は{office['ratio']}倍、XMLは深さ{office['depth']}・合計{office['nodes']:,}要素まで。"
            f"ファイルの検査・処理は{office['seconds']}秒を超えると中止します。"
        )
        t.p(
            f"本文の表は{book['rows']:,}行、{book['columns']}列、{book['cells']:,}セル、"
            f"{book['sheets']}シート、保存{book['workbook_bytes']:,}バイトまで。"
            f"範囲取込は{book['import_file']:,}バイト、展開後{book['import_expanded']:,}バイトまで。"
        )
        t.p(
            f"公開する抜粋は本文と合わせて1節{text['section_chars']:,}文字、"
            f"{text['sections']}節、合計{text['bytes']:,}バイトまで。添付は{files['count']}件、"
            f"1件あたりBase64で{files['encoded_each']:,}文字、元の合計で{files['total']:,}バイトまで。"
        )
