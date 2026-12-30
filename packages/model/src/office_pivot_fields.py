"""ピボットの共有項目を値で同定し、明細更新後に選択とグループを結び直す。"""

from datetime import date, timedelta
from decimal import Decimal

from packages.model.src.office_book import as_value, flag, positions
from packages.model.src.office_create import child
from packages.model.src.office_elements import choice, discard, integer, limited, ordered
from packages.model.src.office_formula import BLANK, Calculator, Expression, number, string
from packages.model.src.office_functions import from_serial, to_serial
from packages.model.src.office_package import guard, local
from packages.model.src.office_styles import format_id, style_sheet

PIVOT_ORDER = """location pivotFields rowFields rowItems colFields colItems pageFields dataFields
  formats conditionalFormats chartFormats pivotHierarchies pivotTableStyleInfo filters rowHierarchiesUsage
  colHierarchiesUsage extLst""".split()
FILTER_ACTIONS = {
    "page": "レポートの抽出",
    "slicer": "スライサー",
    "timeline": "タイムライン",
    "number": "数値のグループ",
    "months": "年月のグループ",
    "calculated": "計算フィールド",
}
FIELD_ORDER = "items autoSortScope extLst".split()


def columns(pivot, role):
    return [int(node.attrib["x"]) for node in pivot.findall("{*}" + role + "Fields/{*}field")]


def set_axis(pivot, role, ids):
    fields = pivot.find("{*}pivotFields")
    if any(index < 0 or index >= len(fields) for index in ids) or len(set(ids)) != len(ids):
        raise ValueError("軸には集計元の異なる列番号を指定してください。")
    for i in columns(pivot, role):
        if fields[i].get("axis") == "axis" + role.capitalize():
            fields[i].attrib.pop("axis", None)
    discard(pivot, role + "Fields")
    if ids:
        collection = ordered(pivot, role + "Fields", PIVOT_ORDER)
        collection.set("count", str(len(ids)))
        for idx in ids:
            child(collection, "field", x=idx)
            fields[idx].set("axis", "axis" + role.capitalize())
    items = ordered(pivot, role + "Items", PIVOT_ORDER)
    items.clear()
    items.set("count", "1")
    child(items, "i")


def configure_fields(book, pivot, options):
    fields = pivot.find("{*}pivotFields")
    field = pivot.find("{*}dataFields/{*}dataField")
    if "aggregate" in options:
        field.set(
            "subtotal",
            choice(options["aggregate"], {"sum", "count", "countNums", "average", "product", "min", "max"}),
        )
    if "value" in options:
        new = integer(options["value"], 1, len(fields)) - 1
        fields[int(field.attrib["fld"])].attrib.pop("dataField", None)
        fields[new].set("dataField", "1")
        field.set("fld", str(new))
    for key in ("row", "col"):
        if key in options:
            ids = [] if options[key] == "0" else [int(s) - 1 for s in options[key].split(",")]
            set_axis(pivot, key, ids)
    rows, cols = columns(pivot, "row"), columns(pivot, "col")
    if set(rows) & set(cols) or not (rows or cols) or len(rows) > 5 or len(cols) > 1:
        raise ValueError("行は5段、列は1段まで、違うフィールドを選んでください。")
    if "show" in options:
        field.set(
            "showDataAs",
            choice(options["show"], {"normal", "percentOfTotal", "percentOfRow", "percentOfCol", "runTotal"}),
        )
        if rows:
            field.set("baseField", str(rows[0]))
            field.set("baseItem", "0")
    if "numberFormat" in options:
        field.set("numFmtId", format_id(book, style_sheet(book), options["numberFormat"]))
    for key in ("rowGrandTotals", "colGrandTotals"):
        if key in options:
            pivot.set(key, str(integer(options[key], 0, 1)))
    if rows:
        head = fields[rows[0]]
        if "sort" in options:
            head.set("sortType", choice(options["sort"], ("manual", "ascending", "descending")))
        if "subtotal" in options:
            head.set("defaultSubtotal", str(integer(options["subtotal"], 0, 1)))
        if "expanded" in options:
            for item in head.findall("{*}items/{*}item[@x]"):
                item.set("sd", str(integer(options["expanded"], 0, 1)))
    if "label" in options:
        field.set("name", limited(options["label"]))


