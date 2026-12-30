"""Excelの印刷範囲・タイトル・区切りとPDFの可視セルを同じ順で配置する。"""

import re

from packages.model.src import office_pdf as pdf
from packages.model.src.office_book import display, flag
from packages.model.src.office_create import address, bounds, child, coords, quoted
from packages.model.src.office_drawing import absolute
from packages.model.src.office_elements import (
    WORKBOOK,
    WORKSHEET,
    choice,
    dimension,
    discard,
    integer,
    limited,
    ordered,
)
from packages.model.src.office_formula import BLANK
from packages.model.src.office_package import guard
from packages.model.src.office_pivot import verify_values

PAPER_IDS = {"Letter": "1", "Legal": "5", "A3": "8", "A4": "9", "A5": "11", "B5": "13"}
ORIENTATIONS = {"portrait": "縦", "landscape": "横"}
MARGINS = ("left", "right", "top", "bottom", "header", "footer")
DEFAULTS = (0.7, 0.7, 0.75, 0.75, 0.3, 0.3)
PRINT_TITLES = "_xlnm.Print_Titles"
PRINT_AREA = "_xlnm.Print_Area"


def define(book, sheet, name, text):
    section = ordered(book.pkg.edit(book.pkg.main), "definedNames", WORKBOOK)
    idx = str(list(book.sheets).index(sheet))
    for item in list(section):
        if item.get("name", "").upper() == name.upper() and item.get("localSheetId") == idx:
            section.remove(item)
    if text:
        child(section, "definedName", name=name, localSheetId=idx).text = text


def title_ranges(book, sheet, options):
    result = []
    for key, kind, example in (("repeatRows", r"[1-9]\d{0,6}", "1:2"), ("repeatCols", r"[A-Z]{1,3}", "A:B")):
        value = options.get(key, "").upper()
        if not value:
            continue
        if not re.fullmatch(f"{kind}:{kind}", value):
            raise ValueError(f"印刷タイトルには {example} の形式で範囲を指定してください。")
        start, end = value.split(":")
        if key == "repeatRows":
            bounds("A" + start + ":A" + end, 250)
        else:
            bounds(start + "1:" + end + "1", 50)
        result.append(quoted(sheet) + "$" + start + ":$" + end)
    define(book, sheet, PRINT_TITLES, ",".join(result))


def page_breaks(root, tag, values):
    discard(root, tag)
    if values == "0":
        return
    largest, other = (1048575, 16383) if tag == "rowBreaks" else (16383, 1048575)
    items = sorted({integer(item.strip(), 1, largest) for item in values.split(",")})
    if len(items) > 250:
        raise ValueError("改ページは250件までです。")
    target = ordered(root, tag, WORKSHEET)
    target.attrib.update({"count": str(len(items)), "manualBreakCount": str(len(items))})
    for item in items:
        child(target, "brk", id=item, min=0, max=other, man=1)


