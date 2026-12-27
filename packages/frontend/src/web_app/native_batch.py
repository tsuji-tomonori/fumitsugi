"""複数セルの操作を一つの候補として検査し、成功時だけシートを置き換える。"""

import copy
import csv
import io
from datetime import date, timedelta
from decimal import Decimal

if __package__:
    from packages.model.src.spreadsheet_import import normalized_book_bytes

    from .native_borders import DIAGONALS, SIDES, Borders, owners
    from .native_data_model import data_engine, limit_engine
    from .native_format import InputValueError, display, raw_text, typed_special
    from .native_formula import calculated, engine, protected
    from .native_merges import Merges, coordinates, overlaps, range_label
    from .native_tables import typed_cell
else:
    from native_borders import DIAGONALS, SIDES, Borders, owners
    from native_data_model import data_engine, limit_engine
    from native_format import InputValueError, display, raw_text, typed_special
    from native_formula import calculated, engine, protected
    from native_merges import Merges, coordinates, overlaps, range_label
    from native_tables import typed_cell
    from spreadsheet_import import normalized_book_bytes

BLANK = {"kind": "blank", "value": None}
LIMIT = limit_engine.CELLS
BYTES = limit_engine.PASTE_BYTES
ALL_EDGES = SIDES + DIAGONALS


def guard(sheet, bounds, changing=False):
    r1, r2, c1, c2 = bounds
    if not (0 <= r1 <= r2 < len(sheet["rows"]) and 0 <= c1 <= c2 < len(sheet["columns"])):
        raise ValueError("行列の範囲外です。")
    if (r2 - r1 + 1) * (c2 - c1 + 1) > LIMIT:
        raise ValueError("一操作のセル数は5,000以内です。")
    for rect in Merges(sheet).rects:
        if overlaps(bounds, rect):
            raise ValueError(
                f"{range_label(bounds)} は結合範囲 {range_label(rect)} と重なります。結合範囲の複数セル操作は解除後に実行してください。"
            )
    if any(
        sheet[axis][i].get("hidden")
        for axis, start, end in (("rows", r1, r2), ("columns", c1, c2))
        for i in range(start, end + 1)
    ):
        raise ValueError("非表示を解除してから複数セル操作を行ってください。")
    if any(r1 <= r <= r2 for r in data_engine.filtered_rows(sheet)):
        raise ValueError("絞り込んだ行を解除してから範囲操作を行ってください。")
    if changing and protected(sheet):
        raise ValueError("数式・集計・グラフの参照変更は未対応です。保存値を変更しません。")


def matrix(sheet, bounds):
    guard(sheet, bounds)
    r1, r2, c1, c2 = bounds
    view = Borders(sheet)
    result = []
    for r in range(r1, r2 + 1):
        row = []
        for c in range(c1, c2 + 1):
            item = view.cell(r, c)
            if item.get("formula") and not engine.managed(sheet):
                raise ValueError("旧未検証の数式付きセルを複製できません。")
            style = copy.deepcopy(item.get("style") or {})
            style.pop("borders", None)
            row.append(
                {
                    "input": copy.deepcopy(item.get("input") or BLANK),
                    "style": style,
                    "edges": {side: copy.deepcopy(view.line(r, c, side)) for side in ALL_EDGES},
                    **(
                        {"formula": item["formula"], "result": copy.deepcopy(item["result"]), "origin": (r, c)}
                        if item.get("formula")
                        else {}
                    ),
                }
            )
        result.append(row)
    return result


def tsv(data):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, delimiter="\t", lineterminator="\r\n")
    for row in data:
        values = []
        for item in row:
            value = raw_text(item)
            # 外への貼付では、文字列を数式として実行させない。
            if (item.get("result") or item["input"])["kind"] in ("text", "error") and value.lstrip().startswith(
                ("=", "+", "-", "@")
            ):
                value = "'" + value
            values.append(value)
        writer.writerow(values)
    return stream.getvalue()


def parse_tsv(text):
    if len(text.encode("utf-8")) > BYTES:
        raise ValueError("貼り付けるデータは100KB以内です。")
    try:
        rows = list(csv.reader(io.StringIO(text, newline=""), delimiter="\t", strict=True))
    except csv.Error as error:
        raise ValueError("タブ区切りの貼り付け形式を確認してください。") from error
    if not rows:
        raise ValueError("貼り付ける文字列を入力してください。")
    width = max(1, max(map(len, rows)))
    if len(rows) * width > LIMIT or width > limit_engine.COLUMNS or len(rows) > limit_engine.ROWS:
        raise ValueError("貼り付ける行列数の上限です。")
    if any(len(text) > limit_engine.CELL_TEXT for row in rows for text in row):
        raise ValueError("一セルの入力は8,000文字以内です。")
    return [
        [
            {
                "input": copy.deepcopy(BLANK) if not text else {"kind": "text", "value": text},
                "style": {},
                "edges": {s: None for s in ALL_EDGES},
            }
            for text in row + [""] * (width - len(row))
        ]
        for row in rows
    ]


