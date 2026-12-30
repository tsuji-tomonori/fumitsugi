"""スライサーとタイムラインは連動先ごとにキャッシュの項目と照合する。"""

from datetime import date, timedelta

from packages.model.src.office_book import as_value, flag
from packages.model.src.office_create import child
from packages.model.src.office_elements import choice, dimension, discard, integer, limited, ordered
from packages.model.src.office_functions import to_serial
from packages.model.src.office_package import local
from packages.model.src.office_pivot_fields import (
    FILTER_ACTIONS,
    PIVOT_ORDER,
    columns,
    day_value,
    metrics,
    prior_items,
    set_axis,
    timestamp,
)


def selection(book, sheet, target):
    paths = book.pkg.targets(book.sheets[sheet], "pivotTable")
    index = integer(target, 1, len(paths)) - 1
    table = book.pkg.edit(paths[index])
    definition = book.pkg.targets(paths[index], "pivotCacheDefinition")
    if len(definition) != 1:
        raise ValueError("共有キャッシュを確認してください。")
    return table, book.pkg.edit(definition[0])


def selectors(book, cache):
    identity = cache.find("{*}extLst/{*}ext/{*}pivotCacheDefinition")
    if identity is None or not identity.get("pivotCacheId"):
        return
    for path, tree in book.pkg.trees.items():
        if local(tree) in {"timelineCacheDefinition", "slicerCacheDefinition"}:
            state = tree.find("{*}state")
            if state is None:
                state = tree.find("{*}data/{*}tabular")
            if state is not None and state.get("pivotCacheId") == identity.get("pivotCacheId"):
                yield book.pkg.edit(path), state


def linked(tree):
    return {node.attrib["name"] for node in tree.findall("{*}pivotTables/{*}pivotTable")}


def date_filter(pivot, col, start, end):
    holder = ordered(pivot, "filters", PIVOT_ORDER)
    for node in list(holder):
        if node.get("fld") == str(col):
            if node.get("type") != "dateBetween":
                raise ValueError("他の抽出条件と重複しています。")
            holder.remove(node)
    if start is not None:
        number = max([int(n.attrib["id"]) for n in holder] + [0]) + 1
        node = child(holder, "filter", fld=col, type="dateBetween", evalOrder=-1, id=number)
        conditions = child(child(child(node, "autoFilter", ref="A1"), "filterColumn", colId=0), "customFilters")
        conditions.set("and", "1")
        child(conditions, "customFilter", operator="greaterThanOrEqual", val=start)
        child(conditions, "customFilter", operator="lessThanOrEqual", val=end)
    if not len(holder):
        pivot.remove(holder)
    else:
        holder.set("count", str(len(holder)))


def timeline(book, pivot, col, state, lookup, visible):
    span = state.find("{*}selection")
    days = {value: day_value(value, book.since1904) for value in lookup[col]}
    start = min(days.values()).replace(month=1, day=1)
    end = max(days.values()).replace(day=31, month=12) + timedelta(days=1)
    state.find("{*}bounds").attrib.update({"startDate": timestamp(start), "endDate": timestamp(end)})
    if span is None:
        return
    if state.get("filterType") != "dateBetween":
        raise ValueError("タイムラインの日付範囲を指定し直してください。")
    first, last = (date.fromisoformat(span.attrib[k][:10]) for k in ("startDate", "endDate"))
    date_filter(pivot, col, to_serial(first, book.since1904), to_serial(last, book.since1904))
    visible[col] = {key for key, d in days.items() if first <= d <= last}


