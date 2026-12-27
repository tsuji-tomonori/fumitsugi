"""版に保存された系列を実際のSVG・キーボード対応の数値表に描く。"""

import copy
from uuid import uuid4

from js import document
from native_data_model import chart_engine, pivot_engine
from native_data_ui import append
from native_formula import engine
from native_state import action_text, checked_input, input_error, required_label
from native_tables import change_chart, line_insert
from puepy import t

SVG = "http://www.w3.org/2000/svg"
TYPE_NAMES = dict(
    zip(chart_engine.KINDS, ("縦棒", "横棒", "積み上げ棒", "折れ線", "円", "面", "散布図"), strict=True)
)


def title_id(identifier, scope="reader"):
    return scope + "-chart-" + identifier.replace("/", "-")


def svg_node(parent, tag, attrs, text=None):
    child = document.createElementNS(SVG, tag)
    for key, value in attrs.items():
        child.setAttribute(key, str(value))
    if text is not None:
        child.textContent = text
    parent.appendChild(child)
    return child


def raw_chart(parent, book, chart, *, preview=None):
    parent.replaceChildren()
    append(parent, "h4", chart["title"])
    observed = chart_engine.observation(book, chart, preview=preview)
    append(parent, "p", chart["alt"])
    if observed["error"]:
        append(parent, "p", observed["error"], role="alert")
        return
    shape = observed["geometry"]
    svg = svg_node(
        parent,
        "svg",
        {
            "viewBox": f"0 0 {shape['width']} {shape['height']}",
            "width": chart["width"],
            "height": chart["height"],
            "role": "img",
            "aria-label": chart["alt"],
            "style": f"max-width:100%;height:auto;aspect-ratio:{chart['width']}/{chart['height']}",
        },
    )
    for tag, attrs, label in shape["shapes"]:
        if tag == "text":
            svg_node(svg, tag, attrs, label)
            continue
        node = svg_node(
            svg,
            tag,
            attrs
            | ({"tabindex": 0, "aria-label": label, "role": "img", "data-chart-mark": "true"} if label else {}),
        )
        if label:
            svg_node(node, "title", {}, label)
    append(parent, "p", "X: " + chart["x_label"] + " / Y: " + chart["y_label"] + " " + chart["unit"])
    if chart["legend"]:
        append(
            parent,
            "p",
            "凡例: "
            + " / ".join(f"{s['name']} ({s['color']}, {s['stroke']}, {s['marker']})" for s in observed["series"]),
        )
    for warning in observed["warnings"]:
        append(parent, "p", warning, role="status")
    details = append(parent, "details", open="")
    append(details, "summary", "数値表・欠測値")
    table = append(details, "table", aria_label=chart["title"] + " 数値表")
    head = append(append(table, "thead"), "tr")
    for title in ["項目", *[s["name"] for s in observed["series"]]]:
        append(head, "th", title)
    body = append(table, "tbody")
    for item in observed["items"]:
        row = append(body, "tr")
        append(row, "th", item["label"])
        for val in item["values"]:
            append(row, "td", "欠測" if val is None else str(val))


def draw_chart(book, chart, scope="reader", *, reference=None):
    observed = chart_engine.observation(book, chart)
    with t.figure(id=title_id(chart["id"], scope), data_chart_id=chart["id"], classes="table-scroll"):
        t.figcaption(chart["title"])
        t.p(chart["alt"])
        if observed["error"]:
            t.p(observed["error"], role="alert")
            return
        shape = observed["geometry"]
        with t.svg(
            xmlns=SVG,
            viewBox=f"0 0 {shape['width']} {shape['height']}",
            width=chart["width"],
            height=chart["height"],
            role="img",
            aria_label=chart["alt"],
            style=f"max-width:100%;height:auto;aspect-ratio:{chart['width']}/{chart['height']}",
        ):
            for tag, attrs, label in shape["shapes"]:
                if tag == "text":
                    getattr(t, tag)(label, xmlns=SVG, **attrs)
                    continue
                if label:
                    with getattr(t, tag)(
                        xmlns=SVG, tabindex=0, role="img", aria_label=label, data_chart_mark="true", **attrs
                    ):
                        t.title(label, xmlns=SVG)
                else:
                    getattr(t, tag)(xmlns=SVG, **attrs)
        t.p("X: " + chart["x_label"] + " / Y: " + chart["y_label"] + " " + chart["unit"])
        if chart["legend"]:
            t.p(
                "凡例: "
                + " / ".join(
                    f"{s['name']} ({s['color']}, {s['stroke']}, {s['marker']})" for s in observed["series"]
                )
            )
        for warning in observed["warnings"]:
            t.p(warning, role="status")
        with t.details(open=True):
            t.summary("数値表・欠測値")
            with t.table(aria_label=chart["title"] + " 数値表"):
                with t.thead():
                    with t.tr():
                        t.th("項目")
                        for item in observed["series"]:
                            t.th(item["name"])
                with t.tbody():
                    for i, item in enumerate(observed["items"]):
                        with t.tr():
                            t.th(item["label"], scope="row")
                            for j, value in enumerate(item["values"]):
                                marked = (
                                    reference
                                    and reference["kind"] == "chart"
                                    and reference.get("target") == chart["id"]
                                    and (reference["row"], reference["column"]) == (i, j)
                                )
                                quote = (
                                    {"data_reader_quote": True, "data_native_citation": True, "tabindex": "-1"}
                                    if marked
                                    else {}
                                )
                                t.td("欠測" if value is None else str(value), **quote)


