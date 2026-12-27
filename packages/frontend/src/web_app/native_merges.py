"""結合範囲を安定した行列IDで管理し、値・境界を破壊しない。"""

import copy
from urllib.parse import quote

if __package__:
    from .native_borders import Borders, border_value, css, owners
    from .native_formula import engine, protected
else:
    from native_borders import Borders, border_value, css, owners
    from native_formula import engine, protected


def rect_bounds(sheet, record):
    rows = {item["id"]: i for i, item in enumerate(sheet["rows"])}
    cols = {item["id"]: i for i, item in enumerate(sheet["columns"])}
    return (
        rows[record["first_row"]],
        rows[record["last_row"]],
        cols[record["first_column"]],
        cols[record["last_column"]],
    )


def range_label(rect):
    r1, r2, c1, c2 = rect
    return engine.address(r1, c1) + ":" + engine.address(r2, c2)


def overlaps(a, b):
    return a[0] <= b[1] and b[0] <= a[1] and a[2] <= b[3] and b[2] <= a[3]


def contains(outer, inner):
    return outer[0] <= inner[0] <= inner[1] <= outer[1] and outer[2] <= inner[2] <= inner[3] <= outer[3]


def coordinates(rect):
    r1, r2, c1, c2 = rect
    return ((r, c) for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))


def record_for(sheet, rect):
    r1, r2, c1, c2 = rect
    return {
        key: sheet[axis][i]["id"]
        for key, axis, i in (
            ("first_row", "rows", r1),
            ("last_row", "rows", r2),
            ("first_column", "columns", c1),
            ("last_column", "columns", c2),
        )
    }


