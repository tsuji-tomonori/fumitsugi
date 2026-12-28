"""合成有効化時の表計算グリッド。編集中の本文と表のIDを保持する。"""

from js import Object, document, window
from native_batch import parse_tsv, tsv
from native_borders import border_value, css, stroke_side
from native_data_model import data_engine, layout_engine, pivot_engine, rule_engine, workbook_engine
from native_data_ui import Controls as DataControls
from native_format import (
    FIELDS,
    MARKDOWN_EMPHASIS,
    InputValueError,
    append_marked_runs,
    display,
    edit_kind,
    marked_text_runs,
    raw_text,
    validate_style,
)
from native_formula import diagnostics, engine, formula_text, protected
from native_grid import (
    AXES,
    LIMITS,
    SIZES,
    Grid,
    cell_label,
    column_label,
    displayed,
    schedule_cell_calculation,
    shown,
)
from native_merges import Merges
from native_pivot_ui import PivotControls
from native_rule_ui import RuleControls, append_decorations, rule_style
from native_state import checked_input, input_error, required_label
from puepy import t

CALCULATION_SCHEDULE_ERRORS = (ValueError, RuntimeError)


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
    def __init__(self, commit, restore_inline, chart_source=None, chart_refs=None, chart_preview=None):
        self.commit = commit
        self.restore_inline = restore_inline
        self.chart_source = chart_source
        self.chart_refs = chart_refs or (lambda *_: [])
        self.chart_preview = chart_preview
        self.rendered_values = {}
        self.formula_highlights = {}
        self.calculation_pending = None
        self.calculation_handle = None
        self.sheet_scroll = {}
        self.restore_sheet_scroll = None
        self.sheet_removal = None
        self.data_controls = DataControls(
            "grid-table", lambda: self.grid, self.render, report=self.message, guard=self.guard_table_controls
        )
        self.pivot_controls = PivotControls(lambda: self.grid, self.render, self.guard_table_controls)
        self.rule_controls = RuleControls(lambda: self.grid, self.render, self.message, self.guard_table_controls)
        self.grid = None
        self.positions = {}
        self.copied_formats = None
        self.clipboard = None
        self.search_context = None
        self.replace_pending = None
        self.fill_drag = False
        self.last_pointer_type = ""
        self.formula_target = None
        self.formula_dirty = False
        self.formula_cache_sheet = None
        self.formula_cache = ({}, {})
        self.cross_links = {}
        self.return_point = None
        self.inline_return = None
        self.drag = False
        self.resize_drag = None
        self.handle_drag = None
        self.extend_touch = False
        self.composing = False
        self.stroke = None
        self.last_pointer = None
        self.merge_pending = None

    def guard_table_controls(self):
        self.ensure_formula_idle()
        self.ensure_settled()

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
        self.clear_calculation()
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
        self.refresh_sheets()
        for key in (
            "grid-formula-text",
            "grid-function-choice",
            "grid-fill-count",
            "grid-search-query",
            "grid-cross-address",
            "grid-sheet-name",
            "grid-sheet-rows",
            "grid-sheet-columns",
            "grid-size-row",
            "grid-size-column",
            "grid-frozen-row",
            "grid-frozen-column",
        ):
            node(key).removeAttribute("aria-invalid")
        self.data_controls.reset_name()
        self.cancel_sheet_remove(None)
        node("grid-cell-editor").hidden = True
        self.cancel_merge(None)
        self.rule_controls.cancel_remove(None)
        self.formula_target = None
        self.formula_dirty = False
        self.formula_cache_sheet = None
        self.search_context = None
        self.replace_pending = None
        self.fill_drag = False
        node("grid-replace-confirm").hidden = True
        node("grid-search-results").replaceChildren()
        node("grid-pen-mode").value = "select"
        self.pen_mode(None)
        self.border_preview(None)
        node("native-grid-dialog").classList.remove("native-grid-expanded")
        if inline is not None:
            node("native-grid-dialog").classList.add("native-grid-expanded")
        node("native-grid-dialog").showModal()
        self.filter_functions(None)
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
        self.invalidate_merge_selection()
        grid = self.grid
        sheet = grid.sheet
        wrapper = node("grid-scroll")
        top, left = self.restore_sheet_scroll or (wrapper.scrollTop, wrapper.scrollLeft)
        self.restore_sheet_scroll = None
        self.refresh_sheets()
        wrapper.replaceChildren()
        self.rendered_values = {}
        self.formula_highlights = {}
        table = add(
            wrapper,
            "table",
            role="grid",
            aria_label="表計算セル",
            aria_rowcount=len(sheet["rows"]) + 1,
            aria_colcount=len(sheet["columns"]) + 1,
            data_grid_guides=str(bool(node("grid-show-guides").checked)).lower(),
        )
        self.compressed = False
        filtered = data_engine.filtered_rows(sheet)
        rows_for_display = [
            dict(row, hidden=True) if i in filtered else row for i, row in enumerate(sheet["rows"])
        ]
        display_rows = self.responsive_axes(
            rows_for_display, "row", max(wrapper.clientHeight, round(window.innerHeight * 0.46))
        )
        display_cols = self.responsive_axes(sheet["columns"], "column", wrapper.clientWidth or 600)
        self.display_rows, self.display_cols = display_rows, display_cols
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
        merges = Merges(sheet)
        values = merges.borders.cells
        pivot_cells = grid.pivot_cells()
        overlay = rule_engine.appearance(sheet)
        locked = rule_engine.protected_cells(sheet)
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
                layout = merges.layout(r, c, rows, cols)
                if layout is None:
                    continue
                rect, rr, cc = layout
                ar, ac = rect[0], rect[2]
                item = values.get(grid.coordinates(ar, ac), {})
                derived = pivot_cells.get((ar, ac))
                runs = (
                    marked_text_runs(item)
                    if not derived and (item.get("style") or {}).get("number_format") == MARKDOWN_EMPHASIS
                    else []
                )
                text = (
                    pivot_engine.text(derived)
                    if derived
                    else "".join(text for _, text in runs)
                    if runs
                    else displayed(item)
                )
                selected = grid.selected(ar, ac)
                label = cell_label(ar, ac)
                if rect[0] != rect[1] or rect[2] != rect[3]:
                    label += ":" + cell_label(rect[1], rect[3]) + " 結合範囲"
                cell = add(
                    tr,
                    "td",
                    "" if runs else text,
                    role="gridcell",
                    aria_readonly=str(bool(derived) or (ar, ac) in locked).lower(),
                    data_rule_protected=str((ar, ac) in locked).lower(),
                    data_pivot_output=str(bool(derived)).lower(),
                    data_formula_reference="",
                    data_grid_row=ar,
                    data_grid_column=ac,
                    data_grid_rows=",".join(map(str, rr)),
                    data_grid_columns=",".join(map(str, cc)),
                    aria_colindex=ac + 2,
                    aria_selected=str(selected).lower(),
                    aria_label=f"{label} {text or '空欄'}" + (" 集計結果" if derived else ""),
                    tabindex=0 if (ar, ac) == grid.active else -1,
                    rowspan=len(rr),
                    colspan=len(cc),
                    aria_rowspan=rect[1] - rect[0] + 1,
                    aria_colspan=rect[3] - rect[2] + 1,
                )
                self.rendered_values[(ar, ac)] = (cell, item, derived)
                cell.style.cssText = (
                    merges.format(rect, rr, cc, rows, cols, display_rows, display_cols)
                    + ";"
                    + rule_style(item, overlay.get((ar, ac), {}))
                )
                if runs:
                    append_marked_runs(cell, runs, add)
                append_decorations(cell, overlay.get((ar, ac), {}), add)
                self.sticky(cell, display_rows, rr[0], "row", 32)
                self.sticky(cell, display_cols, cc[0], "column", 44)
                if len(rr) > 1:
                    cell.style.height = str(sum(display_rows[i].get("size") or SIZES["row"] for i in rr)) + "px"
                if len(cc) > 1:
                    size = str(sum(display_cols[i].get("size") or SIZES["column"] for i in cc)) + "px"
                    cell.style.width = size
                    cell.style.minWidth = size
                style = {**(item.get("style") or {}), **overlay.get((ar, ac), {})}
                if style.get("background"):
                    cell.style.backgroundColor = style["background"]
                alignment = style.get("alignment")
                if alignment in ("left", "right", "center"):
                    cell.style.textAlign = alignment
        self.handles()
        self.update_mixed()
        self.update_formula()
        self.refresh_chart()
        if node("grid-table-status").closest("details").open:
            self.data_controls.refresh()
        if node("grid-pivot-status").closest("details").open:
            self.pivot_controls.refresh()
        if node("grid-rule-info").closest("details").open:
            self.rule_controls.refresh()
        wrapper.scrollTop, wrapper.scrollLeft = top, left
        self.message(
            f"{grid.selection} 選択中・{len(sheet['rows'])}行 × {len(sheet['columns'])}列"
            + ("。狭幅の固定表示を縮小しています。保存寸法は変更しません。" if self.compressed else "")
            + ("。" + rule_engine.warnings(sheet) if sheet.get("validation_rules") else "")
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
        for handle in wrapper.querySelectorAll("[data-range-handle],[data-fill-handle]"):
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

        if node("grid-batch-controls").open:
            _, r, _, c = self.grid.bounds
            cell = wrapper.querySelector(f'[data-grid-row="{r}"][data-grid-column="{c}"]')
            if cell:
                add(
                    cell,
                    "button",
                    type="button",
                    tabindex=-1,
                    aria_label="フィルハンドル",
                    data_fill_handle="true",
                    **{"class": "grid-fill-handle"},
                )

    def batch_toggle(self, _event):
        if self.grid:
            self.handles()

    def selection_only(self):
        self.invalidate_merge_selection()
        for cell in node("grid-scroll").querySelectorAll("[data-grid-row][data-grid-column]"):
            r, c = cell_position(cell)
            cell.setAttribute("aria-selected", str(self.grid.selected(r, c)).lower())
            cell.tabIndex = 0 if (r, c) == self.grid.active else -1
        self.message(f"{self.grid.selection} 選択中")
        self.update_mixed()
        self.update_formula()
        if not self.handle_drag:
            self.handles()

    def pen_value(self):
        return border_value(
            str(node("grid-border-line").value),
            self.action_number("grid-border-width", 1, 6, "線幅は1〜6pxです。"),
            str(node("grid-border-color").value),
        )

    def border_preview(self, _event):
        if node("grid-border-width").getAttribute("aria-required") == "false":
            return
        spec = self.pen_value()
        requested = int(node("grid-border-width").value)
        node("grid-border-sample").style.cssText = css({side: spec for side in ("top", "right", "bottom", "left")})
        node("grid-border-hint").textContent = (
            "二重線は間隔を確保するため3pxに補正します。"
            if requested != spec["width"]
            else f"{spec['width']}px・{spec['color']}"
        )

    def apply_border(self, _event):
        mode = str(node("grid-border-placement").value)
        self.grid.borders(mode, self.pen_value() if mode != "none" else None)
        if mode == "none":
            node("grid-border-width").removeAttribute("aria-invalid")
        self.render()

    def border_requirement(self, _event):
        width = node("grid-border-width")
        active = str(node("grid-border-placement").value) != "none" or str(node("grid-pen-mode").value) == "pen"
        width.setAttribute("aria-required", str(active).lower())
        node("grid-border-width-required").hidden = not active
        if not active:
            width.removeAttribute("aria-invalid")

    def pen_mode(self, _event):
        mode = str(node("grid-pen-mode").value)
        node("grid-scroll").setAttribute("data-pen-mode", mode)
        self.border_requirement(None)
        self.stroke = None
        self.last_pointer = None

    def trace_edge(self, x, y, movement):
        target = document.elementFromPoint(x, y)
        pos = cell_position(target)
        if not pos:
            return
        cell = target.closest("[data-grid-row][data-grid-column]")
        rect = cell.getBoundingClientRect()
        side = stroke_side((rect.left, rect.top, rect.right, rect.bottom), (x, y), movement)
        if side is not None:
            rows = [int(i) for i in str(cell.dataset.gridRows).split(",")]
            cols = [int(i) for i in str(cell.dataset.gridColumns).split(",")]

            def segment(items, indexes, axis, fraction):
                sizes = [items[i].get("size") or SIZES[axis] for i in indexes]
                length = max(0, min(0.99999, fraction)) * sum(sizes)
                for index, size in zip(indexes, sizes, strict=True):
                    if length < size:
                        return index
                    length -= size
                return indexes[-1]

            r = (
                rows[0]
                if side == "top"
                else rows[-1]
                if side == "bottom"
                else segment(self.display_rows, rows, "row", (y - rect.top) / rect.height)
            )
            c = (
                cols[0]
                if side == "left"
                else cols[-1]
                if side == "right"
                else segment(self.display_cols, cols, "column", (x - rect.left) / rect.width)
            )
            self.stroke.add((r, c, side))

    def stroke_move(self, event):
        x, y = event.clientX, event.clientY
        oldx, oldy = self.last_pointer or (x, y)
        movement = (x - oldx, y - oldy)
        if self.last_pointer is not None and movement == (0, 0):
            return  # 指を離すときに交点の別方向の辺を追加しない。
        samples = min(100, max(1, round(max(map(abs, movement)) / 8)))
        for i in range(1, samples + 1):
            self.trace_edge(oldx + movement[0] * i / samples, oldy + movement[1] * i / samples, movement)
        self.last_pointer = x, y
        self.message(f"罫線を選択中：{len(self.stroke)}辺")

    def pointer_down(self, event):
        self.last_pointer_type = str(event.pointerType or "")
        if not node("grid-cell-editor").hidden:
            event.preventDefault()
            raise ValueError("セルの確定または取消を先に実行してください。")
        if str(node("grid-pen-mode").value) != "select":
            if self.stroke is not None:
                return
            event.preventDefault()
            self.stroke = set()
            self.last_pointer = None
            self.stroke_move(event)
            node("grid-scroll").setPointerCapture(event.pointerId)
            return
        if fill := event.target.closest("[data-fill-handle]"):
            event.preventDefault()
            self.fill_drag = True
            fill.setPointerCapture(event.pointerId)
            return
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
        if self.fill_drag:
            event.preventDefault()
            return
        if self.stroke is not None:
            event.preventDefault()
            self.stroke_move(event)
            return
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
        if self.fill_drag:
            self.fill_drag = False
            pos = cell_position(document.elementFromPoint(event.clientX, event.clientY))
            if not pos:
                raise ValueError("連続入力する終点を選択してください。")
            r1, r2, c1, c2 = self.grid.bounds
            r, c = pos
            if r > r2 and c1 <= c <= c2:
                direction, count = "down", r - r2
            elif c > c2 and r1 <= r <= r2:
                direction, count = "right", c - c2
            else:
                raise ValueError("フィルハンドルは選択範囲の下または右へ移動してください。")
            self.grid.fill_range(direction, count, node("grid-fill-series").checked)
            self.render()
            return
        if self.stroke is not None:
            event.preventDefault()
            self.stroke_move(event)
            edges = self.stroke
            self.stroke = None
            self.last_pointer = None
            if edges:
                self.grid.border_edges(edges, self.pen_value() if node("grid-pen-mode").value == "pen" else None)
            self.render()
            return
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
        self.stroke = None
        self.last_pointer = None
        self.fill_drag = False
        self.drag = False
        self.resize_drag = None
        self.handle_drag = None
        self.selection_only()

    def edit(self, _event=None):
        self.grid.guard_pivot([self.grid.active])
        if self.grid.active in rule_engine.protected_cells(self.grid.sheet):
            raise ValueError("保護セルです。規則を明示解除してから編集してください。")
        self.ensure_formula_idle()
        if _event is not None and _event.type == "dblclick" and self.last_pointer_type == "touch":
            return  # タッチ範囲選択の連続タップを入力開始に変えない。
        self.ensure_settled()
        item = self.grid.cell()
        if protected(self.grid.sheet):
            raise ValueError("旧形式の数式と集計・グラフは値を保持します。")
        node("grid-value").removeAttribute("aria-invalid")
        node("grid-value").value = item.get("formula") or raw_text(item)
        node("grid-value-kind").value = "formula" if item.get("formula") else edit_kind(item)
        node("grid-cell-editor").hidden = False
        node("grid-value").focus()

    def refresh_chart(self, _=None):
        if self.chart_preview and self.grid and node("grid-live-charts").closest("details").open:
            self.chart_preview(node("grid-live-charts"), self.grid.table)

    def refresh_values(self, prior, active, anchor):
        current = self.grid.sheet
        if (
            data_engine.visible_rows(prior) != data_engine.visible_rows(current)
            or active != self.grid.active
            or anchor != self.grid.anchor
            or any(
                prior.get(key) != current.get(key)
                for key in (
                    "rows",
                    "columns",
                    "merges",
                    "data_tables",
                    "validation_rules",
                    "format_rules",
                    "protections",
                    "pivot_views",
                )
            )
            or any(current.get(k) for k in ("merges", "validation_rules", "format_rules", "protections"))
        ):
            self.render()
            return
        values = self.grid.indexed_cells()
        pivots = self.grid.pivot_cells()
        for pos, (element, old_item, old_derived) in list(self.rendered_values.items()):
            item = values.get(pos, {})
            derived = pivots.get(pos)
            if item == old_item and derived == old_derived:
                continue
            if MARKDOWN_EMPHASIS in (
                (item.get("style") or {}).get("number_format"),
                (old_item.get("style") or {}).get("number_format"),
            ):
                # A marked cell can change its DOM runs; the ordinary text-only fast path
                # remains unchanged for all legacy/unmarked cells.
                self.render()
                return
            text = pivot_engine.text(derived) if derived else displayed(item)
            # The selection and geometry are unchanged. Preserve the actual range/fill handles
            # (including their event targets) rather than tearing down and rebuilding their DOM.
            first = element.firstChild
            if first and first.nodeType == 3:
                first.nodeValue = text
            elif text:
                element.insertBefore(document.createTextNode(text), first)
            element.setAttribute(
                "aria-label", f"{cell_label(*pos)} {text or '空欄'}" + (" 集計結果" if derived else "")
            )
            element.setAttribute("aria-readonly", str(bool(derived)).lower())
            element.setAttribute("data-pivot-output", str(bool(derived)).lower())
            self.rendered_values[pos] = (element, item, derived)
        self.update_mixed()
        self.update_formula()
        if node("grid-table-status").closest("details").open:
            self.data_controls.refresh()
        if node("grid-pivot-status").closest("details").open:
            self.pivot_controls.refresh()
        if node("grid-rule-info").closest("details").open:
            self.rule_controls.refresh()
        self.refresh_chart()
        self.message(
            f"{self.grid.selection} 選択中・{len(current['rows'])}行 × {len(current['columns'])}列"
            + ("。狭幅の固定表示を縮小しています。保存寸法は変更しません。" if self.compressed else "")
        )
        focus = node("grid-scroll").querySelector('[role="gridcell"][tabindex="0"]')
        if focus:
            focus.focus()

    def finish_cell(self, dr=0, dc=0):
        if self.calculation_pending is not None:
            self.message("計算処理中です。中断または完了を待ってください。")
            return
        text = str(node("grid-value").value)
        kind = str(node("grid-value-kind").value)
        if len(self.grid.sheet["cells"]) < 200:
            self.finish_value(text, kind, dr, dc)
            return
        token = object()
        self.calculation_pending = token
        self.message("計算中…")
        node("grid-cell-editor").setAttribute("aria-busy", "true")
        node("grid-calculation-cancel").hidden = False
        # Allow a paint/abort before bounded synchronous calculation. The candidate is independent;
        # a newer edit/cancellation never gets overwritten by an earlier queued operation.
        try:
            self.calculation_handle = schedule_cell_calculation(
                self.calculate, token, self.grid, self.grid.sheet["id"], self.grid.active, text, kind, dr, dc
            )
        except CALCULATION_SCHEDULE_ERRORS:
            self.clear_calculation()
            raise

    def calculate(self, token, grid, sheet, active, text, kind, dr, dc):
        if self.calculation_pending is not token:
            return
        try:
            if (
                self.grid is not grid
                or grid.sheet["id"] != sheet
                or not node("native-grid-dialog").open
                or grid.active != active
                or str(node("grid-value").value) != text
                or str(node("grid-value-kind").value) != kind
            ):
                raise ValueError("計算前に入力が変わりました。新しい入力を保持しています。再試行してください。")
            self.finish_value(text, kind, dr, dc)
        except (ValueError, KeyError, IndexError) as exc:
            self.message(str(exc))
        finally:
            if self.calculation_pending is token:
                self.calculation_handle = None  # This timer has already executed.
                self.clear_calculation()

    def clear_calculation(self):
        self.calculation_pending = None
        if self.calculation_handle is not None:
            self.calculation_handle.cancel()
            self.calculation_handle = None
        node("grid-cell-editor").removeAttribute("aria-busy")
        node("grid-calculation-cancel").hidden = True

    def stop_calculation(self, _=None):
        self.clear_calculation()
        self.message("計算を中断しました。入力を保持しています。再試行できます。")

    def finish_value(self, text, kind, dr, dc):
        prior = self.grid.sheet
        active, anchor = self.grid.active, self.grid.anchor
        self.message("計算中…")
        box = node("grid-value")
        try:
            self.grid.write(text, kind=kind)
        except (
            InputValueError,
            engine.FormulaLimit,
            rule_engine.EditViolation,
            data_engine.ColumnHeaderError,
        ) as error:
            input_error(box, str(error))
        box.removeAttribute("aria-invalid")
        node("grid-cell-editor").hidden = True
        if dc:
            self.grid.tab(dc)
        elif dr or self.grid.anchor != self.grid.active:
            self.grid.move(dr, dc)
        self.refresh_values(prior, active, anchor)

    def cancel_cell(self, _event=None):
        self.stop_calculation()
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
        self.ensure_settled()
        if (event.ctrlKey or event.metaKey) and event.key.lower() in ("d", "r"):
            event.preventDefault()
            self.keyboard_fill("down" if event.key.lower() == "d" else "right")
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
            if self.grid.tab(-1 if event.shiftKey else 1):
                event.preventDefault()
                self.render()
        elif event.key in ("Delete", "Backspace"):
            event.preventDefault()
            self.clear_cells(None)

    def refresh_sheets(self):
        picker = node("grid-sheet")
        tabs = node("grid-sheet-tabs")
        picker.replaceChildren()
        tabs.replaceChildren()
        for i, sheet in enumerate(self.grid.table["sheets"]):
            label = sheet["name"] + ("（非表示）" if sheet.get("hidden") else "")
            add(picker, "option", label, value=i)
            if not sheet.get("hidden"):
                add(
                    tabs,
                    "button",
                    label,
                    type="button",
                    data_sheet_index=i,
                    aria_pressed=str(i == self.grid.sheet_index).lower(),
                )
        picker.value = str(self.grid.sheet_index)
        node("grid-sheet-status").textContent = (
            "編集中 "
            + self.grid.sheet["name"]
            + "・本文の初期表示: "
            + (
                layout_engine.require_sheet(self.grid.table, self.grid.table["initial_sheet"])["name"]
                if self.grid.table.get("initial_sheet")
                else "従来の全シート"
            )
        )
        node("grid-sheet-hide").textContent = (
            "シートを再表示" if self.grid.sheet.get("hidden") else "シートを非表示"
        )
        picker = node("grid-cross-sheet")
        previous = str(picker.value)
        picker.replaceChildren()
        for item in self.grid.table["sheets"]:
            add(picker, "option", item["name"], value=item["id"])
        picker.value = previous if layout_engine.sheet(self.grid.table, previous) else self.grid.sheet["id"]
        self.refresh_cross_named(None)

    def preserve_sheet_scroll(self):
        holder = node("grid-scroll")
        self.sheet_scroll[(self.grid.table["id"], self.grid.sheet["id"])] = (holder.scrollTop, holder.scrollLeft)

    def switch_sheet(self, index):
        self.guard_table_controls()
        self.cancel_sheet_remove(None)
        self.preserve_sheet_scroll()
        self.grid.choose_sheet(index)
        self.restore_sheet_scroll = self.sheet_scroll.get((self.grid.table["id"], self.grid.sheet["id"]), (0, 0))
        self.formula_cache_sheet = None
        self.render(focus=False)

    def select_sheet(self, event):
        self.switch_sheet(int(event.target.value))

    def select_sheet_tab(self, event):
        button = event.target.closest("[data-sheet-index]")
        if button:
            self.switch_sheet(int(button.dataset.sheetIndex))

    @staticmethod
    def action_number(key, minimum, maximum, message):
        box = node(key)

        def read():
            try:
                value = int(box.value)
            except ValueError:
                raise ValueError(message) from None
            if not minimum <= value <= maximum:
                raise ValueError(message)
            return value

        return checked_input(box, read)

    def sheet_name(self, action):
        box = node("grid-sheet-name")
        identifier = self.grid.sheet["id"] if action == "rename" else None
        return checked_input(box, lambda: layout_engine.checked_name(self.grid.table, str(box.value), identifier))

    def sheet_action(self, action):
        self.guard_table_controls()
        self.cancel_sheet_remove(None)
        self.preserve_sheet_scroll()
        if action != "add":
            for key in ("grid-sheet-rows", "grid-sheet-columns"):
                node(key).removeAttribute("aria-invalid")
        if action not in ("add", "rename", "duplicate"):
            node("grid-sheet-name").removeAttribute("aria-invalid")
        if action == "add":
            rows = self.action_number("grid-sheet-rows", 1, LIMITS["row"], "行列数を確認してください。")
            columns = self.action_number("grid-sheet-columns", 1, LIMITS["column"], "行列数を確認してください。")
            self.grid.sheet_add(self.sheet_name(action), rows, columns)
        elif action == "rename":
            self.grid.sheet_rename(self.sheet_name(action))
        elif action == "duplicate":
            self.grid.sheet_duplicate(self.sheet_name(action))
        elif action == "hide":
            self.grid.sheet_hide(not self.grid.sheet.get("hidden"))
        elif action == "initial":
            self.grid.sheet_initial()
        elif action in ("up", "down"):
            self.grid.sheet_move(-1 if action == "up" else 1)
        self.restore_sheet_scroll = self.sheet_scroll.get((self.grid.table["id"], self.grid.sheet["id"]), (0, 0))
        self.formula_cache_sheet = None
        self.render(focus=False)

    def prepare_sheet_remove(self, _):
        self.guard_table_controls()
        self.sheet_removal = self.grid.sheet["id"]
        refs = self.chart_refs(self.grid.table["id"], self.sheet_removal)
        formulas = workbook_engine.impacts(self.grid.table, self.sheet_removal)
        pivots = [
            s["name"] + "の集計 " + p["id"]
            for s in self.grid.table["sheets"]
            if s["id"] != self.sheet_removal
            for p in s.get("pivot_views", [])
            if p.get("source_sheet") == self.sheet_removal
        ]
        node("grid-sheet-remove-impact").textContent = (
            "削除対象: "
            + self.grid.sheet["name"]
            + "。数式の影響（確定後#REF!）: "
            + ("、".join(formulas) if formulas else "なし")
            + "。グラフ・集計の参照（先に変更が必要）: "
            + ("、".join(refs + pivots) if refs or pivots else "なし")
        )
        node("grid-sheet-remove-confirm").hidden = False
        node("grid-sheet-remove-cancel").focus()

    def cancel_sheet_remove(self, _):
        self.sheet_removal = None
        node("grid-sheet-remove-confirm").hidden = True

    def confirm_sheet_remove(self, _):
        self.guard_table_controls()
        if self.sheet_removal != self.grid.sheet["id"]:
            raise ValueError("削除対象が変わりました。")
        self.preserve_sheet_scroll()
        self.grid.sheet_delete(self.chart_refs(self.grid.table["id"], self.sheet_removal))
        self.cancel_sheet_remove(None)
        self.restore_sheet_scroll = self.sheet_scroll.get((self.grid.table["id"], self.grid.sheet["id"]), (0, 0))
        self.formula_cache_sheet = None
        self.render(focus=False)

    def operation(self, axis, action):
        def run(_event):
            self.guard_table_controls()
            if action == "delete" and not window.confirm("選択した行列と値を削除しますか？"):
                return
            self.grid.structure(axis, action)
            self.render()

        return self.safe(run)

    def axis_action(self, axis, action):
        def run(_event):
            self.guard_table_controls()
            if action == "resize":
                size = self.action_number("grid-size-" + axis, 1, 2000, "寸法は1〜2000pxです。")
                self.grid.resize(axis, size)
            elif action == "freeze":
                # 結合状態の拒否は値の誤りとは区別する。
                if self.grid.sheet.get("merges"):
                    raise ValueError("結合範囲の固定境界変更は先に結合を解除してください。")
                count = self.action_number(
                    "grid-frozen-" + axis,
                    0,
                    len(self.grid.sheet[AXES[axis]]),
                    "固定する行列数を確認してください。",
                )
                self.grid.freeze(axis, count)
            else:
                getattr(self.grid, action)(axis)
            self.render()

        return self.safe(run)

    def undo(self, _event):
        self.guard_table_controls()
        self.grid.undo()
        self.render()

    def merge_options(self):
        return str(node("grid-merge-mode").value), bool(node("grid-merge-center").checked)

    def merge_selection(self):
        return self.grid.sheet["id"], self.grid.bounds

    def invalidate_merge_options(self, _event):
        if self.merge_pending is not None:
            self.cancel_merge(None)
            self.message("結合範囲または中央揃えが変化しました。再度確認してください。")

    def invalidate_merge_selection(self):
        if self.merge_pending is not None and self.merge_pending[0] != self.merge_selection():
            self.cancel_merge(None)

    def begin_merge(self, _event):
        self.ensure_formula_idle()
        self.cancel_merge(None)
        mode, center = self.merge_options()
        discarded = self.grid.merge_preview(mode)
        if not discarded:
            self.grid.merge(mode, center)
            self.render()
            return
        self.merge_pending = (self.merge_selection(), mode, center, discarded)
        node("grid-merge-lost").textContent = "\n".join(
            f"{cell_label(r, c)} {value['kind']}: {value['value']}" for r, c, value in discarded
        )
        node("grid-merge-confirm").hidden = False
        node("grid-merge-cancel").focus()

    def cancel_merge(self, _event):
        self.merge_pending = None
        node("grid-merge-confirm").hidden = True

    def confirm_merge(self, _event):
        self.ensure_formula_idle()
        if self.merge_pending is None:
            raise ValueError("結合内容を確認してください。")
        selection, mode, center, discarded = self.merge_pending
        if self.merge_options() != (mode, center) or self.merge_selection() != selection:
            self.cancel_merge(None)
            raise ValueError("結合の設定または選択範囲が変化しました。再度確認してください。")
        if self.grid.merge_preview(mode) != discarded:
            self.cancel_merge(None)
            raise ValueError("選択範囲または内容が変化しました。再度確認してください。")
        self.grid.merge(mode, center, confirmed=True)
        self.cancel_merge(None)
        self.render()

    def update_formula(self):
        if self.grid is None:
            return
        sheet = self.grid.sheet
        if self.formula_cache_sheet is not sheet:
            saved = self.grid.render_diagnostics
            if saved is not None and saved[0] is sheet:
                self.formula_cache = saved[1]
                self.cross_links = saved[2]
            elif self.grid.table.get("layout_version"):
                _, all_problems, self.cross_links = workbook_engine.recalculate(self.grid.table)
                sid = sheet["id"]
                local = {
                    key[1:]: {dep[1:] for dep in inputs if dep[0] == sid}
                    for key, inputs in self.cross_links.items()
                    if key[0] == sid
                }
                self.formula_cache = (all_problems.get(sid, {}), local)
            else:
                self.formula_cache = diagnostics(sheet, self.grid.table)
                self.cross_links = {}
            self.formula_cache_sheet = sheet
        problems, dependencies = self.formula_cache
        active = self.formula_target if self.formula_dirty else self.grid.active
        label = cell_label(*active)
        if not self.formula_dirty:
            self.formula_target = active
            node("grid-formula-text").value = formula_text(self.grid.cell(*active))
        node("grid-formula-clock").textContent = (
            "計算時点（UTC）: " + sheet["calculation_at"] + " / " + sheet["calculation_zone"]
            if sheet.get("calculation_at")
            else "現在時刻を使わない式"
        )
        node("grid-formula-target").textContent = label + (" の未確定数式" if self.formula_dirty else " の数式")
        refs = dependencies.get(active, set())
        dependents = {pos for pos, inputs in dependencies.items() if active in inputs}
        note = problems.get(active, "")
        if not engine.managed(sheet) and self.grid.cell(*active).get("formula"):
            note = "旧数式・保存時の結果（未検証）。"
        node("grid-formula-status").textContent = (
            note
            + " 参照元："
            + "、".join(cell_label(*p) for p in sorted(refs))
            + "、".join(
                layout_engine.require_sheet(self.grid.table, p[0])["name"] + "!" + cell_label(*p[1:])
                for p in sorted(self.cross_links.get((sheet["id"], *active), set()))
                if p[0] != sheet["id"]
            )
            + " / 参照先："
            + "、".join(cell_label(*p) for p in sorted(dependents))
            + "、".join(
                layout_engine.require_sheet(self.grid.table, p[0])["name"] + "!" + cell_label(*p[1:])
                for p, inputs in self.cross_links.items()
                if p[0] != sheet["id"] and (sheet["id"], *active) in inputs
            )
        )
        highlights = {p: "source" for p in refs}
        highlights.update({p: "dependent" for p in dependents if p not in highlights})
        for pos in self.formula_highlights.keys() | highlights.keys():
            if self.formula_highlights.get(pos) != highlights.get(pos) and pos in self.rendered_values:
                self.rendered_values[pos][0].setAttribute("data-formula-reference", highlights.get(pos, ""))
        self.formula_highlights = highlights

    def filter_functions(self, _event):
        query = str(node("grid-function-query").value).strip().casefold()
        picker = node("grid-function-choice")
        selected = str(picker.value)
        picker.replaceChildren()
        for name, spec in engine.FUNCTIONS.items():
            if query in " ".join((name, *spec[:3])).casefold():
                add(picker, "option", f"{spec[0]} / {name} — {spec[1]}", value=name)
        if selected in engine.FUNCTIONS and any(str(option.value) == selected for option in picker.options):
            picker.value = selected
        self.function_help(None)

    def function_help(self, _event):
        picker = node("grid-function-choice")
        name = str(picker.value)
        if name not in engine.FUNCTIONS:
            node("grid-function-help").textContent = "該当する関数がありません。"
            return
        picker.removeAttribute("aria-invalid")
        category, meaning, args, example, _, _ = engine.FUNCTIONS[name]
        node(
            "grid-function-help"
        ).textContent = (
            f"{category}：{meaning}。引数：{args}。入力例：={example}。型・引数・範囲の不一致はエラーになります。"
        )

    def insert_function(self, _event):
        self.ensure_settled()
        picker = node("grid-function-choice")
        name = str(picker.value)
        if name not in engine.FUNCTIONS:
            input_error(picker, "入力候補から関数を選択してください。")
        picker.removeAttribute("aria-invalid")
        box = node("grid-formula-text")
        example = engine.FUNCTIONS[name][3]
        if not self.formula_dirty or not str(box.value):
            box.value = "=" + example
        else:
            box.setRangeText(example, int(box.selectionStart), int(box.selectionEnd), "end")
        self.formula_dirty = True
        box.focus()
        self.update_formula()

    def edit_formula(self, _event):
        self.formula_dirty = True
        self.update_formula()

    def insert_reference(self, _event):
        self.ensure_settled()
        if not self.formula_dirty:
            raise ValueError("数式欄を編集してから参照範囲を選択してください。")
        box = node("grid-formula-text")
        start, end = int(box.selectionStart), int(box.selectionEnd)
        box.setRangeText(self.grid.selection, start, end, "end")
        box.focus()
        self.update_formula()

    def refresh_cross_named(self, _):
        sheet = layout_engine.require_sheet(self.grid.table, str(node("grid-cross-sheet").value))
        choice = node("grid-cross-named")
        previous = str(choice.value)
        choice.replaceChildren()
        add(choice, "option", "セルまたは範囲", value="")
        for named in sheet.get("data_tables", []):
            add(choice, "option", named["name"], value=named["id"])
        if any(str(o.value) == previous for o in choice.options):
            choice.value = previous
        self.cross_address_required(None)

    def cross_address_required(self, _):
        required = not str(node("grid-cross-named").value)
        target = node("grid-cross-address")
        node("grid-cross-address-required").hidden = not required
        if required:
            target.setAttribute("aria-required", "true")
        else:
            target.removeAttribute("aria-required")
            target.removeAttribute("aria-invalid")

    def cross_address(self, source):
        refs = str(node("grid-cross-address").value).strip().upper().split(":")
        if not 1 <= len(refs) <= 2:
            raise ValueError("別シートの参照はA1またはA1:B2です。")
        for value in refs:
            r, c, *_ = engine.reference(value)
            if not 0 <= r < len(source["rows"]) or not 0 <= c < len(source["columns"]):
                raise ValueError("別シートのセル範囲を確認してください。")
        return engine.qualified_address(source["name"], refs[0], False, refs[1] if len(refs) == 2 else None)

    def insert_cross_reference(self, _):
        self.ensure_settled()
        source = layout_engine.require_sheet(self.grid.table, str(node("grid-cross-sheet").value))
        named = str(node("grid-cross-named").value)
        self.cross_address_required(None)
        if named:
            target = data_engine.table(source, named)["name"]
            text = engine.qualified_address(source["name"], target, True)
        else:
            text = checked_input(node("grid-cross-address"), lambda: self.cross_address(source))
        box = node("grid-formula-text")
        if not self.formula_dirty and not str(box.value):
            box.value = "=" + text
        else:
            box.setRangeText(text, int(box.selectionStart), int(box.selectionEnd), "end")
        self.formula_dirty = True
        box.focus()
        self.update_formula()

    def commit_formula(self, _event):
        self.ensure_settled()
        if self.formula_target is None:
            raise ValueError("数式の対象セルを選択してください。")
        box = node("grid-formula-text")
        text = str(box.value)
        if len(text) > engine.MAX_FORMULA:
            input_error(box, "数式は2,000文字以内です。")
        if not text.startswith("="):
            input_error(box, "数式は=で始めてください。")
        box.removeAttribute("aria-invalid")
        previous = self.grid.anchor, self.grid.active
        try:
            self.grid.select(*self.formula_target)
            self.grid.write(text, kind="formula")
        except (
            InputValueError,
            engine.FormulaLimit,
            rule_engine.EditViolation,
            data_engine.ColumnHeaderError,
        ) as error:
            self.grid.anchor, self.grid.active = previous
            input_error(box, str(error))
        except ValueError:
            self.grid.anchor, self.grid.active = previous
            raise
        self.formula_dirty = False
        self.render()

    def cancel_formula(self, _event):
        self.formula_dirty = False
        node("grid-formula-text").removeAttribute("aria-invalid")
        self.update_formula()

    def clear_cells(self, _event):
        self.ensure_formula_idle()
        self.grid.clear()
        self.render()

    def ensure_formula_idle(self):
        if self.formula_dirty:
            raise ValueError("未確定の数式欄を先に確定または取り消してください。")

    def ensure_settled(self):
        if not node("grid-cell-editor").hidden:
            raise ValueError("セルの確定または取消を先に実行してください。")

    def copy_batch(self, cut=False, event=None):
        self.ensure_formula_idle()
        self.ensure_settled()
        data = self.grid.copy_range()
        text = tsv(data)
        self.clipboard = (self.grid.table["id"], self.grid.sheet_index, self.grid.bounds, data, cut)
        box = node("grid-paste-text")
        box.value = text
        if event is not None:
            event.clipboardData.setData("text/plain", text)
            event.preventDefault()
        else:
            box.focus()
            box.select()
        self.message(
            "切り取り元は貼付確定まで保持します。"
            if cut
            else "範囲をコピーしました。TSVは文字列として外部へ渡せます。"
        )

    def paste_batch(self, external=False, event=None):
        self.ensure_formula_idle()
        self.ensure_settled()
        mode = str(node("grid-paste-mode").value)
        if external or event is not None:
            if event is not None:
                event.preventDefault()
                text = str(event.clipboardData.getData("text/plain"))
            else:
                text = str(node("grid-paste-text").value)
            data = (
                parse_tsv(text)
                if event is not None
                else checked_input(node("grid-paste-text"), lambda: parse_tsv(text))
            )
            # 外部TSVに型・書式・数式はない。すべて文字列で読み込む。
            try:
                self.grid.paste_range(data, "values")
            except (rule_engine.EditViolation, data_engine.ColumnHeaderError) as error:
                if event is not None:
                    raise
                input_error(node("grid-paste-text"), str(error))
        else:
            if self.clipboard is None:
                raise ValueError("先に範囲をコピーしてください。")
            table, idx, bounds, data, cut = self.clipboard
            if cut and (table != self.grid.table["id"] or idx != self.grid.sheet_index):
                raise ValueError("別シートへの切り取りは未対応です。元データは保持します。")
            self.grid.paste_range(data, mode, (bounds, data) if cut else None)
            if cut:
                self.clipboard = None
        self.render()

    def clear_batch(self, _event):
        self.ensure_formula_idle()
        self.ensure_settled()
        self.grid.clear_range(str(node("grid-clear-mode").value))
        self.render()

    def fill_count(self, direction):
        try:
            count = int(node("grid-fill-count").value)
        except ValueError:
            raise ValueError("連続入力する方向とセル数を指定してください。") from None
        if not 1 <= count <= LIMITS["row"]:
            raise ValueError("連続入力する方向とセル数を指定してください。")
        _, r2, _, c2 = self.grid.bounds
        rows, columns = len(self.grid.sheet["rows"]), len(self.grid.sheet["columns"])
        if direction == "down" and r2 + count >= rows or direction == "right" and c2 + count >= columns:
            raise ValueError("行列の範囲外です。")
        return count

    def fill_batch(self, _event):
        self.ensure_formula_idle()
        self.ensure_settled()
        direction = str(node("grid-fill-direction").value)
        count = checked_input(node("grid-fill-count"), lambda: self.fill_count(direction))
        self.grid.fill_range(direction, count, node("grid-fill-series").checked)
        self.render()

    def keyboard_fill(self, direction):
        self.ensure_formula_idle()
        self.ensure_settled()
        r1, r2, c1, c2 = self.grid.bounds
        if direction == "down" and r2 > r1:
            source, count = (r1, r1, c1, c2), r2 - r1
        elif direction == "right" and c2 > c1:
            source, count = (r1, r2, c1, c1), c2 - c1
        else:
            raise ValueError("複製元と複製先を選択してください。")
        old = self.grid.anchor, self.grid.active
        try:
            self.grid.select(source[0], source[2])
            self.grid.select(source[1], source[3], True)
            self.grid.fill_range(direction, count, False)
        finally:
            self.grid.anchor, self.grid.active = old
        self.render()

    def search_batch(self, _event):
        self.ensure_formula_idle()
        self.ensure_settled()
        box = node("grid-search-query")
        query, mode = str(box.value), str(node("grid-search-mode").value)
        if not query:
            input_error(box, "検索語と対象を確認してください。")
        box.removeAttribute("aria-invalid")
        whole = bool(node("grid-search-whole").checked)
        matches = self.grid.find_range(query, mode, whole)
        self.search_context = (self.grid.table["id"], self.grid.sheet_index, query, mode, whole, matches)
        result = node("grid-search-results")
        result.replaceChildren()
        for i, (r, c, text) in enumerate(matches):
            add(result, "option", f"{cell_label(r, c)}: {text}", value=i)
        self.message(f"{len(matches)}件見つかりました。")

    def move_to_match(self, _event):
        self.ensure_formula_idle()
        self.ensure_settled()
        matches = self.current_matches()
        value = str(node("grid-search-results").value)
        if value == "":
            raise ValueError("検索結果を選択してください。")
        r, c, _ = matches[int(value)]
        self.grid.select(r, c)
        self.render()

    def current_matches(self):
        if self.search_context is None:
            raise ValueError("先に検索してください。")
        table, idx, query, mode, whole, matches = self.search_context
        if (table, idx, query, mode, whole) != (
            self.grid.table["id"],
            self.grid.sheet_index,
            str(node("grid-search-query").value),
            str(node("grid-search-mode").value),
            bool(node("grid-search-whole").checked),
        ):
            raise ValueError("検索条件が変化しました。再度検索してください。")
        return matches

    def begin_replace(self, every):
        self.ensure_formula_idle()
        self.ensure_settled()
        matches = self.current_matches()
        selected = str(node("grid-search-results").value)
        if not every and selected == "":
            raise ValueError("置換する検索結果を選択してください。")
        chosen = matches if every else [matches[int(selected)]]
        if not chosen:
            raise ValueError("置換するセルがありません。")
        text = str(node("grid-replace-text").value)
        self.replace_pending = (self.search_context, chosen, text)
        node("grid-replace-list").textContent = "\n".join(f"{cell_label(r, c)}: {value}" for r, c, value in chosen)
        node("grid-replace-confirm").hidden = False
        node("grid-replace-cancel").focus()

    def cancel_replace(self, _event):
        self.replace_pending = None
        node("grid-replace-confirm").hidden = True

    def confirm_replace(self, _event):
        self.ensure_formula_idle()
        self.ensure_settled()
        self.current_matches()
        if self.replace_pending is None:
            raise ValueError("置換内容を確認してください。")
        context, chosen, text = self.replace_pending
        if context != self.search_context or text != str(node("grid-replace-text").value):
            raise ValueError("置換内容が変化しました。再度確認してください。")
        replacement = node("grid-replace-text")
        try:
            self.grid.replace_range(chosen, context[2], text, context[3])
        except (
            InputValueError,
            engine.FormulaProblem,
            engine.FormulaLimit,
            rule_engine.EditViolation,
            data_engine.ColumnHeaderError,
        ) as error:
            input_error(replacement, str(error))
        replacement.removeAttribute("aria-invalid")
        self.cancel_replace(None)
        self.search_context = None
        node("grid-search-results").replaceChildren()
        self.render()

    def update_mixed(self, _event=None):
        indicator = node("grid-format-mixed")
        if not indicator.closest("details").open or self.grid is None:
            return
        mixed = self.grid.mixed_format()
        labels = [str(node("grid-format-" + key).labels[0].textContent) for key in mixed]
        indicator.textContent = "混在: " + "、".join(labels) if mixed else "共通書式"

    @staticmethod
    def format_options(key):
        if key == "number_format":
            return [
                ("standard", "標準"),
                ("text", "文字列"),
                (MARKDOWN_EMPHASIS, "Markdown強調（文字列の表示のみ）"),
                ("integer", "整数"),
                ("date", "日付"),
                ("time", "時刻"),
                ("datetime", "日時"),
            ] + [
                (f"{name}:{n}", f"{label} 小数{n}桁")
                for name, label in (
                    ("decimal", "数値"),
                    ("group", "桁区切り"),
                    ("percent", "割合"),
                    ("currency:JPY", "円"),
                    ("currency:USD", "米ドル"),
                    ("currency:EUR", "ユーロ"),
                    ("currency:GBP", "英ポンド"),
                )
                for n in range(7)
            ]
        labels = {
            "sans": "ゴシック系",
            "serif": "明朝系",
            "mono": "等幅",
            "left": "左",
            "center": "中央",
            "right": "右",
            "top": "上",
            "middle": "中央",
            "bottom": "下",
            "horizontal": "横",
            "vertical": "縦",
            "rotated": "横倒し",
            "minus": "負号",
            "parentheses": "括弧",
            "zero": "0",
            "blank": "空表示",
            "dash": "ダッシュ",
        }
        return [
            (str(v), "有効" if v is True else "無効" if v is False else labels.get(v, str(v))) for v in FIELDS[key]
        ]

    def format_patch(self):
        values = {}
        for key in FIELDS:
            box = node("grid-format-" + key)
            raw = str(box.value).strip()
            box.removeAttribute("aria-invalid")
            if not raw:
                continue
            if raw == "reset":
                values[key] = None
            elif key in ("bold", "italic", "underline", "strikethrough", "wrap"):
                values[key] = raw == "True"
            elif key in ("font_size", "indent"):
                values[key] = int(raw)
            else:
                values[key] = raw
            if key in ("foreground", "background"):
                checked_input(box, lambda: validate_style({key: values[key]}))
        return values

    def preview_format(self, _event):
        patch = self.format_patch()
        if patch.get("number_format") == MARKDOWN_EMPHASIS:
            node("grid-format-example").textContent = "例: 強調表示（元の文字列 **強調** を保持）"
            return
        node("grid-format-example").textContent = "例: " + " / ".join(
            display({"input": {"kind": "number", "value": v}, "style": patch}) for v in (0.125, -1234.5, 0)
        )

    def apply_format(self, _event):
        self.ensure_formula_idle()
        self.grid.format(self.format_patch())
        for key in FIELDS:
            node("grid-format-" + key).value = ""
        self.render()

    def copy_format(self, _event):
        self.copied_formats = self.grid.copy_format()
        self.message("文字・表示書式をコピーしました。値・罫線は含みません。")

    def paste_format(self, _event):
        self.ensure_formula_idle()
        self.grid.paste_format(self.copied_formats)
        self.render()

    def redo(self, _event):
        self.guard_table_controls()
        self.grid.redo()
        self.render()

    def use_chart_range(self, _event):
        r1, r2, c1, c2 = self.grid.bounds
        if r1 == r2:
            raise ValueError("見出しと明細の範囲を選択してください。")
        table, sheet = self.grid.table["id"], self.grid.sheet["id"]
        self.finish(True)
        self.chart_source(table, sheet, (r1, r2, c1, c2))

    def finish(self, apply):
        if apply and (
            not node("grid-cell-editor").hidden
            or self.merge_pending is not None
            or self.replace_pending is not None
            or self.rule_controls.removal is not None
            or self.sheet_removal is not None
            or self.formula_dirty
        ):
            raise ValueError("セルの確定または取消を先に実行してください。")
        dirty = self.grid.table != self.grid.original or self.formula_dirty or not node("grid-cell-editor").hidden
        if not apply and dirty and not window.confirm("未保存の表編集を取り消しますか？"):
            return
        if not apply and self.calculation_pending is not None:
            self.stop_calculation()
        if apply or not dirty:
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
            t.div(
                id="grid-sheet-tabs",
                classes="row",
                on_click=self.safe(self.select_sheet_tab),
                aria_label="シートタブ",
            )
            with t.details():
                t.summary("シートの管理")
                t.p(id="grid-sheet-status", role="status")
                required_label("grid-sheet-name", "シート名（追加・改名・複製で必須、200文字まで）")
                t.input(id="grid-sheet-name", type="text", aria_required="true", aria_describedby="grid-message")
                required_label("grid-sheet-rows", "追加するシートの行数")
                t.input(
                    id="grid-sheet-rows",
                    type="number",
                    min=1,
                    max=LIMITS["row"],
                    value=10,
                    aria_required="true",
                    aria_describedby="grid-message",
                )
                required_label("grid-sheet-columns", "追加するシートの列数")
                t.input(
                    id="grid-sheet-columns",
                    type="number",
                    min=1,
                    max=LIMITS["column"],
                    value=5,
                    aria_required="true",
                    aria_describedby="grid-message",
                )
                for label, action in (
                    ("シートを追加", "add"),
                    ("シート名を変更", "rename"),
                    ("シートを複製", "duplicate"),
                    ("シートを左へ", "up"),
                    ("シートを右へ", "down"),
                    ("本文の初期シートに指定", "initial"),
                ):
                    t.button(
                        label, type="button", on_click=self.safe(lambda _, key=action: self.sheet_action(key))
                    )
                t.button(
                    "シートを非表示",
                    id="grid-sheet-hide",
                    type="button",
                    on_click=self.safe(lambda _: self.sheet_action("hide")),
                )
                t.button("シートを削除", type="button", on_click=self.safe(self.prepare_sheet_remove))
                with t.div(
                    id="grid-sheet-remove-confirm", hidden=True, role="group", aria_label="シート削除の確認"
                ):
                    t.p(id="grid-sheet-remove-impact")
                    t.button(
                        "シート削除を取消",
                        id="grid-sheet-remove-cancel",
                        type="button",
                        on_click=self.cancel_sheet_remove,
                    )
                    t.button("シートの削除を確定", type="button", on_click=self.safe(self.confirm_sheet_remove))
            t.p(id="grid-message", role="status", aria_live="polite")
            with t.details():
                t.summary("数式バー")
                t.p(id="grid-formula-target")
                required_label("grid-formula-text", "数式（=から始める）")
                t.input(
                    id="grid-formula-text",
                    type="text",
                    aria_required="true",
                    aria_describedby="grid-message",
                    on_input=self.safe(self.edit_formula),
                )
                t.button("選択範囲を数式へ挿入", type="button", on_click=self.safe(self.insert_reference))
                required_label("grid-cross-sheet", "参照するシート")
                t.select(
                    id="grid-cross-sheet", aria_required="true", on_change=self.safe(self.refresh_cross_named)
                )
                t.label("名前付き明細またはセル", for_="grid-cross-named")
                t.select(id="grid-cross-named", on_change=self.safe(self.cross_address_required))
                with t.label(for_="grid-cross-address"):
                    t.span(
                        "* ",
                        id="grid-cross-address-required",
                        classes="required",
                        title="必須",
                        aria_hidden="true",
                    )
                    t.span("別シートのセルまたは範囲")
                t.input(
                    id="grid-cross-address", type="text", aria_required="true", aria_describedby="grid-message"
                )
                t.button("別シートの参照を挿入", type="button", on_click=self.safe(self.insert_cross_reference))
                t.button("数式を確定", type="button", on_click=self.safe(self.commit_formula))
                t.button("数式欄を取消", type="button", on_click=self.safe(self.cancel_formula))
                t.p(id="grid-formula-status", role="status")
                t.p(id="grid-formula-clock", role="status")
                t.label("用途・関数名で候補検索", for_="grid-function-query")
                t.input(id="grid-function-query", type="text", on_input=self.safe(self.filter_functions))
                required_label("grid-function-choice", "挿入する関数候補")
                t.select(
                    id="grid-function-choice",
                    aria_required="true",
                    aria_describedby="grid-message",
                    on_change=self.safe(self.function_help),
                )
                t.p(id="grid-function-help", role="status")
                t.button("関数の入力例を挿入", type="button", on_click=self.safe(self.insert_function))
            with t.details(on_toggle=self.safe(self.refresh_chart)):
                t.summary("関連グラフの更新プレビュー")
                t.div(id="grid-live-charts", aria_label="未保存の同じ表のグラフ結果")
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
                    on_click=self.safe(self.clear_cells),
                )
                t.button("行列・セルの操作を元に戻す", type="button", on_click=self.safe(self.undo))
                t.button("表計算の操作をやり直す", type="button", on_click=self.safe(self.redo))
            with t.details():
                t.summary("罫線")
                t.label("描画方法", for_="grid-pen-mode")
                with t.select(id="grid-pen-mode", on_change=self.safe(self.pen_mode)):
                    for value, label in (("select", "選択"), ("pen", "罫線ペン"), ("eraser", "消しゴム")):
                        t.option(label, value=value)
                t.p("ペン・消しゴムはセルの辺に沿ってなぞります。指を離すと一操作として確定します。")
                t.label("罫線の位置", for_="grid-border-placement")
                with t.select(id="grid-border-placement", on_change=self.safe(self.border_requirement)):
                    for value, label in (
                        ("top", "上"),
                        ("bottom", "下"),
                        ("left", "左"),
                        ("right", "右"),
                        ("outer", "外枠"),
                        ("vertical", "内側の縦だけ"),
                        ("horizontal", "内側の横だけ"),
                        ("grid", "格子"),
                        ("diagonal_down", "右下への斜線"),
                        ("diagonal_up", "右上への斜線"),
                        ("none", "罫線なし"),
                    ):
                        t.option(label, value=value)
                t.label("線種", for_="grid-border-line")
                with t.select(id="grid-border-line", on_change=self.safe(self.border_preview)):
                    for value, label in (
                        ("solid", "実線"),
                        ("double", "二重線"),
                        ("dotted", "点線"),
                        ("dashed", "破線"),
                    ):
                        t.option(label, value=value)
                with t.label(for_="grid-border-width"):
                    t.span(
                        "* ", id="grid-border-width-required", classes="required", title="必須", aria_hidden="true"
                    )
                    t.span("線幅（描画・設定時必須、1〜6px）")
                t.input(
                    id="grid-border-width",
                    aria_required="true",
                    aria_describedby="grid-message",
                    type="number",
                    min=1,
                    max=6,
                    value=1,
                    on_input=self.safe(self.border_preview),
                )
                with t.div(classes="row"):
                    for width, label in ((1, "細"), (2, "中"), (4, "太")):
                        t.button(
                            label,
                            type="button",
                            on_click=self.safe(
                                lambda _, n=width: (
                                    setattr(node("grid-border-width"), "value", str(n)),
                                    self.border_preview(None),
                                )
                            ),
                        )
                t.label("罫線色（RGB）", for_="grid-border-color")
                t.input(
                    id="grid-border-color", type="color", value="#223366", on_input=self.safe(self.border_preview)
                )
                with t.div(classes="row"):
                    for color, label in (
                        ("#223366", "紺"),
                        ("#808080", "灰"),
                        ("#d03030", "赤"),
                        ("#111111", "黒"),
                    ):
                        t.button(
                            label,
                            type="button",
                            on_click=self.safe(
                                lambda _, v=color: (
                                    setattr(node("grid-border-color"), "value", v),
                                    self.border_preview(None),
                                )
                            ),
                        )
                t.p("罫線の見本", id="grid-border-sample")
                t.p(id="grid-border-hint", role="status")
                t.button("選択範囲に罫線を適用", type="button", on_click=self.safe(self.apply_border))
                with t.label():
                    t.input(
                        id="grid-show-guides",
                        type="checkbox",
                        checked=True,
                        on_change=self.safe(lambda _: self.render()),
                    )
                    t.span("補助グリッドを表示")
            t.div(
                id="grid-scroll",
                classes="native-grid-scroll",
                on_keydown=self.safe(self.key),
                on_copy=self.safe(lambda e: self.copy_batch(False, e)),
                on_cut=self.safe(lambda e: self.copy_batch(True, e)),
                on_paste=self.safe(lambda e: self.paste_batch(event=e)),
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
                    aria_describedby="grid-message",
                    on_keydown=self.safe(self.editor_key),
                    on_compositionstart=lambda _: setattr(self, "composing", True),
                    on_compositionend=lambda _: setattr(self, "composing", False),
                )
                t.label("入力の型", for_="grid-value-kind")
                with t.select(id="grid-value-kind"):
                    t.option("文字列", value="text")
                    t.option("数値", value="number")
                    t.option("数式（=から）", value="formula")
                    for label, kind in (
                        ("日付", "date"),
                        ("時刻", "time"),
                        ("日時", "datetime"),
                        ("真偽値", "boolean"),
                        ("エラー値", "error"),
                    ):
                        t.option(label, value=kind)
                t.button("セル入力を確定", type="button", on_click=self.safe(lambda _: self.finish_cell()))
                t.button(
                    "計算を中断（入力を保持）",
                    id="grid-calculation-cancel",
                    hidden=True,
                    type="button",
                    on_click=self.stop_calculation,
                )
                t.button("セル入力を取消", type="button", on_click=self.cancel_cell)
            with t.details(id="grid-batch-controls", on_toggle=self.safe(self.batch_toggle)):
                t.summary("コピー・連続入力・検索置換")
                t.button("範囲をコピー", type="button", on_click=self.safe(lambda _: self.copy_batch()))
                t.button("範囲を切り取り", type="button", on_click=self.safe(lambda _: self.copy_batch(True)))
                t.label("貼り付ける形式", for_="grid-paste-mode")
                with t.select(id="grid-paste-mode"):
                    for key, label in (
                        ("all", "すべて"),
                        ("values", "値のみ"),
                        ("formats", "書式のみ"),
                        ("transpose", "行列入れ替え"),
                        ("formulas", "式のみ"),
                    ):
                        t.option(label, value=key)
                t.button(
                    "コピーした範囲を貼り付け", type="button", on_click=self.safe(lambda _: self.paste_batch())
                )
                t.label("外部のタブ区切り文字列（文字列のみ、式は実行しない）", for_="grid-paste-text")
                t.textarea(id="grid-paste-text", rows=4, aria_describedby="grid-message")
                t.button(
                    "TSVを値として貼り付け", type="button", on_click=self.safe(lambda _: self.paste_batch(True))
                )
                t.label("消去対象", for_="grid-clear-mode")
                with t.select(id="grid-clear-mode"):
                    for key, label in (("values", "内容のみ"), ("formats", "書式のみ"), ("all", "内容と書式")):
                        t.option(label, value=key)
                t.button("選択範囲を消去", type="button", on_click=self.safe(self.clear_batch))
                t.label("連続入力の方向", for_="grid-fill-direction")
                with t.select(id="grid-fill-direction"):
                    t.option("下", value="down")
                    t.option("右", value="right")
                required_label("grid-fill-count", "追加する行または列の数")
                t.input(
                    id="grid-fill-count",
                    type="number",
                    min=1,
                    max=LIMITS["row"],
                    value=1,
                    aria_required="true",
                    aria_describedby="grid-message",
                )
                with t.label():
                    t.input(id="grid-fill-series", type="checkbox")
                    t.span("数値・日付の連続値（オフは複製）")
                t.button("選択範囲から連続入力", type="button", on_click=self.safe(self.fill_batch))
                t.p("フィルハンドルで下・右へドラッグ。Ctrl+D/Rで選択範囲内を複製できます。")
                required_label("grid-search-query", "検索語")
                t.input(id="grid-search-query", type="text", aria_required="true", aria_describedby="grid-message")
                t.label("検索対象", for_="grid-search-mode")
                with t.select(id="grid-search-mode"):
                    t.option("表示値", value="values")
                    t.option("数式", value="formulas")
                with t.label():
                    t.input(id="grid-search-whole", type="checkbox", checked=True)
                    t.span("シート全体（オフは選択範囲）")
                t.button("セルを検索", type="button", on_click=self.safe(self.search_batch))
                t.label("検索結果", for_="grid-search-results")
                t.select(id="grid-search-results")
                t.button("選択した結果へ移動", type="button", on_click=self.safe(self.move_to_match))
                t.label("置換後の文字列", for_="grid-replace-text")
                t.input(id="grid-replace-text", type="text", aria_describedby="grid-message")
                t.button(
                    "選択した一件を置換", type="button", on_click=self.safe(lambda _: self.begin_replace(False))
                )
                t.button(
                    "検索結果を一括置換", type="button", on_click=self.safe(lambda _: self.begin_replace(True))
                )
                with t.div(id="grid-replace-confirm", hidden=True, classes="panel", role="alert"):
                    t.p("置換対象を確認してください。")
                    t.pre(id="grid-replace-list")
                    t.button("置換を取消", id="grid-replace-cancel", type="button", on_click=self.cancel_replace)
                    t.button("対象を置換する", type="button", on_click=self.safe(self.confirm_replace))
            with t.details(on_toggle=self.update_mixed):
                t.summary("文字・表示書式")
                t.p(id="grid-format-mixed", role="status")
                for key, label in (
                    ("font", "フォント"),
                    ("font_size", "文字サイズ"),
                    ("bold", "太字"),
                    ("italic", "斜体"),
                    ("underline", "下線"),
                    ("strikethrough", "取り消し線"),
                    ("alignment", "横揃え"),
                    ("vertical", "縦揃え"),
                    ("indent", "インデント"),
                    ("wrap", "折り返し"),
                    ("orientation", "文字の向き"),
                    ("negative", "負数"),
                    ("zero", "ゼロ"),
                    ("number_format", "表示形式"),
                ):
                    t.label(label, for_="grid-format-" + key)
                    with t.select(id="grid-format-" + key, on_change=self.safe(self.preview_format)):
                        t.option("変更しない", value="")
                        t.option("既定に戻す", value="reset")
                        for value, option in self.format_options(key):
                            t.option(option, value=str(value))
                for key, label in (("foreground", "文字色"), ("background", "背景色")):
                    t.label(label + "（#RRGGBB、空欄は変更しない）", for_="grid-format-" + key)
                    t.input(
                        id="grid-format-" + key,
                        type="text",
                        placeholder="#223366",
                        aria_describedby="grid-message",
                    )
                t.p(id="grid-format-example", role="status")
                t.button("選択範囲に文字・表示書式を適用", type="button", on_click=self.safe(self.apply_format))
                t.button(
                    "文字・表示書式を解除",
                    type="button",
                    on_click=self.safe(lambda _: (self.grid.clear_format(), self.render())),
                )
                t.button("文字・表示書式をコピー", type="button", on_click=self.safe(self.copy_format))
                t.button("文字・表示書式を貼り付け", type="button", on_click=self.safe(self.paste_format))
                for name, label in (
                    ("heading", "見出し書式"),
                    ("stripe", "交互色"),
                    ("total", "最終行を合計書式"),
                ):
                    t.button(
                        label,
                        type="button",
                        on_click=self.safe(lambda _, n=name: (self.grid.format_preset(n), self.render())),
                    )
            self.data_controls.controls()
            self.pivot_controls.controls()
            self.rule_controls.controls()
            if self.chart_source:
                t.button("選択範囲をグラフ元に指定", type="button", on_click=self.safe(self.use_chart_range))
            with t.details():
                t.summary("セルの結合・解除")
                t.label("結合範囲", for_="grid-merge-mode")
                with t.select(id="grid-merge-mode", on_change=self.invalidate_merge_options):
                    t.option("長方形", value="rectangle")
                    t.option("行ごと", value="rows")
                    t.option("列ごと", value="columns")
                with t.label():
                    t.input(id="grid-merge-center", type="checkbox", on_change=self.invalidate_merge_options)
                    t.span("結合して中央揃え")
                t.button("結合する", type="button", on_click=self.safe(self.begin_merge))
                t.button(
                    "結合を解除", type="button", on_click=self.safe(lambda _: (self.grid.unmerge(), self.render()))
                )
                with t.div(id="grid-merge-confirm", hidden=True, classes="panel", role="alert"):
                    t.p("左上以外の入力が空欄になります。対象番地と内容を確認してください。")
                    t.pre(id="grid-merge-lost")
                    t.button("結合を取消", id="grid-merge-cancel", type="button", on_click=self.cancel_merge)
                    t.button("左上だけ残して結合", type="button", on_click=self.safe(self.confirm_merge))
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
                        required_label("grid-size-" + axis, label + "の寸法（px）")
                        t.input(
                            id="grid-size-" + axis,
                            type="number",
                            min=1,
                            max=2000,
                            value=SIZES[axis],
                            aria_required="true",
                            aria_describedby="grid-message",
                        )
                        t.button(label + "の寸法を設定", type="button", on_click=self.axis_action(axis, "resize"))
                        t.button(label + "を自動調整", type="button", on_click=self.axis_action(axis, "auto_size"))
                        required_label("grid-frozen-" + axis, "先頭" + label + "の固定数")
                        t.input(
                            id="grid-frozen-" + axis,
                            type="number",
                            min=0,
                            value=0,
                            aria_required="true",
                            aria_describedby="grid-message",
                        )
                        t.button(label + "の固定を設定", type="button", on_click=self.axis_action(axis, "freeze"))
                        t.button(label + "を非表示", type="button", on_click=self.axis_action(axis, "hide"))
                        t.button(label + "を再表示", type="button", on_click=self.axis_action(axis, "unhide"))
