"""ローカルの明細からピボットのキャッシュと表示範囲、グラフの系列を同期する。"""

from decimal import Decimal

from lxml import etree as xml

from packages.model.src import office_pivot_fields as setup
from packages.model.src import office_slicer
from packages.model.src.office_book import as_value, positions
from packages.model.src.office_create import address, bounds, child, inline
from packages.model.src.office_elements import WORKBOOK, integer, ordered, part_name
from packages.model.src.office_formula import BLANK, number, string
from packages.model.src.office_package import SHEET, guard, local, q
from packages.model.src.office_styles import format_cells


def totals(values, method):
    nums = [v for k, v in values if k == "number"]
    if method == "count":
        return number(sum(k != "blank" for k, _ in values))
    if method == "countNums":
        return number(len(nums))
    if method not in {"sum", "average", "max", "min", "product"}:
        raise ValueError("ピボットの集計方法が未検証です。")
    if not nums:
        return BLANK
    if method == "average":
        return number(sum(nums) / len(nums))
    if method == "product":
        result = Decimal(1)
        for value in nums:
            result *= value
        return number(result)
    return number(sum(nums) if method == "sum" else min(nums) if method == "min" else max(nums))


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


def cache_data(cache, records, headers, rows, group_columns, since1904):
    fields = cache.find("{*}cacheFields")
    if (
        fields is None
        or len(fields) < len(headers)
        or any((field.get("databaseField", "1") == "0") != (i >= len(headers)) for i, field in enumerate(fields))
    ):
        raise ValueError("集計列とキャッシュの項目数が異なります。")
    cache.set("recordCount", str(len(rows)))
    cache.set("missingItemsLimit", "0")
    cache.set("refreshOnLoad", "1")
    cache.attrib.pop("refreshedBy", None)
    cache.attrib.pop("refreshedDate", None)
    lookup = {}
    for i, field in enumerate(fields):
        if i >= len(headers):
            continue
        dates = (
            field.find('{*}sharedItems[@containsDate="1"]') is not None
            or field.find("{*}fieldGroup[@par]") is not None
        )
        field.set("name", headers[i])
        values = [row[i] for row in rows]
        shared = field.find("{*}sharedItems")
        if shared is not None:
            field.remove(shared)
        shared = xml.Element(q(xml.QName(cache).namespace, "sharedItems"))
        field.insert(0, shared)
        nums = [v for k, v in values if k == "number"]
        if dates:
            setup.date_bounds(shared, [setup.day_value(value, since1904) for value in values])
        elif nums:
            shared.attrib.update({"containsNumber": "1", "minValue": str(min(nums)), "maxValue": str(max(nums))})
            if len(nums) == len(values):
                shared.attrib.update({"containsSemiMixedTypes": "0", "containsString": "0"})
            if all(v == int(v) for v in nums):
                shared.set("containsInteger", "1")
        if BLANK in values:
            shared.set("containsBlank", "1")
        if dates or i in group_columns or len(nums) != len(values):
            lookup[i] = {value: n for n, value in enumerate(dict.fromkeys(values))}
            shared.set("count", str(len(lookup[i])))
            for value in lookup[i]:
                if dates:
                    child(shared, "d", v=setup.timestamp(setup.day_value(value, since1904)))
                else:
                    record(shared, value)
    for node in list(records):
        if local(node) == "r":
            records.remove(node)
    records.set("count", str(len(rows)))
    for row in rows:
        item = child(records, "r")
        for i, value in enumerate(row):
            if i in lookup:
                child(item, "x", v=lookup[i][value])
            else:
                record(item, value)
    return lookup


def put_grid(book, sheet, location, grid):
    first, col, end, last = bounds(location.attrib["ref"])
    rows, cols = len(grid), len(grid[0])
    if rows * cols > 20000:
        raise ValueError("集計結果が大きすぎます。")
    for i in range(max(rows, end - first + 1)):
        for j in range(max(cols, last - col + 1)):
            target = (sheet, address(first + i, col + j))
            if (first + i > end or col + j > last) and target in book.values or target in book.formulas:
                raise ValueError("集計先に明細または数式があります。")
            value = grid[i][j] if i < rows and j < cols else BLANK
            if value == book.values.get(target, BLANK):
                continue
            cell = book.ensure_cell(target)
            for node in list(cell):
                cell.remove(node)
            cell.attrib.pop("t", None)
            inline(cell, value[1])
            book.values[target] = value
    location.set("ref", address(first, col) + ":" + address(first + rows - 1, col + cols - 1))