class Merges:
    def __init__(self, sheet):
        self.sheet = sheet
        rows = {item["id"]: i for i, item in enumerate(sheet["rows"])}
        cols = {item["id"]: i for i, item in enumerate(sheet["columns"])}
        self.rects = [
            (rows[m["first_row"]], rows[m["last_row"]], cols[m["first_column"]], cols[m["last_column"]])
            for m in sheet.get("merges", [])
        ]
        self._borders = None

    @property
    def borders(self):
        if self._borders is None:
            self._borders = Borders(self.sheet)
        return self._borders

    def rect(self, row, col):
        return next(
            (rect for rect in self.rects if rect[0] <= row <= rect[1] and rect[2] <= col <= rect[3]),
            (row, row, col, col),
        )

    def anchor(self, row, col):
        r1, _, c1, _ = self.rect(row, col)
        return r1, c1

    def layout(self, row, col, rows, cols):
        rect = self.rect(row, col)
        if rect == (row, row, col, col):
            return (rect, [row], [col]) if row in rows and col in cols else None
        rr = [r for r in rows if rect[0] <= r <= rect[1]]
        cc = [c for c in cols if rect[2] <= c <= rect[3]]
        if not rr or not cc or (row, col) != (rr[0], cc[0]):
            return None
        return rect, rr, cc

    def pages(self, rows, cols, selected):
        """非表示行を飛ばし、結合範囲を分割せずに選択行を含むページを返す。"""
        if len(rows) * len(cols) <= 1200:
            return rows, {}
        limit = max(1, 600 // len(cols))
        starts = [0]
        for i, row in enumerate(rows):
            if i - starts[-1] >= limit and not any(a < row <= b for a, b, _, _ in self.rects):
                starts.append(i)
        page = max(i for i, start in enumerate(starts) if i == 0 or rows[start] <= selected)
        visible = rows[starts[page] : starts[page + 1] if page + 1 < len(starts) else None]
        return visible, {
            "先頭へ": rows[0],
            "前のページ": rows[starts[max(0, page - 1)]],
            "次のページ": rows[starts[min(page + 1, len(starts) - 1)]],
            "末尾へ": rows[starts[-1]],
        }

    def cells_once(self, rect):
        # 将来の集計・参照機能は表示位置ではなくこの一意な位置を使う。
        return list(dict.fromkeys(self.anchor(r, c) for r, c in coordinates(rect)))

    def edge_visible(self, edge):
        candidates = owners(self.sheet, *edge)
        if len(candidates) == 1:
            return self.rect(*edge[:2]) == (edge[0], edge[0], edge[1], edge[1]) or edge[2] not in (
                "diagonal_up",
                "diagonal_down",
            )
        return self.rect(*candidates[0][:2]) != self.rect(*candidates[1][:2])

    def format(self, rect, rr, cc, rows, cols, display_rows=None, display_cols=None):
        # 単一セルは通常の辺描画を使う。結合中の内部辺は保存したまま描かない。
        if rect[0] == rect[1] and rect[2] == rect[3]:
            return css(self.borders.displayed(rect[0], rect[2], rows, cols))
        segments = []

        def breaks(items, indexes, default):
            sizes = [items[i].get("size") or default for i in indexes]
            total = sum(sizes)
            return [sum(sizes[:i]) * 100 / total for i in range(len(sizes) + 1)]

        x = breaks(display_cols or self.sheet["columns"], cc, 130)
        y = breaks(display_rows or self.sheet["rows"], rr, 36)
        for i, c in enumerate(cc):
            if rr[0] == rect[0] and (line := self.borders.displayed(rr[0], c, rows, cols).get("top")):
                segments.append((x[i], 0, x[i + 1], 0, line))
            if rr[-1] == rect[1] and (line := self.borders.displayed(rr[-1], c, rows, cols).get("bottom")):
                segments.append((x[i], 100, x[i + 1], 100, line))
        for i, r in enumerate(rr):
            if cc[0] == rect[2] and (line := self.borders.displayed(r, cc[0], rows, cols).get("left")):
                segments.append((0, y[i], 0, y[i + 1], line))
            if cc[-1] == rect[3] and (line := self.borders.displayed(r, cc[-1], rows, cols).get("right")):
                segments.append((100, y[i], 100, y[i + 1], line))
        return perimeter_css(segments)


def perimeter_css(segments):
    paths = []
    for i, (x1, y1, x2, y2, raw) in enumerate(segments):
        value = border_value(**raw)
        width = value["width"]
        line = value["line"]
        color = value["color"]
        # 境界の外へ半分はみ出すSVG線を避けるため、線幅を2倍にし内側半分を描く。
        # 他のセルの同一辺は canonical owner が一方だけに描画する。
        dash = (
            f' stroke-dasharray="{width} {width * 2}" stroke-linecap="round"'
            if line == "dotted"
            else f' stroke-dasharray="{width * 4} {width * 3}"'
            if line == "dashed"
            else ""
        )

        def path(stroke, weight):
            return f'<path d="M {x1} {y1} L {x2} {y2}" fill="none" stroke="{stroke}" stroke-width="{weight}" vector-effect="non-scaling-stroke"{dash}/>'

        if line == "double":
            # 境界線に沿った中央区間をマスクして内側に2本分を描く。
            mask = f"merged-edge-{i}"
            paths.append(
                f'<defs><mask id="{mask}"><rect width="100" height="100" fill="white"/>{path("black", width * 4 / 3)}</mask></defs><g mask="url(#{mask})">{path(color, width * 2)}</g>'
            )
            # 外側半分がクリップされるため内側の細線も別パスとして残す。
            paths.append(path(color, width * 2 / 3))
        else:
            paths.append(path(color, width * 2))
    if not paths:
        return ""
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" preserveAspectRatio="none">'
        + "".join(paths)
        + "</svg>"
    )
    return (
        'background-image:url("data:image/svg+xml,'
        + quote(svg, safe="")
        + '");background-size:100% 100%;background-repeat:no-repeat'
    )


