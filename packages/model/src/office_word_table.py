"""Word表の物理セルと結合範囲を行列に対応付け、段落を移し替える。"""

from copy import deepcopy
from decimal import Decimal, InvalidOperation

from lxml import etree as xml

from packages.model.src import office_word as w
from packages.model.src.office_changes import CHANGES
from packages.model.src.office_create import bounds, child, word_child, word_text
from packages.model.src.office_elements import choice, integer
from packages.model.src.office_package import guard, local, q

TABLE = "tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd tblBorders shd tblLayout tblCellMar tblLook tblCaption tblDescription tblPrChange".split()
CELL = "cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark headers cellIns cellDel cellMerge tcPrChange".split()
ROW = "cnfStyle divId gridBefore gridAfter wBefore wAfter cantSplit trHeight tblHeader tblCellSpacing jc hidden ins del trPrChange".split()
EDGES = "top left bottom right insideH insideV tl2br tr2bl".split()
MODIFY = {
    "insertRow": "行を挿入",
    "insertColumn": "列を挿入",
    "moveRow": "行を移動",
    "moveColumn": "列を移動",
    "deleteRow": "行を削除",
    "deleteColumn": "列を削除",
    "merge": "結合",
    "unmerge": "結合解除",
    "divide": "セルを分割",
    "separate": "表を分割",
    "join": "次の表と結合",
    "sort": "並べ替え",
}
MODES = {"set": "本文を変更", "append": "段落を追加", "formula": "計算フィールド", "refresh": "再計算"}
SEPARATORS = {"tab": "タブ", "comma": "カンマ", "space": "全角空白"}


def blank(ns, tag):
    return xml.Element(q(ns, tag))


def paragraph(ns, text):
    p = blank(ns, "p")
    if text:
        word_text(child(p, "r"), text)
    return p


def cell(ns, text=""):
    tc = blank(ns, "tc")
    child(tc, "tcPr")
    tc.append(paragraph(ns, text))
    return tc


def cell_text(doc, tc):
    return "\n".join(doc.text(p) for p in tc.findall("{*}p"))


def dimensions(rows, cols):
    if not 1 <= rows <= 2000 or not 1 <= cols <= 63 or rows * cols > 12000:
        raise ValueError("Word表は2,000行・63列、計12,000マス以内にしてください。")


def props(tc):
    return w.properties(tc, "tcPr")


def span(tc):
    return integer(w.attr(tc.find("{*}tcPr/{*}gridSpan"), "val", 1), 1, 63)


def val(item, key):
    return w.attr(item.find("{*}tcPr/{*}" + key))


def locate(doc, target):
    number, _, region = target.partition("/")
    index = integer(number, 1, len(doc.tables))
    return Grid(doc, doc.tables[index - 1]), region or "A1"


def table(ns, values, total):
    rows, columns = len(values), len(values[0])
    dimensions(rows, columns)
    if any(len(row) != columns for row in values):
        raise ValueError("全行の列数を揃えてください。")
    tbl = blank(ns, "tbl")
    settings = child(tbl, "tblPr")
    word_child(settings, "tblW", w=total, type="dxa")
    borders = child(settings, "tblBorders")
    for edge in EDGES[:6]:
        word_child(borders, edge, val="single", sz=4, color="89939F")
    word_child(settings, "tblLayout", type="fixed")
    grid = child(tbl, "tblGrid")
    width = total // columns
    if width < 100:
        raise ValueError("用紙に収まる列数を指定してください。")
    for _ in range(columns):
        word_child(grid, "gridCol", w=width)
    for cells in values:
        line = child(tbl, "tr")
        for text in cells:
            tc = cell(ns, text)
            w.set_prop(props(tc), "tcW", CELL, w=width, type="dxa")
            line.append(tc)
    return tbl


def rows_of(value, opts):
    separator = {"comma": ",", "space": "　", "tab": "\t"}[choice(opts.get("separator", "tab"), SEPARATORS)]
    if value:
        return [row.split(separator) for row in value.replace("\r\n", "\n").rstrip("\n").split("\n")]
    rows = integer(opts.get("rows", 2), 1, 2000)
    cols = integer(opts.get("cols", 2), 1, 63)
    dimensions(rows, cols)
    return [[""] * cols for _ in range(rows)]


