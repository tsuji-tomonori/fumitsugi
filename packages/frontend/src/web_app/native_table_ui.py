"""原文の位置と表データを一つの編集セッションに保つ。"""

import json

from js import Event, document
from native_grid_ui import Editor as GridEditor
from native_state import element, lookup, pending
from native_tables import (
    candidates,
    change_table,
    empty_book,
    from_markdown,
    line_insert,
    markdown,
    new_table,
    replace_table,
)
from puepy import t


def cell_text(cell):
    value = (cell.get("result") or cell.get("input") or {}).get("value")
    return "" if value is None else str(value)


def grid(table):
    for sheet in table["sheets"]:
        cells = {(cell["row"], cell["column"]): cell for cell in sheet["cells"]}
        yield (
            sheet["name"],
            [
                [
                    cell_text(cells.get((row["id"], col["id"]), {}))
                    for col in sheet["columns"]
                    if not col.get("hidden")
                ]
                for row in sheet["rows"]
                if not row.get("hidden")
            ],
        )


def draw_table(table):
    from editor import inline

    with t.div(classes="table-scroll native-table", tabindex="0", data_native_table=table["id"]):
        t.strong(table["name"])
        for name, rows in grid(table):
            t.small(name)
            with t.table():
                for row in rows:
                    with t.tr():
                        for cell in row:
                            with t.td():
                                for kind, text in inline(cell):
                                    if kind == "strong_mark":
                                        with t.mark():
                                            t.strong(text)
                                    else:
                                        getattr(t, kind)(text)


