"""文書の位置を離れず、セルの型と入力値を明示して編集する。"""

from js import Object, document
from native_data_model import data_engine, pivot_engine, rule_engine
from native_format import (
    MARKDOWN_EMPHASIS,
    InputValueError,
    append_marked_runs,
    edit_kind,
    marked_text_runs,
    raw_text,
)
from native_formula import engine, protected
from native_grid import Grid, cell_label, column_label, displayed, shown
from native_merges import Merges
from native_rule_ui import append_decorations, rule_style
from native_state import input_error, lookup, pending


def append(parent, tag, text="", **attrs):
    child = document.createElement(tag)
    child.textContent = text
    for key, value in attrs.items():
        child.setAttribute(key.replace("_", "-"), str(value))
    parent.appendChild(child)
    return child


def render(block, table, enabled, position=None):
    positions = {}
    for pane in block.querySelectorAll("[data-inline-pane]"):
        key = str(pane.getAttribute("data-inline-pane"))
        scroll = pane.querySelector(".native-inline-scroll")
        if scroll:
            positions[key] = (
                str(pane.getAttribute("data-last-row") or ""),
                str(pane.getAttribute("data-last-column") or ""),
                scroll.scrollLeft,
                scroll.scrollTop,
            )
    block.replaceChildren()
    append(block, "strong", table["name"])
    if enabled:
        if position is None or table["sheets"][position[0]].get("hidden"):
            grid = Grid(table)
            position = grid.sheet_index, grid.active
        append(block, "button", "表を拡大表示", type="button", data_inline_action="expand")
        append(block, "p", cell_label(*position[1]) + " 選択中", data_inline_selection="true", role="status")
    configured = table.get("layout_version") == 1
    selected = (
        position[0]
        if position
        else next((i for i, s in enumerate(table["sheets"]) if s["id"] == table.get("initial_sheet")), 0)
    )
    if configured and enabled:
        tabs = append(block, "div", aria_label="表のシートタブ", **{"class": "row"})
        for index, item in enumerate(table["sheets"]):
            if not item.get("hidden"):
                append(
                    tabs,
                    "button",
                    item["name"],
                    type="button",
                    data_inline_action="sheet",
                    data_inline_index=index,
                    aria_pressed=str(index == selected).lower(),
                )
    for index, sheet in enumerate(table["sheets"]):
        if configured and sheet.get("hidden"):
            continue
        pane = append(block, "div", data_inline_pane=index)
        pane.hidden = bool(configured and index != selected)
        previous = positions.get(str(index))
        if previous:
            pane.setAttribute("data-last-row", previous[0])
            pane.setAttribute("data-last-column", previous[1])
        append(pane, "small", sheet["name"])
        if sheet.get("calculation_at"):
            append(
                pane,
                "small",
                "計算時点（UTC）: " + sheet["calculation_at"] + " / " + sheet["calculation_zone"],
                data_formula_clock="true",
            )
        merges = Merges(sheet)
        row_positions = data_engine.visible_rows(sheet)
        col_positions = shown(sheet["columns"])
        if enabled:
            selected_row = position[1][0] if index == selected else int(previous[0] or 0) if previous else 0
            row_positions, pages = merges.pages(row_positions, col_positions, selected_row)
            if pages:
                bar = append(pane, "div", **{"class": "row"})
                append(bar, "small", f"{row_positions[0] + 1}〜{row_positions[-1] + 1}行を表示", role="status")
                for label, target in pages.items():
                    button = append(
                        bar, "button", label, type="button", data_inline_action="page", data_inline_target=target
                    )
                    button.disabled = target == row_positions[0]
        scroll = append(pane, "div", **{"class": "native-inline-scroll"})
        matrix = append(
            scroll,
            "table",
            aria_label=sheet["name"],
            role="grid",
            aria_rowcount=len(sheet["rows"]) + 1,
            aria_colcount=len(sheet["columns"]) + 1,
        )
        header = append(append(matrix, "thead"), "tr", role="row")
        append(header, "th", "", role="columnheader")
        for c in col_positions:
            append(header, "th", column_label(c), role="columnheader", scope="col", aria_colindex=c + 2)
        cells = merges.borders.cells
        pivot_cells = pivot_engine.observations(sheet, table)[1]
        overlay = rule_engine.appearance(sheet)
        locked = rule_engine.protected_cells(sheet)
        body = append(matrix, "tbody")
        for r in row_positions:
            row = append(body, "tr", role="row", aria_rowindex=r + 2)
            append(row, "th", str(r + 1), role="rowheader", scope="row")
            for c in col_positions:
                layout = merges.layout(r, c, row_positions, col_positions)
                if layout is None:
                    continue
                rect, rr, cc = layout
                ar, ac = rect[0], rect[2]
                item = cells.get((sheet["rows"][ar]["id"], sheet["columns"][ac]["id"]), {})
                derived = pivot_cells.get((ar, ac))
                runs = (
                    marked_text_runs(item)
                    if not derived and (item.get("style") or {}).get("number_format") == MARKDOWN_EMPHASIS
                    else []
                )
                visual = "".join(text for _, text in runs) if runs else displayed(item)
                label = cell_label(ar, ac)
                if rect[0] != rect[1] or rect[2] != rect[3]:
                    label += ":" + cell_label(rect[1], rect[3]) + " 結合範囲"
                cell = append(
                    row,
                    "td",
                    data_inline_table=table["id"],
                    data_inline_sheet=index,
                    data_inline_row=ar,
                    data_inline_column=ac,
                    role="gridcell",
                    aria_colindex=ac + 2,
                    aria_selected=str(enabled and position == (index, (ar, ac))).lower(),
                    rowspan=len(rr),
                    colspan=len(cc),
                    aria_rowspan=rect[1] - rect[0] + 1,
                    aria_colspan=rect[3] - rect[2] + 1,
                    aria_label=f"{sheet['name']} {label} {pivot_engine.text(derived) if derived else visual or '空欄'}",
                )
                cell.style.cssText = (
                    merges.format(rect, rr, cc, row_positions, col_positions)
                    + ";"
                    + rule_style(item, overlay.get((ar, ac), {}))
                )
                if (ar, ac) in locked:
                    cell.setAttribute("aria-readonly", "true")
                    cell.setAttribute("data-rule-protected", "true")
                if (alignment := (item.get("style") or {}).get("alignment")) in ("left", "right", "center"):
                    cell.style.textAlign = alignment
                if background := ({**(item.get("style") or {}), **overlay.get((ar, ac), {})}).get("background"):
                    cell.style.backgroundColor = background
                text = pivot_engine.text(derived) if derived else visual
                if derived:
                    cell.textContent = text
                    cell.setAttribute("aria-readonly", "true")
                    cell.setAttribute("data-pivot-output", "true")
                    if enabled:
                        cell.tabIndex = 0 if position == (index, (ar, ac)) else -1
                elif enabled:
                    button = append(
                        cell,
                        "button",
                        "" if runs else text or "空欄",
                        type="button",
                        data_inline_action="edit",
                        aria_label=f"{sheet['name']} {label} {text or '空欄'} を編集",
                        tabindex=0 if position == (index, (ar, ac)) else -1,
                        **{"class": "native-inline-cell"},
                    )
                    if runs:
                        append_marked_runs(button, runs, append)
                elif runs:
                    append_marked_runs(cell, runs, append)
                else:
                    cell.textContent = text
                append_decorations(cell, overlay.get((ar, ac), {}), append)
        if previous and not pane.hidden:
            scroll.scrollLeft, scroll.scrollTop = previous[2], previous[3]


