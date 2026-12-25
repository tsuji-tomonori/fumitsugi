"""現在の公開版の検証済み表を、表示用の根拠だけへ投影する。内部式・非表示値は渡さない。"""

import hashlib
import json
import re

from packages.backend.src import native_review, spreadsheet
from packages.backend.src.errors import Problem
from packages.model.src import spreadsheet_chart as charts
from packages.model.src import spreadsheet_data_table as data
from packages.model.src import spreadsheet_pivot as pivots
from packages.model.src.spreadsheet_display import display

INTERNAL = re.compile(r"<!--(?:表計算|グラフ):[0-9a-f]{32}/[a-zA-Z0-9_-]{1,64}-->")


def fixed_publication(doc, revision):
    """現在の公開ポインタと版の所属・状態を照合する。状態未登録の旧公開版だけは許容する。"""
    return bool(
        revision
        and revision.get("id") == doc.get("published")
        and revision.get("id") != doc.get("draft")
        and revision.get("document") == doc.get("id")
        and revision.get("status", "公開済み") == "公開済み"
    )


def public_text(sections):
    return [{"heading": INTERNAL.sub("", s["heading"]), "text": INTERNAL.sub("", s["text"])} for s in sections]


def book_for(objects, revision):
    body = spreadsheet.load_body(objects, revision["id"])
    native = spreadsheet.read_revision_data(body, revision["document"], revision.get("spreadsheet_digest"))
    native_review.verify_derivation(native, body, revision)
    return body, native if revision.get("native_derivation") else None


def quote(
    section,
    table,
    sheet,
    kind,
    row,
    col,
    text,
    *,
    target=None,
    source_range=None,
    cell_range=None,
    source_sheet=None,
):
    return {
        "section": section,
        "text": INTERNAL.sub("", text),
        "native": {
            "kind": kind,
            "table": table["id"],
            "sheet": sheet["id"],
            "range": (cell_range or data.cell_address(row, col)) if kind != "chart" else None,
            "source_range": source_range,
            "source_sheet": source_sheet["id"] if source_sheet else None,
            "source_sheet_name": source_sheet["name"] if source_sheet else None,
            "row": row,
            "column": col,
            "target": target,
        },
    }


def sheet_quotes(table, sheet, section):
    rows, cols = data.visible_rows(sheet), [c for c, item in enumerate(sheet["columns"]) if not item.get("hidden")]
    values = data.cells(sheet)
    results, overlay = pivots.observations(sheet, table)

    def label(r, c):
        cell = values.get((r, c))
        return display(cell) if cell and r in rows and c in cols and (r, c) not in covered else ""

    def describe(r, c):
        top, left, detail = (rows[0] if rows else 0), (cols[0] if cols else 0), ""
        for named in sheet.get("data_tables", []):
            r1, r2, c1, c2 = data.bounds(sheet, named)
            if r1 <= r <= r2 and c1 <= c <= c2:
                top, left, detail = r1, c1, named["name"]
                break
        row_header = label(r, left) if c != left else ""
        col_header = label(top, c) if r != top else ""
        return " / ".join(filter(None, [table["name"], sheet["name"], detail, row_header, col_header]))

    # 結合領域は左上の表示セルだけ。隠れた原本や内部式への逆参照は作らない。
    rm, cm = data.indices(sheet)
    covered, ranges = set(), {}
    for m in sheet.get("merges", []):
        r1, r2, c1, c2 = rm[m["first_row"]], rm[m["last_row"]], cm[m["first_column"]], cm[m["last_column"]]
        ranges[(r1, c1)] = range_label((r1, r2, c1, c2))
        covered.update((r, c) for r in range(r1, r2 + 1) for c in range(c1, c2 + 1) if (r, c) != (r1, c1))
    for (r, c), item in sorted(values.items()):
        if r not in rows or c not in cols or (r, c) in covered:
            continue
        if (value := display(item)) and (item.get("result") or item.get("input") or {}).get("kind") != "error":
            yield quote(
                section,
                table,
                sheet,
                "cell",
                r,
                c,
                f"{describe(r, c)} {ranges.get((r, c), data.cell_address(r, c))}: {value}",
                cell_range=ranges.get((r, c)),
            )
    for pivot in sheet.get("pivot_views", []):
        result = results[pivot["id"]]
        if result["error"] or not safe_pivot(sheet, pivot, result, table):
            continue
        target = pivot["destination"]
        r, c = rm[target["row"]], cm[target["column"]]
        for i, line in enumerate(result["matrix"], 1):
            for j, item in enumerate(line[1:], 1):
                pos = (r + i, c + j)
                if pos[0] not in rows or pos[1] not in cols or pos not in overlay or item["kind"] == "error":
                    continue
                value = pivots.text(item)
                text = f"{table['name']} / {sheet['name']} / ピボット / 行{pivots.text(line[0])} / 列{result['headers'][j]}: {value}（集計対象 {len(result['included'])}/{result['total']}行・{scope_label(pivot)}）"
                yield quote(
                    section,
                    table,
                    sheet,
                    "pivot",
                    *pos,
                    text,
                    target=pivot["id"],
                    source_range=range_label(pivots.source_bounds(sheet, pivot, table)),
                    source_sheet=pivots.source_sheet(sheet, pivot, table),
                )


