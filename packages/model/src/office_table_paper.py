"""セル・罫線・段落の座標を用紙へ移し、結合行と見出しを考慮してページを送る。"""

import re

from packages.model.src import office_japanese as ja
from packages.model.src import office_word as w
from packages.model.src import office_word_table as tb
from packages.model.src.office_package import guard, local


def tables(flow, indices):
    doc = flow.doc
    result: dict[int, tuple] = {}
    if not doc.tables:
        return result
    positions = {p: i for i, p in enumerate(doc.paragraphs, 1)}
    for n, tbl in enumerate(doc.tables, 1):
        if tbl.getparent() != doc.body:
            continue
        contained = [positions[p] for p in tbl.iter("{*}p") if p in positions]
        included = [i for i in contained if i in indices]
        if not included:
            continue
        if included != contained:
            flow.warnings.add(f"Word表{n}の一部が指定され、選択した段落の文字だけを印刷します。")
            continue
        result[included[0]] = (n, tbl, included[-1], positions)
    return result


def metric(tc, key, side, default=0):
    tag = tc.find("{*}tcPr/{*}" + key + "/{*}" + side)
    return max(0, int(w.attr(tag, "w", default)) / 20)


def cell_frame(grid, tc):
    result = []
    edges = ("top", "left", "bottom", "right")
    for edge in edges:
        style = tc.find("{*}tcPr/{*}tcBorders/{*}" + edge)
        if style is None:
            style = grid.node.find("{*}tblPr/{*}tblBorders/{*}" + edge)
        line = w.attr(style)
        if not line or line in {"none", "nil"}:
            continue
        color = w.attr(style, "color", "")
        result.append(
            [
                edge,
                line,
                min(12, int(w.attr(style, "sz", 4)) / 8),
                color if re.fullmatch("[A-Fa-f0-9]{6}", str(color)) else "647080",
            ]
        )
    fill = str(w.attr(tc.find("{*}tcPr/{*}shd"), "fill", ""))
    return result, fill if re.fullmatch("[A-Fa-f0-9]{6}", fill) else ""


def line_data(flow, p, index, width):
    from packages.model.src import office_typography

    doc = flow.doc
    props = office_typography.describe(w.effective(doc, p))
    runs = list(ja.segments(doc, p))
    if not runs or "".join(r["text"] for r in runs) != doc.lines[index]:
        runs = [dict(text=doc.lines[index], style={"size": 10.5})]
    lines = list(ja.wrap(runs, props, width))
    images = list(flow.inlines(index, width))
    if images and not doc.lines[index]:
        for run, h in images:
            yield 0, h, run
        return
    for glyphs, _ in lines or [([], "")]:
        length = sum(g["advance"] for g in glyphs)
        height = 1.65 * max((g["size"] for g in glyphs), default=10.5)
        align = props.get("jc")
        x = (
            max(0, width - length)
            if align == "right"
            else max(0, width - length) / 2
            if align == "center"
            else 0.0
        )
        yield x, height, glyphs
    for run, h in images:
        yield 0, h, run


