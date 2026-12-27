"""グラフの系列・図形を同じ版の明細または集計から生成する。"""

import math
import re

try:
    from . import spreadsheet_data_table as data
    from . import spreadsheet_limits as limits
    from . import spreadsheet_pivot as pivot
except ImportError:
    import spreadsheet_data_table as data
    import spreadsheet_limits as limits
    import spreadsheet_pivot as pivot

KINDS = ("bar", "horizontal", "stacked", "line", "pie", "area", "scatter")
PALETTE = ("#2458b8", "#bc4a1a", "#127761", "#793ab0", "#9a6300", "#a12f62")
POINTS = limits.CHART_POINTS


class ChartInputError(ValueError):
    """A rejected chart field, rather than the source workbook or observation."""

    def __init__(self, field, message):
        super().__init__(message)
        self.field = field


def validate(chart):
    if (
        chart["kind"] not in KINDS
        or chart["scope"] not in ("all", "visible")
        or chart["orientation"] not in ("columns", "rows")
    ):
        raise ValueError("グラフの種類・読取方向・対象を確認してください。")
    if sum(bool(chart.get(key)) for key in ("range", "named", "pivot")) != 1:
        raise ValueError("グラフの元範囲を一つ指定してください。")
    if not chart["title"].strip() or not chart["alt"].strip():
        raise ValueError("タイトルと代替説明を入力してください。")
    if not 1 <= len(chart["series"]) <= 6:
        raise ValueError("系列は1〜6件です。")
    if any(not s["name"].strip() or not s["field"] for s in chart["series"]):
        raise ValueError("系列の名前と参照列を指定してください。")
    for key, maximum in (("title", 200), ("alt", 500), ("unit", 50), ("x_label", 200), ("y_label", 200)):
        if len(chart[key]) > maximum:
            raise ChartInputError(key, "タイトル・代替説明・軸名・単位の文字数を確認してください。")
    for key, minimum, maximum in (("width", 240, 1200), ("height", 180, 900)):
        if not minimum <= chart[key] <= maximum:
            raise ChartInputError(key, "グラフの寸法を確認してください。")
    seen = set()
    for i, series in enumerate(chart["series"]):
        if (
            len(series["name"]) > 200
            or not re.fullmatch(r"#[0-9A-Fa-f]{6}", series["color"])
            or series["stroke"] not in ("solid", "dash", "dot")
            or series["marker"] not in ("circle", "square", "none")
        ):
            raise ValueError("系列の色・線種・マーカーを確認してください。")
        if series["field"] in seen:
            raise ChartInputError(f"series-{i}", "系列の参照が重複しています。")
        seen.add(series["field"])
    if not chart["category"]:
        raise ValueError("項目またはX軸を指定してください。")
    if chart["category"] in seen:
        raise ChartInputError("category", "項目・系列には別の参照を指定してください。")
    for axis in ("x", "y"):
        low, high = chart.get(axis + "_min"), chart.get(axis + "_max")
        for key, value in ((axis + "_min", low), (axis + "_max", high)):
            if value is not None and (not math.isfinite(value) or abs(value) > 10**15):
                raise ChartInputError(key, "軸範囲の下限・上限を確認してください。")
        if low is not None and high is not None and low >= high:
            raise ChartInputError(axis + "_max", "軸範囲の下限・上限を確認してください。")
    if chart["kind"] == "pie" and len(chart["series"]) != 1:
        raise ChartInputError("series-1", "円グラフは1系列を指定してください。")
    if chart["kind"] == "pie":
        for key in ("x_min", "x_max", "y_min", "y_max"):
            if chart.get(key) is not None:
                raise ChartInputError(key, "円グラフに数値軸範囲は指定できません。")
    if chart["kind"] != "scatter":
        for key in ("x_min", "x_max"):
            if chart.get(key) is not None:
                raise ChartInputError(key, "数値X軸の範囲指定は散布図で利用できます。")


def sheet_for(book, chart):
    table = next((t for t in book["tables"] if t["id"] == chart["table"]), None)
    if not table:
        raise ValueError("元の表が削除されています。")
    sheet = next((s for s in table["sheets"] if s["id"] == chart["sheet"]), None)
    if not sheet:
        raise ValueError("元シートが削除されています。")
    return sheet


