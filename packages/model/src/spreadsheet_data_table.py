"""名前付き明細範囲、型付き条件、行IDを保つ安定並べ替え。外部入出力・数式実行はしない。"""

import copy
from datetime import date, datetime, time
from decimal import Decimal

NAME_MAX_CHARACTERS = 200

BLANK = {"kind": "blank", "value": None}
MODES = {"values", "contains", "number", "date", "blank", "nonblank"}
SORT_TYPES = {"number", "date", "datetime", "time", "text", "boolean"}


def indices(sheet):
    return (
        {item["id"]: i for i, item in enumerate(sheet["rows"])},
        {item["id"]: i for i, item in enumerate(sheet["columns"])},
    )


def bounds(sheet, item):
    rows, cols = indices(sheet)
    ref = item["range"]
    try:
        r1, r2, c1, c2 = (
            rows[ref["first_row"]],
            rows[ref["last_row"]],
            cols[ref["first_column"]],
            cols[ref["last_column"]],
        )
    except KeyError as error:
        raise ValueError("明細テーブルの範囲が存在しません。") from error
    if not (r1 < r2 and c1 <= c2):
        raise ValueError("見出し行と一行以上の明細を選んでください。")
    return r1, r2, c1, c2


def name_of_column(number):
    result = ""
    n = number + 1
    while n:
        n, remain = divmod(n - 1, 26)
        result = chr(65 + remain) + result
    return result


def cell_address(r, c):
    return name_of_column(c) + str(r + 1)


def cells(sheet):
    rows, cols = indices(sheet)
    return {(rows[c["row"]], cols[c["column"]]): c for c in sheet["cells"]}


def literal(item):
    return item.get("input") or BLANK


def visible_value(item):
    return item.get("result") or literal(item)


def validate_filter(item):
    mode = item["mode"]
    values = item.get("values", [])
    text = item.get("text")
    lower, upper = item.get("lower"), item.get("upper")
    if (
        mode not in MODES
        or mode != "values"
        and values
        or mode != "contains"
        and text is not None
        or mode not in ("number", "date")
        and (lower is not None or upper is not None)
    ):
        raise ValueError("絞り込み条件の型を確認してください。")
    if mode == "contains" and (not isinstance(text, str) or not text or len(text) > 8000):
        raise ValueError("部分一致の文字列を入力してください。")
    if mode == "values" and len({(v["kind"], v["value"]) for v in values}) != len(values):
        raise ValueError("選択値が重複しています。")
    if mode in ("number", "date"):
        if lower is None and upper is None:
            raise ValueError("範囲の下限または上限を指定してください。")
        if any(v is not None and v["kind"] != mode for v in (lower, upper)):
            raise ValueError("絞り込み範囲と値の型を一致させてください。")
        if lower is not None and upper is not None and comparable(lower) > comparable(upper):
            raise ValueError("下限を上限以下にしてください。")


def validate_table_name(name):
    if not isinstance(name, str) or not name.strip() or len(name) > NAME_MAX_CHARACTERS:
        raise ValueError(f"明細テーブル名は空白でない1〜{NAME_MAX_CHARACTERS}文字で指定してください。")


class ColumnHeaderError(ValueError):
    """明細入力が列名契約に反する。"""


