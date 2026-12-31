"""本文と選択範囲の書式操作。"""

from components.controls import edit_button, view_button
from components.visuals import face, icon
from js import document, window
from puepy import t

TEXT_ACTIONS = ("bold", "italic", "underline", "hiliteColor")


def format_face(name, glyph):
    if glyph:
        icon(glyph, 23)
    t.span(name, classes="sr-only")


def tool(editor, name, action, glyph=None):
    edit_button(
        name,
        t,
        classes="format-tool",
        data_command=action,
        title=name,
        aria_label=name,
        on_pointerdown=editor.keep_selection,
        on_click=editor.format(action),
        render_label=lambda: format_face(name, glyph),
    )


def text_style(editor, floating=False):
    with t.div(classes="text-style"):
        edit_button(
            "標準" if not floating else "本文に戻す",
            t,
            on_pointerdown=editor.keep_selection,
            on_click=editor.format("p"),
        )
        with t.details(classes="style-list"):
            with t.summary(
                title="段落の書式", aria_label="段落の書式を選択", on_pointerdown=editor.keep_selection
            ):
                icon("down", 17)
            with t.div(classes="tool-options"):
                choices = (("本文", "p"), ("節見出し", "h2"), ("小見出し", "h3"), ("番号付きリスト", "number"))
                for label, kind in choices:
                    edit_button(
                        label,
                        t,
                        on_pointerdown=editor.keep_selection,
                        on_click=editor.format(kind),
                        aria_label=label + "に変更" if floating else label,
                    )


def zoom(event):
    paper = document.getElementById("editor-paper")
    scale = event.currentTarget.textContent
    paper.style.setProperty("--magnification", str(int(str(scale).removesuffix("%")) / 100))
    document.getElementById("zoom-level").textContent = scale
    event.currentTarget.closest("details").open = False


def magnification():
    with t.details(classes="zoom"):
        with t.summary(title="本文の表示倍率", aria_label="本文の表示倍率"):
            t.span("100%", id="zoom-level")
            icon("down", 17)
        with t.div(classes="tool-options"):
            for amount in (75, 90, 100, 125, 150, 200):
                view_button(f"{amount}%", t, on_click=zoom)


def toolbar(editor):
    with t.div(id="rich-tools", classes="rich-tools", aria_label="本文の書式", role="group", hidden=True):
        for name, offset, glyph in (("元に戻す", -1, "undo"), ("やり直す", 1, "redo")):
            edit_button(
                name,
                t,
                title=name,
                classes=glyph,
                on_click=editor.history_action(offset),
                on_pointerdown=editor.keep_selection,
                render_label=lambda: face(glyph, name, compact=True),
            )
        text_style(editor)
        with t.div(classes="tool-set"):
            tool(editor, "選択範囲を太字にする", "bold")
            tool(editor, "斜体", "italic", "italic")
            tool(editor, "下線", "underline")
            tool(editor, "選択範囲にマーカーを引く", "hiliteColor")
        with t.div(classes="tool-set"):
            tool(editor, "箇条書き", "list", "list")
            tool(editor, "チェックリスト", "tasks", "tasks")
            tool(editor, "表を挿入", "table", "table")
            tool(editor, "表の行を追加", "new-row", "row")
        with t.div(classes="tool-set"):
            tool(editor, "リンク", "link", "link")
            edit_button(
                "画像やファイルを添付",
                t,
                title="画像やファイルを添付",
                on_click=lambda _: document.getElementById("files").click(),
                render_label=lambda: face("photo", "画像やファイルを添付", compact=True),
            )
            view_button(
                "原文へ切り替え",
                t,
                title="Markdown原文",
                on_click=lambda _: document.getElementById("rich-mode").click(),
                render_label=lambda: face("code", "原文へ切り替え", compact=True),
            )
        magnification()


def floating_toolbar(editor):
    with t.div(
        id="rich-selection",
        classes="rich-tools",
        aria_label="選択した文字の書式",
        role="group",
        hidden=True,
        on_keydown=editor.selection_toolbar_keydown,
    ):
        tool(editor, "太字", "bold")
        tool(editor, "選択文字に下線を引く", "underline")
        tool(editor, "マーカー", "hiliteColor", "pen")
        tool(editor, "リンクの挿入と編集", "link", "link")
        text_style(editor, True)
        t.small("Alt+F10：文字の書式へ。Esc：本文へ戻る。", classes="sr-only")


def show_selection(span):
    bar = document.getElementById("rich-selection")
    if not bar:
        return
    bar.hidden = not span or span.collapsed
    for action in TEXT_ACTIONS:
        pressed = document.queryCommandState(action)
        if action == "hiliteColor":
            pressed = document.queryCommandValue("hiliteColor") not in ("", "transparent", "rgba(0, 0, 0, 0)")
        for control in document.querySelectorAll(f'[data-command="{action}"]'):
            control.setAttribute("aria-pressed", str(pressed).lower())
    if bar.hidden:
        return
    rect = span.getBoundingClientRect()
    parent = bar.offsetParent.getBoundingClientRect()
    left = min(rect.left + rect.width * 0.35, window.innerWidth - bar.offsetWidth - 10)
    top = rect.top - bar.offsetHeight - 15
    if top < 8 and rect.bottom + bar.offsetHeight + 12 <= window.innerHeight:
        top = rect.bottom + 10
    bar.style.left = f"{max(8, left) - parent.left}px"
    bar.style.top = f"{top - parent.top}px"
