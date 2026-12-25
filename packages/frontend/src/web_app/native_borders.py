"""一つの物理境界を一つのセル辺に保存し、別セル側の旧指定も消去する。"""

import copy
import re
from urllib.parse import quote

SIDES = ("top", "right", "bottom", "left")
DIAGONALS = ("diagonal_down", "diagonal_up")
OPPOSITE = {"top": "bottom", "right": "left", "bottom": "top", "left": "right"}
OFFSET = {"top": (-1, 0), "right": (0, 1), "bottom": (1, 0), "left": (0, -1)}
LINES = ("solid", "double", "dotted", "dashed")


def border_value(line, width, color):
    if (
        line not in LINES
        or type(width) is not int
        or not 1 <= width <= 6
        or not re.fullmatch(r"#[a-fA-F0-9]{6}", color)
    ):
        raise ValueError("線種・線幅1〜6px・RGB色を確認してください。")
    return {"line": line, "width": max(3, width) if line == "double" else width, "color": color.lower()}


def stroke_side(bounds, point, movement):
    """直線の途中で別方向の境界と交差しても、なぞる方向に平行な辺だけを選ぶ。"""
    left, top, right, bottom = bounds
    x, y = point
    dx, dy = map(abs, movement)
    horizontal = ((abs(y - top), "top"), (abs(y - bottom), "bottom"))
    vertical = ((abs(x - right), "right"), (abs(x - left), "left"))
    candidates = horizontal if dx > dy else vertical if dy > dx else horizontal + vertical
    distance, side = min(candidates)
    return side if distance <= 15 else None


def owners(sheet, r, c, side):
    if not 0 <= r < len(sheet["rows"]) or not 0 <= c < len(sheet["columns"]) or side not in (*SIDES, *DIAGONALS):
        raise ValueError("罫線の位置が表の範囲外です。")
    here = (r, c, side)
    if side in DIAGONALS:
        return [here]
    dr, dc = OFFSET[side]
    rr, cc = r + dr, c + dc
    if not 0 <= rr < len(sheet["rows"]) or not 0 <= cc < len(sheet["columns"]):
        return [here]
    neighbor = (rr, cc, OPPOSITE[side])
    return [neighbor, here] if side in ("top", "left") else [here, neighbor]


def selected_edges(bounds, mode):
    r1, r2, c1, c2 = bounds
    edges = set()
    if mode not in (*SIDES, *DIAGONALS, "outer", "vertical", "horizontal", "grid", "none"):
        raise ValueError("罫線の種類を選択してください。")
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            for side, inside, edge in (
                ("top", r > r1, r == r1),
                ("bottom", r < r2, r == r2),
                ("left", c > c1, c == c1),
                ("right", c < c2, c == c2),
            ):
                if (
                    mode in ("grid", "none")
                    or mode == "outer"
                    and edge
                    or mode == side
                    and edge
                    or mode == "vertical"
                    and inside
                    and side in ("left", "right")
                    or mode == "horizontal"
                    and inside
                    and side in ("top", "bottom")
                ):
                    edges.add((r, c, side))
            for side in DIAGONALS:
                if mode in (side, "none"):
                    edges.add((r, c, side))
    return edges


class Borders:
    def __init__(self, sheet):
        self.sheet = sheet
        self.cells = {(cell["row"], cell["column"]): cell for cell in sheet["cells"]}

    def key(self, r, c):
        return self.sheet["rows"][r]["id"], self.sheet["columns"][c]["id"]

    def cell(self, r, c):
        return self.cells.get(self.key(r, c), {})

    def stored(self, r, c, side):
        return (self.cell(r, c).get("style") or {}).get("borders", {}).get(side)

    def line(self, r, c, side):
        for candidate in owners(self.sheet, r, c, side):
            if line := self.stored(*candidate):
                return line
        return None

    def displayed(self, r, c, rows, cols):
        result = {}
        for side in (*SIDES, *DIAGONALS):
            positions = owners(self.sheet, r, c, side)
            first = positions[0]
            if first[:2] != (r, c) and first[0] in rows and first[1] in cols:
                continue
            if line := self.line(r, c, side):
                result[side] = line
        return result


def paint(sheet, edges, value):
    # 入力値・書式・数式を保持した新しいシートだけを返す（不正な範囲は変更しない）。
    if value is not None:
        value = border_value(value["line"], value["width"], value["color"])
    canonical = {owners(sheet, *edge)[0] for edge in edges}
    changed = copy.deepcopy(sheet)
    view = Borders(changed)
    for edge in sorted(canonical):
        candidates = owners(changed, *edge)
        for r, c, side in candidates:
            cell = view.cell(r, c)
            if cell and cell.get("style"):
                cell["style"].get("borders", {}).pop(side, None)
        if value is not None:
            r, c, side = candidates[0]
            key = view.key(r, c)
            if key not in view.cells:
                if len(changed["cells"]) >= 5000:
                    raise ValueError("保存できるセルの上限です。")
                cell = {"row": key[0], "column": key[1], "input": {"kind": "blank", "value": None}}
                changed["cells"].append(cell)
                view.cells[key] = cell
            cell = view.cells[key]
            if cell.get("style") is None:
                cell["style"] = {}
            cell["style"].setdefault("borders", {})[side] = dict(value)
    return changed


def diagonal_image(borders):
    paths = []
    for side in DIAGONALS:
        if side not in borders:
            continue
        value = border_value(**borders[side])
        direction = "M 0 0 L 100 100" if side == "diagonal_down" else "M 0 100 L 100 0"
        line, width, color = value["line"], value["width"], value["color"]
        dash = (
            f' stroke-dasharray="{width} {width * 2}" stroke-linecap="round"'
            if line == "dotted"
            else f' stroke-dasharray="{width * 4} {width * 3}"'
            if line == "dashed"
            else ""
        )

        def path(stroke, weight):
            return f'<path d="{direction}" fill="none" stroke="{stroke}" stroke-width="{weight}" vector-effect="non-scaling-stroke"{dash}/>'

        if line == "double":
            # SVGマスクで中央を透過させる。背景色や他方の斜線を塗り潰さない。
            mask = f"cut-{side}"
            paths.append(
                f'<defs><mask id="{mask}"><rect width="100" height="100" fill="white"/>{path("black", max(1, width - 2))}</mask></defs><g mask="url(#{mask})">{path(color, width)}</g>'
            )
        else:
            paths.append(path(color, width))
    if not paths:
        return ""
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" preserveAspectRatio="none">'
        + "".join(paths)
        + "</svg>"
    )
    return 'url("data:image/svg+xml,' + quote(svg, safe="") + '")'


def css(borders):
    # 保存済み旧データの幅2の二重線は表示だけ補正。データ自体を書き換えない。
    declarations = []
    for side in SIDES:
        if side in borders:
            value = border_value(**borders[side])
            declarations.append(f"border-{side}:{value['width']}px {value['line']} {value['color']}")
    if image := diagonal_image(borders):
        declarations.extend(
            (f"background-image:{image}", "background-size:100% 100%", "background-repeat:no-repeat")
        )
    return ";".join(declarations)