def filter_rows(pivot, rows, mapped, hidden, visible, axes):
    records = []
    for n, row in enumerate(rows):
        keys = {i: mapped[i][n] if i in mapped else row[i] for i in set(axes) | set(hidden) | set(visible)}
        if any(keys[i] in skipped for i, skipped in hidden.items()) or any(
            keys[i] not in allowed for i, allowed in visible.items()
        ):
            continue
        records.append((tuple(keys[i] for i in axes), row))
    return records


def layout(pivot, role, indices, ordinals, folded, keys, grand):
    rows = []
    output = pivot.find("{*}" + role + "Items")
    output.clear()

    def visit(parent, values):
        depth = len(parent)
        if depth == len(indices):
            return
        col = indices[depth]
        groups: dict[tuple, list] = {}
        for item in values:
            groups.setdefault(item[depth], []).append(item)
        for val in sorted(groups, key=lambda v: ordinals[col][v]):
            item = child(output, "i")
            if depth:
                item.set("r", str(depth))
            child(item, "x", v=ordinals[col][val])
            key = parent + (val,)
            rows.append(key)
            if val not in folded.get(col, ()):
                visit(key, groups[val])

    if indices:
        visit((), keys)
    if indices and grand:
        child(child(output, "i", t="grand"), "x")
        rows.append(())
    elif not rows:
        child(output, "i")
        rows.append(())
    output.set("count", str(len(output)))
    return rows


def summaries(book, fields, headers, field, groups):
    method = field.get("subtotal", "sum")
    column = int(field.attrib["fld"])
    metric = setup.metrics(book, fields, headers, column)
    results = {}

    def result(a, b):
        key = a, b
        if key not in results:
            records = groups.get(key, [])
            results[key] = metric(records) if metric else totals([record[column] for record in records], method)
        return results[key]

    return result