def rectangles(bounds, mode):
    r1, r2, c1, c2 = bounds
    if mode == "rectangle":
        values = [bounds]
    elif mode == "rows":
        values = [(r, r, c1, c2) for r in range(r1, r2 + 1)]
    elif mode == "columns":
        values = [(r1, r2, c, c) for c in range(c1, c2 + 1)]
    else:
        raise ValueError("結合方法を確認してください。")
    result = [rect for rect in values if rect[0] != rect[1] or rect[2] != rect[3]]
    if not result:
        raise ValueError("結合するセルを2つ以上選択してください。")
    return result


def merge_plan(sheet, bounds, mode):
    view = Merges(sheet)
    if protected(sheet):
        raise ValueError("数式・集計・グラフの参照を保護するため結合できません。")
    rects = rectangles(bounds, mode)
    for rect in rects:
        for old in view.rects:
            if overlaps(rect, old):
                raise ValueError(
                    f"{range_label(rect)} は既存の結合範囲 {range_label(old)} と重複しています。先に結合を解除してください。"
                )
        for axis, a, b in (("rows", rect[0], rect[1]), ("columns", rect[2], rect[3])):
            items = sheet[axis][a : b + 1]
            if any(item.get("hidden") for item in items) or len({bool(item.get("frozen")) for item in items}) > 1:
                raise ValueError("非表示または固定の境界をまたぐ結合は先に解除してください。")
    if len(view.rects) + len(rects) > 100:
        raise ValueError("結合範囲の上限です。")
    discarded = []
    for rect in rects:
        for r, c in coordinates(rect):
            item = view.borders.cell(r, c)
            if (r, c) != (rect[0], rect[2]):
                if formula := item.get("formula"):
                    discarded.append((r, c, {"kind": "formula", "value": formula}))
                elif item.get("input", {}).get("kind", "blank") != "blank":
                    discarded.append((r, c, copy.deepcopy(item["input"])))
    return rects, discarded


def merge(sheet, bounds, mode, center, confirmed):
    rects, discarded = merge_plan(sheet, bounds, mode)
    if discarded and not confirmed:
        raise ValueError("左上以外にも入力があります。内容を確認してください。")
    result = copy.deepcopy(sheet)
    view = Borders(result)
    for rect in rects:
        result.setdefault("merges", []).append(record_for(result, rect))
        if center:
            r, c = rect[0], rect[2]
            key = view.key(r, c)
            if key not in view.cells:
                if len(result["cells"]) >= 5000:
                    raise ValueError("保存できるセルの上限です。")
                cell = {"row": key[0], "column": key[1], "input": {"kind": "blank", "value": None}}
                result["cells"].append(cell)
                view.cells[key] = cell
            cell = view.cells[key]
            if cell.get("style") is None:
                cell["style"] = {}
            cell["style"]["alignment"] = "center"
        for r, c in coordinates(rect):
            if (r, c) != (rect[0], rect[2]) and (cell := view.cell(r, c)):
                cell["input"] = {"kind": "blank", "value": None}
                cell.pop("formula", None)
                cell.pop("result", None)
    return result


def unmerge(sheet, bounds):
    view = Merges(sheet)
    matches = [rect for rect in view.rects if overlaps(rect, bounds)]
    if not matches:
        raise ValueError("解除する結合範囲を選択してください。")
    if any(not contains(bounds, rect) for rect in matches):
        raise ValueError("結合範囲の一部だけを解除できません。")
    if protected(sheet):
        raise ValueError("数式・集計・グラフの参照を保護するため解除できません。")
    for rect in matches:
        if any(
            (r, c) != (rect[0], rect[2])
            and (
                view.borders.cell(r, c).get("input", {}).get("kind", "blank") != "blank"
                or view.borders.cell(r, c).get("formula")
            )
            for r, c in coordinates(rect)
        ):
            raise ValueError("旧形式の結合内部の値を保護するため解除できません。")
    result = copy.deepcopy(sheet)
    result["merges"] = [
        record for record in result.get("merges", []) if rect_bounds(result, record) not in matches
    ]
    return result
