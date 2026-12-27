"""明細テーブルの一時ビュー・編集操作に共通の条件入力を用意する。"""

from js import document
from native_data_model import data_engine
from native_format import raw_text, typed_special
from native_state import checked_input, input_error
from native_tables import typed_cell
from puepy import t


def append(parent, tag, text="", **attrs):
    node = document.createElement(tag)
    node.textContent = text
    for name, value in attrs.items():
        node.setAttribute(name.replace("_", "-"), str(value))
    parent.appendChild(node)
    return node


def filter_boundary(text, mode):
    if not text:
        return None
    if mode == "date":
        return typed_special(text, "date")
    value = typed_cell(text, True)
    if value["kind"] != "number":
        raise ValueError("数値範囲を入力してください。")
    return value


def filter_inputs(column, mode, text, lower, upper, *, strip_bounds=True, omit_empty=False):
    """著者・読者・集計の同じ抽出正本。誤値を特定できる入力欄だけへ戻す。"""
    condition = {"column": column, "mode": mode}
    if mode == "contains":
        condition["text"] = str(text.value)
        checked_input(text, lambda: data_engine.validate_filter(condition))
    elif mode in ("number", "date"):
        for key, box in (("lower", lower), ("upper", upper)):
            raw = str(box.value)
            value = checked_input(box, lambda: filter_boundary(raw.strip() if strip_bounds else raw, mode))
            if value is not None or not omit_empty:
                condition[key] = value
        # 空の両端は下限、矛盾する上下限は上限へ戻す。片側だけの値は正当。
        target = upper if condition.get("upper") is not None else lower
        checked_input(target, lambda: data_engine.validate_filter(condition))
    else:
        data_engine.validate_filter(condition)
    return condition


def filter_required(mode, text, lower, upper, marker, bounds_note, *, active=True):
    contains = active and mode == "contains"
    bounded = active and mode in ("number", "date")
    marker.hidden = not contains
    bounds_note.hidden = not bounded
    if contains:
        text.setAttribute("aria-required", "true")
    else:
        text.removeAttribute("aria-required")
    if not contains and (text is not lower or not bounded):
        text.removeAttribute("aria-invalid")
    if not bounded:
        for box in (lower, upper):
            if box is not text or not contains:
                box.removeAttribute("aria-invalid")