def controls(doc, book, editor, latest_href, enabled):
    current = book
    preview = None
    previous = None
    listed = []

    def source():
        return str(element("body").value)

    def cursor():
        box = element("body")
        if box.hidden:
            raise ValueError("挿入・移動位置はMarkdown原文で選択してください。")
        return len(
            source().encode("utf-16-le")[: int(box.selectionStart) * 2].decode("utf-16-le", errors="ignore")
        )

    def message(text):
        element("native-status").textContent = text

    def options(key, values):
        node = element(key)
        node.replaceChildren()
        for value, label in values:
            option = document.createElement("option")
            option.value = value
            option.textContent = label
            node.appendChild(option)

    def refresh(_event=None):
        nonlocal listed
        listed = candidates(source())
        options("native-candidate", [(str(i), " / ".join(table["rows"][0])) for i, table in enumerate(listed)])
        options(
            "native-existing",
            [
                (table["id"], table["name"] + " (" + table["id"].split("/")[-1][:8] + ")")
                for table in (current or {}).get("tables", [])
            ],
        )
        message(f"変換候補 {len(listed)}件・表計算 {len((current or {}).get('tables', []))}件")

    def save_state(text, data, remember=True, rebuild=True):
        nonlocal current, previous
        if remember:
            previous = (source(), current, text)
        current = data
        element("native-book").value = json.dumps(data, ensure_ascii=False)
        if element("rich-body").hidden:
            element("body").value = text
            from ui import bubbles_options

            element("body").dispatchEvent(Event.new("input", bubbles_options()))
        else:
            editor.apply(text, rebuild=rebuild)
            if not rebuild:
                from ui import bubbles_options

                element("native-book").dispatchEvent(Event.new("input", bubbles_options()))
        refresh()

    def guard(fn):
        def run(event):
            try:
                if pending():
                    raise ValueError("編集中のセルを確定または取り消してください。")
                fn(event)
            except (ValueError, KeyError, IndexError) as exc:
                message(str(exc))

        return run

    def begin_convert(_event):
        nonlocal preview
        selected = str(element("native-candidate").value)
        if not selected or int(selected) >= len(listed):
            raise ValueError("候補一覧を更新して変換する表を選択してください。")
        candidate = listed[int(selected)]
        if candidate not in candidates(source()):
            raise ValueError("本文が変化しました。候補を更新してください。")
        columns = str(element("native-numeric").value).strip()
        numbers = [int(item.strip()) for item in columns.split(",")] if columns else []
        name = str(element("native-name").value)
        table = from_markdown(doc, name, candidate, numbers)
        preview = candidate, table
        element("native-confirm-preview").textContent = "\n".join(
            f"{cell['row']}/{cell['column']}: {cell['input']['kind']} = {cell_text(cell)}"
            for cell in table["sheets"][0]["cells"]
        )
        element("native-confirm").showModal()

    def confirm(_event):
        nonlocal preview
        candidate, table = preview
        text = replace_table(source(), candidate, table)
        data = current or empty_book(doc)
        save_state(text, {**data, "tables": [*data["tables"], table]})
        preview = None
        element("native-confirm").close()

    def cancel(_event):
        nonlocal preview
        preview = None
        element("native-confirm").close()
        message("変換を取り消しました。本文を変更していません。")

    def create(_event):
        table = new_table(
            doc,
            str(element("native-name").value),
            int(element("native-rows").value),
            int(element("native-columns").value),
        )
        data = current or empty_book(doc)
        save_state(line_insert(source(), cursor(), table["id"]), {**data, "tables": [*data["tables"], table]})

    def change(action):
        def run(_event):
            table = str(element("native-existing").value)
            if not table or current is None:
                raise ValueError("操作する表を選択してください。")
            if action == "delete":
                element("native-delete-confirm").showModal()
                return
            save_state(*change_table(source(), current, table, action, cursor() if action == "move" else None))

        return run

    def delete(_event):
        save_state(*change_table(source(), current, str(element("native-existing").value), "delete"))
        element("native-delete-confirm").close()

    def undo(_event):
        nonlocal previous
        if not previous or source() != previous[2]:
            raise ValueError("操作後に本文を変更しています。入力を失わないため自動で戻しません。")
        text, data, _ = previous
        save_state(text, data, remember=False)
        previous = None

    def update_table(table, rebuild=True):
        if current is None or not any(item["id"] == table["id"] for item in current["tables"]):
            raise ValueError("編集対象の表を選び直してください。")
        save_state(
            source(),
            {**current, "tables": [table if item["id"] == table["id"] else item for item in current["tables"]]},
            rebuild=rebuild,
        )

    grid_editor = GridEditor(update_table, editor.native_inline.restore)
    editor.native_inline.commit = lambda table: update_table(table, rebuild=False)
    editor.native_inline.expand = grid_editor.open

    def open_grid(_event):
        table = lookup(str(element("native-existing").value))
        if table is None:
            raise ValueError("編集する表を選んでください。")
        grid_editor.open(table)

    def export(_event):
        table = lookup(str(element("native-existing").value))
        if table is None:
            raise ValueError("書き出す表を選んでください。")
        element("native-export").value = markdown(table)
        element("native-export-dialog").showModal()

    # 空の旧形式は今までどおり送信する。無効化中も既存nativeを黙って消さない。
    t.textarea(
        json.dumps(book, ensure_ascii=False),
        id="native-book",
        hidden=True,
        data_native_enabled=str(bool(enabled)).lower(),
    )
    if not enabled:
        if book is not None:
            t.p("表計算は現在編集できません。既存の版を保持します。")
        return
    with t.details(classes="panel", id="native-tools", on_toggle=guard(refresh)):
        t.summary("表計算の挿入・変換")
        t.p("Markdown原文で挿入位置を選択します。既存表は対象を選び、変換前に確認できます。")
        t.label("表名", for_="native-name")
        t.input(id="native-name", value="表", aria_describedby="native-status")
        with t.div(classes="row"):
            t.label("行数", for_="native-rows")
            t.input(id="native-rows", type="number", min=1, max=1000, value=3)
            t.label("列数", for_="native-columns")
            t.input(id="native-columns", type="number", min=1, max=100, value=3)
            t.button("カーソル位置に表計算を挿入", type="button", on_click=guard(create))
        t.button("変換候補を更新", type="button", on_click=guard(refresh))
        t.label("変換するMarkdown表", for_="native-candidate")
        t.select(id="native-candidate")
        t.label("数値として取り込む列番号（任意、例 3,4）", for_="native-numeric")
        t.input(id="native-numeric", value="")
        t.button("表計算に変換", type="button", on_click=guard(begin_convert))
        t.label("操作する表計算", for_="native-existing")
        t.select(id="native-existing")
        with t.div(classes="row"):
            t.button("表計算を編集", type="button", on_click=guard(open_grid))
            t.button("カーソル位置へ移動", type="button", on_click=guard(change("move")))
            t.button("表を複製", type="button", on_click=guard(change("duplicate")))
            t.button("表を削除", type="button", on_click=guard(change("delete")))
            t.button("表計算の操作を元に戻す", type="button", on_click=guard(undo))
            t.button("Markdownを書き出す", type="button", on_click=guard(export))
        t.p(id="native-status", role="status")
    t.a("最新版を別タブで確認（この入力を保持）", href=latest_href, target="_blank", rel="noopener")
    t.p("保存が競合した場合は最新版と入力を比較してください。自動上書きはしません。")
    with t.dialog(id="native-confirm", aria_label="表の変換前確認"):
        t.h3("変換内容の確認")
        t.p("数値の列を指定しない値や001、=1+2は文字列です。")
        t.pre(id="native-confirm-preview")
        t.button("変換を確定", type="button", on_click=guard(confirm))
        t.button("変換を取消", type="button", on_click=cancel)
    with t.dialog(id="native-delete-confirm", aria_label="表計算の削除確認"):
        t.p("この表と参照を削除します。保存前に元へ戻せます。")
        t.button("削除を確定", type="button", on_click=guard(delete))
        t.button("削除を取消", type="button", on_click=lambda _: element("native-delete-confirm").close())
    with t.dialog(id="native-export-dialog", aria_label="Markdown書き出し"):
        t.p(
            "先頭シートの表示値を書き出します。数式・結合・罫線・集計・グラフ・他シートは失われます。元の表は変更しません。"
        )
        t.textarea(id="native-export", readonly=True)
        t.button("閉じる", type="button", on_click=lambda _: element("native-export-dialog").close())

    grid_editor.controls()
