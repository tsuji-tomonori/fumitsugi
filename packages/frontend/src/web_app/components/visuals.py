"""文継の操作アイコンと装飾。"""

from puepy import t

SVG = "http://www.w3.org/2000/svg"
PATHS = {
    "doc": "M5 2H14L20 8V22H5Z M14 2V8H20 M9 12H16 M9 16H14",
    "folder": "M2 5H9L12 8H22V20H2Z M3 11H21",
    "check": "M4 12L10 18L21 6",
    "search": "M17 10A7 7 0 1 1 3 10A7 7 0 1 1 17 10 M15 15L22 22",
    "down": "M6 9L12 15L18 9",
    "right": "M9 5L16 12L9 19",
    "download": "M12 2V16 M6 10L12 16L18 10 M3 16V21H21V16",
    "upload": "M12 16V2 M6 8L12 2L18 8 M3 16V21H21V16",
    "send": "M4 12L12 4L20 12 M12 4V21",
    "pen": "M4 16L17 3L21 7L8 20L3 21Z M14 6L18 10",
    "spark": "M10 4Q11 13 19 13Q11 14 10 22Q9 14 1 13Q9 12 10 4Z M19 1V8M15.5 4.5H22.5",
    "review": "M6 5H3V22H20V5H17 M8 2H15V7H8Z M7 14L10 17L16 11",
    "clock": "M22 12A10 10 0 1 1 2 12A10 10 0 1 1 22 12 M12 6V12L16 14",
    "bell": "M3 18H21L19 15V10Q19 3 12 3Q5 3 5 10V15Z M10 21H14",
    "eye": "M1 12Q12 -3 23 12Q12 27 1 12Z M15 12A3 3 0 1 1 9 12A3 3 0 1 1 15 12",
    "code": "M7 6L1 12L7 18 M17 6L23 12L17 18M14 3L10 21",
    "close": "M5 5L19 19M19 5L5 19",
    "table": "M2 4H22V20H2Z M2 10H22M10 10V20",
    "list": "M3 5H4M3 12H4M3 19H4M9 5H22M9 12H22M9 19H22",
    "tasks": "M1 6L3 8L7 3 M10 6H22 M1 15L3 17L7 12M10 15H22",
    "link": "M10 14L14 10M9 9L13 5A4.3 4.3 0 1 1 19 11L16 14M15 15L11 19A4.3 4.3 0 1 1 5 13L8 10",
    "undo": "M3 11H15Q21 11 21 17V19 M9 5L3 11L9 17",
    "photo": "M2 4H22V21H2Z M2 18L9 11L13 15L17 12L22 17 M16 8H17",
    "plus": "M12 3V21M3 12H21",
    "star": "M12 2L15 9L22 10L17 15L18 22L12 18L6 22L7 15L2 10L9 9Z",
    "redo": "M21 11H9Q3 11 3 17V19 M15 5L21 11L15 17",
    "theme": "M12 2A10 10 0 1 0 12 22A10 10 0 1 0 12 2V22 M15 5V19M18 8V16",
    "logout": "M10 3H3V21H10M9 12H22M16 6L22 12L16 18",
    "row": "M2 3H22V11H2Z M11 3V11M12 14V22M8 18H16",
    "settings": "M2 6H8M13 6H22M2 18H13M18 18H22M8 3H13V9H8ZM13 15H18V21H13Z",
    "menu": "M3 5H21M3 12H21M3 19H21",
    "history": "M2 5V12H9M2 12A10 10 0 1 1 5 19M12 7V12L16 14",
    "save": "M3 3H16L21 8V21H3Z M7 3V10H16V3 M7 21V15H17V21",
    "left": "M15 5L8 12L15 19",
    "italic": "M10 4H20M15 4L9 20M4 20H14",
    "guide": "M2 4Q7 2 12 5Q17 2 22 4V20Q17 18 12 21Q7 18 2 20ZM12 5V21",
}


def icon(name, size=22):
    with t.svg(
        xmlns=SVG,
        viewBox="0 0 24 24",
        width=size,
        height=size,
        classes="icon",
        aria_hidden="true",
        fill="none",
        stroke="currentColor",
        stroke_width="1.9",
        stroke_linejoin="round",
        stroke_linecap="round",
    ):
        t.path(xmlns=SVG, d=PATHS[name])


def face(name, label, *, compact=False):
    icon(name)
    t.span(label, classes="sr-only" if compact else "action-text")


def avatar(name, size=40):
    tone = sum(map(ord, name)) % 3
    with t.svg(
        xmlns=SVG,
        viewBox="-22 -22 44 44",
        width=size,
        height=size,
        aria_hidden="true",
        classes=f"avatar portrait-{tone}",
    ):
        t.circle(xmlns=SVG, r=22, classes="back")
        t.circle(xmlns=SVG, cy=-3, r=13, classes="hair")
        if tone != 1:
            t.rect(xmlns=SVG, x=-14, y=-4, width=28, height=18, rx=5, classes="hair")
        t.circle(xmlns=SVG, cy=26, r=18, classes="coat")
        t.rect(xmlns=SVG, x=-4, y=4, width=8, height=10, rx=4, classes="neck")
        t.circle(xmlns=SVG, cy=-1, r=10, classes="skin")
        t.path(
            xmlns=SVG,
            classes="hair",
            d=(
                "M-11 -2Q-3 -6 6 -7L11 -1Q11 -15 0 -14Q-11 -14 -11 -2"
                if tone == 1
                else "M-11 1Q-3 -2 0 -9Q4 -2 11 -2Q10 -15 -2 -14Q-12 -13 -11 1"
            ),
        )
        for x in (-4, 4):
            t.circle(xmlns=SVG, cx=x, r=1.1, classes="hair")
        t.path(xmlns=SVG, d="M-2 4Q0 6 2 4", fill="none", classes="smile")


