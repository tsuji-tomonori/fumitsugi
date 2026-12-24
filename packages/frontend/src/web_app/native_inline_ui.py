"""文書の位置を離れず、セルの型と入力値を明示して編集する。"""

from js import Object, document
from native_grid import Grid, cell_label, column_label, displayed, shown
from native_state import lookup, pending


def append(parent, tag, text="", **attrs):
    child = document.createElement(tag)
    child.textContent = text
    for key, value in attrs.items():
        child.setAttribute(key.replace("_", "-"), str(value))
    parent.appendChild(child)
    return child


def render(block, table, enabled, position=None):
    block.replaceChildren()
    append(block, "strong", table["name"])
    if enabled:
        if position is None:
            grid = Grid(table)
            position = grid.sheet_index, grid.active
        append(block, "button", "表を拡大表示", type="button", data_inline_action="expand")
        append(block, "p", cell_label(*position[1]) + " 選択中", data_inline_selection="true", role="status")
    for index, sheet in enumerate(table["sheets"]):
        append(block, "small", sheet["name"])
        scroll = append(block, "div", **{"class": "native-inline-scroll"})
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
        for c in shown(sheet["columns"]):
            append(header, "th", column_label(c), role="columnheader", scope="col", aria_colindex=c + 2)
        cells = {(cell["row"], cell["column"]): cell for cell in sheet["cells"]}
        body = append(matrix, "tbody")
        for r in shown(sheet["rows"]):
            row = append(body, "tr", role="row", aria_rowindex=r + 2)
            append(row, "th", str(r + 1), role="rowheader", scope="row")
            for c in shown(sheet["columns"]):
                item = cells.get((sheet["rows"][r]["id"], sheet["columns"][c]["id"]), {})
                cell = append(
                    row,
                    "td",
                    data_inline_table=table["id"],
                    data_inline_sheet=index,
                    data_inline_row=r,
                    data_inline_column=c,
                    role="gridcell",
                    aria_colindex=c + 2,
                    aria_selected=str(enabled and position == (index, (r, c))).lower(),
                )
                text = displayed(item)
                if enabled:
                    append(
                        cell,
                        "button",
                        text or "空欄",
                        type="button",
                        data_inline_action="edit",
                        aria_label=f"{sheet['name']} {cell_label(r, c)} {text or '空欄'} を編集",
                        tabindex=0 if position == (index, (r, c)) else -1,
                        **{"class": "native-inline-cell"},
                    )
                else:
                    cell.textContent = text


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
        target.focus(options)

    def start(self, cell):
        if pending():
            raise ValueError("編集中のセルを確定または取り消してください。")
        grid = self.grid(cell)
        item = grid.cell()
        if (
            grid.sheet.get("merges")
            or item.get("formula")
            or any(c.get("formula") for c in grid.sheet["cells"])
            or grid.sheet.get("pivots")
            or grid.sheet.get("charts")
        ):
            raise ValueError(
                "数式・結合・集計・グラフの参照を保持するため、このシートはまだ本文内で編集できません。"
            )
        self.select(cell, focus=False)
        cell.setAttribute("data-native-editing", "true")
        cell.replaceChildren()
        label = cell_label(*grid.active)
        textarea = append(cell, "textarea", aria_label=f"{label} セル入力", rows=2, maxlength=8000)
        textarea.value = displayed(item)
        kind = append(cell, "select", aria_label=f"{label} 入力の型")
        append(kind, "option", "文字列", value="text")
        append(kind, "option", "数値", value="number")
        kind.value = "number" if item.get("input", {}).get("kind") == "number" else "text"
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
        for item in block.querySelectorAll("[data-inline-table]"):
            item.setAttribute("aria-selected", str(item == cell).lower())
            if button := item.querySelector('[data-inline-action="edit"]'):
                button.tabIndex = 0 if item == cell else -1
        block.querySelector("[data-inline-selection]").textContent = (
            cell_label(int(cell.dataset.inlineRow), int(cell.dataset.inlineColumn)) + " 選択中"
        )
        if focus:
            cell.querySelector('[data-inline-action="edit"]').focus()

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
            grid.write(
                str(cell.querySelector("textarea").value), str(cell.querySelector("select").value) == "number"
            )
        block = cell.closest("[data-native-marker]")
        # 未確定状態を解除してから既存の文書保存データへ反映する。
        cell.removeAttribute("data-native-editing")
        if apply:
            self.commit(grid.table)
        grid.move(dr, dc)
        render(block, grid.table, True, (grid.sheet_index, grid.active))
        r, c = grid.active
        destination = block.querySelector(
            f'[data-inline-sheet="{grid.sheet_index}"][data-inline-row="{r}"][data-inline-column="{c}"] button'
        )
        destination.focus()
        self.announce(
            "表の入力を本文に反映しました。文書を保存してください。" if apply else "セル入力を取り消しました。"
        )

    def click(self, event):
        button = event.target.closest("[data-inline-action]")
        if not button:
            return
        try:
            cell = button.closest("[data-inline-table]")
            action = str(button.dataset.inlineAction)
            if action == "expand":
                if pending():
                    raise ValueError("編集中のセルを確定または取り消してください。")
                block = button.closest("[data-native-marker]")
                selected = block.querySelector('[data-inline-table][aria-selected="true"]')
                grid = self.grid(selected)
                self.expand(grid.table, (grid.sheet_index, grid.active))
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
            elif event.target.matches('[data-inline-action="edit"]') and key in (
                "F2",
                "ArrowLeft",
                "ArrowRight",
                "ArrowUp",
                "ArrowDown",
            ):
                event.preventDefault()
                if key == "F2":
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
                    self.select(
                        cell.closest("[data-native-marker]").querySelector(
                            f'[data-inline-sheet="{grid.sheet_index}"][data-inline-row="{r}"][data-inline-column="{c}"]'
                        )
                    )
        except (ValueError, KeyError, IndexError) as exc:
            self.announce(str(exc))
        return True