def configure(book, sheet, area, options):
    root = book.pkg.edit(book.sheets[sheet])
    if area != "-":
        parts = [absolute(sheet, a.strip()) for a in area.split(",")]
        define(book, sheet, PRINT_AREA, ",".join(parts))
    if {"repeatRows", "repeatCols"} & options.keys():
        title_ranges(book, sheet, {} if options.get("repeatRows") == "0" else options)
    setup = ordered(root, "pageSetup", WORKSHEET)
    if "paper" in options:
        setup.set("paperSize", PAPER_IDS[choice(options["paper"], PAPER_IDS)])
    if "orientation" in options:
        setup.set("orientation", choice(options["orientation"], ORIENTATIONS))
    if {"scale", "pagesWide", "pagesTall"} & options.keys():
        if "scale" in options and {"pagesWide", "pagesTall"} & options.keys():
            raise ValueError("倍率かページ数のどちらかを指定してください。")
        prop = ordered(root, "sheetPr", WORKSHEET)
        fit = ordered(prop, "pageSetUpPr", ["tabColor", "outlinePr", "pageSetUpPr"])
        fit.set("fitToPage", "0" if "scale" in options else "1")
        if "scale" in options:
            setup.set("scale", str(integer(options["scale"], 10, 400)))
        else:
            for key, attr in (("pagesWide", "fitToWidth"), ("pagesTall", "fitToHeight")):
                setup.set(attr, str(integer(options.get(key, "0"), 0, 250)))
    if "startPage" in options:
        setup.set("firstPageNumber", str(integer(options["startPage"], 1, 32767)))
        setup.set("useFirstPageNumber", "1")
    if "margins" in options:
        margins = ordered(root, "pageMargins", WORKSHEET)
        numbers = [float(dimension(v, 0, 150)) / 25.4 for v in options["margins"].split(",")]
        if len(numbers) != 6:
            raise ValueError("余白は左、右、上、下、ヘッダー、フッターの順にmmで指定してください。")
        for key, num in zip(MARGINS, numbers, strict=True):
            margins.set(key, f"{num:.8f}")
    for key in ("gridLines", "horizontalCentered", "verticalCentered"):
        if key in options:
            params = ordered(root, "printOptions", WORKSHEET)
            params.set(key, str(integer(options[key], 0, 1)))
            if key == "gridLines":
                params.set("gridLinesSet", "1")
    for key in ("header", "footer"):
        if key not in options:
            continue
        text = limited(options[key])
        if re.search(r"&(?![LCRPN&])", text.replace("&&", "")):
            raise ValueError("ヘッダーとフッターには &L &C &R &P &N && を使用してください。")
        if not text.startswith(("&L", "&C", "&R")):
            text = "&C" + text
        group = ordered(root, "headerFooter", WORKSHEET)
        keys = "oddHeader oddFooter evenHeader evenFooter firstHeader firstFooter".split()
        ordered(group, "odd" + key.capitalize(), keys).text = text
    for tag in ("rowBreaks", "colBreaks"):
        if tag in options:
            page_breaks(root, tag, options[tag])


def references(book, sheet, name):
    source = book.names.get((sheet, name.upper()), "")
    if not source:
        return []
    parts = source.replace(quoted(sheet), "").replace(sheet + "!", "").replace("$", "").split(",")
    if any("!" in item for item in parts):
        raise ValueError("印刷対象のシート名を確認してください。")
    return parts


def titles(book, sheet):
    rows, cols = [], []
    for item in references(book, sheet, PRINT_TITLES):
        start, end = item.split(":")
        if start.isdigit():
            a, _, b, _ = bounds("A" + start + ":A" + end, 250)
            rows = list(range(a, b + 1))
        else:
            _, a, _, b = bounds(start + "1:" + end + "1", 50)
            cols = list(range(a, b + 1))
    return rows, cols


def sheet_ranges(book, sheet, area):
    if area not in ("", "-"):
        regions = area.split(",")
    else:
        regions = references(book, sheet, PRINT_AREA)
        if not regions:
            values = [coords(ref) for tab, ref in book.values if tab == sheet]
            if not values:
                raise ValueError("印刷するセルがありません。")
            rows, cols = zip(*values, strict=True)
            regions = [address(min(rows), min(cols)) + ":" + address(max(rows), max(cols))]
    if len(regions) > 50:
        raise ValueError("印刷範囲は50件までです。")
    return [bounds(region.strip(), 20000) for region in regions]


