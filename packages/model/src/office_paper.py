"""Wordの印刷範囲・段組み・縦横と改ページを組み、PDFと画面に同じ座標を渡す。"""

from packages.model.src import (
    office_japanese as japanese,
)
from packages.model.src import (
    office_pdf as pdf,
)
from packages.model.src import (
    office_sections as sections,
)
from packages.model.src import (
    office_typography as typography,
)
from packages.model.src import (
    office_word as w,
)
from packages.model.src.office_document import paragraph_range
from packages.model.src.office_package import guard, local


def format_number(page, style):
    if style in {"lowerRoman", "upperRoman"} and 1 <= page < 4000:
        text = ""
        for amount, letter in (
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ):
            text += letter * (page // amount)
            page %= amount
        return text if style == "upperRoman" else text.lower()
    if style == "japaneseCounting" and 1 <= page < 10000:
        result = ""
        for value, sign in ((1000, "千"), (100, "百"), (10, "十"), (1, "")):
            digit, page = divmod(page, value)
            if digit:
                result += ("" if digit == 1 and sign else "〇一二三四五六七八九"[digit]) + sign
        return result
    return str(page)


def story_text(doc, p, page, pages, section_pages):
    fields = {"PAGE": page, "NUMPAGES": str(pages), "SECTIONPAGES": str(section_pages)}
    lines = []
    stack: list[list[str]] = []
    for node in p.iterchildren("*"):
        if local(node) == "fldSimple":
            command = w.attr(node, "instr", "").strip().upper().split(" ")[0]
            lines.append(fields.get(command, doc.text(node)))
        elif local(node) == "r":
            for bit in node.iterchildren("*"):
                kind = local(bit)
                if kind == "fldChar":
                    action = w.attr(bit, "fldCharType")
                    if action == "begin":
                        stack.append([])
                    elif action == "end" and stack:
                        code = "".join(stack.pop()).strip().upper().split(" ")[0]
                        lines.append(fields.get(code, ""))
                elif stack and kind == "instrText":
                    stack[-1].append(bit.text or "")
            if not stack and node.find("{*}fldChar") is None:
                lines.append(doc.text(node))
    return "".join(lines).replace("\t", "　").replace("\n", " ")


def finalize(doc, plans):
    ranges: dict[int, list[int]] = {}
    for i, plan in enumerate(plans):
        if not plan.get("blank"):
            ranges.setdefault(plan["section"], []).append(i)
    even = sections.switch(doc, "evenAndOddHeaders")
    for index, pages in ranges.items():
        sect = doc.sections[index - 1]
        if sect is None:
            continue
        title = w.on(sect.find("{*}titlePg"))
        stories = {}
        for i in pages:
            plan = plans[i]
            pos = "first" if title and i == pages[0] else "even" if even and plan["number"] % 2 == 0 else "default"
            num = format_number(plan["number"], sections.option(sect, "pgNumType", "fmt", "decimal"))
            for kind in ("header", "footer"):
                if (kind, pos) not in stories:
                    stories[kind, pos] = sections.linked(doc, index, kind, pos)
                path = stories[kind, pos]
                if not path:
                    continue
                tree = doc.pkg.trees[path]
                size = sections.measure(sect)
                y = size["header"] + 13 if kind == "header" else plan["height"] - size["footer"] - 4
                for paragraph in tree.findall("{*}p"):
                    text = story_text(doc, paragraph, num, len(plans), len(pages))
                    align = doc.val(paragraph, "{*}pPr/{*}jc")
                    start, stop = plan["left"], plan["width"] - plan["right"]
                    x = (start + stop) / 2 if align == "center" else stop if align == "right" else start
                    if text:
                        pdf.line(plan, x, y, 10.5, text, align=align, limit=stop - start)
                        y += 12
                    for mark in paragraph.iter("{*}textpath"):
                        if stamp := mark.get("string"):
                            plan["watermark"] = stamp[:80]
                            point = min(90, 264 / max(1, len(plan["watermark"])))
                            plan["stamp"] = [
                                (plan["width"] + plan["left"] - plan["right"]) / 2 + point * 0.06,
                                (plan["height"] + size["top"] - size["bottom"]) / 2 - point * 0.04,
                                point,
                            ]


def line_height(props, glyphs, minimum, vertical):
    maxpoint = max((c["size"] for c in glyphs), default=10.5)
    extra = max(
        (c["size"] * 0.6 for c in glyphs if "ruby" in c or c["style"].get("em") not in (None, "none")), default=0
    )
    height = maxpoint * (1.7 if vertical else 1.65) + extra
    line = props.get("line")
    if line:
        if props.get("lineRule") == "exact":
            return max(1, int(line) / 20)
        height = max(height, int(line) / 20) if props.get("lineRule") == "atLeast" else height * int(line) / 240
    return max(height, minimum)


def baseline(plan, x, top, size, text, style, *, limit=None):
    if not text:
        return
    text = text.replace("\t", "　")
    n = len(plan["lines"])
    pdf.line(plan, x, top + size, size, text, limit=limit)
    if style.get("b") or style.get("i") or style.get("color") or style.get("u"):
        fmt = {k: style[k] for k in ("b", "i", "color", "u") if k in style}
        plan["appearance"][str(n)] = fmt


def render_items(page, glyphs, x, y, vertical, height):
    if glyphs and "picture" in glyphs[0]:
        width = glyphs[0]["advance"]
        page["images"].append([x - width if vertical else x, y, width, height, glyphs[0]["picture"]])
        return
    previous = None
    run = ""
    start = x
    end = x
    for piece in glyphs:
        style, text, size, advance = piece["style"], piece["text"], piece["size"], piece["advance"]
        ruby = piece.get("ruby")
        mark = style.get("em") not in {None, "none"}
        if not vertical and not ruby and not mark and not style.get("combine") and not page.get("grid"):
            if style != previous:
                if previous is not None:
                    baseline(
                        page, start, y + 2.8, float(previous.get("size", 10.5)), run, previous, limit=end - start
                    )
                previous, run, start = style, "", end
            run += text
            end += advance
            continue
        if previous is not None:
            baseline(page, start, y + 2.8, float(previous.get("size", 10.5)), run, previous, limit=end - start)
            previous, run = None, ""
        px = x - height + 2.2 if vertical else end
        py = y if vertical else y + (height - size if mark or ruby else 3.2)
        if style.get("combine"):
            letters = w.characters(text)
            mid = (len(letters) + 1) // 2
            for j, half in enumerate((letters[:mid], letters[mid:])):
                baseline(page, px, py + j * size / 2, max(5, size / 2), "".join(half), style, limit=size)
        elif vertical and not style.get("vertical"):
            for j, letter in enumerate(w.characters(text)):
                baseline(page, px, py + j * size, size, letter, style)
        else:
            baseline(page, px, py, size, text, style, limit=advance)
        if ruby:
            small = max(5, size / 2)
            if vertical:
                for j, letter in enumerate(w.characters(ruby)):
                    baseline(page, px + size + 0.5, py + j * small, small, letter, {})
            else:
                baseline(page, px, py - small - 0.5, small, ruby, {}, limit=advance)
        if mark:
            baseline(
                page,
                px + size + 0.5 if vertical else px,
                py if vertical else py - 5,
                5,
                "○" if style.get("em") == "circle" else "・",
                {},
            )
        if vertical:
            y += advance
        else:
            end += advance
    if previous is not None:
        baseline(page, start, y + 2.8, float(previous.get("size", 10.5)), run, previous, limit=end - start)


class Flow:
    def __init__(self, doc):
        self.doc = doc
        self.plans = []
        self.page = {}
        self.section = 0
        self.number = 0
        self.fonts = set()
        self.warnings = set()
        self.after = 0.0
        self.used = 0.0
        self.size: dict[str, float] = {}
        self.line_count = 0
        self.step = 0.0
        self.column = 0
        self.next = ""
        self.seen = set()
        self.mirror = sections.switch(doc, "mirrorMargins")
        self.illustrations: dict[int, list] = {}
        self.following = None
        self.defaults = {}

    def draw_pictures(self, page, i, x, y):
        for mode, fixed, dx, dy, width, height, picture in self.illustrations.get(i, []):
            if mode != "inline":
                page["images"].append([dx + (0 if fixed else x), dy + (0 if fixed else y), width, height, picture])

    def inlines(self, i, space):
        for mode, _, _, _, width, height, picture in self.illustrations.get(i, []):
            if mode != "inline":
                continue
            if min(width, height) <= 0:
                raise ValueError("図の寸法を確認してください。")
            k = min(1, space / width, self.depth / height)
            if k < 1:
                self.warnings.add("行内画像を印刷範囲の幅・高さに合わせました。")
            yield [{"picture": picture, "advance": k * width}], k * height

    def paper(self, blank=False):
        if len(self.plans) >= pdf.MAX_PAGES:
            raise ValueError("印刷ページ数が上限を超えました。")
        size = self.size
        page = pdf.page(size["width"], size["height"])
        left, right = size["left"] + size["gutter"], size["right"]
        if self.mirror and len(self.plans) % 2:
            left, right = right, left
        page.update(
            section=self.section,
            blank=blank,
            left=left,
            right=right,
            number=self.number,
            anchors=[],
            appearance={},
            grid=bool(self.step),
        )
        self.plans.append(page)
        if blank:
            return
        self.page = page
        self.used = 0
        self.after = 0
        self.line_count = 0
        self.column = 0
        border = self.get("pgBorders")
        if border is not None:
            for pad in [20, 21.5] if w.attr(border.find("{*}top")) == "double" else [20]:
                page["boxes"].append([pad, pad, page["width"] - pad * 2, page["height"] - pad * 2])

    def get(self, tag):
        return self.sect.find("{*}" + tag) if self.sect is not None else None

    def enter(self, index):
        self.section = index
        self.sect = self.doc.sections[index - 1]
        self.vertical = index in self.doc.vertical
        section_start = sections.next_page(len(self.plans), self.sect, self.doc.parity)
        first = len(self.plans) == 0
        previous = self.size if not first else None
        continuous = not first and section_start == len(self.plans)
        self.size = sections.measure(self.sect)
        if continuous and previous and any(previous[k] != self.size[k] for k in ("width", "height")):
            continuous = False
        if not first and not continuous and section_start > len(self.plans) + 1:
            self.paper(blank=True)
        self.number = int(w.attr(self.get("pgNumType"), "start", self.number + int(not continuous)))
        if not continuous:
            self.next = ""
            self.paper()
        size = self.size
        width = size["width"] - size["left"] - size["right"] - size["gutter"]
        height = size["height"] - size["top"] - size["bottom"]
        if self.vertical:
            width, height = height, width
        columns = self.get("cols")
        self.cols = int(w.attr(columns, "num", 1))
        self.gap = int(w.attr(columns, "space", 0)) / 20
        if not 1 <= self.cols <= 45 or self.gap < 0:
            raise ValueError("段数・段間を確認してください。")
        self.area = (width - (self.cols - 1) * self.gap) / self.cols
        self.depth = height
        if min(self.area, self.depth) < 24 or min(size.values()) < 0:
            raise ValueError("余白・段幅と用紙を確認してください。")
        self.pitch = int(w.attr(self.get("docGrid"), "linePitch", 0)) / 20
        self.step = 0.0
        if w.attr(self.get("docGrid"), "type") in {"linesAndChars", "snapToChars"}:
            self.step = 10.5 + int(w.attr(self.get("docGrid"), "charSpace", 0)) / 4096
        self.page["grid"] = bool(self.step)
        self.count_by = int(w.attr(self.get("lnNumType"), "countBy", 0))

    def advance(self, kind):
        if kind == "column" and self.column + 1 < self.cols:
            self.column += 1
            self.used = 0
            self.after = 0
        else:
            self.number += 1
            self.paper()
        self.next = ""

    def prepare(self, i):
        doc = self.doc
        p = doc.paragraph(i)
        if self.following and self.following[0] == i:
            _, prepared = self.following
            self.following = None
            return prepared
        parts = []
        if (
            i not in doc.blocks
            and len(p) == 1
            and p[0].tag == doc.ns_run
            and len(p[0]) == 1
            and local(p[0][0]) == "t"
        ):
            if not self.defaults:
                self.defaults["p"] = typography.describe(w.effective(doc, p))
                self.defaults["r"] = japanese.run_style(doc, p, p[0])
            props = self.defaults["p"]
            parts = [{"text": doc.lines[i], "style": self.defaults["r"]}]
        else:
            props = typography.describe(w.effective(doc, p))
            if set(doc.blocks.get(i, ())) <= {"ruby", "tab", "br", "cr", "sectPr", "block", "bookmarkStart"}:
                parts = list(japanese.segments(doc, p))
        if not parts or "".join(r["text"] for r in parts) != doc.lines[i]:
            parts = [{"text": doc.lines[i], "style": {"size": 10.5}}]
        if i in doc.numbers and doc.numbers[i]["label"]:
            parts.insert(0, {"text": doc.numbers[i]["label"] + " ", "style": parts[0]["style"]})
        for part in parts:
            for name in ("eastAsia", "ascii"):
                if face := part["style"].get(name):
                    self.fonts.add(face)
        left = int(props.get("left", 0)) / 20
        right = int(props.get("right", 0)) / 20
        first = (int(props.get("firstLine", 0)) - int(props.get("hanging", 0))) / 20
        limit = self.area - left - right - max(first, 0)
        if limit < 8:
            raise ValueError("インデントの値を下げてください。")
        wrapped = list(japanese.wrap(parts, props, limit, step=self.step, vertical=self.vertical))
        rows: list[tuple] = []
        for glyphs, kind in wrapped or [([], "end")]:
            if not glyphs and kind == "end" and rows and rows[-1][1] in {"column", "page"}:
                continue
            h = line_height(props, glyphs, self.pitch, self.vertical)
            if h > self.depth:
                raise ValueError("行送りが用紙の範囲を超えています。")
            rows.append((glyphs, kind, h))
        images = list(self.inlines(i, limit))
        if images and not doc.lines[i]:
            rows = []
        rows.extend((run, "end", height) for run, height in images)
        return props, rows, left, right, first

    def write(self, i, indices):
        doc = self.doc
        if doc.section_index[i] != self.section:
            self.enter(doc.section_index[i])
        props, lines, left, right, first = self.prepare(i)
        if self.next:
            self.advance(self.next)
        if props.get("pageBreakBefore") and self.used:
            self.advance("page")
        space = max(self.after, int(props.get("before", 0)) / 20)
        required = sum(r[2] for r in lines) if props.get("keepLines") or props.get("keepNext") else lines[0][2]
        if props.get("keepNext") and i + 1 in indices and doc.section_index[i + 1] == self.section:
            prepared = self.prepare(i + 1)
            self.following = i + 1, prepared
            following, rows, *_ = prepared
            if not following.get("pageBreakBefore"):
                head = len(rows) if following.get("keepLines") else 2 if following.get("widowControl", True) else 1
                required += sum(row[2] for row in rows[:head])
                required += max(int(props.get("after", 0)), int(following.get("before", 0))) / 20
        if self.used and self.used + space + required > self.depth and required <= self.depth:
            self.advance("column")
        if self.used:
            self.used += space
        self.after = int(props.get("after", 0)) / 20
        for j, (glyphs, kind, height) in enumerate(lines):
            if self.next:
                self.advance(self.next)
            room = self.depth - self.used
            widow = (
                props.get("widowControl", True)
                and len(lines) > 1
                and j in {0, len(lines) - 2}
                and j + 1 < len(lines)
                and room < height + lines[j + 1][2]
            )
            if self.used and (room < height or widow):
                self.advance("column")
            offset = self.column * (self.area + self.gap) + left + (0 if j else first)
            if props.get("jc") in {"center", "right"}:
                offset += max(0, self.area - left - right - sum(c["advance"] for c in glyphs)) / (
                    2 if props["jc"] == "center" else 1
                )
            if self.vertical:
                x = self.size["width"] - self.page["right"] - self.used
                y = self.size["top"] + offset
            else:
                x = self.page["left"] + offset
                y = self.size["top"] + self.used
            if not j:
                self.page["anchors"].append([i, round(x - height if self.vertical else x, 2), round(y, 2)])
                self.draw_pictures(self.page, i, x, y)
            self.line_count += 1
            if self.count_by and not self.vertical and not self.line_count % self.count_by:
                pdf.line(self.page, x - 9, y + 10, 9, str(self.line_count), align="right")
            render_items(self.page, glyphs, x, y, self.vertical, height)
            self.used += height
            if kind in {"page", "column"}:
                self.next = kind
        guard(doc.pkg.start)

    def preview(self, indices):
        from packages.model.src import office_media, office_table_paper

        office_media.print_images(self, indices)
        grid = office_table_paper.tables(self, indices)
        through = 0
        for i in indices:
            if i <= through:
                continue
            if i in grid:
                through = grid[i][2]
                office_table_paper.print_table(self, i, grid[i])
                continue
            self.write(i, indices)
        finalize(self.doc, self.plans)
        if self.fonts:
            self.warnings.add(
                "指定書体 "
                + "・".join(sorted(self.fonts)[:12])
                + " はPDFでは平成角ゴシックで代替します。改行・字幅が変わる場合があります。"
            )
        return pdf.describe(self.plans, sorted(self.warnings))


def preview(doc, region):
    indices = paragraph_range("1:" if region == "-" else region, len(doc.lines))
    return Flow(doc).preview(indices)