def sync(book, pivot, cache, headers, previous, lookup, hidden):
    visible: dict[int, set] = {}
    for tree, state in selectors(book, cache):
        if pivot.get("name") not in linked(tree):
            continue
        col = headers.index(tree.attrib["sourceName"])
        if local(state) == "state":
            timeline(book, pivot, col, state, lookup, visible)
            continue
        items = state.find("{*}items")
        selected = {previous[col][int(n.attrib["x"])] for n in items if flag(n, "s")}
        if len(selected) == len(items):
            selected = set(lookup[col])
        if not selected.intersection(lookup[col]):
            raise ValueError("スライサーの選択項目がなくなります。先に選択を解除してください。")
        hidden[col] = set(lookup[col]) - selected
    for auto in pivot.findall("{*}filters/{*}filter"):
        if auto.get("type") != "dateBetween" or int(auto.attrib["fld"]) not in visible:
            raise ValueError("ピボットの抽出条件をExcelで確認してください。")
    return visible


def sync_items(book, cache, headers, previous, lookup):
    for tree, state in selectors(book, cache):
        if local(state) != "tabular":
            continue
        col = headers.index(tree.attrib["sourceName"])
        items = state.find("{*}items")
        selected = {previous[col][int(n.attrib["x"])] for n in items if flag(n, "s")}
        all_items = len(selected) == len(items)
        items.clear()
        items.set("count", str(len(lookup[col])))
        for value, index in lookup[col].items():
            node = child(items, "i", x=index)
            if all_items or value in selected:
                node.set("s", "1")


def connect(book, tables, tree, value):
    names = {part.strip() for part in value.split(",") if part.strip()}
    found = {p.get("name"): sheet for sheet, p in tables}
    if not names or not names.issubset(found):
        raise ValueError("同じキャッシュを使う連動先の名前を指定してください。")
    old = linked(tree)
    holder = tree.find("{*}pivotTables")
    holder.clear()
    sheets = {s.get("name"): s.get("sheetId") for s in book.root.find("{*}sheets")}
    for name in sorted(names):
        child(holder, "pivotTable", tabId=sheets[found[name]], name=name)
    return old - names


def edit_selector(book, tables, cache, previous, col, value, opts):
    header = cache.find("{*}cacheFields")[col].attrib["name"]
    for tree, state in selectors(book, cache):
        if tree.get("sourceName") != header or (local(state) == "tabular") != (opts["action"] == "slicer"):
            continue
        disconnected = connect(book, tables, tree, opts["links"]) if opts.get("links") else set()
        if local(state) == "tabular":
            choices = set(value.split(",")) if value else {as_value(x) for x in previous[col]}
            if choices - {as_value(x) for x in previous[col]}:
                raise ValueError("スライサーに存在する値を選択してください。")
            for item in state.find("{*}items"):
                selected = as_value(previous[col][int(item.attrib["x"])]) in choices
                item.set("s", str(int(selected)))
        else:
            if value:
                start, end = map(date.fromisoformat, value.split(","))
                if start > end:
                    raise ValueError("タイムラインの開始日と終了日を確認してください。")
                span = ordered(state, "selection", ["selection", "bounds", "extLst"])
                span.attrib.update({"startDate": timestamp(start), "endDate": timestamp(end)})
                state.set("filterType", "dateBetween")
            else:
                discard(state, "selection")
                state.attrib.pop("filterType", None)
        for _, p in tables:
            if p.get("name") in disconnected or p.get("name") in linked(tree):
                for item in p.find("{*}pivotFields")[col].findall("{*}items/{*}item"):
                    item.attrib.pop("h", None)
                if local(state) == "state":
                    date_filter(p, col, None, None)
        return
    raise ValueError("選択した列に対応するスライサーまたはタイムラインがありません。")