def validate_tables(sheet):
    tables = sheet.get("data_tables") or []
    if not tables:
        return
    if len(tables) > 20:
        raise ValueError("明細テーブル数の上限です。")
    index = cells(sheet)
    names, ids = set(), set()
    row_ranges = []
    row_map, col_map = indices(sheet)
    for item in tables:
        name = item["name"]
        validate_table_name(name)
        normalized = name.strip().casefold()
        if item["id"] in ids or normalized in names:
            raise ValueError("テーブル名またはIDが重複しています。")
        names.add(normalized)
        ids.add(item["id"])
        r1, r2, c1, c2 = bounds(sheet, item)
        if any(a <= r2 and r1 <= b for a, b in row_ranges):
            raise ValueError("行全体を保持するため、別の明細テーブルと行が重複できません。")
        row_ranges.append((r1, r2))
        if sheet["rows"][r1].get("hidden") or any(sheet["columns"][c].get("hidden") for c in range(c1, c2 + 1)):
            raise ValueError("列名とテーブル列を表示してから操作してください。")
        labels = set()
        for c in range(c1, c2 + 1):
            cell = index.get((r1, c), {})
            value = literal(cell)
            label = value["value"].strip().casefold() if value["kind"] == "text" else ""
            if cell.get("formula") or not label or label in labels:
                raise ColumnHeaderError(cell_address(r1, c) + " の列名が空欄・数式または重複です。")
            labels.add(label)
        for merged in sheet.get("merges", []):
            mr1, mr2 = row_map[merged["first_row"]], row_map[merged["last_row"]]
            mc1, mc2 = col_map[merged["first_column"]], col_map[merged["last_column"]]
            if mr1 <= r2 and r1 <= mr2 and mc1 <= c2 and c1 <= mc2:
                raise ValueError(cell_address(mr1, mc1) + " の結合を解除してからテーブル化してください。")
        columns = set()
        for cond in item.get("filters", []):
            column = cond["column"]
            if column in columns or column not in col_map or not c1 <= col_map[column] <= c2:
                raise ValueError("絞り込む列が範囲外または重複です。")
            columns.add(column)
            validate_filter(cond)
            c = col_map[column]
            if any(index.get((r, c), {}).get("formula") for r in range(r1 + 1, r2 + 1)):
                raise ValueError("数式とフィルターの循環を防ぐため、値を直接入力した列で絞り込んでください。")


def comparable(value):
    kind, data = value["kind"], value["value"]
    if kind == "number":
        return Decimal(str(data))
    if kind == "date":
        return date.fromisoformat(data)
    if kind == "datetime":
        return datetime.fromisoformat(data)
    if kind == "time":
        return time.fromisoformat(data)
    if kind == "text":
        return data.casefold()
    if kind == "boolean":
        return int(data)
    raise ValueError("型を比較できません。")


def matches(value, condition):
    mode = condition["mode"]
    if mode in ("blank", "nonblank"):
        return (value["kind"] == "blank") == (mode == "blank")
    if mode == "values":
        return any(value == allowed for allowed in condition.get("values", []))
    if mode == "contains":
        return value["kind"] == "text" and condition["text"].casefold() in value["value"].casefold()
    if value["kind"] != mode:
        return False
    val = comparable(value)
    lower, upper = condition.get("lower"), condition.get("upper")
    return (lower is None or comparable(lower) <= val) and (upper is None or val <= comparable(upper))


def filtered_rows(sheet):
    if not sheet.get("data_tables"):
        return set()
    validate_tables(sheet)
    index = cells(sheet)
    _, cols = indices(sheet)
    excluded = set()
    for item in sheet["data_tables"]:
        r1, r2, _, _ = bounds(sheet, item)
        for r in range(r1 + 1, r2 + 1):
            if not all(
                matches(literal(index.get((r, cols[cond["column"]]), {})), cond)
                for cond in item.get("filters", [])
            ):
                excluded.add(r)
    return excluded


def visible_rows(sheet):
    excluded = filtered_rows(sheet)
    return [i for i, row in enumerate(sheet["rows"]) if not row.get("hidden") and i not in excluded]


def table(sheet, identifier):
    item = next((t for t in sheet.get("data_tables", []) if t["id"] == identifier), None)
    if item is None:
        raise ValueError("明細テーブルを選択してください。")
    return item


def stats(sheet, item):
    r1, r2, _, _ = bounds(sheet, item)
    excluded = filtered_rows(sheet)
    return sum(r not in excluded and not sheet["rows"][r].get("hidden") for r in range(r1 + 1, r2 + 1)), r2 - r1


