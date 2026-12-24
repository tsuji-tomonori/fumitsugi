"""合成有効化時の表計算グリッド。編集中の本文と表のIDを保持する。"""

from js import Object, document, window
from native_grid import AXES, SIZES, Grid, cell_label, column_label, displayed, shown
from puepy import t


def node(key):
    return document.getElementById(key)


def add(parent, tag, text="", **attrs):
    child = document.createElement(tag)
    child.textContent = text
    for name, value in attrs.items():
        child.setAttribute(name.replace("_", "-"), str(value))
    parent.appendChild(child)
    return child


def cell_position(target):
    cell = target.closest("[data-grid-row][data-grid-column]") if target else None
    if cell is None:
        return None
    return int(cell.dataset.gridRow), int(cell.dataset.gridColumn)


class Editor:
    def __init__(self, commit, restore_inline):
        self.commit = commit
        self.restore_inline = restore_inline
        self.grid = None
        self.positions = {}
        self.return_point = None
        self.inline_return = None
        self.drag = False
        self.resize_drag = None
        self.handle_drag = None
        self.extend_touch = False
        self.composing = False

    def message(self, text):
        node("grid-message").textContent = text

    def safe(self, action):
        def call(event):
            try:
                action(event)
            except (ValueError, KeyError, IndexError) as exc:
                self.message(str(exc))

        return call

    def open(self, table, inline=None):
        self.inline_return = inline
        self.return_point = (window.scrollY, int(node("body").selectionStart), int(node("body").selectionEnd))
        self.grid = Grid(table)
        if inline is not None:
            self.grid.choose_sheet(inline[0])
            self.grid.select(*inline[1])
        elif table["id"] in self.positions:
            index, active, anchor = self.positions[table["id"]]
            try:
                self.grid.choose_sheet(index)
                self.grid.select(*anchor)
                self.grid.select(*active, True)
            except (ValueError, IndexError) as exc:
                self.grid.reset_selection()
                self.message(str(exc))
        picker = node("grid-sheet")
        picker.replaceChildren()
        for i, sheet in enumerate(table["sheets"]):
            add(picker, "option", sheet["name"], value=i)
        picker.value = str(self.grid.sheet_index)
        node("grid-cell-editor").hidden = True
        node("native-grid-dialog").classList.remove("native-grid-expanded")
        if inline is not None:
            node("native-grid-dialog").classList.add("native-grid-expanded")
        node("native-grid-dialog").showModal()
        self.render()

    def visible_window(self, items, active, width):
        visible = shown(items)
        frozen = [i for i in visible if items[i].get("frozen")]
        rest = [i for i in visible if i not in frozen]
        # 大きい表でもDOMを無制限に拡張しない。選択した端まで順に移動できる。
        if active in rest:
            start = max(0, min(rest.index(active) - width // 2, len(rest) - width))
        else:
            start = 0
        return frozen + rest[start : start + width]

    def responsive_axes(self, items, axis, viewport):
        # 保存済みの寸法は変えず、狭幅でも非固定セルに到達できる表示幅・固定数を確保。
        fixed = [i for i, item in enumerate(items) if item.get("frozen") and not item.get("hidden")]
        reserve = 144 if axis == "column" else 84
        minimum = 44 if axis == "column" else 28
        if not fixed or sum(items[i].get("size") or SIZES[axis] for i in fixed) <= viewport - reserve:
            return items
        display = [dict(item) for item in items]
        keep = max(1, min(len(fixed), (viewport - reserve) // minimum))
        cap = max(minimum, (viewport - reserve) // keep)
        for i in fixed[:keep]:
            display[i]["size"] = min(items[i].get("size") or SIZES[axis], cap)
        for i in fixed[keep:]:
            display[i]["frozen"] = False
        self.compressed = True
        return display

    @staticmethod
    def sticky(child, items, index, axis, offset):
        size = items[index].get("size") or SIZES[axis]
        child.style.setProperty("height" if axis == "row" else "min-width", f"{size}px")
        if axis == "column":
            child.style.setProperty("width", f"{size}px")
        if items[index].get("frozen"):
            child.style.position = "sticky"
            child.style.setProperty(
                "top" if axis == "row" else "left",
                str(
                    offset
                    + sum(
                        item.get("size") or SIZES[axis]
                        for item in items[:index]
                        if item.get("frozen") and not item.get("hidden")
                    )
                )
                + "px",
            )
            child.classList.add("grid-fixed")

    def render(self, focus=True):
        grid = self.grid
        sheet = grid.sheet
        wrapper = node("grid-scroll")
        top, left = wrapper.scrollTop, wrapper.scrollLeft
        wrapper.replaceChildren()
        table = add(
            wrapper,
            "table",
            role="grid",
            aria_label="表計算セル",
            aria_rowcount=len(sheet["rows"]) + 1,
            aria_colcount=len(sheet["columns"]) + 1,
        )
        self.compressed = False
        display_rows = self.responsive_axes(
            sheet["rows"], "row", max(wrapper.clientHeight, round(window.innerHeight * 0.46))
        )
        display_cols = self.responsive_axes(sheet["columns"], "column", wrapper.clientWidth or 600)
        rows = self.visible_window(display_rows, grid.active[0], 30)
        cols = self.visible_window(display_cols, grid.active[1], 12)
        head = add(add(table, "thead"), "tr", role="row")
        add(head, "th", "", role="columnheader")
        for c in cols:
            header = add(head, "th", column_label(c), role="columnheader", scope="col")
            self.sticky(header, display_cols, c, "column", 44)
            add(
                header,
                "button",
                "↔",
                type="button",
                aria_label=f"{column_label(c)}列の幅を調整",
                data_resize_axis="column",
                data_resize_index=c,
                **{"class": "grid-resize"},
            )
        body = add(table, "tbody")
        values = {(cell["row"], cell["column"]): cell for cell in sheet["cells"]}
        for r in rows:
            tr = add(body, "tr", role="row", aria_rowindex=r + 2)
            header = add(tr, "th", str(r + 1), role="rowheader", scope="row")
            self.sticky(header, display_rows, r, "row", 32)
            add(
                header,
                "button",
                "↕",
                type="button",
                aria_label=f"{r + 1}行の高さを調整",
                data_resize_axis="row",
                data_resize_index=r,
                **{"class": "grid-resize"},
            )
            for c in cols:
                item = values.get(grid.coordinates(r, c), {})
                selected = grid.selected(r, c)
                cell = add(
                    tr,
                    "td",
                    displayed(item),
                    role="gridcell",
                    data_grid_row=r,
                    data_grid_column=c,
                    aria_colindex=c + 2,
                    aria_selected=str(selected).lower(),
                    aria_label=f"{cell_label(r, c)} {displayed(item) or '空欄'}",
                    tabindex=0 if (r, c) == grid.active else -1,
                )
                self.sticky(cell, display_rows, r, "row", 32)
                self.sticky(cell, display_cols, c, "column", 44)
                alignment = (item.get("style") or {}).get("alignment")
                if alignment in ("left", "right", "center"):
                    cell.style.textAlign = alignment
        self.handles()
        wrapper.scrollTop, wrapper.scrollLeft = top, left
        self.message(
            f"{grid.selection} 選択中・{len(sheet['rows'])}行 × {len(sheet['columns'])}列"
            + ("。狭幅の固定表示を縮小しています。保存寸法は変更しません。" if self.compressed else "")
        )
        if focus:
            current = wrapper.querySelector('[role="gridcell"][tabindex="0"]')
            if current:
                current.focus()
                options = Object.new()
                options.block = "nearest"
                options.inline = "nearest"
                current.scrollIntoView(options)

    def handles(self):
        wrapper = node("grid-scroll")
        for handle in wrapper.querySelectorAll("[data-range-handle]"):
            handle.remove()
        for end, (r, c) in (("anchor", self.grid.anchor), ("focus", self.grid.active)):
            cell = wrapper.querySelector(f'[data-grid-row="{r}"][data-grid-column="{c}"]')
            if cell:
                add(
                    cell,
                    "button",
                    type="button",
                    tabindex=-1,
                    aria_label="範囲の始点ハンドル" if end == "anchor" else "範囲の終点ハンドル",
                    data_range_handle=end,
                    **{"class": "grid-range-handle " + end},
                )

    def selection_only(self):
        for cell in node("grid-scroll").querySelectorAll("[data-grid-row][data-grid-column]"):
            r, c = cell_position(cell)
            cell.setAttribute("aria-selected", str(self.grid.selected(r, c)).lower())
            cell.tabIndex = 0 if (r, c) == self.grid.active else -1
        self.message(f"{self.grid.selection} 選択中")
        if not self.handle_drag:
            self.handles()

    def pointer_down(self, event):
        handle = event.target.closest("[data-range-handle]")
        if handle:
            event.preventDefault()
            self.handle_drag = str(handle.dataset.rangeHandle)
            handle.setPointerCapture(event.pointerId)
            return
        resize = event.target.closest("[data-resize-axis]")
        if resize:
            event.preventDefault()
            axis = str(resize.dataset.resizeAxis)
            index = int(resize.dataset.resizeIndex)
            item = self.grid.sheet[AXES[axis]][index]
            position = event.clientX if axis == "column" else event.clientY
            self.resize_drag = axis, index, position, item.get("size") or SIZES[axis]
            resize.setPointerCapture(event.pointerId)
            return
        if pos := cell_position(event.target):
            self.grid.select(*pos, bool(event.shiftKey) or self.extend_touch)
            self.extend_touch = False
            self.drag = True
            self.selection_only()
            event.target.focus()

    def pointer_move(self, event):
        if self.handle_drag:
            event.preventDefault()
            pos = cell_position(document.elementFromPoint(event.clientX, event.clientY))
            if pos:
                self.grid.move_handle(self.handle_drag, *pos)
                self.selection_only()
            return
        if self.drag and not self.resize_drag and event.buttons:
            pos = cell_position(document.elementFromPoint(event.clientX, event.clientY))
            if pos and pos != self.grid.active:
                self.grid.select(*pos, True)
                self.selection_only()

    def pointer_up(self, event):
        self.drag = False
        if self.handle_drag:
            self.handle_drag = None
            self.render()
            return
        if self.resize_drag:
            axis, index, position, size = self.resize_drag
            self.resize_drag = None
            r, c = self.grid.active
            self.grid.select(index if axis == "row" else r, index if axis == "column" else c)
            delta = (event.clientX if axis == "column" else event.clientY) - position
            self.grid.resize(axis, min(2000, max(1, round(size + delta))))
            self.render()

    def pointer_cancel(self, _event):
        self.drag = False
        self.resize_drag = None
        self.handle_drag = None
        self.selection_only()

    def edit(self, _event=None):
        item = self.grid.cell()
        if item.get("formula"):
            raise ValueError("数式編集は計算機能の対応後に利用できます。")
        node("grid-value").value = displayed(item)
        node("grid-value-kind").value = "number" if item.get("input", {}).get("kind") == "number" else "text"
        node("grid-cell-editor").hidden = False
        node("grid-value").focus()

    def finish_cell(self, dr=0, dc=0):
        self.grid.write(str(node("grid-value").value), str(node("grid-value-kind").value) == "number")
        node("grid-cell-editor").hidden = True
        self.grid.move(dr, dc)
        self.render()

    def cancel_cell(self, _event=None):
        node("grid-cell-editor").hidden = True
        self.composing = False
        self.render()

    def editor_key(self, event):
        if self.composing or event.isComposing:
            return
        if event.key == "Escape":
            event.preventDefault()
            event.stopPropagation()
            self.cancel_cell()
        elif event.key == "Enter" and event.altKey:
            event.preventDefault()
            target = node("grid-value")
            target.setRangeText("\n", target.selectionStart, target.selectionEnd, "end")
        elif event.key in ("Enter", "Tab") and not event.altKey:
            event.preventDefault()
            direction = -1 if event.shiftKey else 1
            self.finish_cell(direction if event.key == "Enter" else 0, direction if event.key == "Tab" else 0)

    def key(self, event):
        if event.isComposing or not cell_position(event.target):
            return
        directions = {"ArrowUp": (-1, 0), "ArrowDown": (1, 0), "ArrowLeft": (0, -1), "ArrowRight": (0, 1)}
        if event.key in directions:
            event.preventDefault()
            self.grid.move(*directions[event.key], bool(event.shiftKey), bool(event.ctrlKey or event.metaKey))
            self.render()
        elif event.key in ("F2", "Enter"):
            event.preventDefault()
            self.edit()
        elif event.key == "Tab":
            # 最後の表示セルからは通常のTabで操作欄へ戻れる。
            r, c = self.grid.active
            columns, rows = shown(self.grid.sheet["columns"]), shown(self.grid.sheet["rows"])
            if (
                (r, c) == (rows[0], columns[0])
                and event.shiftKey
                or (r, c) == (rows[-1], columns[-1])
                and not event.shiftKey
            ):
                return
            event.preventDefault()
            if event.shiftKey and c == columns[0]:
                self.grid.select(rows[rows.index(r) - 1], columns[-1])
            elif not event.shiftKey and c == columns[-1]:
                self.grid.select(rows[rows.index(r) + 1], columns[0])
            else:
                self.grid.move(0, -1 if event.shiftKey else 1)
            self.render()
        elif event.key in ("Delete", "Backspace"):
            event.preventDefault()
            self.grid.clear()
            self.render()

    def select_sheet(self, event):
        self.grid.choose_sheet(int(event.target.value))
        self.render()

    def operation(self, axis, action):
        def run(_event):
            if action == "delete" and not window.confirm("選択した行列と値を削除しますか？"):
                return
            self.grid.structure(axis, action)
            self.render()

        return self.safe(run)

    def axis_action(self, axis, action):
        def run(_event):
            if action == "resize":
                self.grid.resize(axis, int(node("grid-size-" + axis).value))
            elif action == "freeze":
                self.grid.freeze(axis, int(node("grid-frozen-" + axis).value))
            else:
                getattr(self.grid, action)(axis)
            self.render()

        return self.safe(run)

    def undo(self, _event):
        self.grid.undo()
        self.render()

    def finish(self, apply):
        if apply and not node("grid-cell-editor").hidden:
            raise ValueError("セルの確定または取消を先に実行してください。")
        self.positions[self.grid.table["id"]] = self.grid.sheet_index, self.grid.active, self.grid.anchor
        if apply:
            self.commit(self.grid.table)
        node("native-grid-dialog").close()
        y, start, end = self.return_point
        body = node("body")
        if self.inline_return is not None and not body.hidden:
            self.inline_return = None
        if self.inline_return is not None:
            table = self.grid.table if apply else self.grid.original
            position = (self.grid.sheet_index, self.grid.active) if apply else self.inline_return
            self.restore_inline(table, position)
            self.inline_return = None
        elif not body.hidden:
            body.focus()
            body.setSelectionRange(start, end)
        else:
            if target := node("rich-body").querySelector('[tabindex="0"]'):
                target.focus()
        window.scrollTo(0, y)

    def controls(self):
        with t.dialog(
            id="native-grid-dialog",
            aria_label="表計算のセル編集",
            on_cancel=lambda e: (e.preventDefault(), self.finish(False)),
        ):
            with t.div(classes="row"):
                t.h3("表計算のセル編集")
                t.button(
                    "拡大・標準を切り替える",
                    type="button",
                    on_click=lambda _: node("native-grid-dialog").classList.toggle("native-grid-expanded"),
                )
                t.button("本文へ反映して戻る", type="button", on_click=self.safe(lambda _: self.finish(True)))
                t.button("表の編集を取消", type="button", on_click=self.safe(lambda _: self.finish(False)))
            t.label("シート", for_="grid-sheet")
            t.select(id="grid-sheet", on_change=self.safe(self.select_sheet))
            t.p(id="grid-message", role="status", aria_live="polite")
            t.p("矢印で移動、Shift＋矢印で範囲選択、Enter/F2で編集、Alt＋Enterで改行。")
            with t.div(classes="row"):
                t.button(
                    "タッチ範囲の終点を選択", type="button", on_click=lambda _: setattr(self, "extend_touch", True)
                )
                for label, dr, dc in (("上", -1, 0), ("下", 1, 0), ("左", 0, -1), ("右", 0, 1)):
                    t.button(
                        "範囲を" + label + "へ",
                        type="button",
                        on_click=lambda _, r=dr, c=dc: (self.grid.move(r, c, True), self.render()),
                    )
                t.button("セルを編集", type="button", on_click=self.safe(self.edit))
                t.button(
                    "選択セルを消去",
                    type="button",
                    on_click=self.safe(lambda _: (self.grid.clear(), self.render())),
                )
                t.button("行列・セルの操作を元に戻す", type="button", on_click=self.safe(self.undo))
            t.div(
                id="grid-scroll",
                classes="native-grid-scroll",
                on_keydown=self.safe(self.key),
                on_dblclick=self.safe(self.edit),
                on_pointerdown=self.safe(self.pointer_down),
                on_pointermove=self.safe(self.pointer_move),
                on_pointerup=self.safe(self.pointer_up),
                on_pointercancel=self.pointer_cancel,
            )
            with t.div(id="grid-cell-editor", hidden=True, classes="panel"):
                t.label("セル入力", for_="grid-value")
                t.textarea(
                    id="grid-value",
                    on_keydown=self.safe(self.editor_key),
                    on_compositionstart=lambda _: setattr(self, "composing", True),
                    on_compositionend=lambda _: setattr(self, "composing", False),
                )
                t.label("入力の型", for_="grid-value-kind")
                with t.select(id="grid-value-kind"):
                    t.option("文字列", value="text")
                    t.option("数値", value="number")
                t.button("セル入力を確定", type="button", on_click=self.safe(lambda _: self.finish_cell()))
                t.button("セル入力を取消", type="button", on_click=self.cancel_cell)
            for axis, label in (("row", "行"), ("column", "列")):
                with t.details():
                    t.summary(label + "の操作")
                    with t.div(classes="row"):
                        for action, name in (
                            ("insert", "挿入"),
                            ("delete", "削除"),
                            ("up", "前へ移動"),
                            ("down", "後へ移動"),
                        ):
                            t.button(label + "を" + name, type="button", on_click=self.operation(axis, action))
                        t.label(label + "の寸法（px）", for_="grid-size-" + axis)
                        t.input(id="grid-size-" + axis, type="number", min=1, max=2000, value=SIZES[axis])
                        t.button(label + "の寸法を設定", type="button", on_click=self.axis_action(axis, "resize"))
                        t.button(label + "を自動調整", type="button", on_click=self.axis_action(axis, "auto_size"))
                        t.label("先頭" + label + "の固定数", for_="grid-frozen-" + axis)
                        t.input(id="grid-frozen-" + axis, type="number", min=0, value=0)
                        t.button(label + "の固定を設定", type="button", on_click=self.axis_action(axis, "freeze"))
                        t.button(label + "を非表示", type="button", on_click=self.axis_action(axis, "hide"))
                        t.button(label + "を再表示", type="button", on_click=self.axis_action(axis, "unhide"))
