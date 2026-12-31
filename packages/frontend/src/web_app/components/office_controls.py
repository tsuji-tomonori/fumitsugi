"""原本の取込・校閲・申請範囲の入力欄。"""

import components.office_mail as office_mail
import components.office_reader as office_reader
import components.office_text as office_text
from components.controls import edit_button, remove_button, view_button
from components.office_view import limits, node
from components.ui import t
from components.visuals import face, file_icon, icon


def file_hover(event):
    event.preventDefault()
    if event.type == "dragover":
        event.currentTarget.dataset.dropActive = "true"
        event.dataTransfer.dropEffect = "copy"
    elif event.type == "drop" or not event.currentTarget.contains(event.relatedTarget):
        event.currentTarget.removeAttribute("data-drop-active")


def back_to_document(_event):
    panel = node("panel")
    panel.open = False
    panel.closest("[data-edit]").querySelector("#title").focus()


def jump_to_import(_event):
    node("format").focus()
    node("start").scrollIntoView()


def office_heading(editor):
    with t.summary():
        with t.span(classes="office-choice"):
            file_icon("sheet.xlsx")
            file_icon("text.docx")
            t.span("Excel ブック・Word 文書を編集")
        with t.span(classes="office-info"):
            with t.strong(classes="excel-name"):
                file_icon("workbook.xlsx")
                t("Excel ブック")
            with t.strong(classes="word-name"):
                file_icon("document.docx")
                t("Word 文書")
            t.span(id="office-summary", classes="office-summary")
        t.span(id="office-status", role="status", aria_live="polite")
        icon("down", 19)
    with t.div(classes="office-actions"):
        view_button(
            "本文の編集に戻る",
            t,
            on_click=back_to_document,
            render_label=lambda: face("left", "本文の編集に戻る"),
        )
        view_button(
            "新規・取り込み",
            t,
            on_click=jump_to_import,
            classes="show-import",
            render_label=lambda: face("folder", "新規・取り込み"),
        )
        edit_button(
            "変更を保存",
            t,
            classes="primary",
            id="office-apply",
            on_click=editor.action("edit"),
            render_label=lambda: face("save", "変更を保存"),
        )


def import_controls(self):
    def drop(event):
        file_hover(event)
        if self.busy:
            return
        if event.dataTransfer.files.length != 1:
            self.status("編集するファイルを1件ずつ選んでください。")
            return
        node("file").files = event.dataTransfer.files
        self.clear_file()
        node("file").focus()

    with t.div(id="office-start"):
        with t.div(classes="office-choices"):
            with t.div(classes="office-new"):
                with t.div(classes="office-file-pair"):
                    file_icon("sheet.xlsx")
                    file_icon("text.docx")
                t.label("新規ファイル", for_="office-format")
                with t.select(id="office-format"):
                    t.option("Excel ブック", value="xlsx")
                    t.option("Word 文書", value="docx")
                    t.option("文継の出張申請書（Word）", value="application")
                edit_button(
                    "新規作成",
                    t,
                    classes="primary",
                    on_click=self.action("create"),
                    render_label=lambda: face("plus", "新規作成"),
                )
            with t.div(classes="office-drop", on_dragover=file_hover, on_dragleave=file_hover, on_drop=drop):
                with t.span(classes="drop-icon"):
                    icon("upload", 28)
                t.label("取込ファイル", for_="office-file")
                t.p("ここに Excel・Word ファイルをドロップ")
                t.input(id="office-file", type="file", on_change=self.clear_file)
                view_button(
                    "形式と差分を確認",
                    t,
                    on_click=self.action("inspect"),
                    render_label=lambda: face("review", "形式と差分を確認"),
                )
        t.p("原本と共同下書きは本文・添付と別に保管します。原本は管理者だけが取得できます。", classes="muted")
        with t.details():
            t.summary("外部接続のあるExcelの保存値を確認")
            t.p("シートの順番と100セル以内の範囲を指定して「形式と差分を確認」を押します。外部更新は行いません。")
            with t.div(classes="office-fields"):
                with t.label():
                    t.span("シート番号（左から）")
                    t.input(id="office-sample-sheet", type="number", value="1", min="1", max="50")
                with t.label():
                    t.span("保存値の範囲")
                    t.input(id="office-sample-area", placeholder="A1:D10")
        t.div(id="office-report", classes="office-report")
        with t.label():
            t.input(id="office-replace", type="checkbox")
            t.span("取込・差替えの内容を確認し、現在の共同下書きがあれば置き換えます")
        with t.div(classes="row"):
            edit_button(
                "取り込んで編集",
                t,
                id="office-import",
                classes="primary",
                on_click=self.action("import"),
                disabled=True,
            )
            if self.archive:
                edit_button("確認中の公開履歴から下書きを復元", t, on_click=self.action("restore"))
            view_button("最新の状態を読む", t, on_click=self.action("open"))
        limits(self.limits)