def column_labels(sheet, item):
    r1, _, c1, c2 = bounds(sheet, item)
    index = cells(sheet)
    return [
        (sheet["columns"][c]["id"], name_of_column(c) + " " + literal(index[(r1, c)])["value"])
        for c in range(c1, c2 + 1)
    ]


def value_choices(sheet, item, column):
    r1, r2, c1, c2 = bounds(sheet, item)
    _, cols = indices(sheet)
    c = cols.get(column, -1)
    if not c1 <= c <= c2:
        raise ValueError("テーブルの列を選択してください。")
    index = cells(sheet)
    result = {}
    for r in range(r1 + 1, r2 + 1):
        value = literal(index.get((r, c), {}))
        result[(value["kind"], value["value"])] = value
    return list(result.values())


def named_range(sheet, bounds_, identifier, name):
    r1, r2, c1, c2 = bounds_
    result = copy.deepcopy(sheet)
    result.setdefault("data_tables", []).append(
        {
            "id": identifier,
            "name": name,
            "range": {
                "first_row": sheet["rows"][r1]["id"],
                "last_row": sheet["rows"][r2]["id"],
                "first_column": sheet["columns"][c1]["id"],
                "last_column": sheet["columns"][c2]["id"],
            },
            "filters": [],
        }
    )
    validate_tables(result)
    return result


def filter_table(sheet, identifier, condition=None, clear_column=None, clear_all=False):
    result = copy.deepcopy(sheet)
    item = table(result, identifier)
    if clear_all:
        item["filters"] = []
    else:
        key = condition["column"] if condition is not None else clear_column
        item["filters"] = [c for c in item.get("filters", []) if c["column"] != key]
        if condition is not None:
            item["filters"].append(condition)
    validate_tables(result)
    return result


class SortInputError(ValueError):
    """並べ替え入力の列と型・順方向の不一致。"""

    def __init__(self, column, field, message):
        super().__init__(message)
        self.column, self.field = column, field


def sort_table(sheet, identifier, keys):
    validate_tables(sheet)
    if sheet.get("merges") or sheet.get("pivots") or sheet.get("charts"):
        raise ValueError("行全体の並べ替えは結合・集計・グラフのある表では未対応です。")
    item = table(sheet, identifier)
    r1, r2, c1, c2 = bounds(sheet, item)
    _, cols = indices(sheet)
    if not 1 <= len(keys) <= 3 or len({key["column"] for key in keys}) != len(keys):
        raise ValueError("並べ替え列を1〜3個、重複せず指定してください。")
    index = cells(sheet)
    order = list(range(r1 + 1, r2 + 1))
    # 後順位から安定ソート。空欄は各キーで末尾に保ち、同順位の元の順序を維持。
    for key in reversed(keys):
        c = cols.get(key["column"], -1)
        for field, valid in (
            ("col", c1 <= c <= c2),
            ("kind", key["kind"] in SORT_TYPES),
            ("dir", key["direction"] in ("asc", "desc")),
        ):
            if not valid:
                raise SortInputError(key["column"], field, "並べ替えの列・型・方向を確認してください。")
        nonblank, blank = [], []
        for r in order:
            value = visible_value(index.get((r, c), {}))
            if value["kind"] == "blank":
                blank.append(r)
            elif value["kind"] != key["kind"]:
                raise SortInputError(
                    key["column"], "kind", cell_address(r, c) + " の型が並べ替え指定と異なります。"
                )
            else:
                nonblank.append((r, comparable(value)))
        order = [
            r for r, _ in sorted(nonblank, key=lambda pair: pair[1], reverse=key["direction"] == "desc")
        ] + blank
    result = copy.deepcopy(sheet)
    rows = result["rows"]
    rows[r1 + 1 : r2 + 1] = [rows[r] for r in order]
    count = sum(bool(row.get("frozen")) for row in rows)
    for i, row in enumerate(rows):
        row["frozen"] = i < count
    table(result, identifier)["range"]["last_row"] = rows[r2]["id"]
    validate_tables(result)
    return result