def prior_items(fields, since1904):
    result = {}
    for i, field in enumerate(fields):
        items = field.find("{*}fieldGroup/{*}groupItems")
        if items is None:
            items = field.find("{*}sharedItems")
        if items is None:
            continue
        values = []
        for item in items:
            kind = local(item)
            text = item.get("v", "")
            if kind == "d":
                values.append(number(to_serial(date.fromisoformat(text[:10]), since1904)))
            elif kind == "n":
                values.append(number(text))
            elif kind == "m":
                values.append(BLANK)
            elif kind == "b":
                values.append(("boolean", text == "1"))
            else:
                values.append(string(text))
        result[i] = values
    return result


def axis_state(pivot, previous, lookup):
    hidden: dict[int, set] = {}
    folded: dict[int, set] = {}
    pages = {int(f.get("fld")): f for f in pivot.findall("{*}pageFields/{*}pageField")}
    selected = {}
    for i, field in enumerate(pivot.find("{*}pivotFields")):
        old = field.find("{*}items")
        if old is None:
            continue
        available = previous.get(i, [])
        for index, item in enumerate(old):
            if "x" not in item.attrib:
                continue
            n = int(item.get("x"))
            if n >= len(available) or n < 0:
                raise ValueError("ピボットの保存項目を確認してください。")
            val = available[n]
            if flag(item, "h"):
                hidden.setdefault(i, set()).add(val)
            if item.get("sd") == "0":
                folded.setdefault(i, set()).add(val)
            if i in pages and pages[i].get("item") == str(index):
                selected[i] = val
    for col, page in pages.items():
        if "item" in page.attrib:
            if selected.get(col) not in lookup[col]:
                raise ValueError("抽出中の項目がなくなります。レポートの抽出を解除してください。")
            hidden[col] = set(lookup[col]) - {selected[col]}
    return hidden, folded, pages, selected


def items(pivot, lookup, state):
    hidden, folded, pages, selected = state
    ordinals = {}
    for i, field in enumerate(pivot.find("{*}pivotFields")):
        if i not in lookup or not ("axis" in field.attrib or field.find("{*}items") is not None or i in hidden):
            continue
        sequence = list(lookup[i])
        sort = field.get("sortType", "manual")
        if sort != "manual":
            sequence.sort(key=lambda x: (x[0], x[1]), reverse=sort == "descending")
        target = ordered(field, "items", FIELD_ORDER)
        target.clear()
        ordinals[i] = {v: n for n, v in enumerate(sequence)}
        for key in sequence:
            item = child(target, "item", x=lookup[i][key])
            if key in hidden.get(i, ()) and i not in selected:
                item.set("h", "1")
            if key in folded.get(i, ()):
                item.set("sd", "0")
        if field.get("defaultSubtotal", "1") != "0":
            child(target, "item", t="default")
        target.set("count", str(len(target)))
        if i in selected:
            pages[i].set("item", str(ordinals[i][selected[i]]))
    return ordinals


def timestamp(day):
    return day.isoformat() + "T00:00:00"


def day_value(value, since1904):
    if value[0] != "number" or value[1] != int(value[1]):
        raise ValueError("年月グループには日付の明細を選んでください。")
    return date.fromisoformat(from_serial(value[1], since1904))


def date_bounds(shared, dates):
    first, last = min(dates), max(dates) + timedelta(days=1)
    shared.attrib.update(
        {
            "containsSemiMixedTypes": "0",
            "containsString": "0",
            "containsDate": "1",
            "containsNonDate": "0",
            "minDate": timestamp(first),
            "maxDate": timestamp(last),
        }
    )
    return first, last