def editor_controls(self):
    t.p(id="office-people", aria_live="polite")
    with t.div(classes="office-fields office-bar"):
        with t.div(id="office-excel"):
            t.label("表示シート", for_="office-sheet")
            t.select(id="office-sheet", on_change=self.invalidate)
        with t.div(id="office-word"):
            t.label("校閲表示", for_="office-mode")
            with t.select(id="office-mode"):
                t.option("変更後", value="after")
                t.option("変更前", value="before")
                t.option("挿入と削除を表示", value="all")
            t.label("本文の表示", for_="office-layout")
            with t.select(id="office-layout", on_change=office_text.layout):
                t.option("ページ表示", value="page")
                t.option("連続表示", value="continuous")
        with t.div():
            t.label("表示範囲", for_="office-region")
            t.input(id="office-region", maxlength=200)
        view_button("範囲を表示", t, on_click=self.action("open"), render_label=lambda: face("eye", "範囲を表示"))
        for key, label in (("undo", "元に戻す"), ("redo", "やり直す")):
            edit_button(
                label,
                t,
                id="office-" + key,
                title=label,
                on_click=self.action(key),
                render_label=lambda: face(key, label, compact=True),
            )
    office_reader.controls(self)
    t.div(id="office-inputs", classes="office-inputs", on_click=self.pick, hidden=True)
    t.details(id="office-navigation", on_click=self.pick, hidden=True)
    with t.div(classes="office-manipulation"):
        with t.div(
            classes="office-canvas",
            on_click=self.pick,
            on_dblclick=lambda e: office_reader.edit(self, e),
            on_keydown=lambda e: office_reader.move(self, e),
            on_copy=lambda e: office_reader.copy(self, e),
            on_paste=lambda e: office_reader.paste(self, e),
        ):
            t.div(
                id="office-paper",
                tabindex="0",
                aria_label="編集対象",
                title="セルや段落をダブルクリックまたは F2 で編集",
                role="region",
            )
            t.div(id="office-threads", aria_label="コメントと変更", role="region")
        with t.div(classes="office-fields office-targeting"):
            with t.div():
                t.label("操作", for_="office-operation")
                t.select(id="office-operation", on_change=self.operation)
            with t.div(classes="office-address"):
                t.label("対象", id="office-target-label", for_="office-target")
                t.input(id="office-target", maxlength=200, on_input=self.input)
        with t.div(on_input=self.input, classes="office-changes"):
            t.div(id="office-options", classes="office-fields")
            office_mail.controls(self)
            t.div(id="office-substitute", hidden=True)
            with t.div(id="office-compare-box", hidden=True):
                t.label("比較する校閲版（.docx）", for_="office-compare-file")
                t.input(type="file", id="office-compare-file", accept=".docx")
            with t.div(id="office-image-box", hidden=True):
                t.label("画像（PNG・JPEG、1 MBまで）", for_="office-image-file")
                t.input(type="file", id="office-image-file", accept="image/png,image/jpeg")
            with t.div(id="office-value-box"):
                t.label("内容", id="office-value-label", for_="office-value")
                t.textarea(
                    id="office-value",
                    rows="2",
                    maxlength=32767,
                    on_compositionstart=self.composition,
                    on_compositionend=self.composition,
                )
    t.pre(id="office-analysis", on_click=self.pick)
    with t.div(id="office-print-box", hidden=True):
        t.label("プレビューの倍率（%）", for_="office-zoom")
        t.input(
            id="office-zoom",
            type="range",
            min="50",
            max="250",
            step="25",
            value="100",
            on_input=office_text.zoom,
        )
        t.div(id="office-pages", tabindex="0", role="region", aria_label="印刷プレビュー")
        edit_button("確認した紙面のPDFを取得", t, id="office-pdf", on_click=self.action("pdf"))
        office_mail.output(self)
    t.p(id="office-local-state", role="status")
    with t.div(id="office-conflict", classes="publication-change", hidden=True):
        t.pre(id="office-theirs")
        t.pre(id="office-mine")
    with t.div(classes="row office-save-row"):
        view_button("置換件数を確認", t, id="office-find", on_click=self.action("analyze"), hidden=True)
        edit_button(
            "初期化したひな形を取得（.dotx）",
            t,
            id="office-export-template",
            on_click=self.action("export-template"),
            hidden=True,
        )
        edit_button(
            "確認した範囲をMarkdownで取得",
            t,
            id="office-export-markdown",
            on_click=self.action("export-markdown"),
            hidden=True,
        )
        remove_button("入力を破棄", t, on_click=self.action("discard"))
        with t.label():
            t.input(id="office-auto", type="checkbox")
            t.span("セル・段落の入力を自動保存")
    t.small("Ctrl＋Enterで保存。競合時は双方を確認し、手元の入力を保存するか破棄してください。")
    with t.details(id="office-functions"):
        t.summary("関数を探す")
        t.small(
            "表にフォーカスして Ctrl＋矢印で端へ移動、Shift＋矢印で選択。表示中の列は Ctrl＋Space、行は Shift＋Space で選択します。"
        )
        t.label("関数名または分類", for_="office-function-search")
        t.input(id="office-function-search", on_input=self.suggestions, maxlength=100)
        t.p(id="office-count")
        t.ul(id="office-candidates")
    with t.details():
        t.summary("直近の編集者と変更位置")
        t.p(id="office-history")
    with t.div(classes="row office-downloads"):
        for key, label in (("editable", "編集用ファイルを取得"), ("original", "取込原本を取得")):
            edit_button(
                label,
                t,
                id="office-" + key,
                on_click=self.action(key),
                render_label=lambda: face("download", label),
            )
    t.small("編集用には、保護や未検証の部品がない場合、再取込時に照合する基準版を文書プロパティに追加します。")
    with t.section(classes="office-public"):
        t.h4("申請に含める範囲")
        t.p("入力した範囲から抜粋を作成し、本文と一緒に公開します。編集後は再確認が必要です。")
        with t.div(classes="office-fields"):
            with t.div():
                t.label("公開するセルまたは段落の範囲", for_="office-publish-area")
                t.input(id="office-publish-area", maxlength=200, on_input=self.invalidate)
            view_button("配布内容を確認", t, on_click=self.action("preview"))
        t.div(id="office-preview")
        with t.label(id="office-confirm", hidden=True):
            t.input(id="office-consent", type="checkbox")
            t.span("抜粋と変換で除かれる内容を確認し、この範囲を申請に含めます")
