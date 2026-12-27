"""表計算の編集状態。行・列のIDは位置と独立し、原文や公開版に触れない。"""

import asyncio
import copy
import json
from unicodedata import east_asian_width
from uuid import uuid4

if __package__:
    from . import native_batch
    from .native_borders import paint, selected_edges
    from .native_data_model import (
        data_engine,
        layout_engine,
        limit_engine,
        pivot_engine,
        rule_engine,
        workbook_engine,
    )
    from .native_format import FIELDS, InputValueError, display, typed_special, validate_style
    from .native_formula import NumericDependencies, calculated, calculated_details, engine, protected
    from .native_merges import Merges, contains, merge, merge_plan, overlaps, range_label, unmerge
    from .native_tables import typed_cell
else:
    import native_batch
    from native_borders import paint, selected_edges
    from native_data_model import (
        data_engine,
        layout_engine,
        limit_engine,
        pivot_engine,
        rule_engine,
        workbook_engine,
    )
    from native_format import FIELDS, InputValueError, display, typed_special, validate_style
    from native_formula import NumericDependencies, calculated, calculated_details, engine, protected
    from native_merges import Merges, contains, merge, merge_plan, overlaps, range_label, unmerge
    from native_tables import typed_cell

AXES = {"row": "rows", "column": "columns"}
LIMITS = {"row": limit_engine.ROWS, "column": limit_engine.COLUMNS}
SIZES = {"row": 36, "column": 130}


def column_label(index):
    result = ""
    n = index + 1
    while n:
        n, rem = divmod(n - 1, 26)
        result = chr(65 + rem) + result
    return result


def cell_label(row, column):
    return column_label(column) + str(row + 1)


def index_of(items, identifier):
    return next(i for i, item in enumerate(items) if item["id"] == identifier)


def shown(items):
    return [i for i, item in enumerate(items) if not item.get("hidden")]


def displayed(cell):
    return display(cell)


def schedule_cell_calculation(callback, *args):
    """取消可能な16msの一回のタイマーで、同期確定を実行待ちにする。"""
    return asyncio.get_event_loop().call_later(0.016, callback, *args)


def copy_value_tree(value):
    """JSON値の個別所有コピー。行列・セル・書式・値に共有参照を残さない。"""
    if type(value) is dict:
        return {k: copy_value_tree(v) for k, v in value.items()}
    if type(value) is list:
        return [copy_value_tree(v) for v in value]
    if value is None or type(value) in (str, bool, int, float):
        return value
    return copy.deepcopy(value)