def groups(book, fields, rows, lookup):
    mapped: dict[int, list] = {}
    for index, field in enumerate(fields):
        group = field.find("{*}fieldGroup")
        if group is None or (span := group.find("{*}rangePr")) is None:
            continue
        base = int(group.attrib["base"])
        mode = span.get("groupBy", "range")
        if mode == "range":
            low, high, step = (Decimal(span.attrib[key]) for key in ("startNum", "endNum", "groupInterval"))
            if (
                low >= high
                or step <= 0
                or (high - low) / step > 1000
                or any(v != int(v) for v in (low, high, step))
            ):
                raise ValueError("数値グループの開始・終了・間隔は整数で1,000区分までです。")
            labels = (
                [f"<{low}"]
                + [f"{n}-{n + int(step) - 1}" for n in range(int(low), int(high) + 1, int(step))]
                + [f">{high + 1}"]
            )
            indices = []
            for row in rows:
                kind, val = row[base]
                if kind != "number" or val != int(val):
                    raise ValueError("整数の明細を選んでください。")
                indices.append(0 if val < low else len(labels) - 1 if val > high else 1 + int((val - low) // step))
        elif mode in ("months", "years"):
            dates = [day_value(row[base], book.since1904) for row in rows]
            first, last = min(dates), max(dates) + timedelta(days=1)
            span.attrib.update({"startDate": timestamp(first), "endDate": timestamp(last)})
            if mode == "years":
                labels = [str(y) + "年" for y in range(first.year, max(d.year for d in dates) + 1)]
                indices = [d.year - first.year + 1 for d in dates]
            else:
                labels = [str(m) + "月" for m in range(1, 13)]
                indices = [d.month for d in dates]
            labels = [f"<{first.year}/{first.month}/{first.day}", *labels, f">{last.year}/{last.month}/{last.day}"]
        else:
            raise ValueError("このフィールドのグループ化は未検証です。")
        discard(group, "groupItems")
        holder = child(group, "groupItems", count=len(labels))
        for label in labels:
            child(holder, "s", v=label)
        mapped[index] = [string(labels[i]) for i in indices]
        lookup[index] = {string(name): i for i, name in enumerate(labels)}
        guard(book.pkg.start)
    return mapped


def metrics(book, fields, headers, index):
    formula = fields[index].get("formula")
    if not formula:
        return None
    calc = Calculator(["集計"], {}, {}, book.pkg.start)
    tree = Expression(formula).parse()
    variables = set()

    def validate(node):
        if node[0] == "binary" and node[1] in {"+", "-", "*", "/", "^"}:
            validate(node[2])
            validate(node[3])
        elif node[0] == "name" and not node[1] and node[2] in [h.upper() for h in headers]:
            variables.add(node[2])
        elif node[0] != "value" or node[1][0] != "number":
            raise ValueError("計算フィールドには見出し・数値と四則演算を使用してください。")

    validate(tree)
    if not variables:
        raise ValueError("計算フィールドに元の見出しを含めてください。")

    def result(rows):
        if not rows:
            return BLANK
        for i, label in enumerate(headers):
            if label.upper() in variables:
                calc.variables[label.upper()] = number(sum(row[i][1] for row in rows if row[i][0] == "number"))
        return calc.evaluate(tree)

    return result


def read_data(book, source):
    if source is None or source.getparent().get("type") != "worksheet":
        raise ValueError("ローカルの明細だけで集計できます。")
    if source.get("name") in book.tables:
        sheet, area, _, total = book.tables[source.get("name")]
    else:
        sheet, area, total = source.get("sheet"), source.get("ref"), 0
    if sheet not in book.sheets or not area:
        raise ValueError("ピボットの集計元が見つかりません。")
    grid = positions(area, 250000)
    if len(grid) < 2 + total:
        raise ValueError("集計する明細がありません。")
    labels = [as_value(book.values.get((sheet, ref), BLANK)) for ref in grid[0]]
    if not all(labels) or len(set(labels)) != len(labels):
        raise ValueError("集計列の見出しを確認してください。")
    rows = [[book.values.get((sheet, ref), BLANK) for ref in row] for row in grid[1 : len(grid) - total]]
    return labels, rows


def record(node, item):
    kind, value = item
    if kind == "blank":
        return child(node, "m")
    return child(
        node,
        {"boolean": "b", "text": "s", "number": "n", "date": "d", "error": "e"}[kind],
        v=int(value) if kind == "boolean" else as_value(item),
    )