class Layout:
    height: float

    def __init__(self, flow, tbl, positions, width, level=0):
        if level > 4:
            raise ValueError("入れ子の表が深すぎます。")
        self.flow = flow
        self.positions = positions
        grid = self.grid = tb.Grid(flow.doc, tbl)
        total = sum(grid.widths) / 20
        if not total or min(grid.widths) < 1:
            raise ValueError("印刷する表の列幅を指定してください。")
        self.width = min(width, total)
        if total > width + 1:
            flow.warnings.add("用紙に収まるように表の幅を調整しました。")
        if tbl.find("{*}tblPr/{*}tblpPr") is not None:
            flow.warnings.add("回り込みの表を本文の位置に配置します。")
        self.x = [0.0]
        for val in grid.widths:
            self.x.append(self.x[-1] + self.width * val / sum(grid.widths))
        self.heights = []
        self.header = 0
        self.unbroken = []
        self.groups = []
        self.items = []
        self.fixed = []
        for i, row in enumerate(grid.rows):
            if i == self.header and w.on(row.find("{*}trPr/{*}tblHeader")):
                self.header += 1
            height = row.find("{*}trPr/{*}trHeight")
            self.heights.append(int(w.attr(height, "val", 0)) / 20)
            self.fixed.append(w.attr(height, "hRule") == "exact")
            self.unbroken.append(w.on(row.find("{*}trPr/{*}cantSplit")))
            self.groups.append(i)
        for tc, (r, c, b, d) in grid.rect.items():
            self.groups[r] = max(b, self.groups[r])
            left, right, top, bottom = (
                metric(tc, "tcMar", edge, 108 if edge in ("left", "right") else 0)
                for edge in ("left", "right", "top", "bottom")
            )
            span = self.x[d + 1] - self.x[c]
            available = span - left - right
            if available < 5:
                raise ValueError("表の列幅を広げるか余白を小さくしてください。")
            items = []
            y = top
            for part in tc.iterchildren("*"):
                if local(part) == "tbl":
                    child = Layout(flow, part, positions, available, level + 1)
                    items.append((0.0, y, child.height, 0, child))
                    y += child.height
                elif local(part) == "p":
                    index = positions[part]
                    if (
                        not flow.doc.lines[index]
                        and part.getprevious() is not None
                        and local(part.getprevious()) == "tbl"
                    ):
                        continue
                    for start, h, glyphs in line_data(flow, part, index, available):
                        items.append((start, y, h, index, glyphs))
                        y += h
            if tb.val(tc, "textDirection") not in {None, "lrTb"}:
                flow.warnings.add("表内の縦書きは横書きで印刷します。")
            if self.fixed[b]:
                self.heights[b] = max(
                    self.heights[b], int(w.attr(grid.rows[b].find("{*}trPr/{*}trHeight"), "val", 0)) / 20 + bottom
                )
            required = y + bottom
            if required > sum(self.heights[r : b + 1]):
                if all(self.fixed[r : b + 1]):
                    flow.warnings.add("固定した行の文字が切れないよう行高を広げました。")
                self.heights[b] += required - sum(self.heights[r : b + 1])
            self.items.append((tc, r, b, self.x[c], span, left, required, items))
            guard(flow.doc.pkg.start)
        self.y = [0.0]
        for h in self.heights:
            self.y.append(self.y[-1] + max(h, 1))
        self.height = self.y[-1]
        self.blocks = []
        for tc, r, b, x, span, pad, required, items in self.items:
            height = self.y[b + 1] - self.y[r]
            valign = tb.val(tc, "vAlign")
            shift = (height - required) * (0.5 if valign == "center" else 1 if valign == "bottom" else 0)
            self.blocks.append(
                (
                    r,
                    b,
                    x,
                    self.y[r],
                    span,
                    height,
                    cell_frame(grid, tc),
                    [
                        (x + pad + dx, self.y[r] + shift + dy, h, index, content)
                        for dx, dy, h, index, content in items
                    ],
                )
            )

    def draw(self, page, left, top, start, stop, *, repeat=False):
        from packages.model.src.office_paper import render_items

        for _, _, x, y, width, height, (edges, fill), items in self.blocks:
            if y >= stop or y + height <= start:
                continue
            frame = [
                left + x,
                top + max(y, start) - start,
                width,
                min(stop, y + height) - max(start, y),
                edges,
                fill,
            ]
            page.setdefault("cells", []).append(frame)
            for dx, dy, h, index, content in items:
                if not start <= dy < stop:
                    continue
                if not index:
                    content.draw(page, left + dx, top + dy - start, 0.0, content.height, repeat=repeat)
                    continue
                if not repeat and index not in self.flow.seen:
                    page["anchors"].append([index, round(left + dx, 2), round(top + dy - start, 2)])
                    self.flow.seen.add(index)
                    self.flow.draw_pictures(page, index, left + dx, top + dy - start)
                render_items(page, content, left + dx, top + dy - start, False, h)

    def limit(self, start, end):
        for *_, items in self.blocks:
            for _, y, height, _, _ in items:
                if start <= y < end < y + height:
                    end = y
        return end


def print_table(flow, index, details):
    doc = flow.doc
    n, tbl, _, positions = details
    if doc.section_index[index] != flow.section:
        flow.enter(doc.section_index[index])
    if flow.vertical:
        raise ValueError("縦書きの節にある表はWordで印刷してください。")
    if flow.next:
        flow.advance(flow.next)
    layout = Layout(flow, tbl, positions, flow.area)
    header = layout.y[layout.header]
    if header >= flow.depth:
        raise ValueError("繰り返す見出しが1ページに収まりません。")

    def draw(a, b, row, repeat=False):
        left = flow.page["left"] + flow.column * (flow.area + flow.gap)
        top = flow.size["top"] + flow.used
        layout.draw(flow.page, left, top, a, b, repeat=repeat)
        flow.page.setdefault("tableRows", []).append([n, row + 1, repeat, round(top, 2)])
        flow.used += b - a

    def advance(row):
        flow.advance("column")
        if header and row >= layout.header:
            draw(0.0, header, 0, True)

    r = 0
    while r < len(layout.heights):
        last = layout.header - 1 if not r and layout.header else r
        i = r
        while i <= last:
            last = max(last, layout.groups[i])
            i += 1
        split = r == last and not layout.unbroken[r] and r >= layout.header
        start, stop = layout.y[r], layout.y[last + 1]
        if flow.used and stop - start > flow.depth - flow.used and (not split or flow.depth - flow.used < 20):
            advance(r)
        if not split and stop - start > flow.depth - flow.used + 0.01:
            raise ValueError("結合行または改ページを禁止した行が用紙に収まりません。")
        while start < stop:
            end = min(stop, start + flow.depth - flow.used)
            if end < stop:
                end = layout.limit(start, end)
            if end <= start:
                raise ValueError("セル内の段落を用紙に収められません。")
            draw(start, end, r)
            start = end
            if end < stop:
                advance(r)
        r = last + 1
        guard(doc.pkg.start)
    flow.after = 0
