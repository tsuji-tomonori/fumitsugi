"""集計の定義・プレビューと読者の根拠明細を、同じ版から表示する。"""

import copy
from uuid import uuid4

from js import document
from native_data_model import data_engine, layout_engine, pivot_engine
from native_data_ui import append, filter_inputs, filter_required
from native_formula import engine
from native_grid import cell_label
from native_state import checked_input, input_error, required_label
from puepy import t


def draw_result(parent, sheet, result):
    parent.replaceChildren()
    if error := result.get("error"):
        append(parent, "p", error, role="alert")
        return
    append(parent, "p", f"集計 {len(result['included'])} / 全 {result['total']}件", role="status")
    table = append(parent, "table", aria_label="ピボット集計のプレビュー")
    head = append(append(table, "thead"), "tr")
    for header in result["headers"]:
        append(head, "th", header)
    body = append(table, "tbody")
    row_map = {r["id"]: i + 1 for i, r in enumerate(sheet["rows"])}
    index = data_engine.cells(sheet)
    for row in result["matrix"]:
        tr = append(body, "tr")
        for i, value in enumerate(row):
            target = append(tr, "td")
            if i:
                details = append(target, "details")
                append(details, "summary", pivot_engine.text(value))
                append(details, "p", f"根拠明細 {len(value['rows'])}件")
                append(
                    details,
                    "p",
                    " / ".join(
                        str(row_map[identifier])
                        + "行: "
                        + ", ".join(
                            pivot_engine.text(
                                data_engine.visible_value(index.get((row_map[identifier] - 1, c), {}))
                            )
                            for c in result["source_columns"]
                        )
                        for identifier in value["rows"]
                    ),
                    data_pivot_detail="true",
                )
            else:
                target.textContent = pivot_engine.text(value)


def render_results(sheet, table=None):
    result_map, _ = pivot_engine.observations(sheet, table)
    for item in sheet.get("pivot_views", []):
        result = result_map[item["id"]]
        with t.details():
            t.summary("集計根拠 " + item["id"][-6:])
            if result.get("error"):
                t.p(result["error"], role="alert")
                continue
            t.p(f"集計 {len(result['included'])} / 全 {result['total']}件")
            source = pivot_engine.source_sheet(sheet, item, table)
            if source["id"] != sheet["id"]:
                t.p("集計元シート: " + source["name"])
            row_map = {r["id"]: i + 1 for i, r in enumerate(source["rows"])}
            with t.table(aria_label="ピボット集計のプレビュー"):
                with t.thead():
                    with t.tr():
                        for header in result["headers"]:
                            t.th(header)
                with t.tbody():
                    for line in result["matrix"]:
                        with t.tr():
                            for i, value in enumerate(line):
                                with t.td():
                                    if not i:
                                        t.span(pivot_engine.text(value))
                                    else:
                                        with t.details():
                                            t.summary(pivot_engine.text(value))
                                            t.p("根拠明細 " + str(len(value["rows"])) + "件")
                                            if not source.get("hidden"):
                                                t.p("、".join(str(row_map[r]) + "行" for r in value["rows"]))