def raw_grid(sheet, chart, table=None, *, preview=None, legacy_labels=False):
    if chart.get("pivot"):
        p = next((item for item in sheet.get("pivot_views", []) if item["id"] == chart["pivot"]), None)
        if not p:
            raise ValueError("元のピボットを確認してください。")
        cached = (
            preview[1]
            if preview is not None and preview[0] is sheet
            else pivot.observations(sheet, table, legacy_labels=legacy_labels)[0]
        )
        original = cached[p["id"]]
        if original.get("error"):
            raise ValueError("集計を更新してください: " + original["error"])
        if chart["scope"] != p["scope"]:
            p = {**p, "scope": chart["scope"]}
            result = pivot.compute(sheet, p, table, legacy_labels=legacy_labels)
        else:
            # The validated observation already contains the identical matrix for this scope.
            result = original
        # 行小計・総計を二重に合算しない。軸なしは唯一の総計を使う。
        matrix = result["matrix"]
        if p["row_depth"]:
            matrix = [r for r in matrix if r[0]["value"] != "総計" and not r[0]["value"].endswith(" 小計")]
        # 各列集計を明示的な系列候補とする。列総計を選ぶこともできる。
        headers = result["headers"] if legacy_labels else result["field_headers"]
        field_ids = ["p:label"] + [f"p:{header}" for header in headers[1:]]
        if len(set(field_ids)) != len(field_ids):
            raise ValueError("集計系列名が重複しています。ピボットの項目を確認してください。")
        return field_ids, result["headers"], matrix
    rect = data.table(sheet, chart["named"])["range"] if chart.get("named") else chart["range"]
    r1, r2, c1, c2 = data.bounds(sheet, {"range": rect})
    index = data.cells(sheet)
    visible = set(data.visible_rows(sheet)) if chart["scope"] == "visible" else set(range(r1, r2 + 1))

    def value(r, c):
        return data.visible_value(index.get((r, c), {}))

    cols = list(range(c1, c2 + 1))
    rows = [r for r in range(r1 + 1, r2 + 1) if r in visible]
    if chart["orientation"] == "rows":
        return (
            [sheet["rows"][r]["id"] for r in [r1, *rows]],
            [caption(value(r, c1)) for r in [r1, *rows]],
            [[value(r, c) for r in [r1, *rows]] for c in cols[1:]],
        )
    return (
        [sheet["columns"][c]["id"] for c in cols],
        [caption(value(r1, c)) for c in cols],
        [[value(r, c) for c in cols] for r in rows],
    )


def caption(value):
    if value.get("empty"):
        return "該当なし"
    if value["kind"] == "blank":
        return "空欄"
    return pivot.text(value)


def fields(book, chart):
    sheet = sheet_for(book, chart)
    table = next(t for t in book["tables"] if t["id"] == chart["table"])
    ids, labels, _ = raw_grid(sheet, chart, table)
    return list(zip(ids, labels, strict=True))


def compute(book, chart, *, preview=None, legacy_labels=False):
    validate(chart)
    sheet = sheet_for(book, chart)
    table = next(t for t in book["tables"] if t["id"] == chart["table"])
    ids, _, rows = raw_grid(sheet, chart, table, preview=preview, legacy_labels=legacy_labels)
    selected = [chart["category"], *(s["field"] for s in chart["series"])]
    if any(field not in ids for field in selected):
        raise ValueError("参照列・行・集計系列が見つかりません。")
    pos = [ids.index(key) for key in selected]
    if len(rows) * len(chart["series"]) > POINTS:
        raise ValueError("グラフの点数が1,000を超えました。範囲を絞ってください。")
    items = []
    issues = []
    for row in rows:
        x = row[pos[0]]
        if chart["kind"] == "scatter" and x["kind"] != "number":
            if x["kind"] != "blank":
                issues.append("散布図のX値が数値ではありません。")
            continue
        values = []
        for col in pos[1:]:
            source = row[col]
            if source["kind"] == "number":
                v = source["value"]
                if chart["kind"] == "pie" and v < 0:
                    raise ValueError("円グラフには負値を使えません。")
                values.append(v)
            else:
                if source["kind"] != "blank":
                    issues.append("系列に文字列またはエラーがあります（欠測として表示）。")
                values.append(None)
        items.append(
            {"label": caption(x), "x": x["value"] if chart["kind"] == "scatter" else None, "values": values}
        )
    if not items or not any(v is not None for row in items for v in row["values"]):
        raise ValueError("表示できる数値データがありません。")
    if chart["kind"] == "pie" and sum(row["values"][0] or 0 for row in items) == 0:
        raise ValueError("円グラフの合計が0です。")
    return {"items": items, "series": chart["series"], "warnings": sorted(set(issues))}


