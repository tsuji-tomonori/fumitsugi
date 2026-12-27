"""明細からの集計は保存セルを変更せず、版ごとに同じ入力・式結果から再構成する。"""

from decimal import Decimal, getcontext
from unicodedata import normalize

try:
    from . import spreadsheet_data_table as data
    from . import spreadsheet_formula as formula
    from . import spreadsheet_limits as limits
except ImportError:
    import spreadsheet_data_table as data
    import spreadsheet_formula as formula
    import spreadsheet_limits as limits

AGGREGATES = ("sum", "count", "count_numbers", "average", "min", "max")
AGG_LABELS = dict(zip(AGGREGATES, ("合計", "件数", "数値件数", "平均", "最小", "最大"), strict=True))
MAX_OUTPUT = limits.PIVOT_OUTPUT


def source(sheet, pivot):
    if pivot.get("table"):
        return data.table(sheet, pivot["table"])["range"]
    if pivot.get("source"):
        return pivot["source"]
    raise ValueError("集計元が見つかりません。")


def address_range(sheet, rect):
    r1, r2, c1, c2 = rect
    return {
        "first_row": sheet["rows"][r1]["id"],
        "last_row": sheet["rows"][r2]["id"],
        "first_column": sheet["columns"][c1]["id"],
        "last_column": sheet["columns"][c2]["id"],
    }


def source_sheet(sheet, pivot, table=None):
    identifier = pivot.get("source_sheet")
    if not identifier or identifier == sheet["id"]:
        return sheet
    found = next((item for item in (table or {}).get("sheets", []) if item["id"] == identifier), None)
    if found is None:
        raise ValueError("同じ表の集計元シートが見つかりません。")
    return found


def source_bounds(sheet, pivot, table=None):
    sheet = source_sheet(sheet, pivot, table)
    return data.bounds(sheet, {"range": source(sheet, pivot)})


def columns(sheet, pivot, table=None):
    sheet = source_sheet(sheet, pivot, table)
    bounds = source_bounds(sheet, pivot)
    return column_labels(sheet, bounds, data.cells(sheet))


def column_labels(sheet, bounds, index):
    r1, _, c1, c2 = bounds
    return [
        (
            sheet["columns"][c]["id"],
            data.name_of_column(c) + " " + str(data.visible_value(index.get((r1, c), {}))["value"] or "空欄"),
        )
        for c in range(c1, c2 + 1)
    ]


def validate(sheet, pivot):
    if bool(pivot.get("source")) == bool(pivot.get("table")):
        raise ValueError("指定範囲または名前付きテーブルを一つ選んでください。")
    rows, cols = pivot["rows"], pivot["columns"]
    metrics = pivot["values"]
    if len(rows) > 3 or len(cols) > 3 or not 1 <= len(metrics) <= 6:
        raise ValueError("行列各3階層、値1〜6個を指定してください。")
    axes = [axis["column"] for axis in rows + cols]
    if len(set(axes)) != len(axes):
        raise ValueError("集計軸の列が重複しています。")
    if any(
        axis["group"] not in ("value", "month") or axis["direction"] not in ("asc", "desc") for axis in rows + cols
    ):
        raise ValueError("集計軸の型・並び順を確認してください。")
    keys = [(m["column"], m["aggregate"], m["ratio"]) for m in metrics]
    if len(set(keys)) != len(keys) or any(
        m["aggregate"] not in AGGREGATES or m["ratio"] not in ("none", "row", "column") for m in metrics
    ):
        raise ValueError("集計値・方法・比率が不正または重複です。")
    if not (0 <= pivot["row_depth"] <= len(rows) and 0 <= pivot["column_depth"] <= len(cols)):
        raise ValueError("展開する階層数を確認してください。")
    if pivot["scope"] not in ("all", "visible"):
        raise ValueError("全件または表示行を指定してください。")
    if len(pivot.get("filters", [])) > 3:
        raise ValueError("集計内絞り込みは3条件までです。")
    for condition in pivot.get("filters", []):
        if condition["mode"] == "values":
            raise ValueError("値選択は明細テーブル側の絞り込みで指定してください。")
        data.validate_filter(condition)
    keys = [c["column"] for c in pivot.get("filters", [])]
    if len(set(keys)) != len(keys):
        raise ValueError("絞り込む列が重複しています。")
    # 元列の削除・移動で参照不能になっても、定義自体を消さない。
    if not pivot["destination"]["row"] or not pivot["destination"]["column"]:
        raise ValueError("集計結果の開始セルを指定してください。")


def key(value, mode):
    kind, raw = value["kind"], value["value"]
    if mode == "month" and kind in ("date", "datetime"):
        moment = data.comparable(value)
        return ("month", f"{moment.year:04d}-{moment.month:02d}")
    return kind, raw