class PivotControls:
    def __init__(self, grid, redraw, guard):
        self.grid = grid
        self.redraw = redraw
        self.guard = guard
        self.id = None
        self.source = None
        self.confirmed_source = None
        self.confirmed_context = None
        self.source_field = "named"
        self.sheet_key = None

    def node(self, key):
        return document.getElementById("grid-pivot-" + key)

    def status(self, text):
        self.node("status").textContent = text

    def safe(self, action):
        def call(event):
            try:
                self.guard()
                action(event)
            except (ValueError, KeyError, IndexError) as exc:
                self.status(str(exc))

        return call

    def options(self, key, items):
        node = self.node(key)
        old = str(node.value)
        node.replaceChildren()
        for value, label in items:
            append(node, "option", label, value=value)
        if old in {v for v, _ in items}:
            node.value = old

    def refresh(self, _=None):
        grid = self.grid()
        if grid is None:
            return
        sheet = grid.sheet
        if self.sheet_key != (grid.table["id"], sheet["id"]):
            self.sheet_key = (grid.table["id"], sheet["id"])
            self.id = None
            self.invalidate_source("named")
            self.options("source-sheet", [(s["id"], s["name"]) for s in grid.table["sheets"]])
            self.node("source-sheet").value = sheet["id"]
        self.options(
            "existing", [("", "新規"), *((p["id"], "集計 " + p["id"][-6:]) for p in sheet.get("pivot_views", []))]
        )
        self.refresh_source_options()
        target = self.node("saved")
        target.replaceChildren()
        results, _ = grid.pivot_results()
        for config in sheet.get("pivot_views", []):
            result = results[config["id"]]
            section = append(target, "section")
            append(section, "h4", "保存済み集計 " + config["id"][-6:])
            draw_result(
                append(section, "div"),
                pivot_engine.source_sheet(sheet, config, grid.table) if not result.get("error") else sheet,
                result,
            )

    def refresh_source_options(self, _=None):
        grid = self.grid()
        selected = str(self.node("source-sheet").value) or grid.sheet["id"]
        self.options("source-sheet", [(s["id"], s["name"]) for s in grid.table["sheets"]])
        if layout_engine.sheet(grid.table, selected):
            self.node("source-sheet").value = selected
        else:
            self.node("source-sheet").value = grid.sheet["id"]
        source = layout_engine.require_sheet(grid.table, str(self.node("source-sheet").value))
        self.options("named", [("", "選択範囲"), *((p["id"], p["name"]) for p in source.get("data_tables", []))])
        self.source_visibility()

    def source_inputs(self):
        sheet, named = (str(self.node(key).value) for key in ("source-sheet", "named"))
        area = str(self.node("source-range").value) if sheet != self.grid().sheet["id"] and not named else ""
        return {"source-sheet": sheet, "named": named, "source-range": area}

    def source_context(self):
        grid = self.grid()
        return grid.table["id"], grid.sheet["id"]

    def invalidate_source(self, field):
        self.source = self.confirmed_source = self.confirmed_context = None
        self.source_field = field
        self.node("source-label").textContent = "集計元を指定してください。"
        self.node("preview").replaceChildren()

    def source_changed(self, field, action=None):
        def change(event):
            self.invalidate_source(field)
            if action is not None:
                self.safe(action)(event)

        return change

    def require_source(self):
        if self.source is not None and self.confirmed_context != self.source_context():
            self.invalidate_source("source-sheet")
        if self.source is not None:
            current = self.source_inputs()
            if current != self.confirmed_source:
                field = next(key for key in current if current[key] != (self.confirmed_source or {}).get(key))
                self.invalidate_source(field)
        if self.source is None:
            input_error(self.node(self.source_field), "集計元を指定してください。")

    def source_visibility(self, _=None):
        node = self.node("source-range")
        if str(self.node("source-sheet").value) != self.grid().sheet["id"] and not str(self.node("named").value):
            node.setAttribute("aria-required", "true")
        else:
            node.removeAttribute("aria-required")
            node.removeAttribute("aria-invalid")

    def populate_columns(self, grid, source):
        choices = [("", "指定しない"), *pivot_engine.columns(grid.sheet, source, grid.table)]
        for axis, limit in (("row", 3), ("column", 3), ("value", 6)):
            for i in range(limit):
                self.options(f"{axis}-{i}", choices)
        for i in range(3):
            self.options(f"filter-col-{i}", choices)
        self.filter_visibility(None)
        rect = pivot_engine.source_bounds(grid.sheet, source, grid.table)
        basis = pivot_engine.source_sheet(grid.sheet, source, grid.table)
        self.node("source-label").textContent = (
            (basis["name"] + "! " if basis["id"] != grid.sheet["id"] else "")
            + cell_label(rect[0], rect[2])
            + ":"
            + cell_label(rect[1], rect[3])
        )
        return choices

    def source_selected(self, _=None):
        grid = self.grid()
        self.invalidate_source("source-sheet")
        source = checked_input(
            self.node("source-sheet"),
            lambda: layout_engine.require_sheet(grid.table, str(self.node("source-sheet").value)),
        )
        named = str(self.node("named").value)
        self.source_field = "named"
        if named:
            candidate = {"table": named, "source": None}
        else:
            if source["id"] == grid.sheet["id"]:
                selected = grid.bounds
            else:
                self.source_field = "source-range"

                def selected_range():
                    refs = str(self.node("source-range").value).strip().upper().split(":")
                    if len(refs) != 2:
                        raise ValueError("別シートの範囲はA1:B10の形式で指定してください。")
                    a, b = map(engine.reference, refs)
                    if not (0 <= a[0] < b[0] < len(source["rows"]) and 0 <= a[1] <= b[1] < len(source["columns"])):
                        raise ValueError("集計元シートの範囲を確認してください。")
                    return a[0], b[0], a[1], b[1]

                selected = checked_input(self.node("source-range"), selected_range)
            candidate = {"source": pivot_engine.address_range(source, selected), "table": None}
        if source["id"] != grid.sheet["id"]:
            candidate["source_sheet"] = source["id"]
        checked_input(self.node(self.source_field), lambda: self.populate_columns(grid, candidate))
        self.source, self.confirmed_source = candidate, self.source_inputs()
        self.confirmed_context = self.source_context()
        for field in self.confirmed_source:
            self.node(field).removeAttribute("aria-invalid")

    def use_selection(self, _=None):
        grid = self.grid()
        self.node("destination").value = cell_label(*grid.active)

    def filter_visibility(self, _=None):
        for i in range(3):
            low = self.node(f"filter-low-{i}")
            filter_required(
                str(self.node(f"filter-mode-{i}").value),
                low,
                low,
                self.node(f"filter-high-{i}"),
                self.node(f"filter-text-required-{i}"),
                self.node(f"filter-bounds-required-{i}"),
                active=bool(self.node(f"filter-col-{i}").value),
            )

    def config(self):
        self.require_source()
        grid = self.grid()
        rows, cols, values = [], [], []
        used_axes, used_metrics = set(), set()
        for axis, items, limit in (("row", rows, 3), ("column", cols, 3), ("value", values, 6)):
            for i in range(limit):
                box = self.node(f"{axis}-{i}")
                box.removeAttribute("aria-invalid")
                column = str(box.value)
                if column:
                    if axis == "value":
                        metric = (
                            column,
                            str(self.node(f"aggregate-{i}").value),
                            str(self.node(f"ratio-{i}").value),
                        )
                        if metric in used_metrics:
                            input_error(box, "集計値・方法・比率が不正または重複です。")
                        used_metrics.add(metric)
                        items.append(
                            {
                                "column": column,
                                "aggregate": str(self.node(f"aggregate-{i}").value),
                                "ratio": str(self.node(f"ratio-{i}").value),
                            }
                        )
                    else:
                        if column in used_axes:
                            input_error(box, "集計軸の列が重複しています。")
                        used_axes.add(column)
                        items.append(
                            {
                                "column": column,
                                "group": str(self.node(f"{axis}-group-{i}").value),
                                "direction": str(self.node(f"{axis}-dir-{i}").value),
                            }
                        )
        if not values:
            input_error(self.node("value-0"), "集計値を1件以上指定してください。")
        self.node("value-0").removeAttribute("aria-invalid")

        def destination():
            try:
                r, c, *_ = engine.reference(str(self.node("destination").value).upper())
            except engine.FormulaProblem as error:
                raise ValueError("出力開始セルをA1形式で入力してください。") from error
            if not 0 <= r < len(grid.sheet["rows"]) or not 0 <= c < len(grid.sheet["columns"]):
                raise ValueError("出力開始セルが存在しません。")
            return grid.coordinates(r, c)

        row, column = checked_input(self.node("destination"), destination)
        filters, filter_columns = [], set()
        self.filter_visibility(None)
        for i in range(3):
            column_box = self.node(f"filter-col-{i}")
            col = str(column_box.value)
            column_box.removeAttribute("aria-invalid")
            if not col:
                continue
            if col in filter_columns:
                input_error(column_box, "絞り込む列が重複しています。")
            filter_columns.add(col)
            mode = str(self.node(f"filter-mode-{i}").value)
            low = self.node(f"filter-low-{i}")
            filters.append(
                filter_inputs(
                    col, mode, low, low, self.node(f"filter-high-{i}"), strip_bounds=False, omit_empty=True
                )
            )

        def depth(key, axes):
            return min(len(axes), int(str(self.node(key + "-depth").value)))

        return {
            "id": self.id or "pivot" + uuid4().hex,
            **self.source,
            "destination": {"row": row, "column": column},
            "rows": rows,
            "columns": cols,
            "values": values,
            "scope": str(self.node("scope").value),
            "row_depth": depth("row", rows),
            "column_depth": depth("column", cols),
            "filters": filters,
        }

    def load(self, _=None):
        identifier = str(self.node("existing").value)
        self.id = identifier or None
        self.invalidate_source("named")
        if not identifier:
            return
        grid = self.grid()
        item = next(p for p in grid.sheet["pivot_views"] if p["id"] == identifier)
        candidate = {
            key: item.get(key)
            for key in ("source", "table", "source_sheet")
            if item.get(key) is not None or key in ("source", "table")
        }
        self.node("source-sheet").value = item.get("source_sheet") or grid.sheet["id"]
        self.refresh_source_options()
        self.node("named").value = item.get("table") or ""
        choices = self.populate_columns(grid, item)
        for axis, limit, items in (
            ("row", 3, item["rows"]),
            ("column", 3, item["columns"]),
            ("value", 6, item["values"]),
        ):
            for i in range(limit):
                self.options(f"{axis}-{i}", choices)
                entry = items[i] if i < len(items) else {}
                self.node(f"{axis}-{i}").value = entry.get("column", "")
                if axis == "value":
                    self.node(f"aggregate-{i}").value = entry.get("aggregate", "sum")
                    self.node(f"ratio-{i}").value = entry.get("ratio", "none")
                else:
                    self.node(f"{axis}-group-{i}").value = entry.get("group", "value")
                    self.node(f"{axis}-dir-{i}").value = entry.get("direction", "asc")
        for i in range(3):
            self.options(f"filter-col-{i}", choices)
        filters = item.get("filters", [])
        for i in range(3):
            cond = filters[i] if i < len(filters) else {}
            self.node(f"filter-col-{i}").value = cond.get("column", "")
            self.node(f"filter-mode-{i}").value = cond.get("mode", "contains")
            self.node(f"filter-low-{i}").value = cond.get("text") or str(
                (cond.get("lower") or {}).get("value", "")
            )
            self.node(f"filter-high-{i}").value = str((cond.get("upper") or {}).get("value", ""))
        self.filter_visibility(None)
        row, col = (
            next((i for i, a in enumerate(grid.sheet["rows"]) if a["id"] == item["destination"]["row"]), None),
            next(
                (i for i, a in enumerate(grid.sheet["columns"]) if a["id"] == item["destination"]["column"]), None
            ),
        )
        self.node("destination").value = "" if row is None or col is None else cell_label(row, col)
        for key in ("scope", "row_depth", "column_depth"):
            self.node(key.replace("_", "-")).value = str(item[key])
        rect = pivot_engine.source_bounds(grid.sheet, item, grid.table)
        self.node("source-range").value = cell_label(rect[0], rect[2]) + ":" + cell_label(rect[1], rect[3])
        self.source_visibility()
        self.source, self.confirmed_source = candidate, self.source_inputs()
        self.confirmed_context = self.source_context()
        for key in ("source-sheet", "named", "source-range", "destination", "value-0"):
            self.node(key).removeAttribute("aria-invalid")

    def preview(self, _=None):
        config = self.config()
        self.status("集計更新中")
        sheet = copy.deepcopy(self.grid().sheet)
        sheet["pivot_views"] = [p for p in sheet.get("pivot_views", []) if p["id"] != config["id"]] + [config]
        table = copy.deepcopy(self.grid().table)
        table["sheets"][self.grid().sheet_index] = sheet
        result = pivot_engine.observations(sheet, table)[0][config["id"]]
        draw_result(
            self.node("preview"),
            pivot_engine.source_sheet(sheet, config, table) if not result.get("error") else sheet,
            result,
        )
        self.status(result.get("error") or "更新完了・未保存")

    def save(self, _=None):
        config = self.config()
        self.grid().save_pivot(config)
        self.id = config["id"]
        self.redraw()
        self.refresh()
        self.node("existing").value = self.id
        self.status("集計定義を反映しました。本文の保存・公開で版に保存されます。")

    def controls(self):
        def key(item):
            return "grid-pivot-" + item

        def select(item, label, options=(), on_change=None):
            t.label(label, for_=key(item))
            attrs = {"on_change": on_change} if on_change else {}
            with t.select(id=key(item), **attrs):
                for value, title in options:
                    t.option(title, value=value)

        with t.details(on_toggle=self.safe(self.refresh)):
            t.summary("ピボットテーブル")
            t.p("集計結果は読み取り専用です。行列項目は欄ごとの選択で順番を組み替えられます。")
            t.label("既存集計", for_=key("existing"))
            t.select(id=key("existing"), on_change=self.safe(self.load))
            t.label("集計元シート", for_=key("source-sheet"))
            t.select(
                id=key("source-sheet"), on_change=self.source_changed("source-sheet", self.refresh_source_options)
            )
            select("named", "集計元（指定必須）", on_change=self.source_changed("named", self.source_visibility))
            t.label("別シートの範囲（名前付き表を指定しない場合は必須、A1:B10）", for_=key("source-range"))
            t.input(
                id=key("source-range"),
                type="text",
                aria_describedby=key("status"),
                on_input=self.source_changed("source-range"),
            )
            t.button("集計元を指定", type="button", on_click=self.safe(self.source_selected))
            t.p(id=key("source-label"))
            required_label(key("destination"), "出力開始セル")
            t.input(id=key("destination"), type="text", aria_required="true", aria_describedby=key("status"))
            t.button("選択セルを出力先にする", type="button", on_click=self.safe(self.use_selection))
            for axis, label in (("row", "行"), ("column", "列")):
                for i in range(3):
                    select(f"{axis}-{i}", f"{label}項目{i + 1}")
                    select(f"{axis}-group-{i}", f"{label}グループ{i + 1}", (("value", "値"), ("month", "年月")))
                    select(f"{axis}-dir-{i}", f"{label}順序{i + 1}", (("asc", "昇順"), ("desc", "降順")))
                select(
                    axis + "-depth",
                    label + "の展開階層",
                    (("3", "全展開"), ("2", "2階層"), ("1", "1階層"), ("0", "総計のみ")),
                )
            t.p("集計値は1〜6件の指定が必須です。")
            for i in range(6):
                select(f"value-{i}", f"集計値{i + 1}")
                select(f"aggregate-{i}", f"集計方法{i + 1}", pivot_engine.AGG_LABELS.items())
                select(
                    f"ratio-{i}", f"比率{i + 1}", (("none", "なし"), ("row", "行総計比"), ("column", "列総計比"))
                )
            select("scope", "明細の抽出範囲", (("all", "全件"), ("visible", "表示行のみ")))
            for i in range(3):
                select(f"filter-col-{i}", f"集計内絞り込み列{i + 1}", on_change=self.safe(self.filter_visibility))
                select(
                    f"filter-mode-{i}",
                    f"集計内絞り込み方式{i + 1}",
                    (
                        ("contains", "部分一致"),
                        ("date", "日付範囲"),
                        ("number", "数値範囲"),
                        ("blank", "空欄"),
                        ("nonblank", "空欄以外"),
                    ),
                    on_change=self.safe(self.filter_visibility),
                )
                with t.p(id=key(f"filter-bounds-required-{i}"), hidden=True):
                    t.span("* ", classes="required", title="必須", aria_hidden="true")
                    t.span("下限または上限のどちらかが必須です。")
                for item, label in (("filter-low", "検索語または下限"), ("filter-high", "上限")):
                    with t.label(for_=key(f"{item}-{i}")):
                        if item == "filter-low":
                            t.span(
                                "* ",
                                id=key(f"filter-text-required-{i}"),
                                classes="required",
                                title="必須",
                                aria_hidden="true",
                                hidden=True,
                            )
                        t.span(f"{label}{i + 1}")
                    t.input(
                        id=key(f"{item}-{i}"),
                        type="text",
                        aria_describedby=key(f"filter-bounds-required-{i}") + " " + key("status"),
                    )
            t.button("集計を更新・プレビュー", type="button", on_click=self.safe(self.preview))
            t.button("集計を反映", type="button", on_click=self.safe(self.save))
            t.p(id=key("status"), role="status")
            t.div(id=key("preview"))
            t.div(id=key("saved"))
