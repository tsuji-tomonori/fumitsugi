"""原文の位置と表データを一つの編集セッションに保つ。"""

import json

from js import Event, document
from native_chart_ui import ChartControls, raw_chart, update_chart_blocks, update_reader_charts
from native_data_model import data_engine, layout_engine, limit_engine, pivot_engine, rule_engine
from native_data_ui import Controls as DataControls
from native_data_ui import append
from native_format import (
    append_marked_runs,
    display,
    markdown_cell_intent,
    marked_text_runs,
    reader_number_no_wrap,
)
from native_grid import Grid, cell_label
from native_grid_ui import Editor as GridEditor
from native_import_ui import FileImport, check_workbook_size
from native_merges import Merges
from native_pivot_ui import draw_result, render_results
from native_rule_ui import append_decorations, draw_decorations, rule_style
from native_state import action_text, element, lookup, pending, required_label
from native_tables import (
    candidates,
    change_table,
    collect,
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


def redraw_reader_table(
    sheet, identifier, book=None, table_id=None, table_context=None, *, selected=None, reference=None
):
    if selected is None:
        update_reader_charts(book, table_id, sheet, table_context)
    target = document.getElementById(identifier)
    target.replaceChildren()
    rows = data_engine.visible_rows(sheet)
    cols = [c for c, item in enumerate(sheet["columns"]) if not item.get("hidden")]
    merges = Merges(sheet)
    bar = document.getElementById(identifier + "-pages")
    if bar:
        rows, pages = merges.pages(rows, cols, selected or 0)
        bar.hidden = not pages
        if pages:
            bar.querySelector("small").textContent = f"{rows[0] + 1}〜{rows[-1] + 1}行を表示"
            for button in bar.querySelectorAll("button"):
                row = pages[str(button.textContent)]
                button.setAttribute("data-page-row", row)
                button.disabled = row == rows[0]
    results, pivots = pivot_engine.observations(sheet, table_context)
    overlay = rule_engine.appearance(sheet)
    panel = document.getElementById(identifier + "-pivots")
    if panel is not None and selected is None:
        panel.replaceChildren()
        for config in sheet.get("pivot_views", []):
            result = results[config["id"]]
            source = pivot_engine.source_sheet(sheet, config, table_context) if not result.get("error") else sheet
            draw_result(append(panel, "div"), source, result)
    body = append(target, "tbody")
    for r in rows:
        tr = append(body, "tr")
        for c in cols:
            layout = merges.layout(r, c, rows, cols)
            if layout is None:
                continue
            rect, rr, cc = layout
            ar, ac = rect[0], rect[2]
            item = merges.borders.cell(ar, ac)
            derived = pivots.get((ar, ac))
            runs = marked_text_runs(item) if derived is None else []
            text = (
                pivot_engine.text(derived)
                if derived is not None
                else "".join(text for _, text in runs)
                if runs
                else display(item)
            )
            label = cell_label(ar, ac)
            if rect[0] != rect[1] or rect[2] != rect[3]:
                label += ":" + cell_label(rect[1], rect[3]) + " 結合範囲"
            td = append(
                tr,
                "td",
                "" if runs else text,
                data_native_row=ar,
                data_native_column=ac,
                data_native_number_nowrap=str(reader_number_no_wrap(item, derived)).lower(),
                rowspan=len(rr),
                colspan=len(cc),
                aria_label=f"{label} {text}",
            )
            td.style.cssText = (
                merges.format(rect, rr, cc, rows, cols) + ";" + rule_style(item, overlay.get((ar, ac), {}))
            )
            if reference == (ar, ac):
                td.setAttribute("data-reader-quote", "true")
                td.setAttribute("data-native-citation", "true")
                td.tabIndex = -1
            if runs:
                append_marked_runs(td, runs, append)
            append_decorations(td, overlay.get((ar, ac), {}), append)


def reader_grid(grid, index):
    if grid.sheet_index != index:
        grid.choose_sheet(index)
    return grid


def reader_pages(identifier, table, grid, index, pages, rows, reference):
    def navigate(event):
        selected = int(event.currentTarget.getAttribute("data-page-row"))
        current = grid.table if grid else table
        redraw_reader_table(
            current["sheets"][index], identifier, table_context=current, selected=selected, reference=reference
        )

    with t.div(id=identifier + "-pages", classes="row"):
        t.small(f"{rows[0] + 1}〜{rows[-1] + 1}行を表示", role="status")
        for label, row in pages.items():
            t.button(label, type="button", data_page_row=row, disabled=row == rows[0], on_click=navigate)


def redraw_reader_workbook(grid, book, scope):
    table = grid.table
    for index, sheet in enumerate(table["sheets"]):
        key = scope + "-table-" + table["id"].replace("/", "-") + "-" + str(index)
        if document.getElementById(key):
            redraw_reader_table(sheet, key, book, table["id"], table)


def select_reader_sheet(event, identifier):
    parent = event.currentTarget.closest("[data-native-table]")
    for pane in parent.querySelectorAll("[data-reader-sheet-view]"):
        pane.hidden = str(pane.getAttribute("data-reader-sheet-view")) != identifier
    for button in parent.querySelectorAll("[data-reader-sheet-tab]"):
        button.setAttribute(
            "aria-pressed", str(str(button.getAttribute("data-reader-sheet-tab")) == identifier).lower()
        )


def draw_marked_runs(runs):
    for kind, text in runs:
        if kind == "strong_mark":
            with t.mark(data_native_emphasis="mark"):
                t.strong(text)
        elif kind == "strong":
            t.strong(text)
        elif kind == "mark":
            t.mark(text, data_native_emphasis="mark")
        else:
            t.span(text)


def draw_table(table, book=None, scope="reader", *, reference=None):
    with t.div(classes="table-scroll native-table", tabindex="0", data_native_table=table["id"]):
        t.strong(table["name"])
        configured = table.get("layout_version") == 1
        temporary = Grid(table) if any(s.get("data_tables") for s in table["sheets"]) else None
        selected = table.get("initial_sheet")
        if (
            configured
            and reference
            and reference.get("table") == table["id"]
            and reference.get("sheet") in {s["id"] for s in layout_engine.visible(table)}
        ):
            selected = reference["sheet"]
        if configured:
            with t.div(classes="row", aria_label="表示するシート"):
                for item in layout_engine.visible(table):
                    t.button(
                        item["name"],
                        type="button",
                        aria_pressed=str(item["id"] == selected).lower(),
                        data_reader_sheet_tab=item["id"],
                        on_click=lambda e, identifier=item["id"]: select_reader_sheet(e, identifier),
                    )
        for index, sheet in enumerate(table["sheets"]):
            if configured and sheet.get("hidden"):
                continue
            with t.div(data_reader_sheet_view=sheet["id"], hidden=bool(configured and selected != sheet["id"])):
                t.small(sheet["name"])
                if sheet.get("calculation_at"):
                    t.small(
                        "計算時点（UTC）: " + sheet["calculation_at"] + " / " + sheet["calculation_zone"],
                        data_formula_clock="true",
                    )
                if scope == "archive" and (sheet.get("pivots") or sheet.get("charts")):
                    t.p("旧形式の集計・グラフは検証済み描画を保存していません。セルの保存値だけを表示します。")
                rows = data_engine.visible_rows(sheet)
                cols = [c for c, item in enumerate(sheet["columns"]) if not item.get("hidden")]
                merges = Merges(sheet)
                overlay = rule_engine.appearance(sheet)
                if any(sheet.get(g) for g in rule_engine.GROUPS):
                    t.p("セル保護・非表示は閲覧権限を意味しません。")
                identifier = scope + "-table-" + table["id"].replace("/", "-") + "-" + str(index)
                if sheet.get("data_tables") and scope != "archive":
                    controls = DataControls(
                        identifier + "-view",
                        lambda g=temporary, i=index: reader_grid(g, i),
                        lambda g=temporary: redraw_reader_workbook(g, book, scope),
                        temporary=True,
                    )
                    controls.controls()
                pivots = pivot_engine.observations(sheet, table)[1]
                if sheet.get("pivot_views"):
                    with t.div(id=identifier + "-pivots"):
                        render_results(sheet, table)
                cited = None
                if (
                    reference
                    and reference["kind"] != "chart"
                    and reference["table"] == table["id"]
                    and reference["sheet"] == sheet["id"]
                ):
                    cited = (reference["row"], reference["column"])
                rows, pages = merges.pages(rows, cols, cited[0] if cited else 0)
                if pages:
                    reader_pages(identifier, table, temporary, index, pages, rows, cited)
                with t.table(id=identifier):
                    for r in rows:
                        with t.tr():
                            for c in cols:
                                layout = merges.layout(r, c, rows, cols)
                                if layout is None:
                                    continue
                                rect, rr, cc = layout
                                ar, ac = rect[0], rect[2]
                                item = merges.borders.cell(ar, ac)
                                derived = pivots.get((ar, ac))
                                runs = marked_text_runs(item) if derived is None else []
                                text = (
                                    pivot_engine.text(derived)
                                    if derived is not None
                                    else "".join(value for _, value in runs)
                                    if runs
                                    else display(item)
                                )
                                style = (
                                    merges.format(rect, rr, cc, rows, cols)
                                    + ";"
                                    + rule_style(item, overlay.get((ar, ac), {}))
                                )
                                if background := ({**(item.get("style") or {}), **overlay.get((ar, ac), {})}).get(
                                    "background"
                                ):
                                    style += ";background-color:" + background
                                if (align := (item.get("style") or {}).get("alignment")) in (
                                    "left",
                                    "right",
                                    "center",
                                ):
                                    style += ";text-align:" + align
                                label = cell_label(ar, ac)
                                if rect[0] != rect[1] or rect[2] != rect[3]:
                                    label += ":" + cell_label(rect[1], rect[3]) + " 結合範囲"
                                quote = (
                                    {"data_reader_quote": True, "data_native_citation": True, "tabindex": "-1"}
                                    if cited == (ar, ac)
                                    else {}
                                )
                                with t.td(
                                    style=style,
                                    **quote,
                                    data_native_row=ar,
                                    data_native_column=ac,
                                    data_native_number_nowrap=str(reader_number_no_wrap(item, derived)).lower(),
                                    rowspan=len(rr),
                                    colspan=len(cc),
                                    aria_label=f"{label} {text}",
                                ):
                                    if runs:
                                        draw_marked_runs(runs)
                                    else:
                                        t.span(text)
                                    draw_decorations(overlay.get((ar, ac), {}))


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
            from components.ui import bubbles_options

            element("body").dispatchEvent(Event.new("input", bubbles_options()))
        else:
            editor.apply(text, rebuild=rebuild)
            from components.ui import bubbles_options

            element("native-book").dispatchEvent(Event.new("input", bubbles_options()))
        update_chart_blocks(current)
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
        name = action_text(element("native-name"), "表名", 200)
        table = from_markdown(doc, name, candidate, numbers)
        preview = candidate, table
        element("native-confirm-preview").textContent = "\n".join(
            f"{cell['row']}/{cell['column']}: {cell['input']['kind']} = {cell_text(cell)}"
            + ("（Markdown強調表示・元文字列保持）" if markdown_cell_intent(cell) else "")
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
            action_text(element("native-name"), "表名", 200),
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

    def chart_guard():
        if pending():
            raise ValueError("編集中のセルを確定または取り消してください。")

    chart_controls = ChartControls(doc, lambda: current, source, cursor, save_state, chart_guard)

    def chart_preview(target, table):
        target.replaceChildren()
        if current is None:
            return
        preview_book = {**current, "tables": [table if t["id"] == table["id"] else t for t in current["tables"]]}
        for chart in current.get("chart_views", []):
            if chart["table"] == table["id"]:
                grid = grid_editor.grid
                preview = (
                    (grid.sheet, grid.pivot_results()[0]) if chart.get("pivot") and grid.table is table else None
                )
                raw_chart(append(target, "div"), preview_book, chart, preview=preview)

    grid_editor = GridEditor(
        update_table,
        editor.native_inline.restore,
        chart_controls.selected_range,
        lambda table, sheet: [
            c["title"]
            for c in (current or {}).get("chart_views", [])
            if c["table"] == table and c["sheet"] == sheet
        ],
        chart_preview,
    )

    def commit_inline(table):
        return update_table(table, rebuild=False)

    editor.native_inline.commit = commit_inline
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
        required_label("native-name", "表名（200文字まで）")
        t.input(id="native-name", value="表", aria_required="true", aria_describedby="native-status")
        with t.div(classes="row"):
            t.label("行数", for_="native-rows")
            t.input(id="native-rows", type="number", min=1, max=limit_engine.ROWS, value=3)
            t.label("列数", for_="native-columns")
            t.input(id="native-columns", type="number", min=1, max=limit_engine.COLUMNS, value=3)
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
        t.p("この表を参照するグラフがある場合は、先にグラフを削除してください。")
        t.button("削除を確定", type="button", on_click=guard(delete))
        t.button("削除を取消", type="button", on_click=lambda _: element("native-delete-confirm").close())
    with t.dialog(id="native-export-dialog", aria_label="Markdown書き出し"):
        t.p(
            "先頭シートの表示値を書き出します。数式・結合・罫線・集計・グラフ・他シートは失われます。セル内の改行は空白に置き換えます。元の表は変更しません。"
        )
        t.textarea(id="native-export", readonly=True)
        t.button("閉じる", type="button", on_click=lambda _: element("native-export-dialog").close())

    def insert_import(table):
        data = current or empty_book(doc)
        new = {**data, "tables": [*data["tables"], table]}
        text = line_insert(source(), cursor(), table["id"])
        _, placed = collect(text, new, doc)
        check_workbook_size(placed)
        save_state(text, new)

    FileImport(doc, insert_import, chart_guard).controls()
    chart_controls.controls()
    grid_editor.controls()