def page_filter(pivot, col, previous, value):
    if col in columns(pivot, "row") + columns(pivot, "col"):
        raise ValueError("行・列と別の抽出項目を選択してください。")
    for other in pivot.findall("{*}pageFields/{*}pageField"):
        pivot.find("{*}pivotFields")[int(other.attrib["fld"])].attrib.pop("axis", None)
    discard(pivot, "pageFields")
    field = pivot.find("{*}pivotFields")[col]
    field.set("axis", "axisPage")
    holder = ordered(pivot, "pageFields", PIVOT_ORDER)
    holder.set("count", "1")
    page = child(holder, "pageField", fld=col, hier=-1)
    pivot.find("{*}location").attrib.update({"rowPageCount": "1", "colPageCount": "1"})
    if value:
        discard(field, "items")
        options = child(field, "items", count=len(previous[col]))
        for i, item in enumerate(previous[col]):
            child(options, "item", x=i)
            if as_value(item) == value:
                page.set("item", str(i))
        if "item" not in page.attrib:
            raise ValueError("レポートに存在する値を指定してください。")


def extra(fields, tables, name, **options):
    existing = [n.get("name") for n in fields]
    if name in existing or len(fields) >= 256:
        raise ValueError("計算・グループ用に別の見出しを指定してください。")
    field = child(fields, "cacheField", name=limited(name), databaseField=0, numFmtId=0, **options)
    fields.set("count", str(len(fields)))
    for _, pivot in tables:
        holder = pivot.find("{*}pivotFields")
        child(holder, "pivotField", showAll=0)
        holder.set("count", str(len(holder)))
    return field


def configure(book, sheet, target, value, opts):
    pivot, cache = selection(book, sheet, target)
    fields = cache.find("{*}cacheFields")
    tables = [
        (s, book.pkg.edit(path))
        for s, src in book.sheets.items()
        for path in book.pkg.targets(src, "pivotTable")
        if book.pkg.trees[path].get("cacheId") == pivot.get("cacheId")
    ]
    action = choice(opts["action"], FILTER_ACTIONS)
    headers = [f.get("name") for f in fields if f.get("databaseField", "1") != "0"]
    if action == "calculated":
        label = limited(opts["label"])
        indexes = [i for i, node in enumerate(fields) if node.get("formula") and node.get("name") == label]
        if indexes:
            idx = indexes[0]
            fields[idx].set("formula", value.removeprefix("="))
        else:
            idx = len(fields)
            extra(fields, tables, label, formula=value.removeprefix("="))
        metrics(book, fields, headers, idx)
        from packages.model.src.office_pivot_fields import configure_fields

        configure_fields(book, pivot, dict(value=str(idx + 1), label="合計 " + label))
        return
    col = integer(opts["column"], 1, len(headers)) - 1
    previous = prior_items(fields, book.since1904)
    if action == "page":
        if not previous.get(col):
            from packages.model.src.office_pivot import read_data

            _, rows = read_data(book, cache.find("{*}cacheSource/{*}worksheetSource"))
            previous[col] = list(dict.fromkeys(r[col] for r in rows))
            from packages.model.src.office_pivot import record

            holder = ordered(fields[col], "sharedItems", ["sharedItems", "fieldGroup", "mpMap", "extLst"])
            for item in previous[col]:
                record(holder, item)
        page_filter(pivot, col, previous, value)
    elif action == "number":
        start, end, interval = [dimension(s, -1000000000, 1000000000) for s in value.split(",")]
        discard(fields[col], "fieldGroup")
        group = child(fields[col], "fieldGroup", base=col)
        child(group, "rangePr", autoStart=0, autoEnd=0, startNum=start, endNum=end, groupInterval=interval)
        discard(pivot.find("{*}pivotFields")[col], "items")
        set_axis(pivot, "row", [col])
    elif action == "months":
        if fields[col].find("{*}fieldGroup") is not None:
            raise ValueError("年月のグループが既にあります。")
        start = len(fields)
        for mode, name in (("months", "月"), ("years", "年")):
            field = extra(fields, tables, name + " (" + headers[col] + ")")
            child(child(field, "fieldGroup", base=col), "rangePr", groupBy=mode)
        child(fields[col], "fieldGroup", par=start + 1)
        set_axis(pivot, "row", [start + 1, start])
    else:
        edit_selector(book, tables, cache, previous, col, value, opts)