AXIS_TYPES = {
    "number": "数値",
    "date": "日付",
    "time": "時刻",
    "datetime": "日時",
    "month": "年月",
    "error": "エラー",
}


def axis_label(kind, value, stored):
    if kind == "blank":
        return "空欄"
    if stored:
        return f"エラー:{value}" if kind == "error" else f"{kind}:{value}"
    if kind == "boolean":
        return "真" if value else "偽"
    if kind != "text":
        return f"{AXIS_TYPES[kind]} {value}"
    if (
        value in ("", "空欄", "総計", "真", "偽")
        or value.startswith("「")
        or value.endswith(" 小計")
        or " / " in value
        or value.partition(" ")[0] in AXIS_TYPES.values()
    ):
        return f"「{value}」"
    return value


def label(group, *, stored=False):
    if not group:
        return "総計"
    return " / ".join(axis_label(kind, value, stored) for kind, value in group)


def order_key(item):
    kind, value = item
    if kind == "blank":
        return "zz", "", ""
    if kind == "month" or kind == "error":
        return kind, value, str(value)
    return kind, data.comparable({"kind": kind, "value": value}), str(value)


def group_order(groups, axes, depth):
    def children(prefix):
        if len(prefix) == depth:
            return [prefix]
        candidates = {
            group[len(prefix)] for group in groups if len(group) > len(prefix) and group[: len(prefix)] == prefix
        }
        ordered = sorted(candidates, key=order_key, reverse=axes[len(prefix)]["direction"] == "desc")
        values = [entry for child in ordered for entry in children((*prefix, child))]
        return [*values, prefix] if prefix else values + [()]

    return children(()) if depth else [()]


def aggregate(records, method):
    if not records:
        return {"kind": "blank", "value": None, "empty": True}
    if method == "count":
        return {"kind": "number", "value": sum(v["kind"] != "blank" for v in records)}
    numbers = [Decimal(str(v["value"])) for v in records if v["kind"] == "number"]
    if method == "count_numbers":
        return {"kind": "number", "value": len(numbers)}
    if error := next((v for v in records if v["kind"] == "error"), None):
        return dict(error)
    if not numbers and method != "sum":
        return {"kind": "blank", "value": None}
    result = {
        "sum": lambda: sum(numbers, Decimal(0)),
        "average": lambda: sum(numbers) / len(numbers),
        "min": lambda: min(numbers),
        "max": lambda: max(numbers),
    }[method]()
    if abs(result) > 10**15:
        return {"kind": "error", "value": "#NUM!"}
    return {"kind": "number", "value": float(result) if result % 1 else int(result)}


def ratio(value, total):
    if value["kind"] != "number":
        return value
    if total["kind"] != "number" or total["value"] == 0:
        return {"kind": "error", "value": "#DIV/0!"}
    return {
        "kind": "number",
        "value": float(Decimal(str(value["value"])) / Decimal(str(total["value"]))),
        "ratio": True,
    }