def insert(doc, target, value, opts):
    from packages.model.src.office_sections import measure

    doc.pkg.edit(doc.pkg.main)
    values = rows_of(value, opts)
    if "/" in target:
        grid, region = locate(doc, target)
        tc = grid.pick(region)
        if sum(local(a) == "tbl" for a in tc.iterancestors()) >= 5:
            raise ValueError("入れ子は5階層までです。")
        x = grid.rect[tc]
        width = sum(grid.widths[x[1] : x[3] + 1]) - 240
        tc.append(table(doc.ns, values, width))
        child(tc, "p")
    else:
        p = doc.paragraph(target)
        if p.getparent() != doc.body:
            raise ValueError("入れ子は表番号とセルを指定してください。")
        size = measure(doc.sections[doc.section_index[int(target)] - 1])
        width = round((size["width"] - size["left"] - size["gutter"] - size["right"]) * 20)
        new = table(doc.ns, values, width)
        p.addnext(new)
        if new.getnext() is None or local(new.getnext()) != "p":
            new.addnext(paragraph(doc.ns, ""))


class Grid:
    def __init__(self, doc, tbl):
        self.doc = doc
        self.node = tbl
        self.rows = list(tbl.findall("{*}tr"))
        grid = tbl.find("{*}tblGrid")
        if grid is None:
            raise ValueError("列の定義がない表です。")
        self.cols = list(grid.findall("{*}gridCol"))
        dimensions(len(self.rows), len(self.cols))
        self.widths = [integer(w.attr(col, "w", 1000), 0, 31680) for col in self.cols]
        self.cells: list[list] = []
        self.continuations: dict[tuple, xml._Element] = {}
        for r, row in enumerate(self.rows):
            group: list = []
            if row.find("{*}trPr/{*}gridBefore") is not None or row.find("{*}trPr/{*}gridAfter") is not None:
                raise ValueError("端に空きのある表はWordで編集してください。")
            for tc in row.findall("{*}tc"):
                direct = tc
                cols = span(tc)
                c = len(group)
                if tc.find("{*}tcPr/{*}hMerge") is not None:
                    raise ValueError("従来の横結合はWordで変更してください。")
                vertical = tc.find("{*}tcPr/{*}vMerge")
                if vertical is not None and w.attr(vertical) != "restart":
                    if any(
                        local(n) in {"drawing", "t", "tbl", "fldChar", "pict", "sdt", "object"}
                        for n in direct.iter("*")
                    ):
                        raise ValueError("結合で隠れた内容があるため編集できません。")
                    if not r or c + cols > len(self.cols):
                        raise ValueError("縦結合の起点を確認してください。")
                    tc = self.cells[r - 1][c]
                    if span(tc) != cols or val(tc, "vMerge") != "restart":
                        raise ValueError("結合する列の幅が揃っていません。")
                    self.continuations[tc, row] = direct
                group.extend([tc] * cols)
            if len(group) != len(self.cols):
                raise ValueError("表の列数とセルが一致しません。")
            self.cells.append(group)
        self.rect = self.rectangles()

    def rectangles(self):
        result = {}
        for r, row in enumerate(self.cells):
            for c, tc in enumerate(row):
                if tc not in result:
                    result[tc] = [r, c, r, c]
                else:
                    origin = result[tc]
                    origin[2] = r
                    origin[3] = max(c, origin[3])
        for tc, (r, c, b, d) in result.items():
            for y in range(r, b + 1):
                if any(n != tc for n in self.cells[y][c : d + 1]):
                    raise ValueError("結合セルの途中では移動・分割できません。")
        return result

    def region(self, region):
        a, b, c, d = bounds(region, 12000)
        if c > len(self.rows) or d > len(self.cols):
            raise ValueError("表内のセルを指定してください。")
        return a - 1, b - 1, c - 1, d - 1

    def pick(self, region):
        a, b, c, d = self.region(region)
        if a != c or b != d:
            raise ValueError("セルを一つ指定してください。")
        return self.cells[a][b]

    def selected(self, region):
        a, b, c, d = self.region(region)
        return list(dict.fromkeys(n for row in self.cells[a : c + 1] for n in row[b : d + 1]))

    def mutable(self):
        if any(
            local(n) in CHANGES | {"sdt", "customXml", "permStart", "permEnd", "tblPrExChange"}
            for n in self.node.iter("*")
        ):
            raise ValueError("表の校閲・保護・入力欄を確認してください。")
        if any(local(n) in {"sdt", "del", "moveFrom"} for n in self.node.iterancestors()):
            raise ValueError("制限付きの表はここで変更できません。")
        self.doc.pkg.edit(self.doc.pkg.main)

    def sync(self):
        dimensions(len(self.rows), len(self.cols))
        self.rect = self.rectangles()
        grid = self.node.find("{*}tblGrid")
        for n in grid.findall("{*}gridCol"):
            grid.remove(n)
        for n, width in zip(self.cols, self.widths, strict=True):
            w.put(n, w=width)
            grid.append(n)
        for n in self.node.findall("{*}tr"):
            self.node.remove(n)
        for r, row in enumerate(self.rows):
            for n in row.findall("{*}tc"):
                row.remove(n)
            for c, origin in enumerate(self.cells[r]):
                a, b, y, x = self.rect[origin]
                if c != b:
                    continue
                tc = origin
                if a != r:
                    tc = self.continuations.get((origin, row))
                    if tc is None:
                        tc = cell(self.doc.ns)
                        tc.replace(props(tc), deepcopy(props(origin)))
                pr = props(tc)
                w.set_prop(pr, "tcW", CELL, w=sum(self.widths[b : x + 1]), type="dxa")
                if x > b:
                    w.set_prop(pr, "gridSpan", CELL, val=x - b + 1)
                else:
                    w.remove(pr.find("{*}gridSpan"))
                if a != y:
                    w.set_prop(pr, "vMerge", CELL, val="restart" if a == r else "continue")
                else:
                    w.remove(pr.find("{*}vMerge"))
                row.append(tc)
            self.node.append(row)
            if r % 100 == 0:
                guard(self.doc.pkg.start)

    def merge(self, region):
        top, left, bottom, right = self.region(region)
        cells = self.selected(region)
        if len(cells) < 2:
            raise ValueError("複数のセルを結合してください。")
        for tc in cells:
            a, b, c, d = self.rect[tc]
            if not (top <= a <= c <= bottom and left <= b <= d <= right):
                raise ValueError("既存の結合を一部だけ選択しています。")
        first = cells[0]
        for other in cells[1:]:
            for n in list(other):
                if local(n) != "tcPr" and (local(n) != "p" or len(n)):
                    first.append(n)
        for r in range(top, bottom + 1):
            self.cells[r][left : right + 1] = [first] * (right - left + 1)

    def unmerge(self, region):
        target = self.pick(region)
        a, b, c, d = self.rect[target]
        if a == c and b == d:
            raise ValueError("結合されたセルを指定してください。")
        for r in range(a, c + 1):
            for col in range(b, d + 1):
                if (r, col) != (a, b):
                    item = cell(self.doc.ns)
                    item.replace(props(item), deepcopy(props(target)))
                    self.cells[r][col] = item

    def divide(self, region, opts):
        origin = self.pick(region)
        a, b, c, d = self.rect[origin]
        if a != c or b != d:
            raise ValueError("結合を解除してから分割してください。")
        rows, cols = integer(opts.get("rows", 1), 1, 32), integer(opts.get("cols", 2), 1, 32)
        dimensions(len(self.rows) + rows - 1, len(self.cols) + cols - 1)
        width = self.widths[b] // cols
        if width < 40:
            raise ValueError("分割後の列が細すぎます。")
        self.widths[b : b + 1] = [width] * cols
        for _ in range(1, cols):
            self.cols.insert(b + 1, deepcopy(self.cols[b]))
        for line in self.cells:
            line[b : b + 1] = [line[b]] * cols
        for _ in range(1, rows):
            self.rows.insert(a + 1, blank(self.doc.ns, "tr"))
            self.cells.insert(a + 1, self.cells[a].copy())
        self.rect = self.rectangles()
        self.unmerge(region)

    def structure(self, action, region, opts):
        r, c, _, _ = self.region(region)
        column = action.endswith("Column")
        src = c if column else r
        axis = self.cols if column else self.rows
        arrays = [axis, self.widths, *self.cells] if column else [axis, self.cells]
        if action.startswith("insert"):
            pos = src + int(opts.get("after") == "1")
            dimensions(len(self.rows) + int(not column), len(self.cols) + int(column))
            if column:
                width = self.widths[src]
                self.cols.insert(pos, blank(self.doc.ns, "gridCol"))
                self.widths.insert(pos, width)
                for row in self.cells:
                    overlap = 0 < pos < len(row) and row[pos - 1] == row[pos]
                    row.insert(pos, row[pos] if overlap else cell(self.doc.ns))
                factor = (sum(self.widths) - width) / max(1, sum(self.widths))
                self.widths = [round(width * factor) for width in self.widths]
            else:
                self.rows.insert(pos, blank(self.doc.ns, "tr"))
                items = []
                for j in range(len(self.cols)):
                    overlap = 0 < pos < len(self.cells) and self.cells[pos - 1][j] == self.cells[pos][j]
                    items.append(self.cells[pos][j] if overlap else cell(self.doc.ns))
                self.cells.insert(pos, items)
        elif action.startswith("move"):
            to = integer(opts["to"], 1, len(axis)) - 1
            for values in arrays:
                values.insert(to, values.pop(src))
        else:
            if len(axis) == 1:
                raise ValueError("最後の行・列は削除できません。")
            for values in arrays:
                values.pop(src)

    def sort(self, region, opts):
        a, c, b, _ = self.region(region)
        if any(w.on(self.rows[i].find("{*}trPr/{*}tblHeader")) for i in range(a, b + 1)):
            raise ValueError("見出し行は並べ替えから除いてください。")
        if any(y != r for r, _, y, _ in self.rect.values()):
            raise ValueError("縦結合を解除してから並べ替えてください。")

        def key(i):
            text = cell_text(self.doc, self.cells[i][c])
            if opts.get("numeric") != "1":
                return text
            try:
                n = Decimal(text)
            except InvalidOperation as exc:
                raise ValueError("数値の列を選んでください。") from exc
            if not n.is_finite():
                raise ValueError("数値の列を選んでください。")
            return n

        order = sorted(range(a, b + 1), key=key, reverse=opts.get("desc") == "1")
        for values in (self.rows, self.cells):
            values[a : b + 1] = [values[i] for i in order]


