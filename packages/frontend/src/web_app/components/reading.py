"""質問パネルと並べた本文の読み位置と添付を保つ。"""

from js import document, window


def reading_pane():
    paper = document.querySelector(".reader-paper")
    return paper if paper and window.getComputedStyle(paper).overflowY == "auto" else None


def place_reader_files(_event=None):
    files = document.querySelector('.reading-layout [aria-label="文書の添付"]')
    if not files:
        return
    target = document.getElementById("reading-files" if reading_pane() else "reader-side")
    if files.parentElement != target:
        target.appendChild(files)


def align_focus(target):
    if paper := reading_pane():
        window.scrollTo(0, 0)
        frame = paper.getBoundingClientRect()
        rect = target.getBoundingClientRect()
        inset = min(110, max(12, frame.height - rect.height - 18))
        paper.scrollTop += rect.top - frame.top - inset
        return frame.top, frame.bottom
    target.scrollIntoView()
    toolbar = document.querySelector(".view-modes")
    return (toolbar.getBoundingClientRect().bottom if toolbar else 0), window.innerHeight


def headings(panel):
    if panel.id == "reading-preview":
        return panel.querySelectorAll("h3")
    return panel.querySelectorAll("[data-source-section]")


def reading_position(panel):
    items = headings(panel)
    if not items.length:
        return None
    # 折り返された表示切替バーでも、隠れた本文を現在位置と誤認しない。
    paper = reading_pane()
    frame = paper.getBoundingClientRect() if paper else None
    line = (
        frame.top + 24
        if frame
        else max(96, document.querySelector(".view-modes").getBoundingClientRect().height + 16)
    )
    # 短い最終節は、ページ末尾でも上の基準線までスクロールできない。
    last = items.item(items.length - 1)
    top = last.getBoundingClientRect().top
    section = last.closest(".reader-section") or last
    offset = paper.scrollTop if paper else window.scrollY
    bottom = frame.bottom if frame else window.innerHeight
    if offset > 0 and top > line and section.getBoundingClientRect().bottom <= bottom:
        return items.length - 1, top
    current = 0
    for index, heading in enumerate(items):
        if heading.getBoundingClientRect().top > line:
            break
        current = index
    return current, items.item(current).getBoundingClientRect().top


def reader_position():
    preview = document.getElementById("reading-preview")
    active = document.getElementById("reading-source") if preview.hidden else preview
    paper = reading_pane()
    return bool(preview.hidden), reading_position(active), paper.scrollTop if paper else window.scrollY


def restore_position(snapshot):
    is_original, position, scroll = snapshot
    place_reader_files()
    preview = document.getElementById("reading-preview")
    original = document.getElementById("reading-source")
    preview.hidden = is_original
    original.hidden = not is_original
    active = original if is_original else preview
    for key, selected in (("view-preview", not is_original), ("view-source", is_original)):
        document.getElementById(key).setAttribute("aria-pressed", str(selected).lower())
    paper = reading_pane()
    if paper:
        window.scrollTo(0, 0)
        paper.scrollTop = scroll
    if position and scroll:
        index, top = position
        heading = headings(active).item(index)
        if heading:
            if paper:
                paper.scrollTop += heading.getBoundingClientRect().top - top
            else:
                window.scrollBy(0, heading.getBoundingClientRect().top - top)
            return
    if not paper:
        window.scrollTo(0, scroll)