def refresh_table(book, sheet, pivot, source, lookup, previous, mapped, cache, headers):
    measures = pivot.findall("{*}dataFields/{*}dataField")
    location = pivot.find("{*}location")
    rows, cols = setup.columns(pivot, "row"), setup.columns(pivot, "col")
    if (
        len(cols) > 1
        or len(rows) > 5
        or any(i < 0 or i not in lookup for i in rows + cols)
        or len(measures) != 1
        or location is None
        or not rows + cols
    ):
        raise ValueError("集計軸または複数の測定値をExcelで確認してください。")
    field = measures[0]
    show = field.get("showDataAs", "normal")
    if show not in {"normal", "percentOfTotal", "percentOfRow", "percentOfCol", "runTotal"}:
        raise ValueError("表示方法が未検証です。")
    state = setup.axis_state(pivot, previous, lookup)
    hidden, folded, pages, selected = state
    visible = office_slicer.sync(book, pivot, cache, headers, previous, lookup, hidden)
    ordinals = setup.items(pivot, lookup, state)
    data = filter_rows(pivot, source, mapped, hidden, visible, rows + cols)
    groups: dict[tuple, list] = {}
    row_keys = set()
    col_keys = set()
    for axes, line in data:
        r, c = axes[: len(rows)], axes[len(rows) :]
        row_keys.add(r)
        col_keys.add(c)
        for level in range(len(r) + 1):
            for label in (c, ()) if c else ((),):
                groups.setdefault((r[:level], label), []).append(line)
    row_labels = layout(pivot, "row", rows, ordinals, folded, row_keys, pivot.get("rowGrandTotals", "1") != "0")
    col_labels = layout(pivot, "col", cols, ordinals, folded, col_keys, pivot.get("colGrandTotals", "1") != "0")
    if (len(row_labels) + 2) * (len(col_labels) + 1) > 20000:
        raise ValueError("ピボットの組み合わせが上限を超えます。")
    top, left, _, _ = bounds(location.attrib["ref"])
    caption = string(field.get("name", "合計"))
    data_start = 1
    if not cols:
        grid = [[string("行ラベル"), caption]]
    else:
        grid = [
            [caption, string("列ラベル")] + [BLANK] * (len(col_labels) - 1),
            [string("行ラベル") if rows else BLANK] + [key[-1] if key else string("総計") for key in col_labels],
        ]
        data_start = 2
    location.set("firstDataRow", str(data_start))
    result = summaries(book, cache.find("{*}cacheFields"), headers, field, groups)
    running: dict[tuple, Decimal] = {}
    for key in row_labels:
        line = [key[-1] if key else string("総計") if rows else caption]
        for label in col_labels:
            value = result(key, label)
            if (
                key
                and len(key) < len(rows)
                and pivot.find("{*}pivotFields")[rows[len(key) - 1]].get("defaultSubtotal") == "0"
            ):
                value = BLANK
            if show.startswith("percentOf") and value != BLANK:
                total = result(key if show == "percentOfRow" else (), label if show == "percentOfCol" else ())
                if not total[1]:
                    raise ValueError("ピボットにゼロ除算が生じます。")
                value = number(value[1] / total[1])
            elif show == "runTotal" and key and value[1] is not None:
                bucket = (key[:-1], label)
                running[bucket] = running.get(bucket, 0) + value[1]
                value = number(running[bucket])
            line.append(value)
        grid.append(line)
    put_grid(book, sheet, location, grid)
    if pages:
        if len(pages) > 1 or top <= 2:
            raise ValueError("集計の上に抽出欄用の2行を空けてください。")
        col = next(iter(pages))
        label = address(top - 2, left)
        title = string(headers[col])
        if book.values.get((sheet, label), title) != title:
            raise ValueError("集計の上の抽出欄が別の値と重なります。")
        book.put((sheet, label), headers[col], "text")
        book.put((sheet, address(top - 2, left + 1)), as_value(selected.get(col, string("(すべて)"))), "text")
        book.pkg.inputs.discard((sheet, label))
        book.pkg.inputs.discard((sheet, address(top - 2, left + 1)))
    if field.get("numFmtId"):
        code = book.formats.get(int(field.get("numFmtId")))
        if code:
            start = address(top + data_start, left + 1)
            last = address(top + len(grid) - 1, left + len(grid[0]) - 1)
            area = start + ":" + last
            if any(book.format_code((sheet, cell)) != code for row in positions(area) for cell in row):
                format_cells(book, sheet, area, code, {})
    guard(book.pkg.start)


def refresh(book):
    pkg = book.pkg
    pivots: dict[str, list[tuple]] = {}
    for sheet, source in book.sheets.items():
        for target in pkg.targets(source, "pivotTable"):
            table = pkg.edit(target)
            pivots.setdefault(table.get("cacheId"), []).append((sheet, table))
    for ref in book.root.findall("{*}pivotCaches/{*}pivotCache"):
        kind, path = pkg.links[pkg.main][ref.get(book.rid)]
        if kind != "pivotCacheDefinition":
            raise ValueError("集計定義と関連先が不一致です。")
        cache = pkg.edit(path)
        tables = pivots.pop(ref.get("cacheId"), [])
        if not tables:
            raise ValueError("未使用のピボットキャッシュがあります。")
        headers, rows = read_data(book, cache.find("{*}cacheSource/{*}worksheetSource"))
        records = pkg.targets(path, "pivotCacheRecords")
        if len(records) != 1:
            raise ValueError("内部キャッシュの件数が不正です。")
        fields = cache.find("{*}cacheFields")
        previous = setup.prior_items(fields, book.since1904)
        indices = {
            i
            for _, t in tables
            for i, field in enumerate(t.find("{*}pivotFields"))
            if field.get("axis") or field.find("{*}items") is not None
        }
        for _, t in tables:
            indices.update(setup.columns(t, "row") + setup.columns(t, "col"))
        for tree, state in office_slicer.selectors(book, cache):
            i = headers.index(tree.attrib["sourceName"])
            indices.add(i)
            if local(state) == "state":
                fields[i].find("{*}sharedItems").set("containsDate", "1")
        lookup = cache_data(cache, pkg.edit(records[0]), headers, rows, indices, book.since1904)
        mapped = setup.groups(book, fields, rows, lookup)
        for sheet, table in tables:
            refresh_table(book, sheet, table, rows, lookup, previous, mapped, cache, headers)
        office_slicer.sync_items(book, cache, headers, previous, lookup)
    if pivots:
        raise ValueError("参照するピボットキャッシュがありません。")