class InlineEditor:
    def __init__(self, announce):
        self.announce = announce
        self.commit = None
        self.expand = None
        self.composing = False

    @staticmethod
    def restore(table, position):
        block = next(
            entry
            for entry in document.getElementById("rich-body").querySelectorAll("[data-native-marker]")
            if str(entry.getAttribute("data-native-marker")) == "<!--表計算:" + table["id"] + "-->"
        )
        render(block, table, True, position)
        target = block.querySelector('[data-inline-table][aria-selected="true"] button')
        options = Object.new()
        options.preventScroll = True
        if target is not None:
            target.focus(options)

    def start(self, cell):
        if pending():
            raise ValueError("編集中のセルを確定または取り消してください。")
        grid = self.grid(cell)
        grid.guard_pivot([grid.active])
        if grid.active in rule_engine.protected_cells(grid.sheet):
            raise ValueError("保護セルです。拡大表示で規則を明示解除してから編集してください。")
        item = grid.cell()
        if protected(grid.sheet):
            raise ValueError("旧数式・集計・グラフの参照を保持するため、このシートはまだ本文内で編集できません。")
        self.select(cell, focus=False)
        cell.setAttribute("data-native-editing", "true")
        cell.replaceChildren()
        label = cell_label(*grid.active)
        textarea = append(cell, "textarea", aria_label=f"{label} セル入力", aria_describedby="rich-status", rows=2)
        textarea.value = item.get("formula") or raw_text(item)
        kind = append(cell, "select", aria_label=f"{label} 入力の型")
        append(kind, "option", "文字列", value="text")
        append(kind, "option", "数値", value="number")
        append(kind, "option", "数式（=から）", value="formula")
        for type_label, value in (
            ("日付", "date"),
            ("時刻", "time"),
            ("日時", "datetime"),
            ("真偽値", "boolean"),
            ("エラー値", "error"),
        ):
            append(kind, "option", type_label, value=value)
        kind.value = "formula" if item.get("formula") else edit_kind(item)
        append(
            cell,
            "button",
            "確定",
            type="button",
            data_inline_action="commit",
            aria_label=f"{label} セル入力を確定",
        )
        append(
            cell,
            "button",
            "取消",
            type="button",
            data_inline_action="cancel",
            aria_label=f"{label} セル入力を取消",
        )
        textarea.focus()
        self.announce("Enterで確定、Shift＋Enterで逆方向、Tabで次の列、Alt＋Enterで改行。Escで取消。")

    @staticmethod
    def select(cell, focus=True):
        block = cell.closest("[data-native-marker]")
        for item in block.querySelectorAll('[data-inline-table][aria-selected="true"]'):
            item.setAttribute("aria-selected", "false")
            button = item.querySelector('[data-inline-action="edit"]') or item
            button.tabIndex = -1
        cell.setAttribute("aria-selected", "true")
        active = cell.querySelector('[data-inline-action="edit"]') or cell
        active.tabIndex = 0
        pane = cell.closest("[data-inline-pane]")
        if pane:
            pane.setAttribute("data-last-row", str(cell.dataset.inlineRow))
            pane.setAttribute("data-last-column", str(cell.dataset.inlineColumn))
        block.querySelector("[data-inline-selection]").textContent = (
            cell_label(int(cell.dataset.inlineRow), int(cell.dataset.inlineColumn)) + " 選択中"
        )
        if focus:
            active.focus()

    @staticmethod
    def grid(cell):
        table = lookup(str(cell.dataset.inlineTable))
        if table is None:
            raise ValueError("編集する表がありません。")
        grid = Grid(table)
        grid.choose_sheet(int(cell.dataset.inlineSheet))
        grid.select(int(cell.dataset.inlineRow), int(cell.dataset.inlineColumn))
        return grid

    def finish(self, cell, apply, dr=0, dc=0):
        if self.composing:
            return
        grid = self.grid(cell)
        if apply:
            entry = cell.querySelector("textarea")
            try:
                grid.write(str(entry.value), kind=str(cell.querySelector("select").value))
            except (
                InputValueError,
                engine.FormulaLimit,
                rule_engine.EditViolation,
                data_engine.ColumnHeaderError,
            ) as error:
                input_error(entry, str(error))
        block = cell.closest("[data-native-marker]")
        # 未確定状態を解除してから既存の文書保存データへ反映する。
        cell.removeAttribute("data-native-editing")
        if apply:
            self.commit(grid.table)
        if dc:
            grid.tab(dc)
        else:
            grid.move(dr, dc)
        render(block, grid.table, True, (grid.sheet_index, grid.active))
        r, c = grid.active
        destination = block.querySelector(
            f'[data-inline-sheet="{grid.sheet_index}"][data-inline-row="{r}"][data-inline-column="{c}"]'
        )
        self.select(destination)
        self.announce(
            "表の入力を本文に反映しました。文書を保存してください。" + rule_engine.warnings(grid.sheet)
            if apply
            else "セル入力を取り消しました。"
        )

    def click(self, event):
        button = event.target.closest("[data-inline-action]")
        if not button:
            return
        try:
            cell = button.closest("[data-inline-table]")
            action = str(button.dataset.inlineAction)
            if action in ("expand", "page"):
                if pending():
                    raise ValueError("編集中のセルを確定または取り消してください。")
                block = button.closest("[data-native-marker]")
                selected = block.querySelector('[data-inline-table][aria-selected="true"]')
                grid = self.grid(selected)
                if action == "page":
                    grid.select(int(button.dataset.inlineTarget), grid.active[1])
                    render(block, grid.table, True, (grid.sheet_index, grid.active))
                    self.select(block.querySelector('[data-inline-table][aria-selected="true"]'))
                else:
                    self.expand(grid.table, (grid.sheet_index, grid.active))
            elif action == "sheet":
                if pending():
                    raise ValueError("編集中のセルを確定または取り消してください。")
                block = button.closest("[data-native-marker]")
                index = str(button.dataset.inlineIndex)
                for tab in block.querySelectorAll("[data-inline-index]"):
                    tab.setAttribute("aria-pressed", str(str(tab.dataset.inlineIndex) == index).lower())
                for pane in block.querySelectorAll("[data-inline-pane]"):
                    pane.hidden = str(pane.getAttribute("data-inline-pane")) != index
                target = block.querySelector(f'[data-inline-pane="{index}"]')
                row, col = target.getAttribute("data-last-row"), target.getAttribute("data-last-column")
                selected = (
                    target.querySelector(f'[data-inline-row="{row}"][data-inline-column="{col}"]')
                    if row and col
                    else None
                )
                selected = selected or target.querySelector("[data-inline-table]")
                if selected:
                    self.select(selected, focus=False)
            elif action == "edit":
                self.start(cell)
            else:
                self.finish(cell, action == "commit")
        except (ValueError, KeyError, IndexError) as exc:
            self.announce(str(exc))

    def key(self, event):
        cell = event.target.closest("[data-inline-table]")
        if not cell:
            return False
        if self.composing or event.isComposing:
            return True
        try:
            key = str(event.key)
            if event.target.tagName == "TEXTAREA":
                if key == "Escape":
                    event.preventDefault()
                    self.finish(cell, False)
                elif key in ("Enter", "Tab"):
                    event.preventDefault()
                    if event.altKey and key == "Enter":
                        target = event.target
                        target.setRangeText("\n", target.selectionStart, target.selectionEnd, "end")
                    else:
                        step = -1 if event.shiftKey else 1
                        self.finish(cell, True, step if key == "Enter" else 0, step if key == "Tab" else 0)
            elif (event.target.matches('[data-inline-action="edit"]') or event.target == cell) and key in (
                "F2",
                "ArrowLeft",
                "ArrowRight",
                "ArrowUp",
                "ArrowDown",
            ):
                event.preventDefault()
                if key == "F2":
                    if cell.hasAttribute("data-pivot-output"):
                        raise ValueError("ピボットの集計結果は直接変更できません。")
                    self.start(cell)
                else:
                    direction = {
                        "ArrowLeft": (0, -1),
                        "ArrowRight": (0, 1),
                        "ArrowUp": (-1, 0),
                        "ArrowDown": (1, 0),
                    }[key]
                    if pending():
                        raise ValueError("編集中のセルを確定または取り消してください。")
                    grid = self.grid(cell)
                    grid.move(*direction)
                    r, c = grid.active
                    block = cell.closest("[data-native-marker]")
                    target = block.querySelector(
                        f'[data-inline-sheet="{grid.sheet_index}"][data-inline-row="{r}"][data-inline-column="{c}"]'
                    )
                    if not target:
                        render(block, grid.table, True, (grid.sheet_index, grid.active))
                        target = block.querySelector('[data-inline-table][aria-selected="true"]')
                    self.select(target)
        except (ValueError, KeyError, IndexError) as exc:
            self.announce(str(exc))
        return True
