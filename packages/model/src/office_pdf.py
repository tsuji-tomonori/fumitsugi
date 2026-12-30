"""プレビューと配布ファイルで共有する紙面。座標は左上からのポイント。"""

import base64
import json

from packages.model.src import office_pdf_page, office_word
from packages.model.src.office_package import LIMITS, digest
from packages.model.src.office_pdf_page import width_of as width_of

MM = 72 / 25.4
PAPERS = {
    "A3": (297, 420),
    "A4": (210, 297),
    "A5": (148, 210),
    "B5": (182, 257),
    "Letter": (215.9, 279.4),
    "Legal": (215.9, 355.6),
}
FONT_NOTE = "PDFは平成角ゴシックの指定です。閲覧環境の代替フォントで字形が変わることがあります。"
MAX_PAGES = 250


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


def render(plans):
    if not 0 < len(plans) <= MAX_PAGES:
        raise ValueError("出力するページ数を確認してください。")
    result = office_pdf_page.build(plans)
    if len(result) > LIMITS["bytes"]:
        raise ValueError("PDFの容量を超えました。印刷範囲を分けてください。")
    return result


def download(preview, confirmed):
    if not confirmed or confirmed != preview["fingerprint"]:
        raise ValueError("紙面を確認してから、同じ版のPDFを取得してください。")
    raw = render(preview["pages"])
    return {"file": {"name": "印刷用.pdf", "data": base64.b64encode(raw).decode(), "fingerprint": digest(raw)}}


def baseline(plan, x, top, size, text, style, *, limit=None):
    if not text:
        return
    text = text.replace("\t", "　")
    n = len(plan["lines"])
    line(plan, x, top + size, size, text, limit=limit)
    if style.get("b") or style.get("i") or style.get("color") or style.get("u"):
        fmt = {k: style[k] for k in ("b", "i", "color", "u") if k in style}
        plan["appearance"][str(n)] = fmt


def render_items(page, glyphs, x, y, vertical, height):
    if glyphs and "picture" in glyphs[0]:
        width = glyphs[0]["advance"]
        page["images"].append([x - width if vertical else x, y, width, height, glyphs[0]["picture"]])
        return
    previous = None
    run = ""
    start = x
    end = x
    for piece in glyphs:
        style, text, size, advance = piece["style"], piece["text"], piece["size"], piece["advance"]
        ruby = piece.get("ruby")
        mark = style.get("em") not in {None, "none"}
        if not vertical and not ruby and not mark and not style.get("combine") and not page.get("grid"):
            if style != previous:
                if previous is not None:
                    baseline(
                        page, start, y + 2.8, float(previous.get("size", 10.5)), run, previous, limit=end - start
                    )
                previous, run, start = style, "", end
            run += text
            end += advance
            continue
        if previous is not None:
            baseline(page, start, y + 2.8, float(previous.get("size", 10.5)), run, previous, limit=end - start)
            previous, run = None, ""
        px = x - height + 2.2 if vertical else end
        py = y if vertical else y + (height - size if mark or ruby else 3.2)
        if style.get("combine"):
            letters = office_word.characters(text)
            mid = (len(letters) + 1) // 2
            for j, half in enumerate((letters[:mid], letters[mid:])):
                baseline(page, px, py + j * size / 2, max(5, size / 2), "".join(half), style, limit=size)
        elif vertical and not style.get("vertical"):
            for j, letter in enumerate(office_word.characters(text)):
                baseline(page, px, py + j * size, size, letter, style)
        else:
            baseline(page, px, py, size, text, style, limit=advance)
        if ruby:
            small = max(5, size / 2)
            if vertical:
                for j, letter in enumerate(office_word.characters(ruby)):
                    baseline(page, px + size + 0.5, py + j * small, small, letter, {})
            else:
                baseline(page, px, py - small - 0.5, small, ruby, {}, limit=advance)
        if mark:
            baseline(
                page,
                px + size + 0.5 if vertical else px,
                py if vertical else py - 5,
                5,
                "○" if style.get("em") == "circle" else "・",
                {},
            )
        if vertical:
            y += advance
        else:
            end += advance
    if previous is not None:
        baseline(page, start, y + 2.8, float(previous.get("size", 10.5)), run, previous, limit=end - start)
