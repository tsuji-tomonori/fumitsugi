"""表示中のセル範囲で移動、選択、コピーを行う。"""

import csv
from io import StringIO

from components.office_view import node, value
from components.ui import browser


def navigate(grid, i, j, key, jump):
    di, dj = {"ArrowUp": (-1, 0), "ArrowDown": (1, 0), "ArrowLeft": (0, -1), "ArrowRight": (0, 1)}[key]
    filled = bool(grid[i][j]["text"])
    gap = not filled
    steps = 0
    while 0 <= i + di < len(grid) and 0 <= j + dj < len(grid[0]):
        next_filled = bool(grid[i + di][j + dj]["text"])
        if jump and filled and steps and not next_filled:
            break
        i, j = i + di, j + dj
        steps += 1
        if not jump or gap and next_filled:
            break
        if not next_filled:
            gap = True
            filled = False
    return i, j


def rectangle(rows, start, end):
    top, left = min(start[0], end[0]), min(start[1], end[1])
    bottom, right = max(start[0], end[0]), max(start[1], end[1])
    return [row[left : right + 1] for row in rows[top : bottom + 1]]


def point(button):
    return int(button.dataset.row), int(button.dataset.col)


def move(editor, event):
    item = event.target.closest("[data-row][data-col]")
    space = event.key == " " and (event.ctrlKey or event.shiftKey)
    if not item or not (space or event.key in ("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight")):
        return
    event.preventDefault()
    if editor.busy or editor.dirty or editor.composing or event.isComposing:
        return
    i, j = point(item)
    rows = editor.view["rows"]
    if space:
        start, end = ((0, j), (len(rows) - 1, j)) if event.ctrlKey else ((i, 0), (i, len(rows[0]) - 1))
        editor.anchor = None
    else:
        dest = navigate(rows, i, j, event.key, event.ctrlKey)
        editor.anchor = (editor.anchor or (i, j)) if event.shiftKey else None
        start, end = editor.anchor or dest, dest
        item.tabIndex = -1
        button = node("paper").querySelector(f'[data-row="{dest[0]}"][data-col="{dest[1]}"]')
        button.tabIndex = 0
        button.focus()
    block = rectangle(rows, start, end)
    first, last = block[0][0]["target"], block[-1][-1]["target"]
    if first == last:
        editor.select("cell", first)
        return
    editor.select("format", first + ":" + last)
    editor.selection = block
    for row in block:
        for cell in row:
            ref = cell["target"]
            node("paper").querySelector(f'[data-office-target="{ref}"]').setAttribute("aria-pressed", "true")
    editor.status("表示範囲内で選択中　" + value("target") + "　Ctrl＋C でコピー")


def copy(editor, event):
    item = event.target.closest("[data-row][data-col]")
    if not item or editor.dirty or editor.busy:
        return
    event.preventDefault()
    i, j = point(item)
    grid = editor.selection or [[editor.view["rows"][i][j]]]
    out = StringIO()
    writer = csv.writer(out, delimiter="\t", lineterminator="\n")
    table = browser.document.createElement("table")
    for row in grid:
        tr = table.insertRow()
        plain = []
        for cell in row:
            text = cell["text"] if not cell["hidden"] else ""
            if text.lstrip().startswith(("=", "+", "-", "@")) and cell["kind"] != "number":
                text = "'" + text
            td = tr.insertCell()
            td.textContent = text
            style = cell["style"]
            if style.get("b"):
                td.style.fontWeight = "bold"
            if style.get("i"):
                td.style.fontStyle = "italic"
            if "color" in style:
                td.style.color = style["color"]
            if "fill" in style:
                td.style.backgroundColor = style["fill"]
            plain.append(text)
        writer.writerow(plain)
    event.clipboardData.setData("text/plain", out.getvalue().rstrip("\n"))
    event.clipboardData.setData("text/html", browser.XMLSerializer.new().serializeToString(table))
    editor.copied = (editor.generation, editor.view["sheet"], grid[0][0]["target"] + ":" + grid[-1][-1]["target"])
    event.clipboardData.setData("text/x-fumitsugi", editor.token)
    editor.status("表示中の値と書式をコピーしました。貼り付け先を選んで Ctrl＋V で内容を確認できます。")


def paste(editor, event):
    item = event.target.closest("[data-row][data-col]")
    if not item or editor.dirty or editor.busy:
        return
    event.preventDefault()
    clipboard = event.clipboardData
    text = str(clipboard.getData("text/plain"))
    html = str(clipboard.getData("text/html"))
    if len(text) > 32767:
        editor.status("貼り付ける範囲を小さくしてください。")
        return
    editor.select("paste", str(item.dataset.officeTarget))
    node("value").value = text
    if (
        clipboard.getData("text/x-fumitsugi") == editor.token
        and editor.copied
        and editor.copied[0] == editor.generation
    ):
        node("option-sheet").value = editor.copied[1]
        node("option-source").value = editor.copied[2]
        node("option-visible").value = "1"
    elif html and len(html) <= 32767 and "<table" in html.lower():
        editor.rich_clipboard = (value("value"), html)
        node("option-html").value = "1"
    editor.pending(True)
    node("option-mode").focus()
    editor.status("貼り付け方を選び、変更を保存してください。外部の図やリンクは取得しません。")
