"""表示した公開版を取り直してから、範囲の出力・印刷を許可する。"""

import asyncio
import base64
import io
import zipfile
from itertools import count
from urllib.parse import quote

from apis.session import request
from js import document, window
from native_borders import css as border_css
from native_data_ui import append
from native_format import append_marked_runs, css_style, marked_text_runs
from native_state import checked_input, input_error, required_label
from puepy import t
from pyodide.ffi import create_proxy
from spreadsheet_export import (
    ExportColumnsError,
    PrintInputError,
    csv_bytes,
    csv_safe,
    export_failures,
    physical_pages,
    print_pages,
    printable_height,
    projection,
    svg_bytes,
    text_at,
    xlsx_bytes,
)

EXPORT_OWNERS = count()


def option(node, value, text):
    item = append(node, "option", text, value=value)
    return item


def cleanup_print(_=None):
    document.body.removeAttribute("data-native-export-print")
    if node := document.getElementById("native-export-print-sheet"):
        node.remove()
    if node := document.getElementById("native-export-page-style"):
        node.remove()


def print_preview(parent, projected, pages, revision, measuring=False):
    parent.replaceChildren()
    parent.setAttribute("data-export-sheet", projected["sheet_id"])
    parent.setAttribute("data-export-revision", revision)
    parent.setAttribute("data-export-paper", pages["paper"])
    parent.setAttribute("data-export-orientation", pages["orientation"])
    parent.setAttribute("data-export-margin", str(pages["margin"]))
    parent.setAttribute("data-export-fit", str(pages["fit"]).lower())
    for n, rows in enumerate(pages["pages"], 1):
        panel = append(parent, "section", classes="native-export-page")
        panel.className = "native-export-page"
        paper = append(panel, "div", classes="native-export-paper")
        paper.className = "native-export-paper"
        paper.style.width = f"{pages['width_mm']}mm"
        append(
            paper, "h3", f"{projected['table']} / {projected['sheet']}　{projected['range']}　公開版 {revision}"
        )
        append(
            paper,
            "p",
            f"{pages['paper']} {pages['orientation']}　余白 {pages['margin']} mm・"
            + ("9999 / 9999" if measuring else f"{n} / {len(pages['pages'])}"),
        )
        tab = append(paper, "table", aria_label="選択範囲の印刷 " + str(n))
        tab.style.width = "100%" if pages["fit"] else "max-content"
        colgroup = append(tab, "colgroup")
        total = sum(v or 96 for v in projected["column_sizes"])
        for size in projected["column_sizes"]:
            col = append(colgroup, "col")
            col.style.width = f"{100 * (size or 96) / total}%" if pages["fit"] else f"{size or 96}px"
        thead = append(tab, "thead") if pages["repeat"] else None
        tbody = append(tab, "tbody")
        blocked = set()
        vertically_merged = set()
        anchors = {}
        for a, b, c, d in projected["merges"]:
            if all(r in rows for r in range(a, b + 1)):
                anchors[(a, c)] = (b - a + 1, d - c + 1)
                if b > a:
                    vertically_merged.update((r, col) for r in range(a, b + 1) for col in range(c, d + 1))
                blocked.update((r, col) for r in range(a, b + 1) for col in range(c, d + 1) if (r, col) != (a, c))
        for r in rows:
            row = append(thead if thead is not None and r == 0 else tbody, "tr", data_export_row_index=r)
            if height := projected["row_sizes"][r]:
                row.style.height = f"{height}px"
            elif all((r, c) in vertically_merged for c in range(len(projected["columns"]))):
                # 全列が縦結合の行も独立したレイアウト行。実測と印刷で同じ最小高さを確保する。
                row.style.height = "1px"
            for c in range(len(projected["columns"])):
                if (r, c) in blocked:
                    continue
                item = projected["cells"].get((r, c), {})
                style = item.get("style") or {}
                rr, cc = anchors.get((r, c), (1, 1))
                runs = marked_text_runs(item)
                node = append(
                    row,
                    "th" if thead is not None and r == 0 else "td",
                    "" if runs else text_at(projected, r, c),
                    rowspan=rr,
                    colspan=cc,
                    data_export_row=r + 1,
                    data_export_column=c + 1,
                )
                if runs:
                    append_marked_runs(node, runs, append)
                node.style.cssText = css_style(style) + ";" + border_css(style.get("borders", {}))
                node.style.whiteSpace = "pre-wrap"
                node.style.overflowWrap = "anywhere"
        for index in pages["chart_pages"][n - 1]:
            chart = projected["charts"][index]
            block = append(paper, "div", classes="native-export-chart-block", data_export_chart_index=index)
            block.className = "native-export-chart-block"
            append(block, "h4", chart["title"])
            raw = base64.b64encode(svg_bytes(chart)).decode()
            append(block, "img", src="data:image/svg+xml;base64," + raw, alt=chart["alt"])