class Change:
    def __init__(self, sheet):
        self.sheet = copy.deepcopy(sheet)
        self.view = Borders(self.sheet)

    def cell(self, r, c, create=False):
        key = self.view.key(r, c)
        if key not in self.view.cells and create:
            if len(self.sheet["cells"]) >= LIMIT:
                raise ValueError("保存できるセル数の上限です。")
            cell = {"row": key[0], "column": key[1], "input": copy.deepcopy(BLANK)}
            self.sheet["cells"].append(cell)
            self.view.cells[key] = cell
        return self.view.cells.get(key)

    def edge(self, r, c, side, value):
        candidates = owners(self.sheet, r, c, side)
        for rr, cc, ss in candidates:
            cell = self.cell(rr, cc)
            if cell and cell.get("style"):
                cell["style"].get("borders", {}).pop(ss, None)
        if value:
            rr, cc, ss = candidates[0]
            cell = self.cell(rr, cc, True)
            if cell.get("style") is None:
                cell["style"] = {}
            cell["style"].setdefault("borders", {})[ss] = copy.deepcopy(value)

    def apply(self, r, c, item, mode, moving=False):
        formula = item.get("formula")
        if mode == "formulas" and not formula:
            return
        value = item["result"] if formula and mode == "values" else item["input"]
        include_formula = formula and mode in ("all", "formulas")
        cell = self.cell(
            r,
            c,
            create=bool(
                include_formula
                or mode != "formats"
                and value["kind"] != "blank"
                or mode not in ("values", "formulas")
                and item["style"]
            ),
        )
        if cell:
            if mode != "formats":
                cell["input"] = copy.deepcopy(value)
                if include_formula:
                    self.sheet["calculation_version"] = 1
                    cell["formula"] = (
                        formula if moving else engine.copied_formula(formula, item["origin"], (r, c), self.sheet)
                    )
                else:
                    cell.pop("formula", None)
                    cell.pop("result", None)
            if mode not in ("values", "formulas"):
                borders = (cell.get("style") or {}).get("borders") or {}
                cell["style"] = copy.deepcopy(item["style"]) | ({"borders": borders} if borders else {})
        if mode not in ("values", "formulas"):
            for side, line in item["edges"].items():
                self.edge(r, c, side, line)

    def finish(self):
        sheet = calculated(self.sheet)
        book = {"tables": [{"sheets": [sheet]}]}
        if normalized_book_bytes(book) > limit_engine.WORKBOOK_BYTES:
            raise ValueError("表の保存容量を超えます。")
        return sheet


def transpose(data):
    # 物理辺と対角線も転置する。
    sides = {
        "top": "left",
        "left": "top",
        "right": "bottom",
        "bottom": "right",
        "diagonal_down": "diagonal_down",
        "diagonal_up": "diagonal_up",
    }
    result = []
    for col in zip(*data, strict=True):
        result.append(
            [{**item, "edges": {sides[key]: value for key, value in item["edges"].items()}} for item in col]
        )
    return result


def paste(sheet, start, data, mode, cut=None):
    if mode == "formulas" and not any(item.get("formula") for row in data for item in row):
        raise ValueError("コピーした範囲に検証済み数式がありません。")
    if mode not in ("all", "values", "formats", "transpose", "formulas"):
        raise ValueError("貼付方式を確認してください。")
    if mode == "transpose":
        if cut is not None and engine.managed(sheet):
            raise ValueError("参照を伴う切り取りの転置は未対応です。")
        mode, data = "all", transpose(data)
    r, c = start
    bounds = (r, r + len(data) - 1, c, c + len(data[0]) - 1)
    guard(sheet, bounds, True)
    change = Change(sheet)
    if cut is not None:
        source, original = cut
        if mode != "all" or matrix(sheet, source) != original:
            raise ValueError("切り取り元が変化したか貼付方式が異なります。再度切り取ってください。")
        # 先に元を空にしてから退避済みのデータを貼る。重なる移動も原子的に処理。
        for rr, cc in coordinates(source):
            change.apply(rr, cc, {"input": BLANK, "style": {}, "edges": {s: None for s in ALL_EDGES}}, "all")
    for i, row in enumerate(data):
        for j, item in enumerate(row):
            change.apply(r + i, c + j, item, mode, moving=cut is not None)
    if cut is not None and engine.managed(change.sheet):
        for item in change.sheet["cells"]:
            if item.get("formula"):
                item["formula"] = engine.moved_formula(item["formula"], source, start, change.sheet)
    return change.finish()


