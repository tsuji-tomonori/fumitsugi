"""編集中の系列から図と代替の値一覧を描く。"""

import math

from components.ui import browser

COLORS = ("#13796c", "#4c7bc5", "#d27a31", "#a7548a", "#4898a9", "#887e39")


def number(text):
    try:
        n = float(str(text))
        return n if math.isfinite(n) else 0
    except ValueError:
        return 0


def circle(ctx, seq, hole):
    start = -math.pi / 2
    total = sum(abs(n) for n in seq) or 1
    for i, n in enumerate(seq):
        rad = abs(n) / total * math.tau
        ctx.beginPath()
        ctx.arc(150, 77, 68, start, start + rad)
        if hole:
            ctx.arc(150, 77, 37, start + rad, start, True)
        else:
            ctx.lineTo(150, 77)
        ctx.fillStyle = COLORS[i % len(COLORS)]
        ctx.fill()
        start += rad


def histogram(seq):
    bins = min(10, max(1, math.ceil(math.sqrt(len(seq)))))
    lo = min(seq)
    gap = (max(seq) - lo) / bins or 1
    counts = [0] * bins
    for x in seq:
        counts[min(bins - 1, int((x - lo) / gap))] += 1
    return counts


def plot(canvas, series):
    data = [[number(v) for v in item["values"]] for item in series if item["values"]]
    if not data:
        return
    canvas.width, canvas.height = 600, 310
    ctx = canvas.getContext("2d")
    ctx.scale(2, 2)
    first = series[0]["kind"]
    if first in ("pie", "doughnut"):
        circle(ctx, data[0], first == "doughnut")
        return
    if first == "histogram":
        data = [histogram(data[0])]
    cumulative = first in ("stacked", "stackedBar", "waterfall")
    maximum = max(len(row) for row in data)
    levels = [0.0] * maximum
    endpoints = [0.0]
    for row in data:
        for i, val in enumerate(row):
            base = levels[i - 1] if first == "waterfall" else levels[i] if cumulative else 0
            levels[i] = base + val
            endpoints.append(levels[i])
    low, high = min(endpoints), max(endpoints)
    if high == low:
        high = low + 1
    length = 280 if first in ("bar", "stackedBar") else 132
    factor = length / (high - low)
    zero = 140 + low * factor
    horizontal = first in ("bar", "stackedBar")
    ctx.fillStyle = "#859597"
    if horizontal:
        ctx.fillRect(10 - low * factor, 7, 1, 136)
    else:
        ctx.fillRect(10, zero, 280, 1)
    levels = [0.0] * maximum
    for j, row in enumerate(data):
        kind = series[j]["kind"]
        shade = COLORS[j % len(COLORS)]
        ctx.strokeStyle = shade
        ctx.lineWidth = 2
        ctx.fillStyle = shade
        spacing = (135 if horizontal else 280) / maximum
        count = 1 if cumulative else len(data)
        size = (1 if first == "histogram" else 0.76) * spacing / count
        ctx.beginPath()
        categories = [number(x) for x in series[j]["categories"]]
        coords = []
        for i, val in enumerate(row):
            base = levels[i - 1] if kind == "waterfall" else levels[i] if cumulative else 0
            levels[i] = base + val
            start = 10 + spacing * (i + 0.12) + (0 if cumulative else j * size)
            x = 10 + spacing * (i + 0.5)
            y = zero - (base + val) * factor
            if kind in ("line", "area"):
                coords.append((x, y))
                if i:
                    ctx.lineTo(x, y)
                else:
                    ctx.moveTo(x, y)
            elif kind in ("scatter", "bubble"):
                if categories and max(categories) > min(categories):
                    x = 15 + 270 * (categories[i] - min(categories)) / (max(categories) - min(categories))
                radius = 4.0
                if item_size := series[j].get("sizes"):
                    radius = 3 + 12 * math.sqrt(
                        abs(number(item_size[i])) / (max(abs(number(n)) for n in item_size) or 1)
                    )
                ctx.beginPath()
                ctx.arc(x, y, radius, 0, math.tau)
                ctx.fill()
            elif horizontal:
                ctx.fillRect(10 + (base - low) * factor, start, val * factor, size)
            else:
                if kind == "waterfall":
                    ctx.fillStyle = COLORS[0 if val >= 0 else 3]
                ctx.fillRect(start, zero - base * factor, size, -val * factor)
        if coords:
            ctx.stroke()
            if kind == "area":
                ctx.lineTo(coords[-1][0], zero)
                ctx.lineTo(coords[0][0], zero)
                ctx.fillStyle = shade + "66"
                ctx.fill()
            for x, y in coords:
                ctx.beginPath()
                ctx.arc(x, y, 2.8, 0, math.tau)
                ctx.fill()


def gallery(parent, items, add, target):
    for item in items:
        name = f"図{item['target']}　" + (item.get("title") or item["name"])
        panel = add(parent, "section", style="office-figure")
        add(panel, "strong", name)
        text = item["position"]
        if item["alt"]:
            text += "　" + item["alt"]
        if item.get("pivot"):
            text += "　ピボットに連動"
        add(panel, "small", text)
        if item.get("image"):
            image = browser.document.createElement("img")
            image.alt = item["alt"]
            image.src = item["image"]
            panel.appendChild(image)
        if item.get("series"):
            canvas = add(panel, "canvas")
            canvas.setAttribute("role", "img")
            canvas.setAttribute("aria-label", item["alt"] or name)
            plot(canvas, item["series"])
            details = add(panel, "details")
            add(details, "summary", item["chart"] + "の系列（簡易表示・先頭40点）")
            for row in item["series"]:
                add(details, "small", row["name"] + "　" + row["ref"])
                labels = row["categories"]
                add(
                    details,
                    "p",
                    " / ".join(
                        (labels[i] + " " if i < len(labels) else "") + (v or "空")
                        for i, v in enumerate(row["values"])
                    ),
                )
            target(panel, item, name + "の系列を編集", "系列と表示を編集", "chart")
        elif item["text"]:
            add(panel, "p", item["text"])
        if item.get("embedded"):
            target(panel, item, name + "の内部ブックを確認", "内部ブックを確認", "chartData")
            target(panel, item, name + "の元データを編集", "元データを編集", "wordSeries")
        if item.get("shapes"):
            target(panel, item, name + "の文字を編集", "文字と書式", "shapeText")
        target(
            panel,
            item,
            name + "の配置を編集",
            "配置・代替テキスト",
            "placement" if item.get("word") else "drawing",
        )