async def paper_ready(root):
    await document.fonts.ready
    for image in root.querySelectorAll("img"):
        await image.decode()


async def print_plan(projected, manual, revision):
    probe = append(document.body, "div", id="native-export-layout-probe", aria_hidden="true")
    try:
        all_rows = list(range(len(projected["rows"])))
        all_charts = list(range(len(projected["charts"])))
        print_preview(
            probe, projected, manual | {"pages": [all_rows], "chart_pages": [all_charts]}, revision, measuring=True
        )
        await paper_ready(probe)
        paper = probe.querySelector(".native-export-paper")
        row_heights = [float(v.getBoundingClientRect().height) for v in paper.querySelectorAll("tr")]
        chart_heights = [
            float(v.getBoundingClientRect().height) for v in paper.querySelectorAll(".native-export-chart-block")
        ]
        # 表境界線・見出し余白を含める。実際の全紙面で再検査する。
        overhead = max(0, float(paper.getBoundingClientRect().height) - sum(row_heights) - sum(chart_heights)) + 2
        plan = physical_pages(projected, manual, row_heights, chart_heights, overhead)
        print_preview(probe, projected, plan, revision)
        await paper_ready(probe)
        for paper in probe.querySelectorAll(".native-export-paper"):
            if (
                float(paper.getBoundingClientRect().height) > printable_height(plan)
                or paper.scrollWidth > paper.clientWidth + 1
            ):
                raise ValueError("印刷範囲が紙面からはみ出します。用紙・向き・余白または範囲を変更してください。")
        return plan
    finally:
        probe.remove()