class Grid:
    def __init__(self, table):
        self.original = copy.deepcopy(table)
        self.table = copy.deepcopy(table)
        self.sheet_index = next(
            (i for i, s in enumerate(self.table["sheets"]) if s["id"] == self.table.get("initial_sheet")), 0
        )
        self.sheet_positions = {}
        self.undo_state = []
        self.redo_state = []
        self.render_diagnostics = None
        self._pivot_cache = None
        self._syntax_cache = {}
        self._arithmetic_cache = {}
        self._pivot_tokens = {}
        self._numeric = None
        self.reset_selection()

    @property
    def sheet(self):
        return self.table["sheets"][self.sheet_index]

    def visible_rows(self):
        return data_engine.visible_rows(self.sheet)

    def reset_selection(self):
        self.anchor = self.active = Merges(self.sheet).anchor(
            self.visible_rows()[0], shown(self.sheet["columns"])[0]
        )

    def choose_sheet(self, index):
        if not 0 <= index < len(self.table["sheets"]):
            raise ValueError("シートを選択してください。")
        self.sheet_positions[self.sheet["id"]] = (self.active, self.anchor)
        self.sheet_index = index
        self.restore_selection()

    def restore_selection(self):
        self.reset_selection()
        previous = self.sheet_positions.get(self.sheet["id"])
        if previous:
            try:
                self.select(*previous[1])
                self.select(*previous[0], extend=True)
            except ValueError:
                self.reset_selection()

    def snapshot(self, replaced=None):
        return (
            replaced
            if replaced is not None
            else json.dumps(self.table, ensure_ascii=False, separators=(",", ":"), allow_nan=False),
            self.sheet_index,
            self.active,
            self.anchor,
            copy.deepcopy(self.sheet_positions),
        )

    def remember(self, replaced=None):
        self._numeric = None
        self.undo_state.append(self.snapshot(replaced))
        self.undo_state = self.undo_state[-32:]
        self.redo_state = []

    def restore(self, snapshot):
        encoded, self.sheet_index, self.active, self.anchor, self.sheet_positions = snapshot
        self._numeric = None
        if isinstance(encoded, dict):
            cells = self.sheet["cells"].copy()
            for i, cell in encoded.items():
                cells[i] = cell
            self.table = self.table_with_sheet({**self.sheet, "cells": cells})
        else:
            self.table = json.loads(encoded)
        self.render_diagnostics = None
        self._pivot_cache = None

    def undo(self):
        if not self.undo_state:
            raise ValueError("戻せる操作がありません。")
        self.redo_state.append(self.snapshot())
        self.restore(self.undo_state.pop())

    def redo(self):
        if not self.redo_state:
            raise ValueError("やり直せる操作がありません。")
        self.undo_state.append(self.snapshot())
        self.restore(self.redo_state.pop())

    def replace_layout(self, changed, identifier):
        if changed == self.table:
            return
        changed = workbook_engine.recalculate(workbook_engine.mark(changed))[0]
        prior = {s["id"]: s for s in self.table["sheets"]}
        for sheet in changed["sheets"]:
            old = prior.get(sheet["id"])
            if old:
                rule_engine.check_transition(old, sheet)
                rule_engine.check_edit(old, sheet)
        self.remember()
        self.sheet_positions[self.sheet["id"]] = (self.active, self.anchor)
        self.table = changed
        self.sheet_index = next(i for i, s in enumerate(changed["sheets"]) if s["id"] == identifier)
        self.restore_selection()

    def sheet_add(self, name, rows=10, columns=5):
        identifier = "s" + uuid4().hex
        self.replace_layout(layout_engine.add(self.table, identifier, name, rows, columns), identifier)

    def sheet_rename(self, name):
        identifier = self.sheet["id"]
        before = self.sheet["name"]
        changed = layout_engine.rename(self.table, identifier, name)
        self.replace_layout(
            workbook_engine.rename_refs(changed, before, layout_engine.require_sheet(changed, identifier)["name"]),
            identifier,
        )

    def sheet_duplicate(self, name):
        identifier = "s" + uuid4().hex
        before = self.sheet["name"]
        changed = layout_engine.duplicate(self.table, self.sheet["id"], identifier, name)
        for pivot in layout_engine.require_sheet(changed, identifier).get("pivot_views", []):
            if pivot.get("source_sheet") == self.sheet["id"]:
                pivot["source_sheet"] = identifier
        self.replace_layout(
            workbook_engine.rename_refs(
                changed, before, layout_engine.require_sheet(changed, identifier)["name"], only_sheet=identifier
            ),
            identifier,
        )

    def sheet_move(self, direction):
        identifier = self.sheet["id"]
        self.replace_layout(layout_engine.move(self.table, identifier, direction), identifier)

    def sheet_hide(self, hidden):
        identifier = self.sheet["id"]
        self.replace_layout(layout_engine.hide(self.table, identifier, hidden), identifier)

    def sheet_initial(self):
        identifier = self.sheet["id"]
        self.replace_layout(layout_engine.initial(self.table, identifier), identifier)

    def sheet_delete(self, external=()):
        if external:
            raise ValueError("参照元を解除してからシートを削除してください: " + "、".join(external))
        if any(
            p.get("source_sheet") == self.sheet["id"]
            for s in self.table["sheets"]
            if s["id"] != self.sheet["id"]
            for p in s.get("pivot_views", [])
        ):
            raise ValueError("集計元のシートは参照するピボットを変更してから削除してください。")
        if any(self.sheet.get(g) for g in rule_engine.GROUPS):
            raise ValueError("シートの入力規則・保護等を明示解除してから削除してください。")
        name = self.sheet["name"]
        changed = layout_engine.delete(self.table, self.sheet["id"])
        self.replace_layout(workbook_engine.delete_refs(changed, name), changed["initial_sheet"])

    def borders(self, mode, value=None):
        if any(self.bounds[0] <= r <= self.bounds[1] for r in data_engine.filtered_rows(self.sheet)):
            raise ValueError("絞り込みで隠れた行は解除後に罫線を変更してください。")
        self.border_edges(selected_edges(self.bounds, mode), None if mode == "none" else value)

    def border_edges(self, edges, value):
        self.guard_pivot(
            (r, c)
            for r in range(self.bounds[0], self.bounds[1] + 1)
            for c in range(self.bounds[2], self.bounds[3] + 1)
        )
        view = Merges(self.sheet)
        filtered = {edge for edge in edges if view.edge_visible(edge)}
        if edges and not filtered:
            raise ValueError("結合範囲の内部に罫線を追加できません。")
        changed = paint(self.sheet, filtered, value)
        if changed == self.sheet:
            return
        self.remember()
        self.replace_sheet(changed)

    def merge_preview(self, mode):
        self.guard_pivot(
            (r, c)
            for r in range(self.bounds[0], self.bounds[1] + 1)
            for c in range(self.bounds[2], self.bounds[3] + 1)
        )
        if any(
            overlaps(self.bounds, data_engine.bounds(self.sheet, item))
            for item in self.sheet.get("data_tables", [])
        ):
            raise ValueError("明細テーブル内を結合できません。")
        return merge_plan(self.sheet, self.bounds, mode)[1]

    def merge(self, mode, center, confirmed=False):
        self.merge_preview(mode)
        changed = merge(self.sheet, self.bounds, mode, center, confirmed)
        self.save_batch(calculated(changed), reselect=False, reject_new_merge_errors=True)
        self.select(self.bounds[0], self.bounds[2])

    def unmerge(self):
        changed = unmerge(self.sheet, self.bounds)
        self.save_batch(calculated(changed), reselect=False, reject_new_merge_errors=True)
        r, c = self.active
        self.select(
            min(self.visible_rows(), key=lambda i: abs(i - r)),
            min(shown(self.sheet["columns"]), key=lambda i: abs(i - c)),
        )

    def visible_anchor(self, row, column):
        view = Merges(self.sheet)
        r1, r2, c1, c2 = view.rect(row, column)
        rows, cols = self.visible_rows(), shown(self.sheet["columns"])
        if (row not in rows or column not in cols) and (
            (row, column) != (r1, c1)
            or not any(r1 <= i <= r2 for i in rows)
            or not any(c1 <= i <= c2 for i in cols)
        ):
            raise ValueError("表示中のセルを選択してください。")
        return r1, c1

    def select(self, row, column, extend=False):
        self.active = self.visible_anchor(row, column)
        if not extend:
            self.anchor = self.active

    def move_handle(self, endpoint, row, column):
        anchor = self.visible_anchor(row, column)
        if endpoint == "anchor":
            self.anchor = anchor
        elif endpoint == "focus":
            self.active = anchor
        else:
            raise ValueError("範囲の端を確認してください。")

    def move(self, dr, dc, extend=False, edge=False):
        row, col = self.active
        r1, r2, c1, c2 = Merges(self.sheet).rect(row, col)

        def step(positions, lo, hi, delta):
            visible = [i for i in positions if lo <= i <= hi]
            if not visible:
                raise ValueError("結合範囲の表示行列を確認してください。")
            current = visible[-1] if delta > 0 else visible[0]
            index = positions.index(current)
            if edge and delta:
                return positions[-1 if delta > 0 else 0]
            return positions[max(0, min(len(positions) - 1, index + delta))]

        self.select(step(self.visible_rows(), r1, r2, dr), step(shown(self.sheet["columns"]), c1, c2, dc), extend)

    @property
    def bounds(self):
        if not self.sheet.get("merges"):
            return (
                min(self.anchor[0], self.active[0]),
                max(self.anchor[0], self.active[0]),
                min(self.anchor[1], self.active[1]),
                max(self.anchor[1], self.active[1]),
            )
        view = Merges(self.sheet)
        a, b = view.rect(*self.anchor), view.rect(*self.active)
        return min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3])

    @property
    def selection(self):
        r1, r2, c1, c2 = self.bounds
        return cell_label(r1, c1) if (r1, c1) == (r2, c2) else cell_label(r1, c1) + ":" + cell_label(r2, c2)

    def selected(self, row, column):
        r1, r2, c1, c2 = self.bounds
        return r1 <= row <= r2 and c1 <= column <= c2

    def coordinates(self, row, column):
        return self.sheet["rows"][row]["id"], self.sheet["columns"][column]["id"]

    def pivot_results(self):
        if (
            self._pivot_cache is None
            or self._pivot_cache[0] is not self.table
            or self._pivot_cache[1] != self.sheet_index
        ):
            self._pivot_cache = (
                self.table,
                self.sheet_index,
                pivot_engine.observations(self.sheet, self.table, self._pivot_tokens),
            )
        return self._pivot_cache[2]

    def pivot_cells(self):
        return self.pivot_results()[1]

    def guard_pivot(self, positions):
        if set(positions) & self.pivot_cells().keys():
            raise ValueError("ピボットの集計結果は直接変更できません。集計元または配置を変更してください。")

    def save_pivot(self, config):
        target = copy.deepcopy(self.sheet)
        current = target.setdefault("pivot_views", [])
        if len(current) >= 20 and not any(p["id"] == config["id"] for p in current):
            raise ValueError("ピボット数の上限です。")
        for i, item in enumerate(current):
            if item["id"] == config["id"]:
                current[i] = config
                break
        else:
            current.append(config)
        candidate = copy.deepcopy(self.table)
        candidate["sheets"][self.sheet_index] = target
        observed, _ = pivot_engine.observations(target, candidate)
        if problem := observed[config["id"]]["error"]:
            raise ValueError(problem)
        self.save_batch(target)

    def cell(self, row=None, column=None):
        if row is None:
            row, column = self.active
        position = Merges(self.sheet).anchor(row, column) if self.sheet.get("merges") else (row, column)
        key = self.coordinates(*position)
        return next((item for item in self.sheet["cells"] if (item["row"], item["column"]) == key), {})

    def indexed_cells(self):
        if self._numeric is not None and self._numeric.calc.sheet is self.sheet:
            return self._numeric.calc.cells
        return data_engine.cells(self.sheet)

    def edit_number(self, value):
        state = self._numeric
        if state is None or state.calc.sheet is not self.sheet:
            return False
        updated = state.edit(self.active, value)
        if updated is None:
            return False
        calc, replaced = updated
        integral = self._integral and pivot_engine.exact_sums(calc.sheet["cells"][i] for i in replaced)
        pivots = pivot_engine.update_values(calc, replaced, self.pivot_results(), integral)
        self.save_batch(
            calc.sheet, attempted=[self.active], diagnostic=self.render_diagnostics[1], replaced=replaced
        )
        if self.sheet is calc.sheet:
            self._integral = integral
            state.calc = calc
            self._numeric = state
            if pivots is not None:
                self._pivot_cache = (self.table, self.sheet_index, pivots)
        return True

    def write(self, text, numeric=False, kind=None):
        if len(text) > limit_engine.CELL_TEXT:
            raise InputValueError("セルの入力は8,000文字以内です。")
        if self.active[0] not in self.visible_rows() or self.active[1] not in shown(self.sheet["columns"]):
            raise ValueError("結合の起点を表示してから変更してください。")
        if protected(self.sheet):
            raise ValueError("旧数式・集計・グラフの参照を保持するため、現在は変更しません。")
        if kind != "formula":
            try:
                value = (
                    typed_special(text, kind)
                    if kind and kind not in ("text", "number")
                    else typed_cell(text, numeric or kind == "number")
                )
            except ValueError as error:
                raise InputValueError(str(error)) from error
            if (numeric or kind == "number") and value["kind"] == "text":
                raise InputValueError("数値として入力できません。文字列を選んでください。")
            if value["kind"] == "number" and self.edit_number(value):
                return
        target = copy_value_tree(self.sheet)
        position = Merges(self.sheet).anchor(*self.active) if self.sheet.get("merges") else self.active
        row, column = self.coordinates(*position)
        item = next((c for c in target["cells"] if (c["row"], c["column"]) == (row, column)), None)
        if item is None:
            if len(target["cells"]) >= limit_engine.CELLS:
                raise ValueError("保存できるセルの上限です。")
            item = {"row": row, "column": column}
            target["cells"].append(item)
        if kind == "formula":
            if not text.startswith("="):
                raise InputValueError("数式は=で始めてください。")
            if len(text) > engine.MAX_FORMULA:
                raise engine.FormulaLimit("数式は2,000文字以内です。")
            target["calculation_version"] = 1
            item.update(input={"kind": "blank", "value": None}, formula=text)
        else:
            item["input"] = value
            item.pop("formula", None)
            item.pop("result", None)
        changed, problems, links = calculated_details(
            target,
            defer=bool(self.table.get("layout_version")),
            owned=True,
            syntax_cache=self._syntax_cache,
            value_cache=self._arithmetic_cache,
        )
        self.save_batch(changed, attempted=[self.active], diagnostic=(problems, links))
        if self.sheet is changed and not problems:
            try:
                self._numeric = NumericDependencies.prepare(self.table, self._syntax_cache, self._arithmetic_cache)
            except engine.FormulaLimit:
                self._numeric = None
            if self._numeric is not None:
                self._integral = pivot_engine.exact_sums(changed["cells"])

    def tab(self, direction):
        view = Merges(self.sheet)
        cells = list(
            dict.fromkeys(view.anchor(r, c) for r in self.visible_rows() for c in shown(self.sheet["columns"]))
        )
        index = cells.index(view.anchor(*self.active)) + direction
        if not 0 <= index < len(cells):
            return False
        self.select(*cells[index])
        return True

    def clear(self):
        view = Merges(self.sheet)
        if protected(self.sheet):
            raise ValueError("数式・結合を保持するため削除できません。")
        if any(overlaps(self.bounds, rect) and not contains(self.bounds, rect) for rect in view.rects):
            raise ValueError("結合範囲の一部を削除できません。")
        keys = {
            self.coordinates(r, c)
            for r, c in view.cells_once(self.bounds)
            if r in self.visible_rows() and c in shown(self.sheet["columns"])
        }
        target = copy.deepcopy(self.sheet)
        for cell in target["cells"]:
            if (cell["row"], cell["column"]) in keys:
                cell["input"] = {"kind": "blank", "value": None}
                cell.pop("formula", None)
                cell.pop("result", None)
        self.save_batch(
            calculated(target), attempted=[p for p in view.cells_once(self.bounds) if self.coordinates(*p) in keys]
        )

    def formatting_targets(self, strict=True):
        view = Merges(self.sheet)
        if strict and any(overlaps(self.bounds, rect) and not contains(self.bounds, rect) for rect in view.rects):
            raise ValueError("結合範囲全体を選択してください。")
        rows, cols = set(self.visible_rows()), set(shown(self.sheet["columns"]))
        return [p for p in view.cells_once(self.bounds) if p[0] in rows and p[1] in cols]

    def mixed_format(self):
        view = Merges(self.sheet)
        items = [view.borders.cell(*p).get("style") or {} for p in self.formatting_targets(strict=False)]
        return [field for field in FIELDS if len({item.get(field) for item in items}) > 1]

    def apply_styles(self, updates):
        updates = list(updates)
        self.guard_pivot(p for p, _ in updates)
        target = copy.deepcopy(self.sheet)
        cells = {(c["row"], c["column"]): c for c in target["cells"]}
        for position, raw in updates:
            patch = validate_style(raw)
            key = self.coordinates(*position)
            cell = cells.get(key)
            if cell is None:
                if not any(v is not None for v in patch.values()):
                    continue
                if len(target["cells"]) >= limit_engine.CELLS:
                    raise ValueError("保存できるセル数の上限です。")
                cell = {"row": key[0], "column": key[1], "input": {"kind": "blank", "value": None}}
                target["cells"].append(cell)
                cells[key] = cell
            style = cell.get("style") or {}
            for key, value in patch.items():
                if value is None:
                    style.pop(key, None)
                else:
                    style[key] = value
            cell["style"] = style or None
        if target != self.sheet:
            self.remember()
            self.replace_sheet(target)

    def format(self, patch):
        self.apply_styles((p, patch) for p in self.formatting_targets())

    def clear_format(self):
        self.format(dict.fromkeys(FIELDS))

    def copy_format(self):
        return [
            {key: (self.cell(*p).get("style") or {}).get(key) for key in FIELDS} for p in self.formatting_targets()
        ]

    def paste_format(self, copied):
        positions = self.formatting_targets()
        if not copied or len(copied) not in (1, len(positions)):
            raise ValueError("同じセル数または一セル分の書式を選択してください。")
        self.apply_styles((p, copied[i % len(copied)]) for i, p in enumerate(positions))

    def format_preset(self, name):
        first, last, _, _ = self.bounds

        def patch(row):
            if name == "heading":
                return {"bold": True, "alignment": "center", "background": "#e3eafa", "foreground": "#223366"}
            if name == "stripe":
                return {"background": "#e6edf6" if (row - first) % 2 == 0 else "#ffffff", "foreground": "#111111"}
            if name == "total" and row == last:
                return {"bold": True, "alignment": "right", "background": "#e3eafa", "foreground": "#223366"}
            return {}

        if name not in ("heading", "stripe", "total"):
            raise ValueError("一括書式を確認してください。")
        self.apply_styles((p, patch(p[0])) for p in self.formatting_targets())

    def table_with_sheet(self, sheet):
        sheets = self.table["sheets"].copy()
        sheets[self.sheet_index] = sheet
        return {**self.table, "sheets": sheets}

    def replace_sheet(self, sheet):
        self.table = self.table_with_sheet(sheet)
        self.render_diagnostics = None

    def save_batch(
        self,
        sheet,
        *,
        temporary=False,
        configuring=False,
        attempted=(),
        reselect=True,
        moved=None,
        diagnostic=None,
        reject_new_merge_errors=False,
        replaced=None,
    ):
        if len(sheet["cells"]) > limit_engine.CELLS:
            raise ValueError("保存できるセルの上限です。")
        data_engine.validate_tables(sheet)
        candidate = self.table_with_sheet(sheet)
        if candidate.get("layout_version"):
            candidate = copy.deepcopy(candidate)
        if replaced is None and engine.has_qualified_formula(sheet) and candidate.get("layout_version") is None:
            candidate = layout_engine.active(candidate)
        if candidate.get("layout_version"):
            if any(
                [a["id"] for a in self.sheet[axis]] != [a["id"] for a in sheet[axis]]
                for axis in ("rows", "columns")
            ):
                for other in self.table["sheets"]:
                    for pivot in other.get("pivot_views", []):
                        if pivot.get("source_sheet") != self.sheet["id"] or not pivot.get("source"):
                            continue
                        old_range = pivot_engine.source_bounds(other, pivot, self.table)
                        new_range = pivot_engine.source_bounds(other, pivot, candidate)
                        for axis, lo, hi in (("rows", 0, 1), ("columns", 2, 3)):
                            before = {v["id"] for v in self.sheet[axis][old_range[lo] : old_range[hi] + 1]}
                            after = {v["id"] for v in sheet[axis][new_range[lo] : new_range[hi] + 1]}
                            if before != after:
                                raise ValueError(
                                    "他のシートの集計元範囲が変わるため、集計元を変更してから操作してください。"
                                )
                candidate = workbook_engine.structure_refs(candidate, self.sheet, sheet)
            if moved:
                candidate = workbook_engine.move_refs(candidate, sheet, moved, self.active)
            candidate, problems, cross = workbook_engine.recalculate(workbook_engine.mark(candidate))
            sheet = candidate["sheets"][self.sheet_index]
            sid = sheet["id"]
            diagnostic = (
                problems.get(sid, {}),
                {
                    key[1:]: {dep[1:] for dep in deps if dep[0] == sid}
                    for key, deps in cross.items()
                    if key[0] == sid
                },
            )
        else:
            cross = {}
        if reject_new_merge_errors:
            self.guard_merge_formula_errors(candidate)
        rule_engine.validate(sheet)
        if sheet.get("format_rules"):
            rule_engine.appearance(sheet)
        if not temporary:
            if set(attempted) & rule_engine.protected_cells(self.sheet):
                raise ValueError("保護セルを含む操作は実行できません。解除してから操作してください。")
            rule_engine.check_transition(self.sheet, sheet)
            if not configuring:
                rule_engine.check_edit(self.sheet, sheet, attempted)
            for i, other in enumerate(candidate["sheets"]):
                if i != self.sheet_index:
                    rule_engine.check_transition(self.table["sheets"][i], other)
                    rule_engine.check_edit(self.table["sheets"][i], other)
        if replaced is not None:
            self.guard_pivot(
                (self._numeric.calc.rows[c["row"]], self._numeric.calc.cols[c["column"]])
                for c in replaced.values()
            )
        elif self.sheet.get("pivot_views"):
            # Stable row/column keys are needed when insertion/sort moves physical positions.
            # The cells already carry exactly those keys; no intermediate position map is needed.
            old_index = {self.coordinates(*p) for p in self.pivot_cells()}
            before = {(c["row"], c["column"]): c for c in self.sheet["cells"]}
            after = {(c["row"], c["column"]): c for c in sheet["cells"]}
            if any(before.get(key) != after.get(key) for key in old_index):
                raise ValueError("ピボットの集計結果は編集できません。")
        visible = data_engine.visible_rows(sheet)
        if not visible:
            raise ValueError("表示する行を一つ以上残してください。")
        if candidate != self.table:
            self.remember(replaced)
            self.table = candidate
            self.render_diagnostics = (sheet, diagnostic, cross) if diagnostic is not None else None
            if reselect and (self.active[0] not in visible or self.anchor[0] not in visible):
                self.select(min(visible, key=lambda r: abs(r - self.active[0])), self.active[1])

    def guard_merge_formula_errors(self, candidate):
        """結合・解除が範囲外の管理式に新しい計算エラーを発生させるなら確定しない。"""

        def errors(table):
            return {
                (sheet["id"], cell["row"], cell["column"]): cell["result"]["value"]
                for sheet in table["sheets"]
                for cell in sheet["cells"]
                if cell.get("formula") and (cell.get("result") or {}).get("kind") == "error"
            }

        previous = errors(self.table)
        for key, error in errors(candidate).items():
            if previous.get(key) != error:
                raise ValueError(
                    "結合・解除で数式の参照に新しい計算エラーが発生します。先に式を修正してください。"
                )

    def copy_range(self):
        return native_batch.matrix(self.sheet, self.bounds)

    def paste_range(self, data, mode, cut=None):
        changed = native_batch.paste(self.sheet, self.active, data, mode, cut)
        r, c = self.active
        rows, cols = (len(data[0]), len(data)) if mode == "transpose" else (len(data), len(data[0]))
        attempted = {(r + i, c + j) for i in range(rows) for j in range(cols)} if mode != "formats" else set()
        if cut:
            a, b, d, e = cut[0]
            attempted.update((i, j) for i in range(a, b + 1) for j in range(d, e + 1))
        elif mode in ("all", "formulas", "transpose"):
            items = native_batch.transpose(data) if mode == "transpose" else data
            cells = data_engine.cells(changed)
            for i, line in enumerate(items):
                for j, item in enumerate(line):
                    pos = (r + i, c + j)
                    target = cells.get(pos)
                    if (
                        item.get("origin")
                        and target
                        and target.get("formula")
                        and engine.has_qualified_text(target["formula"])
                    ):
                        target["formula"] = workbook_engine.copy_refs(
                            target["formula"], self.table, tuple(item["origin"]), pos
                        )
        self.save_batch(changed, attempted=attempted, moved=cut[0] if cut else None)

    def clear_range(self, mode):
        changed = native_batch.clear(self.sheet, self.bounds, mode)
        a, b, c, d = self.bounds
        attempted = [(r, col) for r in range(a, b + 1) for col in range(c, d + 1)] if mode != "formats" else []
        self.save_batch(changed, attempted=attempted)

    def fill_range(self, direction, count, series=False):
        changed = native_batch.fill(self.sheet, self.bounds, direction, count, series)
        a, b, c, d = self.bounds
        attempted = (
            [(r, col) for r in range(b + 1, b + count + 1) for col in range(c, d + 1)]
            if direction == "down"
            else [(r, col) for r in range(a, b + 1) for col in range(d + 1, d + count + 1)]
        )
        cells = data_engine.cells(changed)
        for r, col in attempted:
            origin = (
                (a + (r - b - 1) % (b - a + 1), col)
                if direction == "down"
                else (r, c + (col - d - 1) % (d - c + 1))
            )
            target = cells.get((r, col))
            if target and target.get("formula") and engine.has_qualified_text(target["formula"]):
                target["formula"] = workbook_engine.copy_refs(target["formula"], self.table, origin, (r, col))
        self.save_batch(changed, attempted=attempted)

    def find_range(self, query, mode, whole):
        bounds = (0, len(self.sheet["rows"]) - 1, 0, len(self.sheet["columns"]) - 1) if whole else self.bounds
        return native_batch.find(self.sheet, bounds, query, mode)

    def replace_range(self, matches, query, replacement, mode):
        self.save_batch(
            native_batch.replace(self.sheet, matches, query, replacement, mode),
            attempted=[(r, c) for r, c, _ in matches],
        )

    def rule_set(self, group, config, identifier=None):
        if group not in rule_engine.GROUPS:
            raise ValueError("規則の種類を確認してください。")
        target = copy.deepcopy(self.sheet)
        current = target.setdefault(group, [])
        item = {
            "id": identifier or "rule" + uuid4().hex,
            "range": rule_engine.range_for(self.sheet, self.bounds),
            **config,
        }
        if identifier is None:
            if len(current) >= 20:
                raise ValueError("規則は種類ごとに20件以内です。")
            current.append(item)
        else:
            index = next(i for i, r in enumerate(current) if r["id"] == identifier)
            current[index] = item
        self.save_batch(target, configuring=True)
        return item["id"]

    def rule_remove(self, group, identifier):
        target = copy.deepcopy(self.sheet)
        current = target.get(group, [])
        if not any(r["id"] == identifier for r in current):
            raise ValueError("解除する規則を選択してください。")
        target[group] = [r for r in current if r["id"] != identifier]
        target.setdefault("removed_rules", []).append(identifier)
        if len(target["removed_rules"]) > 100:
            raise ValueError("解除履歴は100件までです。")
        self.save_batch(target, configuring=True)

    def rule_move(self, group, identifier, direction):
        target = copy.deepcopy(self.sheet)
        current = target[group]
        pos = next(i for i, r in enumerate(current) if r["id"] == identifier)
        dst = pos + direction
        if 0 <= dst < len(current):
            current[pos], current[dst] = current[dst], current[pos]
            self.save_batch(target, configuring=True)

    def create_named(self, name):
        identifier = "range" + uuid4().hex
        changed = data_engine.named_range(self.sheet, self.bounds, identifier, name)
        self.save_batch(changed)
        return identifier

    def filter_named(self, identifier, condition=None, clear_column=None, clear_all=False, temporary=False):
        changed = data_engine.filter_table(self.sheet, identifier, condition, clear_column, clear_all)
        if temporary and engine.managed(changed):
            changed = changed if self.table.get("layout_version") else engine.recalculate(changed)[0]
        elif not temporary:
            changed = calculated(changed)
        self.save_batch(changed, temporary=temporary)
        if self.active[0] not in self.visible_rows() or self.anchor[0] not in self.visible_rows():
            self.reset_selection()

    def sort_named(self, identifier, keys, temporary=False):
        old = self.sheet
        if old.get("merges"):
            label = range_label(Merges(old).rects[0])
            raise ValueError(f"結合範囲 {label} を含む表の並べ替えは未対応です。解除後に実行してください。")
        if protected(old):
            raise ValueError("旧数式・集計・グラフの参照を保持するため並べ替えできません。")
        changed = data_engine.sort_table(old, identifier, keys)
        for pivot in old.get("pivot_views", []):
            if pivot.get("source") and not pivot.get("source_sheet"):
                a, b, _, _ = pivot_engine.source_bounds(old, pivot)
                x, y, _, _ = pivot_engine.source_bounds(changed, pivot)
                if {row["id"] for row in old["rows"][a : b + 1]} != {
                    row["id"] for row in changed["rows"][x : y + 1]
                }:
                    raise ValueError("指定範囲の集計元が変わるため、名前付き明細を集計元に指定してください。")
        if engine.managed(changed):
            for cell in changed["cells"]:
                if cell.get("formula"):
                    cell["formula"] = engine.structural_formula(cell["formula"], old, changed)
            changed = (
                (changed if self.table.get("layout_version") else engine.recalculate(changed)[0])
                if temporary
                else calculated(changed)
            )
        self.save_batch(changed, temporary=temporary)
        self.reset_selection()

    def append_named(self, identifier):
        old = self.sheet
        if protected(old) or old.get("merges") or any(item.get("filters") for item in old.get("data_tables", [])):
            raise ValueError("絞り込み・結合・未対応の参照を解除してから追記してください。")
        if len(old["rows"]) >= LIMITS["row"]:
            raise ValueError("保存できる行数の上限です。")
        item = data_engine.table(old, identifier)
        _, last, c1, c2 = data_engine.bounds(old, item)
        if old["rows"][last].get("hidden"):
            raise ValueError("最後の明細行を表示してから追記してください。")
        changed = copy.deepcopy(old)
        new_id = "r" + uuid4().hex
        previous = changed["rows"][last]
        changed["rows"].insert(
            last + 1, {"id": new_id, **({"size": previous["size"]} if previous.get("size") else {})}
        )
        frozen = sum(bool(row.get("frozen")) for row in changed["rows"])
        for i, row in enumerate(changed["rows"]):
            row["frozen"] = i < frozen
        data_engine.table(changed, identifier)["range"]["last_row"] = new_id
        if engine.managed(changed):
            for cell in changed["cells"]:
                if cell.get("formula"):
                    cell["formula"] = engine.structural_formula(cell["formula"], old, changed)
        template = native_batch.matrix(changed, (last, last, c1, c2))
        for cell in template[0]:
            if not cell.get("formula"):
                cell["input"] = {"kind": "blank", "value": None}
        changed = native_batch.paste(changed, (last + 1, c1), template, "all")
        self.save_batch(changed)
        self.select(last + 1, c1)

    def span(self, axis):
        r1, r2, c1, c2 = self.bounds
        return (r1, r2) if axis == "row" else (c1, c2)

    def structure(self, axis, action):
        old = self.sheet
        target = copy.deepcopy(old)
        items = target[AXES[axis]]
        start, end = self.span(axis)
        if old.get("merges"):
            label = range_label(Merges(old).rects[0])
            raise ValueError(
                f"結合範囲 {label} を分断しないため、行列の構造を変更できません。解除後に実行してください。"
            )
        if old.get("data_tables") or protected(old):
            raise ValueError("数式・結合・集計・グラフの参照を保護するため、現在は行列の構造を変更できません。")
        if action == "insert" and len(items) >= LIMITS[axis]:
            raise ValueError("行列数の上限です。")
        if action == "delete" and (
            len(items) == end - start + 1
            or not any(not item.get("hidden") for i, item in enumerate(items) if not start <= i <= end)
        ):
            raise ValueError("表示する行列を一つ以上残してください。")
        if action not in {"insert", "delete", "up", "down"}:
            raise ValueError("行列操作を確認してください。")
        if (action == "up" and start == 0) or (action == "down" and end == len(items) - 1):
            return
        selected = [item["id"] for item in items[start : end + 1]]
        frozen = sum(bool(item.get("frozen")) for item in items)
        if action == "insert":
            identifier = ("r" if axis == "row" else "c") + uuid4().hex
            items.insert(start, {"id": identifier})
            selected = [identifier]
        elif action == "delete":
            target["cells"] = [cell for cell in target["cells"] if cell[axis] not in selected]
            del items[start : end + 1]
            selected = [items[min(start, len(items) - 1)]["id"]]
        else:
            offset = -1 if action == "up" else 1
            block = items[start : end + 1]
            del items[start : end + 1]
            items[start + offset : start + offset] = block
        # 固定は位置の意味を持つ。行そのもののIDや値は変えない。
        for i, item in enumerate(items):
            item["frozen"] = i < frozen
        if engine.managed(target):
            for cell in target["cells"]:
                if cell.get("formula"):
                    cell["formula"] = engine.structural_formula(cell["formula"], old, target)
        self.save_batch(calculated(target))
        positions = shown(items)
        first = index_of(items, selected[0])
        last = index_of(items, selected[-1])
        row, col = self.active
        if first not in positions:
            first = min(positions, key=lambda i: abs(i - first))
        if last not in positions:
            last = min(positions, key=lambda i: abs(i - last))
        self.select(first if axis == "row" else row, first if axis == "column" else col)
        self.select(last if axis == "row" else row, last if axis == "column" else col, True)

    def resize(self, axis, size):
        if not 1 <= size <= 2000:
            raise ValueError("寸法は1〜2000pxです。")
        self.remember()
        start, end = self.span(axis)
        for item in self.sheet[AXES[axis]][start : end + 1]:
            item["size"] = size

    def auto_size(self, axis):
        start, end = self.span(axis)
        self.remember()
        for i in range(start, end + 1):
            items = self.sheet[AXES[axis]]
            values = [displayed(cell) for cell in self.sheet["cells"] if cell[axis] == items[i]["id"]]
            if axis == "row":
                size = max(36, max((len(value.splitlines()) * 20 + 12 for value in values), default=36))
            else:
                width = max(
                    (
                        sum(2 if east_asian_width(char) in "WFA" else 1 for char in line)
                        for value in values
                        for line in value.splitlines()
                    ),
                    default=12,
                )
                size = max(64, width * 8 + 24)
            items[i]["size"] = min(600, size)

    def freeze(self, axis, count):
        if self.sheet.get("merges"):
            raise ValueError("結合範囲の固定境界変更は先に結合を解除してください。")
        items = self.sheet[AXES[axis]]
        if not 0 <= count <= len(items):
            raise ValueError("固定する行列数を確認してください。")
        self.remember()
        for i, item in enumerate(items):
            item["frozen"] = i < count

    def hide(self, axis):
        if self.sheet.get("merges"):
            raise ValueError("結合範囲の非表示は先に結合を解除してください。")
        target = copy.deepcopy(self.sheet)
        items = target[AXES[axis]]
        start, end = self.span(axis)
        if not any(not item.get("hidden") for i, item in enumerate(items) if not start <= i <= end):
            raise ValueError("表示する行列を一つ以上残してください。")
        for item in items[start : end + 1]:
            item["hidden"] = True
        self.save_batch(calculated(target))
        visible = self.visible_rows() if axis == "row" else shown(self.sheet["columns"])
        index = min(visible, key=lambda i: abs(i - start))
        r, c = self.active
        self.select(index if axis == "row" else r, index if axis == "column" else c)

    def unhide(self, axis):
        target = copy.deepcopy(self.sheet)
        for item in target[AXES[axis]]:
            item.pop("hidden", None)
        self.save_batch(calculated(target))