def clear(sheet, bounds, mode):
    if mode not in ("all", "values", "formats"):
        raise ValueError("消去対象を選択してください。")
    guard(sheet, bounds, True)
    change = Change(sheet)
    for r, c in coordinates(bounds):
        change.apply(r, c, {"input": BLANK, "style": {}, "edges": {s: None for s in ALL_EDGES}}, mode)
    return change.finish()


def fill(sheet, bounds, direction, count, series):
    if not 1 <= count <= limit_engine.ROWS or direction not in ("down", "right"):
        raise ValueError("連続入力する方向とセル数を指定してください。")
    data = matrix(sheet, bounds)
    r1, r2, c1, c2 = bounds
    guard(sheet, (r2 + 1, r2 + count, c1, c2) if direction == "down" else (r1, r2, c2 + 1, c2 + count), True)
    if direction == "right":
        data = [list(col) for col in zip(*data, strict=True)]
    length = len(data)
    generated = []
    for i in range(count):
        row = copy.deepcopy(data[i % length])
        if series:
            for j, item in enumerate(row):
                first, last = data[0][j]["input"], data[-1][j]["input"]
                prev = data[-2][j]["input"] if length > 1 else None
                if (
                    last["kind"] == "number"
                    and first["kind"] == "number"
                    and (prev is None or prev["kind"] == "number")
                ):
                    step = Decimal(str(last["value"])) - Decimal(str(prev["value"])) if prev else Decimal(1)
                    value = Decimal(str(last["value"])) + step * (i + 1)
                    if abs(value) > 10**15:
                        raise ValueError("数値の保存範囲を超えます。")
                    item["input"] = {
                        "kind": "number",
                        "value": int(value) if value == int(value) else float(value),
                    }
                elif (
                    last["kind"] == "date" and first["kind"] == "date" and (prev is None or prev["kind"] == "date")
                ):
                    end = date.fromisoformat(last["value"])
                    step = end - date.fromisoformat(prev["value"]) if prev else timedelta(days=1)
                    item["input"] = {"kind": "date", "value": (end + step * (i + 1)).isoformat()}
                else:
                    raise ValueError("連続入力は数値または日付の範囲を選択してください。複製も選べます。")
        generated.append(row)
    if direction == "right":
        generated = [list(col) for col in zip(*generated, strict=True)]
    return paste(sheet, (r2 + 1, c1) if direction == "down" else (r1, c2 + 1), generated, "all")


def find(sheet, bounds, query, mode):
    if not query or mode not in ("values", "formulas"):
        raise ValueError("検索語と対象を確認してください。")
    view = Merges(sheet)
    result = []
    filtered = data_engine.filtered_rows(sheet)
    for r, c in view.cells_once(bounds):
        cell = view.borders.cell(r, c)
        if r in filtered or sheet["rows"][r].get("hidden") or sheet["columns"][c].get("hidden"):
            continue
        text = cell.get("formula") or "" if mode == "formulas" else display(cell)
        if query in text:
            result.append((r, c, text))
    return result


def replace(sheet, matches, query, replacement, mode):
    if mode not in ("values", "formulas"):
        raise ValueError("置換対象を確認してください。")
    change = Change(sheet)
    for r, c, observed in matches:
        guard(sheet, (r, r, c, c), True)
        original = change.view.cell(r, c)
        if mode == "formulas":
            if not engine.managed(sheet) or original.get("formula") != observed or query not in observed:
                raise ValueError("数式の対象が変わったか旧未検証式です。")
            text = observed.replace(query, replacement)
            engine.Parser(text).parse()
            change.cell(r, c, True)["formula"] = text
            continue
        if (
            original.get("formula")
            or display(original) != observed
            or query not in observed
            or raw_text(original) != observed
        ):
            raise ValueError("対象が変わったか、表示形式が内部値と異なります。内部値を確認してください。")
        text = observed.replace(query, replacement)
        if len(text) > limit_engine.CELL_TEXT:
            raise InputValueError("一セルの入力は8,000文字以内です。")
        kind = original["input"]["kind"]
        try:
            item = typed_cell(text, kind == "number") if kind in ("number", "text") else typed_special(text, kind)
        except ValueError as error:
            raise InputValueError(str(error)) from error
        if item["kind"] not in (kind, "blank"):
            raise InputValueError("置換後の値を同じ入力型として保存できません。")
        change.cell(r, c, True)["input"] = item
    return change.finish()