def geometry(chart, result):
    # 実寸と同じ比で作るviewBox。全ての図形座標は有限の数値だけ。
    width, height = 640, 360
    left, top, right, bottom = 64, 30, 600, 295
    items, series = result["items"], result["series"]
    if chart["kind"] == "horizontal" and len(items) <= 20:
        # 11px の全角文字幅を基準に、左の軸名と項目名を分離する。
        left = max(left, min(250, 35 + 11 * max(len(row["label"]) for row in items)))
    cw, ch = right - left, bottom - top
    shapes = []

    def add(tag, attrs, tooltip=None):
        shapes.append((tag, {key: str(value) for key, value in attrs.items()}, tooltip))

    def point_label(i, j, v):
        return f"{series[j]['name']} / {items[i]['label']}: {v} {chart['unit']}".strip()

    def visual(j, i=0):
        s = series[j]
        color = PALETTE[i % len(PALETTE)] if chart["kind"] == "pie" else s["color"]
        return color, {"solid": "", "dash": "8 4", "dot": "2 4"}[s["stroke"]]

    kind = chart["kind"]
    if kind == "pie":
        total = sum(row["values"][0] or 0 for row in items)
        angle = -math.pi / 2
        for i, row in enumerate(items):
            v = row["values"][0]
            if v is None or v == 0:
                continue
            end = angle + 2 * math.pi * v / total
            color, _ = visual(0, i)
            if v == total:
                add("circle", {"cx": 320, "cy": 165, "r": 130, "fill": color}, point_label(i, 0, v))
            else:
                path = f"M320 165 L{320 + 130 * math.cos(angle)} {165 + 130 * math.sin(angle)} A130 130 0 {int(end - angle > math.pi)} 1 {320 + 130 * math.cos(end)} {165 + 130 * math.sin(end)} Z"
                add(
                    "path",
                    {"d": path, "fill": color, "stroke": "currentColor", "stroke-width": 1},
                    point_label(i, 0, v),
                )
            if chart["labels"]:
                mid = (angle + end) / 2
                add(
                    "text",
                    {
                        "x": 320 + 100 * math.cos(mid),
                        "y": 165 + 100 * math.sin(mid),
                        "fill": "currentColor",
                        "text-anchor": "middle",
                        "font-size": 12,
                    },
                    point_label(i, 0, v),
                )
            angle = end
        return {"width": width, "height": height, "shapes": shapes}
    actual = [v for row in items for v in row["values"] if v is not None]
    if kind == "stacked":
        actual += [sum(v for v in row["values"] if v is not None and v > 0) for row in items]
        actual += [sum(v for v in row["values"] if v is not None and v < 0) for row in items]
    lo = chart["y_min"] if chart.get("y_min") is not None else min(0, min(actual))
    hi = chart["y_max"] if chart.get("y_max") is not None else max(0, max(actual))
    if lo == hi:
        hi = lo + 1
    if lo >= hi or any(v < lo or v > hi for v in actual):
        raise ValueError("軸範囲に収まらない値があります。範囲を広げてください。")

    def y(v):
        return bottom - (v - lo) / (hi - lo) * ch

    def xval(v):
        return left + (v - lo) / (hi - lo) * cw

    def x(i):
        return left + (i + 0.5) * cw / len(items)

    add(
        "text",
        {
            "x": (left + right) / 2,
            "y": height - 12,
            "fill": "currentColor",
            "text-anchor": "middle",
            "font-size": 12,
        },
        chart["x_label"],
    )
    add(
        "text",
        {
            "x": 15,
            "y": (top + bottom) / 2,
            "transform": f"rotate(-90 15 {(top + bottom) / 2})",
            "fill": "currentColor",
            "text-anchor": "middle",
            "font-size": 12,
        },
        chart["y_label"] + " " + chart["unit"],
    )
    baseline = min(hi, max(lo, 0))
    if kind == "horizontal":
        add(
            "line", {"x1": xval(baseline), "x2": xval(baseline), "y1": top, "y2": bottom, "stroke": "currentColor"}
        )
    else:
        add("line", {"x1": left, "x2": right, "y1": y(baseline), "y2": y(baseline), "stroke": "currentColor"})
    for k in range(6):
        v = lo + (hi - lo) * k / 5
        if kind == "horizontal":
            add(
                "text",
                {"x": xval(v), "y": bottom + 18, "fill": "currentColor", "text-anchor": "middle", "font-size": 11},
                f"{v:.4g}",
            )
        else:
            add(
                "text",
                {"x": left - 5, "y": y(v) + 4, "fill": "currentColor", "text-anchor": "end", "font-size": 11},
                f"{v:.4g}",
            )
    if kind == "scatter":
        xs = [row["x"] for row in items]
        xmin = chart["x_min"] if chart.get("x_min") is not None else min(xs)
        xmax = chart["x_max"] if chart.get("x_max") is not None else max(xs)
        if xmin == xmax:
            xmax = xmin + 1
        if xmin >= xmax or min(xs) < xmin or max(xs) > xmax:
            raise ValueError("X軸範囲に収まらない値があります。")
        for k in range(6):
            v = xmin + (xmax - xmin) * k / 5
            add(
                "text",
                {
                    "x": left + cw * k / 5,
                    "y": bottom + 18,
                    "fill": "currentColor",
                    "text-anchor": "middle",
                    "font-size": 11,
                },
                f"{v:.4g}",
            )
    for i, row in enumerate(items):
        if len(items) <= 20 and kind not in ("scatter", "horizontal"):
            add(
                "text",
                {"x": x(i), "y": bottom + 18, "fill": "currentColor", "text-anchor": "middle", "font-size": 11},
                row["label"][:24],
            )
        if len(items) <= 20 and kind == "horizontal":
            label = row["label"]
            max_chars = (left - 35) // 11
            abbreviated = len(label) > max_chars
            add(
                "text",
                {
                    "x": left - 5,
                    "y": top + (i + 0.5) * ch / len(items),
                    "fill": "currentColor",
                    "text-anchor": "end",
                    "font-size": 11,
                }
                | ({"aria-label": label} if abbreviated else {}),
                label[: max_chars - 1] + "…" if abbreviated else label,
            )
        positive = negative = 0
        for j, v in enumerate(row["values"]):
            if v is None:
                continue
            color, dash = visual(j)
            if kind in ("bar", "horizontal", "stacked"):
                start, end = baseline, v
                if kind == "stacked":
                    start = positive if v >= 0 else negative
                    end = start + v
                    if v >= 0:
                        positive = end
                    else:
                        negative = end
                    bw = cw / len(items) * 0.72
                    xx = x(i) - bw / 2
                else:
                    bw = cw / len(items) * 0.72 / len(series)
                    xx = x(i) - bw * len(series) / 2 + j * bw
                if kind == "horizontal":
                    bh = ch / len(items) * 0.72 / len(series)
                    yy = top + (i + 0.5) * ch / len(items) - bh * len(series) / 2 + j * bh
                    attrs = {
                        "x": min(xval(start), xval(end)),
                        "y": yy,
                        "width": max(1, abs(xval(end) - xval(start))),
                        "height": bh,
                    }
                    tx, ty = xval(v), yy + bh / 2
                else:
                    attrs = {
                        "x": xx,
                        "y": min(y(start), y(end)),
                        "width": bw,
                        "height": max(1, abs(y(start) - y(end))),
                    }
                    tx, ty = xx + bw / 2, y(end) - 5
                add(
                    "rect",
                    attrs | {"fill": color, "stroke": "currentColor", "stroke-width": 1},
                    point_label(i, j, v),
                )
            else:
                tx = (left + (row["x"] - xmin) / (xmax - xmin) * cw) if kind == "scatter" else x(i)
                ty = y(v)
                if kind in ("line", "area") and i and items[i - 1]["values"][j] is not None:
                    previous = y(items[i - 1]["values"][j])
                    if kind == "area":
                        add(
                            "polygon",
                            {
                                "points": f"{x(i - 1)},{y(baseline)} {x(i - 1)},{previous} {tx},{ty} {tx},{y(baseline)}",
                                "fill": color,
                                "fill-opacity": 0.20,
                            },
                        )
                    add(
                        "line",
                        {
                            "x1": x(i - 1),
                            "y1": previous,
                            "x2": tx,
                            "y2": ty,
                            "stroke": color,
                            "stroke-width": 2,
                            "stroke-dasharray": dash,
                        },
                    )
                if series[j]["marker"] == "square":
                    add(
                        "rect",
                        {"x": tx - 4, "y": ty - 4, "width": 8, "height": 8, "fill": color},
                        point_label(i, j, v),
                    )
                else:
                    add(
                        "circle",
                        {"cx": tx, "cy": ty, "r": 4 if series[j]["marker"] != "none" else 2, "fill": color},
                        point_label(i, j, v),
                    )
            if chart["labels"]:
                add(
                    "text",
                    {"x": tx, "y": ty, "fill": "currentColor", "text-anchor": "middle", "font-size": 12},
                    f"{v:.6g}",
                )
    return {"width": width, "height": height, "shapes": shapes}


def observation(book, chart, *, preview=None, legacy_labels=False):
    try:
        data_ = compute(book, chart, preview=preview, legacy_labels=legacy_labels)
        return data_ | {"geometry": geometry(chart, data_), "error": None}
    except (ValueError, KeyError) as error:
        return {"error": str(error)}