class Controls:
    def __init__(self, prefix, grid, redraw, temporary=False, report=None, guard=None):
        self.prefix = prefix
        self.current_grid = grid
        self.redraw = redraw
        self.temporary = temporary
        self.report = report
        self.guard = guard
        self.choices = []
        self.choice_key = None

    def node(self, key):
        return document.getElementById(self.prefix + "-" + key)

    def safe(self, fn):
        def action(event):
            try:
                if self.guard:
                    self.guard()
                fn(event)
            except (ValueError, KeyError, IndexError) as error:
                self.message(str(error))

        return action

    def message(self, text):
        self.node("status").textContent = text
        if self.report:
            self.report(text)

    def selected(self):
        return data_engine.table(self.current_grid().sheet, str(self.node("select").value))

    @staticmethod
    def options(node, values):
        selected = str(node.value)
        node.replaceChildren()
        for key, label in values:
            append(node, "option", label, value=key)
        if any(key == selected for key, _ in values):
            node.value = selected

    def refresh(self, _event=None):
        grid = self.current_grid()
        if grid is None:
            return
        sheet = grid.sheet
        picker = self.node("select")
        previous = str(picker.value)
        items = sheet.get("data_tables") or []
        self.options(picker, [(item["id"], item["name"]) for item in items])
        if not items:
            self.message("明細テーブルがありません。")
            self.options(self.node("filter-column"), [])
            for i in range(1, 4):
                self.options(self.node(f"sort-col-{i}"), [("", "指定しない")])
            self.filter_visibility(None)
            return
        item = self.selected()
        values = data_engine.column_labels(sheet, item)
        self.options(self.node("filter-column"), values)
        for i in range(1, 4):
            self.options(self.node(f"sort-col-{i}"), [("", "指定しない"), *values])
        if previous != str(picker.value):
            self.choice_key = None
            self.load_filter(None)
        else:
            self.filter_choices()
        shown, total = data_engine.stats(sheet, item)
        self.node("counts").textContent = f"表示 {shown} / 全 {total}件（見出し行を除く）"
        filters = item.get("filters", [])
        names = dict(values)
        self.node("active").textContent = "条件: " + (
            "、".join(names[c["column"]] + " " + self.describe(c) for c in filters) or "なし"
        )

    @staticmethod
    def describe(cond):
        mode = cond["mode"]
        if mode == "values":
            return "選択値 " + str(len(cond.get("values", []))) + " 件"
        if mode in ("number", "date"):
            return (
                str((cond.get("lower") or {}).get("value", "下限なし"))
                + " 〜 "
                + str((cond.get("upper") or {}).get("value", "上限なし"))
            )
        if mode == "contains":
            return "部分一致 " + cond["text"]
        return "空欄" if mode == "blank" else "空欄以外"

    def filter_choices(self):
        item = self.selected()
        col = str(self.node("filter-column").value)
        values = data_engine.value_choices(self.current_grid().sheet, item, col)
        key = (item["id"], col, str(values), str(item.get("filters", [])))
        if key == self.choice_key:
            return
        self.choice_key = key
        self.choices = values
        target = self.node("filter-values")
        target.replaceChildren()
        active = next(
            (cond for cond in item.get("filters", []) if cond["column"] == col and cond["mode"] == "values"), None
        )
        for i, value in enumerate(values):
            label = append(target, "label")
            box = append(label, "input", type="checkbox", value=i, data_filter_choice="true")
            box.checked = bool(active and value in active.get("values", []))
            append(
                label,
                "span",
                value["kind"] + ": " + (raw_text({"input": value}) if value["kind"] != "blank" else "空欄"),
            )

    def load_filter(self, _event):
        item = self.selected()
        col = str(self.node("filter-column").value)
        active = next((c for c in item.get("filters", []) if c["column"] == col), {})
        self.node("filter-mode").value = active.get("mode", "values")
        self.node("filter-text").value = active.get("text") or ""
        self.node("filter-low").value = raw_text({"input": active.get("lower") or {}})
        self.node("filter-high").value = raw_text({"input": active.get("upper") or {}})
        self.choice_key = None
        self.filter_choices()
        self.filter_visibility(None)

    def filter_visibility(self, _event):
        filter_required(
            str(self.node("filter-mode").value),
            self.node("filter-text"),
            self.node("filter-low"),
            self.node("filter-high"),
            self.node("filter-text-required"),
            self.node("filter-bounds-required"),
            active=bool(self.node("filter-column").value),
        )

    def changed_table(self, _event):
        self.refresh()
        self.load_filter(None)

    def reset_name(self):
        if not self.temporary:
            self.node("name").value = ""
            self.name_changed(None)

    def name_changed(self, _event):
        name = self.node("name")
        if name.hasAttribute("aria-invalid"):
            name.removeAttribute("aria-invalid")
            name.setAttribute("aria-describedby", self.control_id("name-hint"))
            self.message("")

    def create(self, _event):
        name = self.node("name")
        try:
            data_engine.validate_table_name(str(name.value))
        except ValueError:
            name.setAttribute("aria-invalid", "true")
            name.setAttribute("aria-describedby", self.control_id("name-hint") + " " + self.control_id("status"))
            name.focus()
            raise
        self.name_changed(None)
        identifier = self.current_grid().create_named(str(name.value))
        self.choice_key = None
        self.redraw()
        self.node("select").value = identifier
        self.changed_table(None)

    def append_row(self, _event):
        self.current_grid().append_named(self.selected()["id"])
        self.redraw()
        self.refresh()

    def sort(self, _event):
        keys, positions = [], {}
        for i in range(1, 4):
            for field in ("col", "kind", "dir"):
                self.node(f"sort-{field}-{i}").removeAttribute("aria-invalid")
            col = str(self.node(f"sort-col-{i}").value)
            if col:
                if col in positions:
                    input_error(self.node(f"sort-col-{i}"), "並べ替え列を1〜3個、重複せず指定してください。")
                positions[col] = i
                keys.append(
                    {
                        "column": col,
                        "kind": str(self.node(f"sort-kind-{i}").value),
                        "direction": str(self.node(f"sort-dir-{i}").value),
                    }
                )
        if not keys:
            input_error(self.node("sort-col-1"), "並べ替え列を1〜3個、重複せず指定してください。")
        try:
            self.current_grid().sort_named(self.selected()["id"], keys, temporary=self.temporary)
        except data_engine.SortInputError as error:
            input_error(self.node(f"sort-{error.field}-{positions[error.column]}"), str(error))
        self.redraw()
        self.refresh()

    def filter(self, _event):
        item = self.selected()
        col = str(self.node("filter-column").value)
        mode = str(self.node("filter-mode").value)
        self.filter_visibility(None)
        cond = filter_inputs(
            col, mode, self.node("filter-text"), self.node("filter-low"), self.node("filter-high")
        )
        if mode == "values":
            cond["values"] = [
                self.choices[int(box.value)]
                for box in self.node("filter-values").querySelectorAll("input:checked")
            ]
        self.current_grid().filter_named(item["id"], cond, temporary=self.temporary)
        self.choice_key = None
        self.redraw()
        self.refresh()

    def clear(self, every):
        item = self.selected()
        self.current_grid().filter_named(
            item["id"],
            clear_column=str(self.node("filter-column").value),
            clear_all=every,
            temporary=self.temporary,
        )
        self.choice_key = None
        self.redraw()
        self.refresh()
        self.load_filter(None)

    def control_id(self, key):
        return self.prefix + "-" + key

    def controls(self):
        key = self.control_id
        with t.details(on_toggle=self.safe(self.refresh)):
            t.summary("明細テーブル・並べ替え・絞り込み")
            t.p(
                "読者の一時操作（公開版は変更しません）。"
                if self.temporary
                else "見出しを含む範囲を名前付き明細にします。並べ替えは行全体を移動します。"
            )
            if not self.temporary:
                with t.label(for_=key("name")):
                    t.span("* ", classes="required", title="必須", aria_hidden="true")
                    t.span("明細テーブル名")
                t.input(
                    id=key("name"),
                    type="text",
                    aria_required="true",
                    aria_describedby=key("name-hint"),
                    data_max_name_characters=str(data_engine.NAME_MAX_CHARACTERS),
                    on_input=self.name_changed,
                )
                t.p(
                    f"新規テーブル名は必須、最大{data_engine.NAME_MAX_CHARACTERS}文字です。",
                    id=key("name-hint"),
                )
                t.button("選択範囲をテーブル化", type="button", on_click=self.safe(self.create))
            t.label("操作する明細テーブル", for_=key("select"))
            t.select(id=key("select"), on_change=self.safe(self.changed_table))
            if not self.temporary:
                t.button("明細行を追記", type="button", on_click=self.safe(self.append_row))
            t.p(id=key("status"), role="status")
            t.p(id=key("counts"), role="status")
            with t.p(id=key("sort-required")):
                t.span("* ", classes="required", title="必須", aria_hidden="true")
                t.span("並べ替え時は重複しないキーを1〜3件指定してください。")
            for i in range(1, 4):
                t.label(f"第{i}並べ替えキー", for_=key(f"sort-col-{i}"))
                t.select(id=key(f"sort-col-{i}"), aria_describedby=key("sort-required") + " " + key("status"))
                t.label(f"第{i}並べ替えの型", for_=key(f"sort-kind-{i}"))
                with t.select(id=key(f"sort-kind-{i}"), aria_describedby=key("status")):
                    for kind, label in (
                        ("text", "文字列"),
                        ("number", "数値"),
                        ("date", "日付"),
                        ("datetime", "日時"),
                        ("time", "時刻"),
                        ("boolean", "真偽値"),
                    ):
                        t.option(label, value=kind)
                t.label(f"第{i}並べ替え方向", for_=key(f"sort-dir-{i}"))
                with t.select(id=key(f"sort-dir-{i}"), aria_describedby=key("status")):
                    t.option("昇順", value="asc")
                    t.option("降順", value="desc")
            t.button("並べ替えを適用", type="button", on_click=self.safe(self.sort))
            t.label("絞り込む列", for_=key("filter-column"))
            t.select(id=key("filter-column"), on_change=self.safe(self.load_filter))
            t.label("絞り込み方式", for_=key("filter-mode"))
            with t.select(id=key("filter-mode"), on_change=self.safe(self.filter_visibility)):
                for mode, label in (
                    ("values", "値をチェック"),
                    ("contains", "部分一致"),
                    ("number", "数値範囲"),
                    ("date", "日付範囲"),
                    ("blank", "空欄のみ"),
                    ("nonblank", "空欄以外"),
                ):
                    t.option(label, value=mode)
            t.div(id=key("filter-values"))
            with t.label(for_=key("filter-text")):
                t.span(
                    "* ",
                    id=key("filter-text-required"),
                    classes="required",
                    title="必須",
                    aria_hidden="true",
                    hidden=True,
                )
                t.span("部分一致文字列")
            t.input(id=key("filter-text"), type="text", aria_describedby=key("status"))
            with t.p(id=key("filter-bounds-required"), hidden=True):
                t.span("* ", classes="required", title="必須", aria_hidden="true")
                t.span("下限または上限のどちらかが必須です。")
            t.label("数値/日付の下限（空欄は制限なし）", for_=key("filter-low"))
            t.input(
                id=key("filter-low"),
                type="text",
                aria_describedby=key("filter-bounds-required") + " " + key("status"),
            )
            t.label("数値/日付の上限（空欄は制限なし）", for_=key("filter-high"))
            t.input(
                id=key("filter-high"),
                type="text",
                aria_describedby=key("filter-bounds-required") + " " + key("status"),
            )
            t.button("絞り込みを適用", type="button", on_click=self.safe(self.filter))
            t.button("この列の絞り込みを解除", type="button", on_click=self.safe(lambda _: self.clear(False)))
            t.button("すべての絞り込みを解除", type="button", on_click=self.safe(lambda _: self.clear(True)))
            t.p(id=key("active"))
            t.p(
                "SUMは全件、SUBTOTAL(9)は絞り込み表示行、109は手動非表示も除外します。ピボットは表示行のみ/全件を選択できます。グラフへの条件適用は未対応です。"
            )