def update_chart_blocks(book):
    if preview := document.getElementById("native-chart-preview"):
        preview.replaceChildren()
        status = document.getElementById("native-chart-status")
        if status is not None:
            status.textContent = "元データまたは配置を更新しました。必要なら再プレビューしてください。"
    for chart in (book or {}).get("chart_views", []):
        for element in document.querySelectorAll("[data-chart-editor]"):
            if str(element.getAttribute("data-chart-editor")) == chart["id"]:
                raw_chart(element, book, chart)


def update_reader_charts(book, table_id, sheet, table_context=None):
    if not book:
        return
    current = copy.deepcopy(book)
    for i, table in enumerate(current["tables"]):
        if table["id"] == table_id:
            if table_context:
                current["tables"][i] = copy.deepcopy(table_context)
            else:
                table["sheets"] = [sheet if s["id"] == sheet["id"] else s for s in table["sheets"]]
    for chart in current.get("chart_views", []):
        if chart["table"] == table_id and (table_context or chart["sheet"] == sheet["id"]):
            node = document.getElementById(title_id(chart["id"]))
            if node is not None:
                raw_chart(node, current, chart)


class ChartControls:
    def __init__(self, doc, book, source, cursor, save, guard):
        self.doc, self.book, self.source, self.cursor, self.save, self.guard = (
            doc,
            book,
            source,
            cursor,
            save,
            guard,
        )
        self.id = None

    def node(self, key):
        return document.getElementById("native-chart-" + key)

    def status(self, text):
        self.node("status").textContent = text

    def safe(self, action):
        def run(event):
            try:
                self.guard()
                action(event)
            except (ValueError, KeyError, IndexError, StopIteration) as exc:
                self.status(str(exc) or "グラフの対象を確認してください。")

        return run

    def options(self, key, choices):
        node = self.node(key)
        old = str(node.value)
        node.replaceChildren()
        for value, label in choices:
            append(node, "option", label, value=value)
        if old in {v for v, _ in choices}:
            node.value = old

    def refresh(self, _=None):
        book = self.book() or {}
        self.options("existing", [("", "新規"), *((c["id"], c["title"]) for c in book.get("chart_views", []))])
        self.options("table", [(t["id"], t["name"]) for t in book.get("tables", [])])
        self.refresh_sheets()

    def refresh_sheets(self, _=None):
        table = next(
            (t for t in (self.book() or {}).get("tables", []) if t["id"] == str(self.node("table").value)), None
        )
        self.options("sheet", [(s["id"], s["name"]) for s in table["sheets"]] if table else [])
        self.refresh_sources()

    def refresh_sources(self, _=None):
        cfg = {"table": str(self.node("table").value), "sheet": str(self.node("sheet").value)}
        if not cfg["table"] or not cfg["sheet"]:
            return
        sheet = chart_engine.sheet_for(self.book(), cfg)
        self.options(
            "source",
            [
                ("range", "セル範囲"),
                *[("named:" + p["id"], "明細 " + p["name"]) for p in sheet.get("data_tables", [])],
                *[("pivot:" + p["id"], "ピボット " + p["id"][-6:]) for p in sheet.get("pivot_views", [])],
            ],
        )
        self.source_visibility()

    def source_visibility(self, _=None):
        node = self.node("range")
        if str(self.node("source").value) == "range":
            node.setAttribute("aria-required", "true")
        else:
            node.removeAttribute("aria-required")
            node.removeAttribute("aria-invalid")

    def selected_range(self, table, sheet, bounds):
        self.node("controls").open = True
        self.refresh()
        self.node("table").value = table
        self.refresh_sheets()
        self.node("sheet").value = sheet
        self.refresh_sources()
        self.node("source").value = "range"
        self.source_visibility()
        r1, r2, c1, c2 = bounds
        self.node("range").value = engine.address(r1, c1) + ":" + engine.address(r2, c2)
        self.fields()
        self.status("選択範囲を指定しました。項目と系列を設定してください。")

    def source_config(self):
        cfg = {
            "table": str(self.node("table").value),
            "sheet": str(self.node("sheet").value),
            "range": None,
            "named": None,
            "pivot": None,
            "orientation": str(self.node("orientation").value),
            "scope": str(self.node("scope").value),
        }
        for key, label in (("table", "元の表"), ("sheet", "元シート")):
            if not cfg[key]:
                input_error(self.node(key), f"{label}を指定してください。")
            self.node(key).removeAttribute("aria-invalid")
        sheet = chart_engine.sheet_for(self.book(), cfg)
        selected = str(self.node("source").value)
        self.source_visibility()
        if selected == "range":

            def selected_range():
                try:
                    first, last = str(self.node("range").value).upper().split(":")
                    r1, c1, *_ = engine.reference(first)
                    r2, c2, *_ = engine.reference(last)
                except ValueError as error:
                    raise ValueError("範囲をA1:B2形式で指定してください。") from error
                if not (0 <= r1 < r2 < len(sheet["rows"]) and 0 <= c1 <= c2 < len(sheet["columns"])):
                    raise ValueError("明細を含む範囲を指定してください。")
                return pivot_engine.address_range(sheet, (r1, r2, c1, c2))

            cfg["range"] = checked_input(self.node("range"), selected_range)
        else:
            key, identifier = selected.split(":", 1)
            cfg[key] = identifier
        return cfg

    def series_visibility(self, _=None):
        for i in range(6):
            active = bool(self.node(f"series-{i}").value)
            marker = self.node(f"name-{i}-required")
            marker.hidden = not active
            name = self.node(f"name-{i}")
            if active:
                name.setAttribute("aria-required", "true")
            else:
                name.removeAttribute("aria-required")
                name.removeAttribute("aria-invalid")

    def fields(self, _=None):
        cfg = self.source_config()
        choices = [("", "選択しない"), *chart_engine.fields(self.book(), cfg)]
        self.options("category", choices)
        for i in range(6):
            self.options(f"series-{i}", choices)
        self.series_visibility()

    def config(self):
        cfg = self.source_config()
        self.series_visibility()

        def number(key, *, optional=False):
            box = self.node(key)

            def read():
                raw = str(box.value).strip()
                try:
                    if box.validity.badInput:
                        raise ValueError
                    return (float(raw) if raw else None) if optional else int(raw)
                except ValueError:
                    raise ValueError(
                        "軸範囲の下限・上限を確認してください。"
                        if optional
                        else "グラフの寸法を確認してください。"
                    ) from None

            return checked_input(box, read)

        for key in ("unit", "x-label", "y-label", *(f"series-{i}" for i in range(6))):
            self.node(key).removeAttribute("aria-invalid")
        series_positions = []

        cfg.update(
            id=self.id or self.doc + "/chart" + uuid4().hex,
            kind=str(self.node("kind").value),
            category=str(self.node("category").value),
            series=[],
            title=action_text(self.node("title"), "タイトル", 200),
            alt=action_text(self.node("alt"), "代替説明", 500),
            unit=str(self.node("unit").value),
            x_label=str(self.node("x-label").value),
            y_label=str(self.node("y-label").value),
            x_min=number("x-min", optional=True),
            x_max=number("x-max", optional=True),
            y_min=number("y-min", optional=True),
            y_max=number("y-max", optional=True),
            legend=bool(self.node("legend").checked),
            labels=bool(self.node("labels").checked),
            width=number("width"),
            height=number("height"),
        )
        for i in range(6):
            field = str(self.node(f"series-{i}").value)
            if field:
                series_positions.append(i)
                cfg["series"].append(
                    {
                        "field": field,
                        "name": action_text(self.node(f"name-{i}"), f"系列名{i + 1}", 200),
                        "color": str(self.node(f"color-{i}").value),
                        "stroke": str(self.node(f"stroke-{i}").value),
                        "marker": str(self.node(f"marker-{i}").value),
                    }
                )
            else:
                self.node(f"name-{i}").removeAttribute("aria-invalid")
        if not cfg["series"]:
            input_error(self.node("series-0"), "系列は1〜6件です。")
        self.node("series-0").removeAttribute("aria-invalid")
        if not cfg["category"]:
            input_error(self.node("category"), "項目またはX軸を指定してください。")
        self.node("category").removeAttribute("aria-invalid")
        try:
            chart_engine.validate(cfg)
        except chart_engine.ChartInputError as exc:
            key = exc.field.replace("_", "-")
            if key.startswith("series-"):
                key = f"series-{series_positions[int(key.split('-')[1])]}"
            input_error(self.node(key), str(exc))
        return cfg

    def preview(self, _=None):
        chart = self.config()
        raw_chart(self.node("preview"), self.book(), chart)
        self.status(chart_engine.observation(self.book(), chart)["error"] or "最新の元値からプレビュー")

    def apply(self, _=None):
        cfg = self.config()
        original = self.book()
        observed = chart_engine.observation(original, cfg)
        if observed["error"]:
            raise ValueError(observed["error"])
        result = copy.deepcopy(original)
        charts = result.setdefault("chart_views", [])
        if len(charts) >= 20 and self.id is None:
            raise ValueError("グラフ数の上限です。")
        text = self.source()
        if self.id:
            charts[:] = [cfg if c["id"] == self.id else c for c in charts]
        else:
            charts.append(cfg)
            text = line_insert(text, self.cursor(), cfg["id"], chart=True)
        self.id = cfg["id"]
        self.save(text, result)
        self.refresh()
        self.node("existing").value = self.id
        self.status("グラフを反映しました。")

    def load(self, _=None):
        val = str(self.node("existing").value)
        self.id = val or None
        if not val:
            return
        cfg = next(c for c in self.book()["chart_views"] if c["id"] == val)
        self.node("table").value = cfg["table"]
        self.refresh_sheets()
        self.node("sheet").value = cfg["sheet"]
        self.refresh_sources()
        self.node("source").value = (
            "named:" + cfg["named"]
            if cfg.get("named")
            else "pivot:" + cfg["pivot"]
            if cfg.get("pivot")
            else "range"
        )
        self.source_visibility()
        for key in (
            "table",
            "sheet",
            "range",
            "category",
            "title",
            "alt",
            "unit",
            "x-label",
            "y-label",
            "x-min",
            "x-max",
            "y-min",
            "y-max",
            "width",
            "height",
            *(f"series-{i}" for i in range(6)),
        ):
            self.node(key).removeAttribute("aria-invalid")
        if cfg.get("range"):
            sheet = chart_engine.sheet_for(self.book(), cfg)
            r1, r2, c1, c2 = pivot_engine.source_bounds(sheet, {"source": cfg["range"]})
            self.node("range").value = engine.address(r1, c1) + ":" + engine.address(r2, c2)
        for key in (
            "kind",
            "orientation",
            "scope",
            "title",
            "alt",
            "unit",
            "x_label",
            "y_label",
            "x_min",
            "x_max",
            "y_min",
            "y_max",
            "width",
            "height",
        ):
            value = cfg.get(key)
            self.node(key.replace("_", "-")).value = "" if value is None else str(value)
        self.node("legend").checked = cfg["legend"]
        self.node("labels").checked = cfg["labels"]
        self.fields()
        self.node("category").value = cfg["category"]
        for i in range(6):
            self.node(f"name-{i}").removeAttribute("aria-invalid")
            item = cfg["series"][i] if i < len(cfg["series"]) else {}
            for key, field, default in (
                ("series", "field", ""),
                ("name", "name", ""),
                ("color", "color", chart_engine.PALETTE[i]),
                ("stroke", "stroke", "solid"),
                ("marker", "marker", "circle"),
            ):
                self.node(f"{key}-{i}").value = item.get(field, default)
        self.series_visibility()

    def change(self, action):
        def apply(_=None):
            if not self.id:
                raise ValueError("既存グラフを選択してください。")
            self.save(
                *change_chart(
                    self.source(), self.book(), self.id, action, self.cursor() if action == "move" else None
                )
            )
            if action == "delete":
                self.id = None
                self.node("delete-dialog").close()
            self.refresh()

        return apply

    def controls(self):
        def key(item):
            return "native-chart-" + item

        def select(item, label, values=(), on_change=None, *, required=False):
            opts = {"on_change": self.safe(on_change)} if on_change else {}
            if required:
                required_label(key(item), label)
                opts.update(aria_required="true", aria_describedby=key("status"))
            else:
                t.label(label, for_=key(item))
            with t.select(id=key(item), **opts):
                for value, name in values:
                    t.option(name, value=value)

        def field(item, label, *, required=False, conditional=False, **attrs):
            if required:
                required_label(key(item), label)
                attrs.update(aria_required="true", aria_describedby=key("status"))
            elif conditional:
                with t.label(for_=key(item)):
                    t.span(
                        "* ",
                        id=key(item + "-required"),
                        classes="required",
                        title="必須",
                        aria_hidden="true",
                        hidden=True,
                    )
                    t.span(label)
            else:
                t.label(label, for_=key(item))
            t.input(id=key(item), **attrs)

        with t.details(id=key("controls"), on_toggle=self.safe(self.refresh)):
            t.summary("グラフの挿入・編集")
            t.p("元の表は変更せず、グラフをMarkdownのカーソル位置に配置します。")
            select("existing", "既存グラフ", on_change=self.load)
            select("table", "元の表", on_change=self.refresh_sheets, required=True)
            select("sheet", "元シート", on_change=self.refresh_sources, required=True)
            select("source", "元データ", on_change=self.source_visibility, required=True)
            field(
                "range",
                "セル範囲（元データがセル範囲の場合は必須、A1:B5）",
                value="A1:B5",
                aria_describedby=key("status"),
            )
            select("orientation", "系列の向き", (("columns", "列ごと"), ("rows", "行ごと")))
            select("scope", "対象行", (("all", "全件"), ("visible", "表示行のみ")))
            t.button("参照する項目を更新", type="button", on_click=self.safe(self.fields))
            select("category", "項目名・X軸", required=True)
            t.p("系列は1〜6件の指定が必須です。")
            for i in range(6):
                select(f"series-{i}", f"系列{i + 1}", on_change=self.series_visibility)
                field(
                    f"name-{i}",
                    f"系列名{i + 1}（系列選択時必須、200文字まで）",
                    value=f"系列{i + 1}",
                    conditional=True,
                    aria_describedby=key("status"),
                )
                field(f"color-{i}", f"系列色{i + 1}", type="color", value=chart_engine.PALETTE[i])
                select(f"stroke-{i}", f"線種{i + 1}", (("solid", "実線"), ("dash", "破線"), ("dot", "点線")))
                select(f"marker-{i}", f"マーカー{i + 1}", (("circle", "丸"), ("square", "四角"), ("none", "なし")))
            select("kind", "グラフ種別", TYPE_NAMES.items())
            field("title", "タイトル（200文字まで）", value="集計", required=True)
            field("alt", "代替説明（500文字まで）", value="集計の数値・推移を表すグラフ", required=True)
            field("x-label", "X軸名（任意、200文字まで）", value="", aria_describedby=key("status"))
            field("y-label", "Y軸名（任意、200文字まで）", value="", aria_describedby=key("status"))
            field("unit", "単位（任意、50文字まで）", value="", aria_describedby=key("status"))
            for item in ("x-min", "x-max", "y-min", "y-max"):
                field(item, item + "（任意）", type="number", step="any", aria_describedby=key("status"))
            field("width", "幅（240〜1200px）", type="number", min=240, max=1200, value=640, required=True)
            field("height", "高さ（180〜900px）", type="number", min=180, max=900, value=360, required=True)
            for item, label in (("legend", "凡例"), ("labels", "値ラベル")):
                field(item, label, type="checkbox", checked=True)
            t.button("グラフをプレビュー", type="button", on_click=self.safe(self.preview))
            t.button("グラフを本文へ反映", type="button", on_click=self.safe(self.apply))
            t.button("グラフをカーソル位置へ移動", type="button", on_click=self.safe(self.change("move")))
            t.button("グラフを複製", type="button", on_click=self.safe(self.change("duplicate")))
            t.button("グラフを削除", type="button", on_click=lambda _: self.node("delete-dialog").showModal())
            t.p(id=key("status"), role="status")
            t.div(id=key("preview"))
        with t.dialog(id=key("delete-dialog"), aria_label="グラフの削除確認"):
            t.p("グラフだけを削除し、元の表を保持します。")
            t.button("グラフ削除を確定", type="button", on_click=self.safe(self.change("delete")))
            t.button("グラフ削除を取消", type="button", on_click=lambda _: self.node("delete-dialog").close())
