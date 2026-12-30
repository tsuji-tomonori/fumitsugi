"""プレビューと配布ファイルで共有する紙面。座標は左上からのポイント。"""

import base64
import json
import re
from io import BytesIO

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen.canvas import Canvas

from packages.model.src.office_package import LIMITS, digest

MM = 72 / 25.4
PAPERS = {
    "A3": (297, 420),
    "A4": (210, 297),
    "A5": (148, 210),
    "B5": (182, 257),
    "Letter": (215.9, 279.4),
    "Legal": (215.9, 355.6),
}
FONT = "HeiseiKakuGo-W5"
FONT_NOTE = "PDFは平成角ゴシックの指定です。閲覧環境の代替フォントで字形が変わることがあります。"
MAX_PAGES = 250


def font():
    if FONT not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(UnicodeCIDFont(FONT))
    return FONT


def width_of(text, size):
    return pdfmetrics.stringWidth(text, font(), size)


def page(width, height) -> dict:
    return dict(width=round(width, 3), height=round(height, 3), lines=[], boxes=[], images=[])


def line(p, x, y, size, text, *, align="left", limit=None):
    if not text:
        return
    if any(ord(c) > 65535 or ord(c) < 32 for c in text):
        raise ValueError("PDFの書体で再現できない文字があります。Officeでの印刷を確認してください。")
    width = width_of(text, size)
    if limit is not None and width > limit:
        size *= limit / width
        width = limit
    if size < 5:
        raise ValueError("文字が小さすぎます。列を広げるか、印刷範囲を絞ってください。")
    if align == "center":
        x -= width / 2
    if align == "right":
        x -= width
    if x < -0.1 or x + width > p["width"] + 0.1 or y < size * 0.75 or y > p["height"]:
        raise ValueError("用紙から文字がはみ出します。余白とページ設定を確認してください。")
    p["lines"].append([round(x, 2), round(y, 2), round(size, 2), text])


def describe(plans, notices):
    if not 0 < len(plans) <= MAX_PAGES:
        raise ValueError("印刷範囲を1〜250ページに絞ってください。")
    raw = json.dumps(plans, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    if len(raw) > LIMITS["bytes"]:
        raise ValueError("紙面の表示容量が上限を超えました。範囲を絞ってください。")
    return {
        "pages": plans,
        "source": f"全{len(plans)}ページ　" + FONT_NOTE + "\n" + "\n".join(notices),
        "fingerprint": digest(raw),
    }


def stamp(output, plan):
    label = plan.get("watermark", "")
    if not label:
        return
    output.saveState()
    x, y, point = plan["stamp"]
    output.translate(x, plan["height"] - y)
    output.rotate(45)
    output.setFont(FONT, point)
    output.setFillColorRGB(0.9, 0.9, 0.9)
    output.drawCentredString(0, -point * 0.34, label)
    output.restoreState()


def print_text(output, plan, index, line):
    x, y, size, text = line
    base = plan["height"] - y
    fmt = plan.get("appearance", {}).get(str(index))
    output.setFont(FONT, size)
    if not fmt:
        output.drawString(x, base, text)
        return
    output.saveState()
    rgb = fmt.get("color")
    if rgb and re.fullmatch("[a-fA-F0-9]{6}", rgb):
        output.setFillColor("#" + rgb)
        output.setStrokeColor("#" + rgb)
    block = output.beginText()
    block.setTextTransform(1, 0, 0.18 if fmt.get("i") else 0, 1, x, base)
    if fmt.get("b"):
        if not rgb or rgb == "auto":
            output.setStrokeColorRGB(0, 0, 0)
        output.setLineWidth(size * 0.025)
        block.setTextRenderMode(2)
    block.textOut(text)
    output.drawText(block)
    if fmt.get("u") and fmt["u"] != "none":
        output.line(x, base - 1, x + width_of(text, size), base - 1)
    output.restoreState()


def edges(frame):
    x, y, width, height, borders, _ = frame
    for edge, kind, size, color in borders:
        horizontal = edge in {"top", "bottom"}
        a, b = x + (width if edge == "right" else 0), y + (height if edge == "bottom" else 0)
        for delta in (-size, size) if kind == "double" else (0,):
            left = a + (0 if horizontal else delta)
            top = b + (delta if horizontal else 0)
            yield (
                left,
                top,
                left + (width if horizontal else 0),
                top + (0 if horizontal else height),
                color,
                size,
                kind,
            )


def table(output, height, cells):
    if not cells:
        return
    output.saveState()
    for x, y, width, h, _, fill in cells:
        if fill:
            output.setFillColor("#" + fill)
            output.rect(x, height - y - h, width, h, stroke=0, fill=1)
    for frame in cells:
        for x, y, a, b, color, size, style in edges(frame):
            output.setStrokeColor("#" + color)
            output.setLineWidth(size)
            output.setDash([1, 2] if style == "dotted" else [4, 3] if style == "dashed" else [])
            output.line(x, height - y, a, height - b)
    output.restoreState()


def render(plans):
    if not 0 < len(plans) <= MAX_PAGES:
        raise ValueError("出力するページ数を確認してください。")
    stream = BytesIO()
    output = Canvas(stream, pageCompression=1, invariant=1, initialFontName=font())
    output.setAuthor("")
    output.setTitle("")
    for plan in plans:
        height = plan["height"]
        output.setPageSize((plan["width"], height))
        stamp(output, plan)
        table(output, height, plan.get("cells"))
        output.setStrokeColorRGB(0.56, 0.58, 0.60)
        output.setLineWidth(0.45)
        for x, y, w, h in plan["boxes"]:
            output.rect(x, height - y - h, w, h)
        for x, y, w, h, encoded in plan["images"]:
            from reportlab.lib.utils import ImageReader

            data = base64.b64decode(encoded, validate=True)
            output.drawImage(
                ImageReader(BytesIO(data)),
                x,
                height - y - h,
                width=w,
                height=h,
                preserveAspectRatio=True,
                mask="auto",
            )
        for index, row in enumerate(plan["lines"]):
            print_text(output, plan, index, row)
        output.showPage()
    output.save()
    result = stream.getvalue()
    if len(result) > LIMITS["bytes"]:
        raise ValueError("PDFの容量を超えました。印刷範囲を分けてください。")
    return result


def download(preview, confirmed):
    if not confirmed or confirmed != preview["fingerprint"]:
        raise ValueError("紙面を確認してから、同じ版のPDFを取得してください。")
    raw = render(preview["pages"])
    return {"file": {"name": "印刷用.pdf", "data": base64.b64encode(raw).decode(), "fingerprint": digest(raw)}}