def compute(sheet, pivot, table=None, *, legacy_labels=False):
    destination = sheet
    sheet = source_sheet(sheet, pivot, table)
    validate(sheet, pivot)
    r1, r2, c1, c2 = source_bounds(sheet, pivot)
    index, (_, cols) = data.cells(sheet), data.indices(sheet)
    rows, columns_, metrics = pivot["rows"], pivot["columns"], pivot["values"]
    conditions = pivot.get("filters", [])
    wanted = [a["column"] for a in rows + columns_ + metrics + conditions]
    if any(col not in cols or not c1 <= cols[col] <= c2 for col in wanted):
        raise ValueError("参照列が削除または集計元から移動しました。")
    hidden = set(data.filtered_rows(sheet))
    if pivot["scope"] == "visible":
        hidden |= {i for i, row in enumerate(sheet["rows"]) if row.get("hidden")}
    else:
        hidden = set()
    grouped = {}
    row_groups, col_groups = {()}, {()}

    def cell(r, c):
        return data.visible_value(index.get((r, cols[c]), {}))

    included = []
    for r in range(r1 + 1, r2 + 1):
        if r in hidden or not all(data.matches(cell(r, cond["column"]), cond) for cond in conditions):
            continue
        row = tuple(key(cell(r, a["column"]), a["group"]) for a in rows[: pivot["row_depth"]])
        col = tuple(key(cell(r, a["column"]), a["group"]) for a in columns_[: pivot["column_depth"]])
        row_groups.add(row)
        col_groups.add(col)
        included.append(sheet["rows"][r]["id"])
        for i in range(len(row) + 1):
            for j in range(len(col) + 1):
                for m, metric in enumerate(metrics):
                    grouped.setdefault((row[:i], col[:j], m), []).append(
                        (sheet["rows"][r]["id"], cell(r, metric["column"]))
                    )
    rs = group_order(row_groups, rows, pivot["row_depth"])
    cs = group_order(col_groups, columns_, pivot["column_depth"])
    if (len(rs) + 1) * (1 + len(cs) * len(metrics)) > MAX_OUTPUT:
        raise ValueError("集計結果が5,000セルを超えました。軸を折りたたんでください。")

    result_cache = {}

    def result(row, col, m):
        token = (row, col, m)
        if token not in result_cache:
            result_cache[token] = aggregate(
                [v for _, v in grouped.get((row, col, m), [])], metrics[m]["aggregate"]
            )
        return result_cache[token]

    labels = dict(column_labels(sheet, (r1, r2, c1, c2), index))

    def headers(*, stored):
        return ["行項目"] + [
            label(c, stored=stored)
            + " / "
            + AGG_LABELS[m["aggregate"]]
            + " "
            + labels[m["column"]]
            + ("（比率）" if m["ratio"] != "none" else "")
            for c in cs
            for m in metrics
        ]

    matrix = []
    for r in rs:
        line = [
            {
                "kind": "text",
                "value": label(r, stored=legacy_labels) + (" 小計" if r and len(r) < pivot["row_depth"] else ""),
            }
        ]
        for c in cs:
            for i, m in enumerate(metrics):
                value = result(r, c, i)
                if m["ratio"] != "none":
                    value = ratio(
                        value, result(r if m["ratio"] == "row" else (), () if m["ratio"] == "row" else c, i)
                    )
                line.append(value | {"rows": [identifier for identifier, _ in grouped.get((r, c, i), [])]})
        matrix.append(line)
    return {
        "headers": headers(stored=legacy_labels),
        **({} if legacy_labels else {"field_headers": headers(stored=True)}),
        "matrix": matrix,
        "included": included,
        "total": r2 - r1,
        "source_columns": list(range(c1, c2 + 1)),
        **({"source_sheet": sheet["id"]} if destination["id"] != sheet["id"] else {}),
    }


def output(sheet, pivot, result, occupied=None, table=None, token_cache=None):
    rowmap, colmap = data.indices(sheet)
    dest = pivot["destination"]
    if dest["row"] not in rowmap or dest["column"] not in colmap:
        raise ValueError("集計結果の開始セルが存在しません。")
    r, c = rowmap[dest["row"]], colmap[dest["column"]]
    height, width = 1 + len(result["matrix"]), len(result["headers"])
    if r + height > len(sheet["rows"]) or c + width > len(sheet["columns"]):
        raise ValueError("集計結果の範囲が足りません。移動先を選択してください。")
    positions = {(i, j) for i in range(r, r + height) for j in range(c, c + width)}
    forbidden = set(data.cells(sheet)) | (occupied or set())
    if source_sheet(sheet, pivot, table)["id"] == sheet["id"]:
        sr1, sr2, sc1, sc2 = source_bounds(sheet, pivot, table)
        forbidden.update((i, j) for i, j in positions if sr1 <= i <= sr2 and sc1 <= j <= sc2)
    for item in sheet.get("data_tables", []):
        a, b, d, e = data.bounds(sheet, item)
        forbidden.update((i, j) for i, j in positions if a <= i <= b and d <= j <= e)
    for merge in sheet.get("merges", []):
        a, b, d, e = (
            rowmap[merge["first_row"]],
            rowmap[merge["last_row"]],
            colmap[merge["first_column"]],
            colmap[merge["last_column"]],
        )
        forbidden.update((i, j) for i, j in positions if a <= i <= b and d <= j <= e)
    if positions & forbidden:
        first = min(positions & forbidden)
        raise ValueError(data.cell_address(*first) + " の既存セル・範囲と重なります。移動先を選択してください。")
    hidden = data.filtered_rows(sheet)
    if any(
        sheet["rows"][i].get("hidden") or sheet["columns"][j].get("hidden") or i in hidden for i, j in positions
    ):
        raise ValueError("非表示の範囲を集計の移動先にできません。")

    def check_ref(i, j, *_):
        if (i, j) in positions:
            raise ValueError("集計出力のセルは数式から参照できません。移動先を選択してください。")
        return formula.address(i, j)

    def check_range(a, b):
        if any(
            min(a[0], b[0]) <= i <= max(a[0], b[0]) and min(a[1], b[1]) <= j <= max(a[1], b[1])
            for i, j in positions
        ):
            raise ValueError("集計出力の範囲は数式から参照できません。移動先を選択してください。")
        return ""

    for cell in sheet["cells"]:
        if cell.get("formula"):
            try:
                formula.rewrite(cell["formula"], check_ref, check_range, token_cache=token_cache)
            except formula.FormulaProblem:
                pass
    # 他シートからの参照も、実セルの存在しない集計出力を読むことは許さない。
    for other in (table or {}).get("sheets", []):
        for cell in other["cells"]:
            if cell.get("formula") and formula.has_qualified_text(cell["formula"]):

                def check_qualified(name, target, named, last):
                    if (
                        normalize("NFC", name.strip()).casefold()
                        == normalize("NFC", sheet["name"].strip()).casefold()
                        and not named
                    ):
                        if last:
                            check_range(formula.reference(target), formula.reference(last))
                        else:
                            check_ref(*formula.reference(target))
                    return None

                try:
                    formula.rewrite_qualified(cell["formula"], check_qualified)
                except formula.FormulaProblem:
                    pass
    values = [[{"kind": "text", "value": header} for header in result["headers"]], *result["matrix"]]
    return {(r + i, c + j): value for i, line in enumerate(values) for j, value in enumerate(line)}


