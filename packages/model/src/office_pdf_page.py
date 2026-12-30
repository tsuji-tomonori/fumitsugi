"""配布用の紙面から文字列・線・画像だけを持つ新しいPDFを構築する。"""

import re
from base64 import b64decode
from io import BytesIO
from math import isfinite

from pypdf import PdfWriter
from pypdf.generic import (
    ArrayObject,
    DecodedStreamObject,
    DictionaryObject,
    NameObject,
    NumberObject,
    TextStringObject,
)

from packages.model.src.office_raster import channels

FONT = "HeiseiKakuGo-W5"
# 和文は1000、半角英数字は平成角ゴシックの送り幅。
WIDTHS = tuple(
    map(
        int,
        (
            "277 305 500 668 668 906 727 305 445 445 508 668 305 379 305 539 "
            "668 668 668 668 668 668 668 668 668 668 305 305 668 668 668 566 "
            "871 727 637 652 699 574 555 676 687 242 492 664 582 789 707 734 "
            "582 734 605 605 641 668 727 945 609 609 574 445 668 445 668 668 "
            "590 555 609 547 602 574 391 609 582 234 277 539 234 895 582 605 "
            "602 602 387 508 441 582 562 781 531 570 555 449 246 449 668 "
        ).split(),
    )
)


def width_of(text, size):
    return size * sum(WIDTHS[ord(c) - 32] if " " <= c <= "~" else 1000 for c in text) / 1000


def entry(**fields):
    return DictionaryObject({NameObject("/" + k): v for k, v in fields.items()})


def numbers(values):
    return ArrayObject(NumberObject(n) for n in values)


def japanese():
    face = NameObject("/" + FONT)
    descriptor = entry(
        Type=NameObject("/FontDescriptor"),
        FontName=face,
        Flags=NumberObject(4),
        FontBBox=numbers([-92, -250, 1010, 922]),
        ItalicAngle=NumberObject(0),
        Ascent=NumberObject(752),
        Descent=NumberObject(-221),
        CapHeight=NumberObject(737),
        StemV=NumberObject(114),
    )
    registry = entry(
        Registry=TextStringObject("Adobe"), Ordering=TextStringObject("Japan1"), Supplement=NumberObject(5)
    )
    descendant = entry(
        Type=NameObject("/Font"),
        Subtype=NameObject("/CIDFontType0"),
        BaseFont=face,
        CIDSystemInfo=registry,
        FontDescriptor=descriptor,
        DW=NumberObject(1000),
        W=ArrayObject([NumberObject(1), numbers(WIDTHS)]),
    )
    return entry(
        Type=NameObject("/Font"),
        Subtype=NameObject("/Type0"),
        BaseFont=face,
        Encoding=NameObject("/UniJIS-UTF16-H"),
        DescendantFonts=ArrayObject([descendant]),
    )


def compressed(data):
    stream = DecodedStreamObject()
    stream.set_data(data)
    return stream.flate_encode()


def image(writer, raw):
    w, h, rgb, alpha = channels(raw)

    def pixels(data, colors):
        obj = compressed(data)
        obj.update(
            entry(
                Type=NameObject("/XObject"),
                Subtype=NameObject("/Image"),
                Width=NumberObject(w),
                Height=NumberObject(h),
                BitsPerComponent=NumberObject(8),
                ColorSpace=NameObject("/DeviceRGB" if colors == 3 else "/DeviceGray"),
                DecodeParms=entry(
                    Predictor=NumberObject(15),
                    Columns=NumberObject(w),
                    Colors=NumberObject(colors),
                    BitsPerComponent=NumberObject(8),
                ),
            )
        )
        return obj

    color = pixels(rgb, 3)
    color[NameObject("/SMask")] = writer._add_object(pixels(alpha, 1))
    return writer._add_object(color), w, h


def coords(*args):
    if not all(isfinite(n) for n in args):
        raise ValueError("印刷する座標を確認してください。")
    return " ".join(f"{n:.5f}".rstrip("0").rstrip(".") for n in args)


def paint(rgb):
    if not rgb or not re.fullmatch("[a-fA-F0-9]{6}", rgb):
        return "0 0 0"
    return coords(*(v / 255 for v in bytes.fromhex(rgb)))


def string(text):
    return "<" + text.encode("utf-16-be").hex() + "> Tj"


def text_commands(plan):
    height = plan["height"]
    if label := plan.get("watermark"):
        x, y, point = plan["stamp"]
        yield "q 0.9 g 0.707107 0.707107 -0.707107 0.707107 " + coords(x, height - y) + " cm"
        yield (
            "BT /F1 "
            + coords(point)
            + " Tf "
            + coords(-width_of(label, point) / 2, -point * 0.34)
            + " Td "
            + string(label)
            + " ET Q"
        )
    for i, (x, y, size, text) in enumerate(plan["lines"]):
        style = plan.get("appearance", {}).get(str(i), {})
        color = paint(style.get("color"))
        base = height - y
        skew = 0.18 if style.get("i") else 0
        yield f"q {color} rg {color} RG " + coords(size * 0.025) + " w"
        yield "BT /F1 " + coords(size) + " Tf " + ("2" if style.get("b") else "0") + " Tr"
        yield coords(1, 0, skew, 1, x, base) + " Tm " + string(text) + " ET"
        if style.get("u") and style["u"] != "none":
            yield coords(x, base - 1) + " m " + coords(x + width_of(text, size), base - 1) + " l S"
        yield "Q"


def graphics(writer, objects, plan):
    height = plan["height"]
    yield "q 0.56 0.58 0.60 RG 0.45 w"
    for x, y, w, h in plan["boxes"]:
        yield coords(x, height - y - h, w, h) + " re S"
    yield "Q"
    for i, (x, y, w, h, encoded) in enumerate(plan["images"]):
        key = NameObject(f"/I{i}")
        ref, width, rows = image(writer, b64decode(encoded, validate=True))
        objects[key] = ref
        ratio = min(w / width, h / rows)
        a, b = width * ratio, rows * ratio
        yield "q " + coords(a, 0, 0, b, x + (w - a) / 2, height - y - (h + b) / 2) + " cm " + key + " Do Q"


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


def table(plan):
    height = plan["height"]
    cells = plan.get("cells", [])
    for x, y, width, h, _, fill in cells:
        if fill:
            yield "q " + paint(fill) + " rg " + coords(x, height - y - h, width, h) + " re f Q"
    for frame in cells:
        for x, y, a, b, color, size, style in edges(frame):
            dash = "[1 2]" if style == "dotted" else "[4 3]" if style == "dashed" else "[]"
            yield (
                "q "
                + paint(color)
                + " RG "
                + coords(size)
                + f" w {dash} 0 d "
                + coords(x, height - y)
                + " m "
                + coords(a, height - b)
                + " l S Q"
            )


def build(plans):
    writer = PdfWriter()
    writer.pdf_header = "%PDF-1.7"
    writer.metadata = None
    font = writer._add_object(japanese())
    for plan in plans:
        page = writer.add_blank_page(width=plan["width"], height=plan["height"])
        objects = DictionaryObject()
        page[NameObject("/Resources")] = entry(Font=entry(F1=font), XObject=objects)
        commands = [*table(plan), *graphics(writer, objects, plan), *text_commands(plan)]
        page[NameObject("/Contents")] = writer._add_object(compressed("\n".join(commands).encode("ascii")))
    buf = BytesIO()
    writer.write(buf)
    return buf.getvalue()