class Export:
    def __init__(self, doc, save):
        self.document, self.revision, self.title = doc["document"], doc["id"], doc["title"]
        self.book = doc["spreadsheet"]
        self.save = save
        self.ready = None
        self.print_plan = None
        self.busy = None
        self.generation = 0
        self.owner = str(next(EXPORT_OWNERS))
        self.print_proxy = None

    def node(self, key):
        return document.getElementById("native-export-" + key)

    def status(self, text):
        if node := self.node("status"):
            node.textContent = text

    def owns_panel(self, panel):
        current = self.node("tools")
        return (
            panel is not None
            and current is not None
            and panel.isSameNode(current)
            and str(panel.getAttribute("data-export-owner")) == self.owner
        )

    def active(self, ticket):
        panel, generation, _ = ticket
        return self.busy is ticket and generation == self.generation and self.owns_panel(panel) and panel.open

    def require_current(self, ticket, config):
        if not self.active(ticket) or self.ready is not ticket[2] or self.config() != config:
            raise ValueError("出力条件が変わりました。プレビューからやり直してください。")

    def require_approved(self, ticket, config):
        self.require_current(ticket, config)
        if not self.node("ack").checked:
            raise ValueError("出力条件が変わりました。プレビューからやり直してください。")

    def save_current(self, ticket, config, name, data):
        self.require_approved(ticket, config)
        self.save(name, data)

    def invalidate(self, _=None):
        if not self.owns_panel(self.node("tools")):
            return
        self.generation += 1
        self.ready = None
        self.print_plan = None
        cleanup_print()
        if self.node("preview") is not None:
            self.node("preview").replaceChildren()
            self.node("issues").textContent = ""
            self.node("ack").checked = False
            self.node("ack").removeAttribute("aria-invalid")
        self.status("出力条件を確認してプレビューを作成してください。")

    def toggle(self, event):
        if not self.owns_panel(event.target):
            return
        if not event.target.open:
            self.invalidate()
        elif not self.node("sheet").options.length:
            self.switch_table()

    def consent_changed(self, _):
        if self.busy is not None:
            self.invalidate()

    def switch_table(self, _=None):
        if not self.owns_panel(self.node("tools")):
            return
        self.invalidate()
        picker = self.node("sheet")
        picker.replaceChildren()
        identifier = str(self.node("table").value)
        for table in self.book["tables"]:
            if table["id"] == identifier:
                for sheet in table["sheets"]:
                    if not sheet.get("hidden"):
                        option(picker, sheet["id"], sheet["name"])
        self.switch_sheet()

    def switch_sheet(self, _=None):
        if not self.owns_panel(self.node("tools")):
            return
        self.invalidate()
        for table in self.book["tables"]:
            if table["id"] == str(self.node("table").value):
                for sheet in table["sheets"]:
                    if sheet["id"] == str(self.node("sheet").value):
                        from spreadsheet_formula import address

                        self.node("range").value = "A1:" + address(
                            len(sheet["rows"]) - 1, len(sheet["columns"]) - 1
                        )
                        self.node("columns").value = ""
                        self.node("range").removeAttribute("aria-invalid")
                        self.node("columns").removeAttribute("aria-invalid")

    def config(self):
        from spreadsheet_export import get_sheet
        from spreadsheet_import import address, rect

        table, sheet = (str(self.node(key).value) for key in ("table", "sheet"))
        for key, label, value in (("table", "表", table), ("sheet", "表示シート", sheet)):
            if not value:
                input_error(self.node(key), f"{label}を選択してください。")
            self.node(key).removeAttribute("aria-invalid")
        area = str(self.node("range").value)

        def range_bounds():
            _, shown = get_sheet(self.book, table, sheet)
            a, b, c, d = rect(area)
            if b >= len(shown["rows"]) or d >= len(shown["columns"]):
                raise ValueError("出力範囲がシートの外にあります。")

        checked_input(self.node("range"), range_bounds)
        columns = str(self.node("columns").value).strip().upper()
        selected = checked_input(
            self.node("columns"),
            lambda: None if not columns else tuple(address(v.strip() + "1")[1] for v in columns.split(",")),
        )

        def parse_breaks():
            try:
                return tuple(int(v.strip()) - 1 for v in str(self.node("breaks").value).split(",") if v.strip())
            except ValueError:
                raise ValueError("改ページは出力順の行番号で指定してください。") from None

        def parse_margin():
            try:
                margin = int(self.node("margin").value)
            except ValueError:
                raise ValueError("余白は5〜30mmで指定してください。") from None
            if not 5 <= margin <= 30:
                raise ValueError("余白は5〜30mmで指定してください。")
            return margin

        breaks = checked_input(self.node("breaks"), parse_breaks)
        margin = checked_input(self.node("margin"), parse_margin)
        return (
            table,
            sheet,
            area,
            selected,
            str(self.node("formula").value) == "formula",
            bool(self.node("pivots").checked),
            bool(self.node("charts").checked),
            str(self.node("encoding").value),
            {"comma": ",", "tab": "\t", "semicolon": ";"}[str(self.node("delimiter").value)],
            str(self.node("paper").value),
            str(self.node("orientation").value),
            margin,
            bool(self.node("fit").checked),
            breaks,
            bool(self.node("repeat").checked),
        )

    async def fresh(self, ticket, config):
        # バージョンを指定し、ブラウザーキャッシュを使わない。その場の閲覧権限と版の一致をサーバーで判定。
        self.require_current(ticket, config)
        view = await request(
            "documents/" + quote(self.document, safe="") + "?revision=" + quote(self.revision, safe=""), fresh=True
        )
        self.require_current(ticket, config)
        if view["id"] != self.revision or view.get("spreadsheet") is None:
            raise ValueError("版または出力条件が変わりました。プレビューからやり直してください。")
        table, sheet, area, cols, form, pivot, chart, *_ = config
        try:
            return projection(
                view["spreadsheet"],
                table,
                sheet,
                area,
                cols,
                preserve_formulas=form,
                include_pivots=pivot,
                include_charts=chart,
            )
        except ExportColumnsError as exc:
            input_error(self.node("columns"), str(exc))

    def run(self, kind):
        def click(_):
            panel = self.node("tools")
            if self.busy is not None or not self.owns_panel(panel) or not panel.open:
                return
            if kind == "preview":
                self.invalidate()
            ticket = self.busy = (panel, self.generation, self.ready)
            panel.setAttribute("aria-busy", "true")
            asyncio.ensure_future(self.perform(kind, ticket))

        return click

    def warnings(self, projected, config):
        issues = list(projected["issues"])
        for cell in projected["cells"].values():
            value = cell.get("input", {})
            if value.get("kind") != "text":
                continue
            try:
                if csv_safe(value) != value["value"]:
                    issues.append("CSVの式と解釈される文字列は先頭にアポストロフィを付けて保護")
                    break
            except ValueError:
                issues.append("CSVに出力できない制御文字を含みます。範囲を変更してください。")
                break
        failures = export_failures(projected, config[7], config[8])
        for kind, label in (("xlsx", "Excel"), ("csv", "CSV")):
            if reason := failures.get(kind):
                issues.append(f"{label}はこの条件では取得できません。{reason}")
        issues.append("CSVは数式・罫線・結合・グラフを保存せずセル値だけを出力")
        if projected["charts"]:
            issues.append("グラフは別のSVG画像ZIPで取得できます。印刷には画像を含めます。")
        return issues

    async def perform(self, kind, ticket):
        panel, _, ready = ticket
        fresh_ok = False
        root = None
        try:
            if not self.active(ticket):
                return
            config = self.config()
            if kind != "preview" and (ready is None or not panel.isSameNode(ready[0]) or ready[1] != config):
                raise ValueError("先に同じ条件でプレビューしてください。")
            self.status("表示中の公開版と現在の閲覧権限を確認中…")
            output = await self.fresh(ticket, config)
            fresh_ok = True
            try:
                pages = print_pages(output, *config[9:])
            except PrintInputError as exc:
                input_error(self.node(exc.field), str(exc))
            if kind == "preview":
                warnings = self.warnings(output, config)
                self.print_plan = None
                self.node("ack").checked = False
                try:
                    plan = await print_plan(output, pages, self.revision)
                except ValueError as exc:
                    self.require_current(ticket, config)
                    self.node("preview").replaceChildren()
                    append(self.node("preview"), "p", str(exc))
                    warnings.append(f"印刷・PDFはこの条件では実行できません。{exc}")
                else:
                    self.require_current(ticket, config)
                    self.print_plan = plan
                    print_preview(self.node("preview"), output, plan, self.revision)
                self.ready = (panel, config)
                self.node("issues").textContent = "\n".join(warnings)
                self.status("対象版と出力内容を確認しました。変換内容に同意して出力してください。")
                return
            if not self.node("ack").checked:
                input_error(self.node("ack"), "プレビューの変換内容を確認し、同意してください。")
            self.node("ack").removeAttribute("aria-invalid")
            self.require_current(ticket, config)
            name = f"公開版-{self.revision[:12]}-表"
            if kind == "csv":
                self.save_current(ticket, config, name + ".csv", csv_bytes(output, config[7], config[8]))
            elif kind == "xlsx":
                self.save_current(ticket, config, name + ".xlsx", xlsx_bytes(output))
            elif kind == "charts":
                if not output["charts"]:
                    raise ValueError("対象範囲から取得できるグラフ画像がありません。")
                stream = io.BytesIO()
                with zipfile.ZipFile(stream, "w", zipfile.ZIP_STORED) as zip_:
                    for i, chart in enumerate(output["charts"], 1):
                        zip_.writestr(f"chart-{i}.svg", svg_bytes(chart))
                self.save_current(ticket, config, name + "-画像.zip", stream.getvalue())
            elif kind == "print":
                preview_plan = self.print_plan
                if preview_plan is None:
                    raise ValueError("紙面に収まる条件へ変更し、印刷プレビューを作成してください。")
                plan = await print_plan(output, pages, self.revision)
                self.require_current(ticket, config)
                if plan != preview_plan or self.print_plan is not preview_plan or not self.node("ack").checked:
                    raise ValueError("紙面または出力条件が変わりました。プレビューからやり直してください。")
                cleanup_print()
                root = append(document.body, "div", id="native-export-print-sheet")
                print_preview(root, output, plan, self.revision)
                await paper_ready(root)
                self.require_current(ticket, config)
                # レイアウト・画像の非同期測定後、実印刷直前にも同版・権限を確認する。
                if (
                    await self.fresh(ticket, config) != output
                    or self.print_plan is not preview_plan
                    or not self.node("ack").checked
                ):
                    raise ValueError("紙面または出力条件が変わりました。プレビューからやり直してください。")
                append(
                    document.head,
                    "style",
                    f"@page {{size: {pages['paper']} {pages['orientation']}; margin: {pages['margin']}mm;}}",
                    id="native-export-page-style",
                )
                document.body.setAttribute("data-native-export-print", "true")
                if self.print_proxy is not None:
                    window.removeEventListener("afterprint", self.print_proxy)
                    self.print_proxy.destroy()
                self.print_proxy = create_proxy(cleanup_print)
                window.addEventListener("afterprint", self.print_proxy)
                self.require_approved(ticket, config)
                window.print()
            else:
                raise ValueError("出力方法を確認してください。")
            self.status("同じ公開版と現在の閲覧権限を確認し、出力を開始しました。")
        except Exception as exc:
            if self.active(ticket):
                if kind == "preview" or not fresh_ok:
                    self.invalidate()
                cleanup_print()
                self.status(str(exc) or "取得できません。文書を開き直してください。")
            elif root is not None:
                root.remove()
        finally:
            if self.busy is ticket:
                self.busy = None
                if self.owns_panel(panel):
                    panel.setAttribute("aria-busy", "false")

    def controls(self):
        with t.details(
            id="native-export-tools",
            classes="panel",
            on_toggle=self.toggle,
            data_export_owner=self.owner,
            aria_busy="false",
        ):
            t.summary("表の出力・印刷", on_click=self.invalidate)
            t.p(f"{self.title} / 表示中の公開版 {self.revision}。保存データは変更しません。")
            required_label("native-export-table", "表")
            with t.select(
                id="native-export-table",
                on_change=self.switch_table,
                aria_required="true",
                aria_describedby="native-export-status",
            ):
                for table in self.book["tables"]:
                    if any(not s.get("hidden") for s in table["sheets"]):
                        t.option(table["name"], value=table["id"])
            required_label("native-export-sheet", "表示シート")
            t.select(
                id="native-export-sheet",
                on_change=self.switch_sheet,
                aria_required="true",
                aria_describedby="native-export-status",
            )
            required_label("native-export-range", "出力・印刷範囲 (A1:B2)")
            t.input(
                id="native-export-range",
                type="text",
                on_input=self.invalidate,
                aria_required="true",
                aria_describedby="native-export-status",
            )
            t.label("出力列 (A,C など。空欄は全可視列)", for_="native-export-columns")
            t.input(id="native-export-columns", type="text", on_input=self.invalidate)
            t.label("Excel出力", for_="native-export-formula")
            with t.select(id="native-export-formula", on_change=self.invalidate):
                t.option("対応数式と書式を保持", value="formula")
                t.option("値のみ・書式を保持", value="value")
            for key, text in (("pivots", "集計は表示値として出力"), ("charts", "範囲内グラフは画像として出力")):
                with t.label():
                    t.input(id="native-export-" + key, type="checkbox", on_change=self.invalidate)
                    t.span(text)
            t.label("CSV文字コード", for_="native-export-encoding")
            with t.select(id="native-export-encoding", on_change=self.invalidate):
                t.option("UTF-8 BOM付き", value="utf-8-sig")
                t.option("CP932", value="cp932")
            t.label("CSV区切り", for_="native-export-delimiter")
            with t.select(id="native-export-delimiter", on_change=self.invalidate):
                for key, text in (("comma", "カンマ"), ("tab", "タブ"), ("semicolon", "セミコロン")):
                    t.option(text, value=key)
            t.label("用紙", for_="native-export-paper")
            with t.select(id="native-export-paper", on_change=self.invalidate):
                for value in ("A4", "A3", "Letter"):
                    t.option(value, value=value)
            t.label("向き", for_="native-export-orientation")
            with t.select(id="native-export-orientation", on_change=self.invalidate):
                t.option("縦", value="portrait")
                t.option("横", value="landscape")
            required_label("native-export-margin", "余白（5〜30mm）")
            t.input(
                id="native-export-margin",
                type="number",
                min=5,
                max=30,
                value=10,
                aria_required="true",
                aria_describedby="native-export-status",
                on_input=self.invalidate,
            )
            for key, text in (("fit", "用紙の横幅に合わせる"), ("repeat", "各ページに1行目の見出しを繰り返す")):
                with t.label():
                    t.input(id="native-export-" + key, type="checkbox", checked=True, on_change=self.invalidate)
                    t.span(text)
            t.label("改ページを始める出力順の行 (例 4,7)", for_="native-export-breaks")
            t.input(
                id="native-export-breaks",
                type="text",
                on_input=self.invalidate,
                aria_describedby="native-export-status",
            )
            t.button("出力・印刷プレビューを作成", type="button", on_click=self.run("preview"))
            t.pre(id="native-export-issues", tabindex="0", aria_label="未対応機能と出力変換")
            with t.div(id="native-export-preview", aria_label="印刷プレビュー"):
                t.p("まだプレビューを作成していません。")
            with t.label():
                t.input(
                    id="native-export-ack",
                    type="checkbox",
                    on_change=self.consent_changed,
                    aria_required="true",
                    aria_describedby="native-export-status",
                )
                t.span("* ", classes="required", title="出力時必須", aria_hidden="true")
                t.span("出力変換・除外内容を確認しました（出力時必須）")
            for kind, label in (
                ("xlsx", "Excelを取得"),
                ("csv", "CSVを取得"),
                ("charts", "グラフ画像を取得"),
                ("print", "印刷・PDFへ"),
            ):
                t.button(label, type="button", on_click=self.run(kind))
            t.p(id="native-export-status", role="status")