def configure(book, sheet, target, options):
    table, cache = office_slicer.selection(book, sheet, target)
    if "area" in options:
        source = cache.find("{*}cacheSource/{*}worksheetSource")
        source.attrib.clear()
        if options["area"] in book.tables:
            source.set("name", options["area"])
        else:
            source.attrib.update({"sheet": options["source"], "ref": options["area"]})
    setup.configure_fields(book, table, options)


def definition_for(book, source, data, headers):
    pkg = book.pkg
    namespace = book.x
    caches = book.root.find("{*}pivotCaches")
    if caches is None:
        caches = ordered(pkg.edit(pkg.main), "pivotCaches", WORKBOOK)
    for item in caches:
        _, path = pkg.links[pkg.main][item.get(book.rid)]
        tree = pkg.trees[path]
        target = tree.find("{*}cacheSource/{*}worksheetSource")
        if target is not None and (
            target.get("name") == data or (target.get("sheet"), target.get("ref")) == (source, data)
        ):
            return path, item.attrib["cacheId"], len(tree.find("{*}cacheFields"))
    idx = 1 + max((int(n.attrib["cacheId"]) for n in caches), default=0)
    cache = xml.Element(
        q(namespace, "pivotCacheDefinition"),
        nsmap={None: namespace, "r": pkg.namespaces["r"]},
        createdVersion="6",
        refreshedVersion="6",
        minRefreshableVersion="3",
    )
    src = child(cache, "cacheSource", type="worksheet")
    if data in book.tables:
        child(src, "worksheetSource", name=data)
    else:
        child(src, "worksheetSource", sheet=source, ref=data)
    cols = child(cache, "cacheFields", count=len(headers))
    for ref in headers:
        child(cols, "cacheField", name=as_value(book.values.get((source, ref), BLANK)))
    definition = part_name(pkg, "pivotCache/", "pivotCacheDefinition")
    identifier = pkg.attach(
        pkg.main, definition, cache, SHEET + "pivotCacheDefinition+xml", "pivotCacheDefinition"
    )
    child(caches, "pivotCache", cacheId=idx).set(book.rid, identifier)
    record_path = part_name(pkg, "pivotCache/", "pivotCacheRecords")
    rec = xml.Element(q(namespace, "pivotCacheRecords"), nsmap={None: namespace})
    cache.set(
        book.rid, pkg.attach(definition, record_path, rec, SHEET + "pivotCacheRecords+xml", "pivotCacheRecords")
    )
    return definition, str(idx), len(headers)