def byline(state, author, project):
    label = next((g["name"] for g in state["groups"] if g["id"] == project), None)
    if label:
        t.span(label, classes="author-space")
    me = state["me"]
    name = me.get("display_name") if me["subject"] == author else None
    avatar(name or author, 28)
    t.span(name or "作成者：" + author, title=author, classes="author-name")


def file_type(name):
    ext = name.lower().rsplit(".", 1)[-1]
    if ext in ("xlsx", "xltx", "xls", "csv"):
        return "excel"
    if ext in ("docx", "dotx", "doc"):
        return "word"
    return "markdown" if ext == "md" else "file"


def file_icon(name):
    t.span(classes="file-icon " + file_type(name), aria_hidden="true")


def file_receipt(trigger, name):
    if not trigger.isConnected:
        return
    if note := trigger.closest("article[data-page]").querySelector(".transfer-receipt"):
        note.querySelector(".file-icon").className = "file-icon " + file_type(name)
        note.querySelector("strong").textContent = name
        notice = note.parentElement
        notice.classList.add("download-started")
        notice.querySelector(".notice-close").title = "閉じる"


def landscape():
    with t.svg(xmlns=SVG, viewBox="0 0 720 180", classes="landscape", aria_hidden="true"):
        with t.defs(xmlns=SVG):
            with t.pattern(xmlns=SVG, id="train-car", width="160", height="35", patternUnits="userSpaceOnUse"):
                for x in range(4, 150, 20):
                    t.rect(xmlns=SVG, x=x, y=7, width=13, height=10, rx=3, fill="#255965")
                t.rect(xmlns=SVG, x=26, y=1, width=3, height=34, rx=1, fill="#7a9597")
                t.rect(xmlns=SVG, x=31, y=4, width=15, height=27, rx=2, fill="#d2e3e2")
        t.circle(xmlns=SVG, cx=554, cy=64, r=39, fill="#ff9c6e")
        for x, y in ((22, 36), (310, 60), (610, 26), (412, 38)):
            t.path(
                xmlns=SVG, d=f"M{x} {y}h69m-35 -7h55", stroke="#ffffffb3", stroke_width=4, stroke_linecap="round"
            )
        for path, fill in (
            (
                "M0 125L80 78L137 100L195 62L281 108L334 83L392 108L466 76L523 101L608 67L655 88L720 55V180H0Z",
                "#86b9be",
            ),
            ("M72 130Q153 95 212 28Q222 24 240 28Q315 91 398 126Z", "#4d8c9e"),
            ("M174 66L212 28Q222 24 240 28L288 66L254 52L260 67L228 46L216 63L215 50L188 69L194 55Z", "#fffaf0"),
            ("M0 85Q67 72 171 114T339 112Q400 77 480 104T631 99L720 68V180H0Z", "#367d80"),
            ("M0 122H720V180H0Z", "#8fcac0"),
            ("M0 96Q89 90 180 159L500 180H0Z M480 180L720 91V180Z", "#205b57"),
        ):
            t.path(xmlns=SVG, d=path, fill=fill)
        for i in range(26):
            t.rect(
                xmlns=SVG, x=(i * 77) % 720, y=125 + (i % 6) * 7, width=26 + (i % 4) * 13, height=2, fill="#c0e3cf"
            )
        for x in range(12, 720, 86):
            t.rect(xmlns=SVG, x=x, y=144, width=9, height=40, fill="#183f47")
        t.rect(xmlns=SVG, y=139, width=720, height=8, fill="#163f47")
        with t.g(xmlns=SVG, transform="translate(0 103)", classes="train"):
            t.path(xmlns=SVG, d="M-680 0H124Q145 0 166 14L204 27Q216 35 196 35H-680Z", fill="#fffef6")
            t.path(xmlns=SVG, d="M133 3Q145 3 166 16L148 16Z", fill="#244a58")
            t.rect(xmlns=SVG, x=-680, y=23, width=862, height=4, rx=2, fill="#e88a43")
            t.rect(xmlns=SVG, x=-680, width=805, height=35, fill="url(#train-car)")
        for i in range(26):
            x = (i * 107) % 720
            if x < 134 or x > 560:
                t.circle(
                    xmlns=SVG,
                    cx=x,
                    cy=151 + (i * 39) % 50,
                    r=14 + (i % 5) * 3,
                    fill="#18464c" if i % 2 else "#28665f",
                )


def link_content(label, glyph):
    if glyph:
        icon(glyph)
    if glyph == "folder":
        t.span(label)
        icon("right", 16)
    elif glyph != "bell":
        t(label)


def file_label(name, item=None):
    file_icon(name)
    with t.span(classes="file-label"):
        t.span("添付 · ", classes="sr-only")
        t.span(name)
        if item:
            size = item["size"]
            value = f"{size / 1024:,.1f}".removesuffix(".0") + " KB" if size >= 1024 else f"{size:,} B"
            t.small(value, aria_hidden="true")
    with t.span(classes="download-icon", aria_hidden="true"):
        icon("download", 23)


def numbered_heading(index, text):
    with t.h3():
        t.span(f"§{index} ", classes="section-number")
        t(text)


def stage_cells(number, stage, publication):
    with t.td():
        if publication:
            avatar(stage["actor"] or stage["label"], 48)
        t.span(str(number))
    t.td(stage["label"])
    t.td(stage["status"])
    t.td(stage["actor"] or "—")