def reject_pivot_source(sheet, pivot, table):
    source = source_sheet(sheet, pivot, table)
    r1, r2, c1, c2 = source_bounds(sheet, pivot, table)
    rm, cm = data.indices(source)
    for other in source.get("pivot_views", []):
        if source["id"] == sheet["id"] and other["id"] == pivot["id"]:
            continue
        try:
            found = compute(source, other, table)
            a, b = rm[other["destination"]["row"]], cm[other["destination"]["column"]]
        except (ValueError, KeyError) as _error:
            continue
        if a <= r2 and r1 <= a + len(found["matrix"]) and b <= c2 and c1 <= b + len(found["headers"]) - 1:
            raise ValueError("別のピボット出力は直接集計できません。明細セルを集計元に指定してください。")


def observations(sheet, table=None, token_cache=None, *, legacy_labels=False):
    results, overlay = {}, {}
    for pivot in sheet.get("pivot_views", []):
        try:
            result = compute(sheet, pivot, table, legacy_labels=legacy_labels)
            if table and table.get("layout_version"):
                reject_pivot_source(sheet, pivot, table)
            cells = output(sheet, pivot, result, set(overlay), table, token_cache)
            overlay.update(cells)
            results[pivot["id"]] = result | {"error": None}
        except (ValueError, KeyError) as error:
            results[pivot["id"]] = {"error": str(error)}
    return results, overlay


def exact_sums(cells):
    """最大1,000行・各値10の15乗以内の整数は、通常の十進精度で丸めが生じない。"""
    context = getcontext()
    return (
        context.prec >= 20
        and context.Emax >= 20
        and all(
            value["kind"] != "number" or type(value["value"]) is int and abs(value["value"]) <= 10**15
            for value in map(data.visible_value, cells)
        )
    )


def update_values(calc, replaced, observations, integral):
    """集計軸と対象行が変わらないとき、変更行を含む結果だけを同じ集計関数で求める。"""
    sheet = calc.sheet
    results, overlay = (part.copy() for part in observations)
    changes = {(cell["row"], cell["column"]): i for i, cell in replaced.items()}
    for pivot in sheet.get("pivot_views", []):
        key = pivot["id"]
        previous = results[key]
        if previous["error"] or not pivot.get("source") or pivot.get("source_sheet"):
            return None
        fixed = {item["column"] for part in ("rows", "columns", "filters") for item in pivot.get(part, [])}
        if any(column in fixed or row == pivot["source"]["first_row"] for row, column in changes):
            return None
        metrics = pivot["values"]
        if any(metric["ratio"] != "none" for metric in metrics):
            return None
        destination = pivot["destination"]
        top, left = calc.rows[destination["row"]], calc.cols[destination["column"]]
        matrix = [line.copy() for line in previous["matrix"]]
        for i, line in enumerate(matrix, 1):
            for j, cell in enumerate(line[1:], 1):
                metric = metrics[(j - 1) % len(metrics)]
                column = metric["column"]
                touched = [index for (row, c), index in changes.items() if c == column and row in cell["rows"]]
                if not touched:
                    continue
                if integral and metric["aggregate"] == "sum" and cell["kind"] == "number":
                    total = cell["value"] + sum(
                        data.visible_value(sheet["cells"][k])["value"] - data.visible_value(replaced[k])["value"]
                        for k in touched
                    )
                    if abs(total) > 10**15:
                        return None
                    value = {**cell, "value": total}
                else:
                    records = [
                        data.visible_value(calc.cells.get((calc.rows[row], calc.cols[column]), {}))
                        for row in cell["rows"]
                    ]
                    value = aggregate(records, metric["aggregate"]) | {"rows": cell["rows"]}
                line[j] = overlay[top + i, left + j] = value
        results[key] = {**previous, "matrix": matrix}
    return results, overlay


def text(value):
    if value.get("empty"):
        return "該当なし"
    if value["kind"] == "blank":
        return "空欄"
    if value.get("ratio"):
        return f"{value['value'] * 100:.2f}%"
    return str(value["value"])