def settings(root):
    node = root.find("{*}pageSetup")
    args = node.attrib if node is not None else {}
    paper = next((name for name, id_ in PAPER_IDS.items() if id_ == args.get("paperSize", "9")), None)
    if not paper:
        raise ValueError("対応する用紙サイズを選択してください。")
    w, h = pdf.PAPERS[paper]
    landscape = args.get("orientation") == "landscape"
    if landscape:
        w, h = h, w
    margins = root.find("{*}pageMargins")
    values = [
        72 * float(margins.get(k, str(v))) if margins is not None else v * 72
        for k, v in zip(MARGINS, DEFAULTS, strict=True)
    ]
    left, right, top, bottom, head, foot = values
    width, height = w * pdf.MM, h * pdf.MM
    if not all(0 <= v <= 500 for v in values) or left + right >= width - 20 or top + bottom >= height - 20:
        raise ValueError("用紙に収まる余白を指定してください。")
    params = root.find("{*}printOptions")
    return dict(
        width=width,
        height=height,
        bodyWidth=width - left - right,
        bodyHeight=height - top - bottom,
        left=left,
        top=top,
        head=head,
        foot=foot,
        paper=paper,
        orientation="横" if landscape else "縦",
        hCenter=flag(params, "horizontalCentered"),
        vCenter=flag(params, "verticalCentered"),
        grid=flag(params, "gridLines"),
        start=integer(args.get("firstPageNumber", "1"), 1, 32767) if flag(node, "useFirstPageNumber") else 1,
        fit=flag(root.find("{*}sheetPr/{*}pageSetUpPr"), "fitToPage"),
        scale=integer(args.get("scale", "100"), 10, 400) / 100,
        wide=integer(args.get("fitToWidth", "1"), 0, 32767),
        tall=integer(args.get("fitToHeight", "1"), 0, 32767),
    )


def split_axis(visible, repeat, sizes, capacity, breaks):
    heading = repeat
    body = [i for i in visible if i not in heading]
    budget = capacity - sum(sizes[i] for i in heading)
    if budget < 0:
        raise ValueError("繰り返し見出しが用紙を超えています。")
    current: list[int] = []
    used = 0.0
    for n in body:
        if sizes[n] > budget + 0.01:
            raise ValueError("一つの行か列が用紙を超えています。")
        if current and (used + sizes[n] > budget + 0.01 or any(current[-1] <= b < n for b in breaks)):
            yield heading + current
            current = []
            used = 0.0
        current.append(n)
        used += sizes[n]
    if current or not body:
        yield heading + current


def sheets(book, sheet, root, region, setup, repeat):
    top, left, bottom, right = region
    raw_rows = list(range(top, bottom + 1))
    raw_cols = list(range(left, right + 1))
    labels, indexes = repeat
    rows = [r for r in raw_rows if (sheet, r) not in book.hidden]
    labels = [r for r in labels if (sheet, r) not in book.hidden]

    def visible(col):
        return not any(a <= col <= b for a, b in book.hidden_cols[sheet])

    cols = [c for c in raw_cols if visible(c)]
    indexes = [c for c in indexes if visible(c)]
    if not rows or not cols:
        return
    base = root.find("{*}sheetFormatPr")
    default = float(base.get("defaultRowHeight", "15")) if base is not None else 15.0
    heights = {
        i: float(book.rows[sheet, i].get("ht", str(default))) if (sheet, i) in book.rows else default
        for i in set(rows + labels)
    }
    sizes = {i: 53.0 for i in set(cols + indexes)}
    for col in root.findall("{*}cols/{*}col"):
        start, end = int(col.get("min")), int(col.get("max"))
        if col.get("width"):
            for i in sizes:
                if start <= i <= end:
                    sizes[i] = float(col.get("width")) * 5.25
    if not all(0 < v <= 5000 for v in [*heights.values(), *sizes.values()]):
        raise ValueError("行高・列幅の設定を確認してください。")
    scale = setup["scale"]

    def manual(tag):
        return {int(b.get("id")) for b in root.findall("{*}" + tag + "/{*}brk") if flag(b, "man")}

    rb, cb = manual("rowBreaks"), manual("colBreaks")
    if setup["fit"]:
        rb, cb = set(), set()
        scale = 1.0
        for key, span, mapping, heads in (
            ("wide", "bodyWidth", sizes, indexes),
            ("tall", "bodyHeight", heights, labels),
        ):
            limit = setup[key]
            if limit:
                need = sum(mapping.values()) + (limit - 1) * sum(mapping[i] for i in heads)
                scale = min(scale, setup[span] * limit / need)
    if scale < 0.1:
        raise ValueError("用紙に収まりません。印刷範囲を絞ってください。")
    for group in split_axis(cols, indexes, sizes, setup["bodyWidth"] / scale, cb):
        for block in split_axis(rows, labels, heights, setup["bodyHeight"] / scale, rb):
            yield block, group, heights, sizes, scale


