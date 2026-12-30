"""Wordが印刷用に描いた合成検体の各ページと、配布前のPDFの位置を比較する。"""

import math
import subprocess
from functools import lru_cache
from struct import unpack_from

from pypdf import PdfReader

from packages.model.src.office_pdf import render
from packages.model.src.office_workspace import opened
from tests.office_desktop import desktop

DPI = 144
# 合成ページで文字・透かしが入る領域。左上のインク位置を比較する。
AREAS = {
    "section-1": {"表紙": (85, 95, 440, 270)},
    "section-3": {
        "見出し": (120, 134, 460, 194),
        "本文": (130, 194, 460, 242),
        "ヘッダー": (385, 55, 755, 123),
        "フッター": (397, 1528, 850, 1627),
        "透かし": (300, 550, 850, 1200),
    },
    "section-4": {"横別表": (90, 90, 470, 275), "偶数ページ": (560, 1040, 1100, 1175)},
    "japanese-1": {"括弧": (100, 108, 775, 178), "和欧": (100, 178, 775, 273)},
    "japanese-2": {"社名": (1488, 98, 1580, 487), "日付": (1458, 98, 1488, 487), "圏点": (1375, 98, 1458, 487)},
}


@lru_cache(maxsize=2)
def decode(path):
    width, height = unpack_from(">II", path.read_bytes(), 16)
    raw = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-loglevel",
            "error",
            "-i",
            str(path),
            "-frames:v",
            "1",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "pipe:1",
        ],
        capture_output=True,
        check=True,
        timeout=30,
    ).stdout
    assert len(raw) == width * height * 3
    return width, raw


def ink(image, box):
    width, pixels = decode(image)
    left, top, right, bottom = box
    points = [
        (x, y)
        for x in range(left, right)
        for y in range(top, bottom)
        if min(pixels[(y * width + x) * 3 : (y * width + x + 1) * 3]) < 245
    ]
    if not points:
        raise ValueError("合成検体の固定位置に文字がありません。")
    return [min(axis) for axis in zip(*points, strict=True)]


def measure(directory):
    metrics = []
    for stem, targets in AREAS.items():
        a, b = directory / (stem + ".png"), directory / ("app-" + stem + ".png")
        for tag, box in targets.items():
            actual, replica = ink(a, box), ink(b, box)
            metrics.append(
                dict(
                    page=stem,
                    position=tag,
                    word=actual,
                    pdf=replica,
                    distance_mm=round(math.dist(actual, replica) * 25.4 / DPI, 3),
                )
            )
    return metrics


def cell_positions(directory, doc, proof):
    from packages.model.src.office_word_table import Grid

    plan = doc.paper("-")["pages"]
    grid = Grid(doc, doc.tables[0])
    lookup = {i: (n, x, y) for n, p in enumerate(plan, 1) for i, x, y in p["anchors"]}
    rows = []
    for i, n, x, y in proof["formPositions"]:
        page, left, top = lookup[doc.paragraphs.index(grid.cells[i - 1][0].find("{*}p")) + 1]
        box = (118, int(2 * y - 15), 289, int(2 * y + 47))
        a, b = directory / f"form-{n}.png", directory / f"app-form-{page}.png"
        pixels = math.dist(ink(a, box), ink(b, box)) * 25.4 / DPI
        rows.append(
            dict(
                row=i,
                wordPage=n,
                pdfPage=page,
                anchor_mm=round(math.dist([x, y], [left, top]) * 25.4 / 72, 3),
                ink_mm=round(pixels, 3),
            )
        )
    return rows


def compare(directory, samples, form):
    counts = {"japanese": 2, "section": 4, "form": 3}
    pages = [f"{k}-{i}.png" for k, n in counts.items() for i in range(1, n + 1)]
    result = desktop(
        directory, "office_pages.ps1", ["", "Test-PolicyPages"], [key + ".docx" for key in counts], pages
    )
    result["dpi"] = DPI
    result["pdfPages"] = {}
    for stem in counts:
        file = directory / (stem + "-app.pdf")
        samples[stem] = opened(samples[stem].pkg.raw, "docx")
        plan = samples[stem].paper("-")
        file.write_bytes(render(plan["pages"]))
        result["pdfPages"][stem] = len(PdfReader(file).pages)
        subprocess.run(
            ["pdftoppm", "-q", "-r", str(DPI), "-png", str(file), str(directory / ("app-" + stem))],
            check=True,
            timeout=60,
        )
    result["positions"] = measure(directory)
    result["tablePositions"] = cell_positions(directory, samples["form"], form)
    result["countsMatch"] = all(result["pdfPages"][k] == len(result[k]) == n for k, n in counts.items())
    return result
