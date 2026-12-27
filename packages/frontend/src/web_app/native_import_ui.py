"""添付と独立したファイル内容の取込。確定までは本文・版・添付を変更しない。"""

import asyncio
from uuid import uuid4

from js import Uint8Array, document
from native_state import action_text, checked_input, element, input_error, required_label
from puepy import t
from pyodide.ffi import JsException
from spreadsheet_import import (
    MAX_FILE,
    TYPE_CHOICES,
    CsvEncodingError,
    Xlsx,
    accepted,
    csv_preview,
    csv_rows,
    normalized_book_bytes,
    rect,
)
from spreadsheet_limits import TABLES, WORKBOOK_BYTES


def check_workbook_size(book):
    if len(book["tables"]) > TABLES or normalized_book_bytes(book) > WORKBOOK_BYTES:
        raise ValueError(f"表数{TABLES}件・表計算データ{WORKBOOK_BYTES // 1000} KB以内で取り込んでください。")


class FileImport:
    def __init__(self, doc, insert, guard):
        self.doc, self.insert, self.guard = doc, insert, guard
        self.raw = None
        self.kind = None
        self.filename = ""
        self.excel = None
        self.preview = None
        self.config = None
        self.generation = 0
        self.reading = False

    def node(self, name):
        return element("native-import-" + name)

    def status(self, value):
        self.node("status").textContent = value

    def safe(self, fn):
        def run(event):
            try:
                self.guard()
                if self.reading:
                    raise ValueError("ファイル読み込み中です。")
                fn(event)
            except (ValueError, KeyError, IndexError, OverflowError, OSError) as exc:
                self.status(str(exc))

        return run

    def invalidate(self, _=None):
        had_preview = self.preview is not None
        self.preview = self.config = None
        self.node("preview").textContent = ""
        self.node("issues").textContent = ""
        self.node("loss").checked = False
        self.loss_required(False)
        self.node("apply").disabled = True
        if had_preview:
            self.status("取込条件が変わりました。プレビューを作り直してください。")

    def loss_required(self, required):
        checkbox = self.node("loss")
        self.node("loss-required").hidden = not required
        if required:
            checkbox.setAttribute("aria-required", "true")
        else:
            checkbox.removeAttribute("aria-required")
            checkbox.removeAttribute("aria-invalid")

    def reset(self, _=None):
        self.generation += 1
        self.raw = self.excel = self.kind = None
        self.filename = ""
        self.invalidate()
        self.node("file").removeAttribute("aria-invalid")
        self.node("encoding").removeAttribute("aria-invalid")
        self.node("name").removeAttribute("aria-invalid")
        self.node("range").removeAttribute("aria-invalid")
        self.node("sheet").removeAttribute("aria-invalid")
        self.node("types").replaceChildren()
        self.node("sheet").replaceChildren()
        self.node("csv").hidden = True
        self.node("xlsx").hidden = True
        self.status("選択したファイルを確認してください。添付は変更しません。")

    def read(self, _):
        asyncio.ensure_future(self.read_file())

    async def read_file(self):
        try:
            self.guard()
            if self.reading:
                return
            self.reset()
            generation = self.generation
            chooser = self.node("file")
            if chooser.files.length != 1:
                input_error(chooser, "ExcelまたはCSVを一つ選択してください。")
            file = chooser.files.item(0)
            name = str(file.name)
            size = int(file.size)
            suffix = name.rsplit(".", 1)[-1].casefold()
            if suffix not in ("xlsx", "csv") or not 1 <= size <= MAX_FILE:
                input_error(chooser, "xlsxまたはcsvの1〜5,000,000バイトを選択してください。")
            self.reading = True
            self.node("read").disabled = True
            self.status("ファイルを解析しています。")
            raw = Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
            if generation != self.generation:
                return
            if chooser.files.length != 1 or str(chooser.files.item(0).name) != name or len(raw) != size:
                raise ValueError("ファイルの選択が変わりました。")
            self.raw, self.kind, self.filename = raw, suffix, name
            self.node("name").value = name.rsplit(".", 1)[0][:200]
            if suffix == "xlsx":
                self.excel = Xlsx(raw)
                self.node("xlsx").hidden = False
                for sheet in self.excel.sheets:
                    self.option(self.node("sheet"), sheet, sheet)
                self.switch_sheet()
                self.status("対象シート・範囲を選択し、プレビューを作成してください。")
            else:
                self.node("csv").hidden = False
                self.columns()
        except (ValueError, KeyError, OverflowError, OSError, JsException) as exc:
            self.status(str(exc) or "ファイルを解析できません。")
        finally:
            self.reading = False
            if self.node("read") is not None:
                self.node("read").disabled = False

    @staticmethod
    def option(node, value, caption):
        item = document.createElement("option")
        item.value = value
        item.textContent = caption
        node.appendChild(item)

    def switch_sheet(self, _=None):
        self.invalidate()
        self.node("range").value = self.excel.suggested(str(self.node("sheet").value))
        self.node("range").removeAttribute("aria-invalid")

    def delimiter(self):
        return {"comma": ",", "tab": "\t", "semicolon": ";"}[str(self.node("delimiter").value)]

    def csv_input(self, parse):
        encoding = self.node("encoding")
        encoding.removeAttribute("aria-invalid")
        try:
            return parse()
        except CsvEncodingError as exc:
            input_error(encoding, str(exc))

    def columns(self, _=None):
        self.invalidate()
        self.node("types").replaceChildren()
        rows = self.csv_input(lambda: csv_rows(self.raw, str(self.node("encoding").value), self.delimiter()))
        for i, name in enumerate(rows[0]):
            holder = document.createElement("div")
            label = document.createElement("label")
            label.textContent = f"{i + 1}列目: {name}" if self.node("header").checked else f"{i + 1}列目"
            key = f"native-import-column-{i + 1}"
            label.htmlFor = key
            chooser = document.createElement("select")
            chooser.id = key
            chooser.setAttribute("data-import-column", str(i + 1))
            for kind, caption in zip(
                TYPE_CHOICES, ("文字列", "数値", "日付", "時刻", "日時", "真偽値"), strict=True
            ):
                self.option(chooser, kind, caption)
            holder.appendChild(label)
            holder.appendChild(chooser)
            self.node("types").appendChild(holder)
        self.status(f"CSVを読みました。{len(rows)} 行 × {len(rows[0])} 列。各列の型を選択してください。")

    def settings(self):
        if self.raw is None:
            raise ValueError("先に対象ファイルを確認してください。")
        if self.kind == "xlsx":
            return self.generation, self.kind, str(self.node("sheet").value), str(self.node("range").value)
        return (
            self.generation,
            self.kind,
            str(self.node("encoding").value),
            self.delimiter(),
            bool(self.node("header").checked),
            tuple(str(s.value) for s in self.node("types").querySelectorAll("select")),
        )

    def show(self, _):
        self.invalidate()
        config = self.settings()
        if self.kind == "xlsx":
            if not config[2]:
                input_error(self.node("sheet"), "対象シートを選択してください。")
            self.node("sheet").removeAttribute("aria-invalid")
            checked_input(self.node("range"), lambda: rect(config[3]))
            result = self.excel.preview(*config[2:])
        else:
            result = self.csv_input(lambda: csv_preview(self.raw, *config[2:]))
        sheet = result["sheet"]
        values = {(v["row"], v["column"]): v for v in sheet["cells"]}
        # 全セルの型・値・式・表示形式と、結合・列幅情報を確認できる。
        lines = [f"{self.filename}: {sheet['name']}　{len(sheet['rows'])} 行 × {len(sheet['columns'])} 列"]
        for row in sheet["rows"]:
            for col in sheet["columns"]:
                cell = values.get((row["id"], col["id"]), {})
                value = cell.get("result") or cell.get("input") or {"kind": "blank", "value": None}
                lines.append(
                    f"{row['id']}/{col['id']}: {value['kind']} {value['value'] if value['value'] is not None else ''}"
                    + (" 数式 " + cell["formula"] if cell.get("formula") else "")
                    + (" 書式 " + str(cell["style"]) if cell.get("style") else "")
                )
        for merge in sheet.get("merges", []):
            lines.append("結合: " + str(merge))
        for col in sheet["columns"]:
            if col.get("size"):
                lines.append(f"{col['id']} 列幅: {col['size']}px")
        self.node("preview").textContent = "\n".join(lines)
        self.node("issues").textContent = "\n".join(result["issues"]) or "未対応項目なし"
        self.preview, self.config = result, config
        self.loss_required(bool(result["issues"]) and not result["blocked"])
        self.node("apply").disabled = result["blocked"]
        self.status(
            "確定できない項目があります。範囲を変更するか中止してください。"
            if result["blocked"]
            else "プレビューを確認し、新規表として取り込めます。"
        )

    def apply(self, _):
        if self.preview is None or self.settings() != self.config:
            raise ValueError("取込条件が変わりました。プレビューを作り直してください。")
        name = action_text(self.node("name"), "表名", 200, trim=True)
        loss = self.node("loss")
        if self.preview["issues"] and not self.preview["blocked"]:
            sheet = checked_input(loss, lambda: accepted(self.preview, bool(loss.checked)))
        else:
            sheet = accepted(self.preview, bool(loss.checked))
        table = {"id": self.doc + "/" + uuid4().hex, "name": name, "sheets": [sheet]}
        self.insert(table)
        self.invalidate()
        self.status("新規の表として本文に挿入しました。元ファイルと添付は変更していません。")

    def cancel(self, _):
        self.reset()
        self.node("file").value = ""
        self.status("取り込みを取り消しました。本文と添付は変更していません。")

    def controls(self):
        with t.details(classes="panel", id="native-import-tools"):
            t.summary("Excel・CSVの内容を表へ取り込む")
            t.p("ファイルを添付する操作とは別です。元のファイルや添付は変更しません。")
            required_label("native-import-file", "Excel・CSV（1ファイル）")
            t.input(
                id="native-import-file",
                type="file",
                accept=".xlsx,.csv",
                on_change=self.reset,
                aria_required="true",
                aria_describedby="native-import-status",
            )
            t.button("ファイル内容を確認", id="native-import-read", type="button", on_click=self.read)
            required_label("native-import-name", "新しい表名（200文字まで）")
            t.input(
                id="native-import-name", type="text", aria_required="true", aria_describedby="native-import-status"
            )
            with t.div(id="native-import-xlsx", hidden=True):
                required_label("native-import-sheet", "対象シート")
                t.select(
                    id="native-import-sheet",
                    on_change=self.safe(self.switch_sheet),
                    aria_required="true",
                    aria_describedby="native-import-status",
                )
                required_label("native-import-range", "対象範囲 (A1:B2)")
                t.input(
                    id="native-import-range",
                    type="text",
                    on_input=self.invalidate,
                    aria_required="true",
                    aria_describedby="native-import-status",
                )
            with t.div(id="native-import-csv", hidden=True):
                t.label("文字コード", for_="native-import-encoding")
                with t.select(
                    id="native-import-encoding",
                    aria_describedby="native-import-status",
                    on_change=self.safe(self.columns),
                ):
                    t.option("UTF-8（BOM対応）", value="utf-8-sig")
                    t.option("CP932（Windows日本語）", value="cp932")
                t.label("区切り", for_="native-import-delimiter")
                with t.select(id="native-import-delimiter", on_change=self.safe(self.columns)):
                    t.option("カンマ", value="comma")
                    t.option("タブ", value="tab")
                    t.option("セミコロン", value="semicolon")
                with t.label():
                    t.input(
                        id="native-import-header", type="checkbox", checked=True, on_change=self.safe(self.columns)
                    )
                    t.span("1行目は見出し")
                t.div(id="native-import-types", on_change=self.safe(self.invalidate))
            t.button("取込プレビューを作成", type="button", on_click=self.safe(self.show))
            t.pre(id="native-import-preview", tabindex="0", aria_label="取込結果")
            t.pre(id="native-import-issues", tabindex="0", aria_label="未対応と変換への影響")
            with t.label():
                t.input(id="native-import-loss", type="checkbox", aria_describedby="native-import-status")
                t.span(
                    "* ",
                    id="native-import-loss-required",
                    classes="required",
                    title="必須",
                    aria_hidden="true",
                    hidden=True,
                )
                t.span("上記の未対応箇所は保持可能な値に変換することに同意する")
            t.button(
                "新規表として取り込む",
                id="native-import-apply",
                type="button",
                disabled=True,
                on_click=self.safe(self.apply),
            )
            t.button("ファイル取込を取消", type="button", on_click=self.cancel)
            t.p(id="native-import-status", role="status")