def scope_label(config):
    return "表示行のみ" if config["scope"] == "visible" else "全行"


def safe_pivot(sheet, pivot, result, table=None):
    sheet = pivots.source_sheet(sheet, pivot, table)
    if sheet.get("hidden"):
        return False
    visible = {sheet["rows"][r]["id"] for r in data.visible_rows(sheet)}
    first_row = pivots.source_bounds(sheet, pivot)[0]
    return (
        sheet["rows"][first_row]["id"] in visible
        and set(result["included"]) <= visible
        and all(not sheet["columns"][c].get("hidden") for c in result["source_columns"])
    )


def range_label(bounds):
    top, bottom, left, right = bounds
    first, last = data.cell_address(top, left), data.cell_address(bottom, right)
    return first if first == last else first + ":" + last


def chart_bounds(sheet, chart, table=None):
    if chart.get("pivot"):
        p = next(item for item in sheet["pivot_views"] if item["id"] == chart["pivot"])
        return pivots.source_bounds(sheet, p, table)
    rect = data.table(sheet, chart["named"])["range"] if chart.get("named") else chart["range"]
    return data.bounds(sheet, {"range": rect})


def safe_chart(sheet, chart, table=None):
    if chart.get("pivot"):
        p = next(item for item in sheet["pivot_views"] if item["id"] == chart["pivot"])
        result = pivots.compute(sheet, {**p, "scope": chart["scope"]}, table)
        return safe_pivot(sheet, p, result, table)
    top, bottom, left, right = chart_bounds(sheet, chart, table)
    visible = set(data.visible_rows(sheet))
    return (
        top in visible
        and (chart["scope"] == "visible" or set(range(top, bottom + 1)) <= visible)
        and not any(sheet["columns"][c].get("hidden") for c in range(left, right + 1))
    )


def projections(book):
    if not book:
        return
    tables = {t["id"]: t for t in book["tables"]}
    for place in book["placements"]:
        table = tables[place["table"]]
        for sheet in table["sheets"]:
            if sheet.get("hidden"):
                continue
            yield from sheet_quotes(table, sheet, place["section"])
    by_chart = {chart["id"]: chart for chart in book.get("chart_views", [])}
    for place in book.get("chart_placements", []):
        chart = by_chart[place["chart"]]
        result = charts.observation(book, chart)
        if result["error"]:
            continue
        table = tables[chart["table"]]
        sheet = next(s for s in table["sheets"] if s["id"] == chart["sheet"])
        if sheet.get("hidden") or not safe_chart(sheet, chart, table):
            continue
        basis = (
            pivots.source_sheet(sheet, next(p for p in sheet["pivot_views"] if p["id"] == chart["pivot"]), table)
            if chart.get("pivot")
            else sheet
        )
        for i, row in enumerate(result["items"]):
            for j, value in enumerate(row["values"]):
                if value is None:
                    continue
                series = result["series"][j]["name"]
                text = f"{table['name']} / {sheet['name']} / {chart['title']} / {row['label']} / {series}: {value} {chart['unit']}（{scope_label(chart)}）".strip()
                yield quote(
                    place["section"],
                    table,
                    sheet,
                    "chart",
                    i,
                    j,
                    text,
                    target=chart["id"],
                    source_range=range_label(chart_bounds(sheet, chart, table)),
                    source_sheet=basis,
                )


def available(objects, revision):
    try:
        return book_for(objects, revision)
    except Problem:
        return None, None


def index_receipt(items):
    """巨大な表示文字列を二重保存せず、再索引対象と確定した候補全量の指紋を記録。"""
    digest = hashlib.sha256()
    for item in items:
        digest.update(json.dumps(item, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())
        digest.update(b"\n")
    return {"version": 1, "count": len(items), "digest": digest.hexdigest()}
