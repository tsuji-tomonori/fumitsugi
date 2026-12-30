"""数式・グラフと縮小画像からメタデータを含まないPNGを生成する。"""

from base64 import b64encode
from functools import cache
from math import cos, radians, sin
from pathlib import Path
from struct import unpack_from
from zlib import decompressobj

from lxml import etree as xml
from resvg_py import svg_to_bytes

FACE = "Noto Sans Math"
FONT = Path(__file__).parent / "fonts" / "NotoSansMath-Regular.ttf"


@cache
def widths():
    # 同梱書体のUnicode全域の文字対応表（形式12）と横の送り幅。
    data = FONT.read_bytes()
    tables = {}
    for offset in range(12, 12 + 16 * unpack_from(">H", data, 4)[0], 16):
        name, start = unpack_from(">4s4xI", data, offset)
        tables[name] = start
    em = unpack_from(">H", data, tables[b"head"] + 18)[0]
    cmap = tables[b"cmap"]
    entries = range(cmap + 4, cmap + 4 + 8 * unpack_from(">H", data, cmap + 2)[0], 8)
    start = cmap + next(
        unpack_from(">I", data, i + 4)[0] for i in entries if unpack_from(">HH", data, i) == (3, 10)
    )
    last = unpack_from(">H", data, tables[b"hhea"] + 34)[0] - 1
    result = {}
    for i in range(unpack_from(">I", data, start + 12)[0]):
        low, high, glyph = unpack_from(">III", data, start + 16 + 12 * i)
        for cp in range(low, high + 1):
            index = min(glyph + cp - low, last)
            result[chr(cp)] = unpack_from(">H", data, tables[b"hmtx"] + index * 4)[0] / em
    return result


def advance(text, size):
    table = widths()
    if any(c not in table or not c.isprintable() for c in text):
        raise ValueError("画像に使う書体で表示できない文字があります。")
    return round(sum(table[c] for c in text) * size)


def canvas(w, h):
    return xml.Element("svg", xmlns="http://www.w3.org/2000/svg", width=str(w), height=str(h))


def caption(node, text, x, y, size, color, centered=True):
    element = xml.SubElement(node, "text", x=str(x), y=str(y + size * 0.35), fill=color)
    element.attrib.update(
        {"font-family": FACE, "font-size": str(size), "text-anchor": "middle" if centered else "start"}
    )
    element.text = text


def png(root):
    data = svg_to_bytes(
        svg_string=xml.tostring(root, encoding="unicode"),
        skip_system_fonts=True,
        font_files=[str(FONT)] if root.find("text") is not None else [],
    )
    return data


def encoded(root):
    return b64encode(png(root)).decode()


def swatch():
    root = canvas(100, 75)
    xml.SubElement(root, "rect", width="100", height="75", fill="#E0E8EE")
    return encoded(root)


def channels(data):
    """描画器が返すRGBAの各行を、PNGの予測方式を保ったまま色と不透明度に分ける。"""
    w, h = unpack_from(">II", data, 16)
    if not 0 < w * h <= 16_000_000 or data[24:29] != b"\x08\x06\0\0\0":
        raise ValueError("印刷する画像の画素形式を確認してください。")
    chunks = bytearray()
    i = 33
    while i + 12 <= len(data):
        n = unpack_from(">I", data, i)[0]
        if data[i + 4 : i + 8] == b"IDAT":
            chunks.extend(data[i + 8 : i + 8 + n])
        i += n + 12
    expected = (w * 4 + 1) * h
    reader = decompressobj()
    pixels = reader.decompress(chunks, expected + 1)
    if not reader.eof or len(pixels) != expected:
        raise ValueError("画像の展開結果を確認してください。")
    rgb, alpha = bytearray(), bytearray()
    for start in range(0, expected, w * 4 + 1):
        row = pixels[start + 1 : start + 1 + w * 4]
        rgb.append(pixels[start])
        color = bytearray(3 * w)
        for base in range(3):
            color[base::3] = row[base::4]
        rgb.extend(color)
        alpha.append(pixels[start])
        alpha.extend(row[3::4])
    return w, h, bytes(rgb), bytes(alpha)


def thumbnail(kind, raw, w, h, maximum, crop=(0, 0, 0, 0), degrees: float = 0):
    left, t, r, b = crop
    if min(crop) < 0 or max(left + r, t + b) >= 1:
        raise ValueError("トリミングの範囲を確認してください。")
    scale = min(1.0, maximum / max(w, h))
    x, y = max(1, round(w * scale)), max(1, round(h * scale))
    width, height = max(1, round(x * (1 - left - r))), max(1, round(y * (1 - t - b)))
    co, si = abs(cos(radians(degrees))), abs(sin(radians(degrees)))
    a, d = round(width * co + height * si), round(width * si + height * co)
    root = canvas(a, d)
    group = xml.SubElement(
        root, "g", transform=f"translate({a / 2} {d / 2}) rotate({degrees}) translate({-width / 2} {-height / 2})"
    )
    clip = xml.SubElement(xml.SubElement(root, "defs"), "clipPath", id="view")
    xml.SubElement(clip, "rect", width=str(width), height=str(height))
    window = xml.SubElement(group, "g", {"clip-path": "url(#view)"})
    xml.SubElement(
        window,
        "image",
        x=str(-round(left * x)),
        y=str(-round(t * y)),
        width=str(x),
        height=str(y),
        href="data:image/" + kind + ";base64," + b64encode(raw).decode(),
        preserveAspectRatio="none",
    )
    image = png(root)
    _, _, _, alpha = channels(image)
    if not any(alpha[i] for j in range(d) for i in range(j * (a + 1) + 1, (j + 1) * (a + 1))):
        raise ValueError("空の画像または読み取れない画像です。トリミングを確認してください。")
    return b64encode(image).decode()