def separate(grid, region):
    cut = grid.region(region)[0]
    if not cut or any(a < cut <= b for a, _, b, _ in grid.rect.values()):
        raise ValueError("縦結合内と先頭を避けて行を指定してください。")
    doc = grid.doc
    second = blank(doc.ns, "tbl")
    for n in grid.node.iterchildren("*"):
        if local(n) in {"tblPr", "tblGrid"}:
            second.append(deepcopy(n))
    for row in grid.rows[cut:]:
        second.append(row)
    grid.node.addnext(second)
    grid.node.addnext(paragraph(doc.ns, ""))


def join(grid):
    between = grid.node.getnext()
    if (
        between is None
        or local(between) != "p"
        or grid.doc.text(between)
        or any(local(n) not in {"r", "t"} for n in between.iterdescendants("*"))
    ):
        raise ValueError("表の間に空段落を一つ置いてください。")
    other = between.getnext()
    if other is None or local(other) != "tbl":
        raise ValueError("次の表がありません。")
    tail = Grid(grid.doc, other)
    tail.mutable()
    if tail.widths != grid.widths:
        raise ValueError("結合する表の列幅を揃えてください。")
    dimensions(len(grid.rows) + len(tail.rows), len(grid.cols))
    for row in tail.rows:
        grid.node.append(row)
    w.remove(between)
    w.remove(other)


def change(doc, target, opts):
    action = choice(opts["action"], MODIFY)
    grid, region = locate(doc, target)
    grid.mutable()
    if action in {
        "insertRow",
        "insertColumn",
        "moveRow",
        "moveColumn",
        "deleteRow",
        "deleteColumn",
        "sort",
        "separate",
    }:
        if any(
            local(n)
            in {"bookmarkStart", "bookmarkEnd", "commentReference", "footnoteReference", "endnoteReference"}
            for n in grid.node.iter("*")
        ):
            raise ValueError("注やブックマークの位置を確認してください。")
    if action.startswith("delete") and any(
        local(n) in {"drawing", "pict", "fldChar", "fldSimple"} for n in grid.node.iter("*")
    ):
        raise ValueError("図・計算式のある表から削除できません。")
    if action == "separate":
        separate(grid, region)
        return
    if action == "join":
        join(grid)
        return
    if action == "sort":
        grid.sort(region, opts)
    elif action == "merge":
        grid.merge(region)
    elif action == "unmerge":
        grid.unmerge(region)
    elif action == "divide":
        grid.divide(region, opts)
    else:
        grid.structure(action, region, opts)
    grid.sync()