def draw(book, sheet, setup, layout):
    rows, cols, heights, sizes, scale = layout
    result = pdf.page(setup["width"], setup["height"])
    left = setup["left"]
    y = setup["top"]
    if setup["hCenter"]:
        left += (setup["bodyWidth"] - sum(sizes[c] for c in cols) * scale) / 2
    if setup["vCenter"]:
        y += (setup["bodyHeight"] - sum(heights[r] for r in rows) * scale) / 2
    for r in rows:
        ht = heights[r] * scale
        x = left
        for c in cols:
            w = sizes[c] * scale
            key = sheet, address(r, c)
            item = book.values.get(key, BLANK)
            text = display(item, book.format_code(key), book.since1904)
            if setup["grid"]:
                result["boxes"].append([round(v, 2) for v in (x, y, w, ht)])
            if text:
                right = item[0] == "number"
                lines = text.replace("\t", "　").splitlines()
                size = min(10 * scale, ht / (1.22 * max(1, len(lines))))
                for index, part in enumerate(lines, 1):
                    pdf.line(
                        result,
                        x + w - 2 if right else x + 2,
                        y + index * ht / len(lines) - ht / len(lines) * 0.21,
                        size,
                        part,
                        align="right" if right else "left",
                        limit=w - 4,
                    )
            x += w
        y += ht
        guard(book.pkg.start)
    return result


def heading(result, root, setup, number, count):
    label = "odd"
    hf = root.find("{*}headerFooter")
    if number == setup["start"] and flag(hf, "differentFirst"):
        label = "first"
    elif number % 2 == 0 and flag(hf, "differentOddEven"):
        label = "even"
    for field, y in (("Header", setup["head"] + 8), ("Footer", result["height"] - setup["foot"])):
        text = root.findtext("{*}headerFooter/{*}" + label + field)
        if not text:
            continue
        width = setup["bodyWidth"]
        block = re.split("&([LCR])", text)
        if block[0]:
            block = ["", "C", *block]
        for place, value in zip(block[1::2], block[2::2], strict=True):
            clean = re.sub(r'&"[^"]*"|&[0-9]+|&[BIUS]', "", value)
            clean = clean.replace("&P", str(number)).replace("&N", str(count)).replace("&&", "&")
            pos, align = {"L": (0, "left"), "C": (0.5, "center"), "R": (1, "right")}[place]
            pdf.line(result, setup["left"] + pos * width, y, 9, clean, align=align, limit=width / 3)


def preview(book, sheet, area):
    if sheet not in book.sheets or sheet in book.hidden_sheets:
        raise ValueError("印刷する表示シートを選んでください。")
    verify_values(book)
    book.evaluate()
    if book.problems or any(
        book.values.get(key, BLANK) != value for key, value in book.calc.cache.items() if key in book.formulas
    ):
        raise ValueError("再計算を確定してから印刷してください。")
    root = book.pkg.trees[book.sheets[sheet]]
    setup = settings(root)
    repeat = titles(book, sheet)
    pages: list[dict] = []
    records = 0
    for region in sheet_ranges(book, sheet, area):
        for layout in sheets(book, sheet, root, region, setup, repeat):
            records += len(layout[0]) * len(layout[1])
            if records > 30000 or len(pages) == pdf.MAX_PAGES:
                raise ValueError("表示できる枚数・セル数を超えています。印刷範囲を分けてください。")
            pages.append(draw(book, sheet, setup, layout))
    for i, result in enumerate(pages):
        heading(result, root, setup, int(setup["start"]) + i, len(pages))
    return pdf.describe(
        pages,
        [
            f"{sheet}　{setup['paper']}{setup['orientation']}　表示セルと印刷見出しだけを出力します。図、注記、作成者の情報は含めません。"
        ],
    )