def create(book, sheet, origin, options):
    pkg = book.pkg
    namespace = book.x
    data = options["area"]
    if data in book.tables:
        source, ref, _, _ = book.tables[data]
    else:
        source, ref = options["source"], data
    headers = positions(ref, 250000)[0]
    row = int(options["row"]) - 1
    field = int(options["value"]) - 1
    if source not in book.sheets or not 0 <= row < len(headers) or not 0 <= field < len(headers) or row == field:
        raise ValueError("ピボットの行と値に異なる列を選んでください。")
    a, b = coords_for_origin(origin)
    if (sheet, origin) in book.values or (sheet, address(a, b + 1)) in book.values:
        raise ValueError("空の集計先を選んでください。")
    definition, idx, count = definition_for(book, source, data, headers)
    names = {p.get("name") for p in pkg.trees.values() if local(p) == "pivotTableDefinition"}
    title = next(f"集計{i}" for i in range(1, len(names) + 2) if f"集計{i}" not in names)
    pivot = xml.Element(
        q(namespace, "pivotTableDefinition"),
        nsmap={None: namespace},
        name=title,
        cacheId=str(idx),
        dataCaption="値",
        createdVersion="6",
        updatedVersion="6",
    )
    child(
        pivot, "location", ref=origin + ":" + address(a, b + 1), firstHeaderRow=1, firstDataRow=1, firstDataCol=1
    )
    fields = child(pivot, "pivotFields", count=count)
    for i in range(count):
        item = child(fields, "pivotField", showAll=0)
        if i == row:
            item.set("axis", "axisRow")
        if i == field:
            item.set("dataField", "1")
    child(child(pivot, "rowFields", count=1), "field", x=row)
    child(pivot, "rowItems")
    child(child(pivot, "colItems", count=1), "i")
    child(
        child(pivot, "dataFields", count=1),
        "dataField",
        name="集計値",
        fld=field,
        subtotal=options.get("aggregate", "sum"),
    )
    table_path = part_name(pkg, "pivotTables/", "pivotTable")
    pkg.attach(book.sheets[sheet], table_path, pivot, SHEET + "pivotTable+xml", "pivotTable")
    pkg.link(table_path, definition, "pivotCacheDefinition")


def coords_for_origin(origin):
    r, c, _, _ = bounds(origin)
    return r, c


def verify_values(book):
    if book.root.find("{*}pivotCaches") is None:
        return
    from packages.model.src.office_book import Book
    from packages.model.src.office_package import Package

    duplicate = Book(Package(book.pkg.raw, book.pkg.format))
    duplicate.evaluate(explicit=True)
    refresh(duplicate)
    for tab, source in duplicate.sheets.items():
        for path in duplicate.pkg.targets(source, "pivotTable"):
            pivot = duplicate.pkg.trees[path]
            region = pivot.find("{*}location").attrib["ref"]
            if region != book.pkg.trees[path].find("{*}location").attrib["ref"]:
                raise ValueError("ピボットの集計範囲が変わります。再集計を確定してください。")
            for row in positions(region, 20000):
                for ref in row:
                    key = tab, ref
                    old = book.values.get(key, BLANK)
                    actual = duplicate.values.get(key, BLANK)
                    if old != actual and ("number" in (old[0], actual[0]) or key in book.formulas):
                        raise ValueError("ピボットの金額が最新ではありません。再集計を確定してください。")


def information(book, sheet, target, options):
    pivot, cache = office_slicer.selection(book, sheet, target)
    src = cache.find("{*}cacheSource/{*}worksheetSource")
    region = src.get("name") or src.get("sheet") + "!" + src.get("ref")
    headers, rows = read_data(book, src)
    details = []
    text = [
        pivot.get("name") + "　集計元 " + region,
        "　".join(f"{i + 1} {h}" for i, h in enumerate(headers)),
        "　".join(
            f"{label} " + ",".join(str(n + 1) for n in setup.columns(pivot, k))
            for k, label in (("row", "行"), ("col", "列"))
        ),
    ]
    for tree, _ in office_slicer.selectors(book, cache):
        text.append(tree.get("name") + "　連動先 " + "、".join(sorted(office_slicer.linked(tree))))
    try:
        verify_values(book)
        status = "再集計と保存済みの値が一致"
    except ValueError as exc:
        status = "保存済みの値のみ　" + str(exc)
    text.append(status)
    if options.get("column"):
        sheet_name, area = (
            book.tables[src.get("name")][:2]
            if src.get("name") in book.tables
            else (src.get("sheet"), src.get("ref"))
        )
        references = positions(area, 250000)[1:]
        index = integer(options["column"], 1, len(headers)) - 1
        for refs, row in zip(references[: len(rows)], rows, strict=True):
            if as_value(row[index]) != options.get("item"):
                continue
            if any(book.hidden_position((sheet_name, ref)) for ref in refs):
                continue
            details.append("\t".join(as_value(x) for x in row))
            if len(details) == 50:
                break
    return {"source": "\n".join(text + details)[:32767], "status": status, "shown": len(details)}
