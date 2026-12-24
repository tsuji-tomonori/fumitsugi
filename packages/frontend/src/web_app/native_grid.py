"""表計算の編集状態。行・列のIDは位置と独立し、原文や公開版に触れない。"""

import copy
from unicodedata import east_asian_width
from uuid import uuid4

if __package__:
    from .native_tables import typed_cell
else:
    from native_tables import typed_cell

AXES = {"row": "rows", "column": "columns"}
LIMITS = {"row": 1000, "column": 100}
SIZES = {"row": 36, "column": 130}


def column_label(index):
    result = ""
    n = index + 1
    while n:
        n, rem = divmod(n - 1, 26)
        result = chr(65 + rem) + result
    return result


def cell_label(row, column):
    return column_label(column) + str(row + 1)


def index_of(items, identifier):
    return next(i for i, item in enumerate(items) if item["id"] == identifier)


def shown(items):
    return [i for i, item in enumerate(items) if not item.get("hidden")]


def displayed(cell):
    value = (cell.get("result") or cell.get("input") or {}).get("value")
    return "" if value is None else str(value)


class Grid:
    def __init__(self, table):
        self.original = copy.deepcopy(table)
        self.table = copy.deepcopy(table)
        self.sheet_index = 0
        self.undo_state = None
        self.reset_selection()

    @property
    def sheet(self):
        return self.table["sheets"][self.sheet_index]

    def reset_selection(self):
        self.anchor = self.active = tuple(shown(self.sheet[key])[0] for key in ("rows", "columns"))

    def choose_sheet(self, index):
        if not 0 <= index < len(self.table["sheets"]):
            raise ValueError("シートを選択してください。")
        self.sheet_index = index
        self.undo_state = None
        self.reset_selection()

    def remember(self):
        self.undo_state = copy.deepcopy(self.sheet), self.active, self.anchor

    def undo(self):
        if self.undo_state is None:
            raise ValueError("戻せる操作がありません。")
        self.table["sheets"][self.sheet_index], self.active, self.anchor = self.undo_state
        self.undo_state = None

    def select(self, row, column, extend=False):
        if row not in shown(self.sheet["rows"]) or column not in shown(self.sheet["columns"]):
            raise ValueError("表示中のセルを選択してください。")
        self.active = (row, column)
        if not extend:
            self.anchor = self.active

    def move_handle(self, endpoint, row, column):
        if row not in shown(self.sheet["rows"]) or column not in shown(self.sheet["columns"]):
            raise ValueError("表示中のセルを選択してください。")
        if endpoint == "anchor":
            self.anchor = (row, column)
        elif endpoint == "focus":
            self.active = (row, column)
        else:
            raise ValueError("範囲の端を確認してください。")

    def move(self, dr, dc, extend=False, edge=False):
        row, col = self.active

        def step(items, current, delta):
            positions = shown(items)
            index = positions.index(current)
            if edge and delta:
                return positions[-1 if delta > 0 else 0]
            return positions[max(0, min(len(positions) - 1, index + delta))]

        self.select(step(self.sheet["rows"], row, dr), step(self.sheet["columns"], col, dc), extend)

    @property
    def bounds(self):
        ar, ac = self.anchor
        r, c = self.active
        return min(ar, r), max(ar, r), min(ac, c), max(ac, c)

    @property
    def selection(self):
        r1, r2, c1, c2 = self.bounds
        return cell_label(r1, c1) if (r1, c1) == (r2, c2) else cell_label(r1, c1) + ":" + cell_label(r2, c2)

    def selected(self, row, column):
        r1, r2, c1, c2 = self.bounds
        return r1 <= row <= r2 and c1 <= column <= c2

    def coordinates(self, row, column):
        return self.sheet["rows"][row]["id"], self.sheet["columns"][column]["id"]

    def cell(self, row=None, column=None):
        if row is None:
            row, column = self.active
        key = self.coordinates(row, column)
        return next((item for item in self.sheet["cells"] if (item["row"], item["column"]) == key), {})

    def write(self, text, numeric=False):
        if len(text) > 8000:
            raise ValueError("セルの入力は8,000文字以内です。")
        item = self.cell()
        if item.get("formula") or self.sheet.get("merges"):
            raise ValueError("数式・結合を保持するため、対応する編集機能が整うまで変更しません。")
        value = typed_cell(text, numeric)
        if numeric and value["kind"] == "text":
            raise ValueError("数値として入力できません。文字列を選んでください。")
        if not item and len(self.sheet["cells"]) >= 5000:
            raise ValueError("保存できるセルの上限です。")
        self.remember()
        row, column = self.coordinates(*self.active)
        cells = self.sheet["cells"]
        if item:
            item["input"] = value
        else:
            cells.append({"row": row, "column": column, "input": value})

    def clear(self):
        rows = {
            self.sheet["rows"][r]["id"] for r in shown(self.sheet["rows"]) if self.bounds[0] <= r <= self.bounds[1]
        }
        columns = {
            self.sheet["columns"][c]["id"]
            for c in shown(self.sheet["columns"])
            if self.bounds[2] <= c <= self.bounds[3]
        }
        cells = [cell for cell in self.sheet["cells"] if cell["row"] in rows and cell["column"] in columns]
        if any(cell.get("formula") for cell in cells) or self.sheet.get("merges"):
            raise ValueError("数式・結合を保持するため削除できません。")
        self.remember()
        for cell in cells:
            cell["input"] = {"kind": "blank", "value": None}

    def span(self, axis):
        r1, r2, c1, c2 = self.bounds
        return (r1, r2) if axis == "row" else (c1, c2)

    def structure(self, axis, action):
        items = self.sheet[AXES[axis]]
        start, end = self.span(axis)
        if (
            self.sheet.get("merges")
            or self.sheet.get("pivots")
            or self.sheet.get("charts")
            or any(cell.get("formula") for cell in self.sheet["cells"])
        ):
            raise ValueError("数式・結合・集計・グラフの参照を保護するため、現在は行列の構造を変更できません。")
        if action == "insert" and len(items) >= LIMITS[axis]:
            raise ValueError("行列数の上限です。")
        if action == "delete" and (
            len(items) == end - start + 1
            or not any(not item.get("hidden") for i, item in enumerate(items) if not start <= i <= end)
        ):
            raise ValueError("表示する行列を一つ以上残してください。")
        if action not in {"insert", "delete", "up", "down"}:
            raise ValueError("行列操作を確認してください。")
        if (action == "up" and start == 0) or (action == "down" and end == len(items) - 1):
            return
        self.remember()
        selected = [item["id"] for item in items[start : end + 1]]
        frozen = sum(bool(item.get("frozen")) for item in items)
        if action == "insert":
            identifier = ("r" if axis == "row" else "c") + uuid4().hex
            items.insert(start, {"id": identifier})
            selected = [identifier]
        elif action == "delete":
            self.sheet["cells"] = [cell for cell in self.sheet["cells"] if cell[axis] not in selected]
            del items[start : end + 1]
            selected = [items[min(start, len(items) - 1)]["id"]]
        else:
            offset = -1 if action == "up" else 1
            block = items[start : end + 1]
            del items[start : end + 1]
            items[start + offset : start + offset] = block
        # 固定は位置の意味を持つ。行そのもののIDや値は変えない。
        for i, item in enumerate(items):
            item["frozen"] = i < frozen
        positions = shown(items)
        first = index_of(items, selected[0])
        last = index_of(items, selected[-1])
        row, col = self.active
        if first not in positions:
            first = min(positions, key=lambda i: abs(i - first))
        if last not in positions:
            last = min(positions, key=lambda i: abs(i - last))
        self.select(first if axis == "row" else row, first if axis == "column" else col)
        self.select(last if axis == "row" else row, last if axis == "column" else col, True)

    def resize(self, axis, size):
        if not 1 <= size <= 2000:
            raise ValueError("寸法は1〜2000pxです。")
        self.remember()
        start, end = self.span(axis)
        for item in self.sheet[AXES[axis]][start : end + 1]:
            item["size"] = size

    def auto_size(self, axis):
        start, end = self.span(axis)
        self.remember()
        for i in range(start, end + 1):
            items = self.sheet[AXES[axis]]
            values = [displayed(cell) for cell in self.sheet["cells"] if cell[axis] == items[i]["id"]]
            if axis == "row":
                size = max(36, max((len(value.splitlines()) * 20 + 12 for value in values), default=36))
            else:
                width = max(
                    (
                        sum(2 if east_asian_width(char) in "WFA" else 1 for char in line)
                        for value in values
                        for line in value.splitlines()
                    ),
                    default=12,
                )
                size = max(64, width * 8 + 24)
            items[i]["size"] = min(600, size)

    def freeze(self, axis, count):
        items = self.sheet[AXES[axis]]
        if not 0 <= count <= len(items):
            raise ValueError("固定する行列数を確認してください。")
        self.remember()
        for i, item in enumerate(items):
            item["frozen"] = i < count

    def hide(self, axis):
        items = self.sheet[AXES[axis]]
        start, end = self.span(axis)
        if not any(not item.get("hidden") for i, item in enumerate(items) if not start <= i <= end):
            raise ValueError("表示する行列を一つ以上残してください。")
        self.remember()
        for item in items[start : end + 1]:
            item["hidden"] = True
        index = min(shown(items), key=lambda i: abs(i - start))
        r, c = self.active
        self.select(index if axis == "row" else r, index if axis == "column" else c)

    def unhide(self, axis):
        self.remember()
        for item in self.sheet[AXES[axis]]:
            item.pop("hidden", None)
