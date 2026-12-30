"""確認画面と入力済み数式の静止画を同じPNGから作る。"""

from base64 import b64encode
from io import BytesIO
from pathlib import Path

import reportlab
from PIL import Image, ImageDraw, ImageFont


def font(size):
    try:
        return ImageFont.truetype("DejaVuSans.ttf", size)
    except OSError:
        return ImageFont.truetype(str(Path(reportlab.__file__).parent / "fonts" / "Vera.ttf"), size)


def raster(expr):
    if len(str(expr)) > 350:
        raise ValueError("静止画に収まる数式を指定してください。")
    canvas = Image.new("RGBA", (2800, 1300))
    draw = ImageDraw.Draw(canvas)
    ink = "#172737"
    normal, small, large = font(48), font(31), font(76)

    def glyph(letter):
        canvas = Image.new("L", (96, 96))
        ImageDraw.Draw(canvas).text((8, 8), letter, font=normal, fill=255)
        return canvas.tobytes()

    bad = glyph("\uffff")
    words = [t for row in expr[1] for t in row] if expr[0] == "matrix" else expr[1:]
    if any(not c.isprintable() or (not c.isascii() and glyph(c) == bad) for c in set("".join(words))):
        raise ValueError("画像に使う書体で表示できない文字があります。")

    def size(s, f=normal):
        return round(f.getlength(s))

    def write(x, y, value, f=normal, anchor="lm"):
        if x + size(value, f) * (1 if anchor == "lm" else 0.5) >= 2795 or y > 1250:
            raise ValueError("静止画の寸法を超えます。")
        draw.text((x, y), value, fill=ink, font=f, anchor=anchor)

    kind, *fields = expr
    if kind == "matrix":
        rows = fields[0]
        x = 25
        h = len(rows) * 70 + 20
        if h > 1250:
            raise ValueError("行列の行数を減らしてください。")
        draw.line([(x, 10), (8, 10), (8, h), (x, h)], fill=ink, width=4)
        for column in zip(*rows, strict=True):
            width = max(size(v) for v in column) + 35
            for i, v in enumerate(column):
                write(x + width / 2, 50 + i * 70, v, normal, "mm")
            x += width
        draw.line([(x, 10), (x + 17, 10), (x + 17, h), (x, h)], fill=ink, width=4)
    elif kind == "f":
        wide = max(map(size, fields)) + 30
        write(wide / 2, 40, fields[0], normal, "mm")
        draw.line((3, 77, wide, 77), fill=ink, width=3)
        write(wide / 2, 112, fields[1], normal, "mm")
    elif kind == "rad":
        a, b = fields
        x = 10 + size(a, small)
        write(6, 31, a, small)
        write(x, 62, "√", large)
        write(x + 50, 65, b)
        draw.line((x + 46, 28, x + 56 + size(b), 28), fill=ink, width=3)
    elif kind == "nary":
        operator, sub, sup, main = fields
        width = max(size(sub, small), size(sup, small), size(operator, large)) + 24
        write(width / 2, 26, sup, small, "mm")
        write(width / 2, 88, operator, large, "mm")
        write(width / 2, 148, sub, small, "mm")
        write(width, 87, main)
    else:
        write(5, 65, fields[0])
        x = 10 + size(fields[0])
        if kind in {"sSub", "sSubSup"}:
            write(x, 88, fields[1], small)
        if kind in {"sSup", "sSubSup"}:
            write(x, 35, fields[-1], small)
    bounds = canvas.getbbox()
    if not bounds or bounds[2] >= canvas.width:
        raise ValueError("数式を画像に収められません。")
    lft, top, right, bottom = bounds
    picture = canvas.crop((lft - 6, top - 6, right + 6, bottom + 6))
    data = BytesIO()
    picture.save(data, "PNG")
    scale = min(0.09, 145 / picture.width)
    return b64encode(data.getvalue()).decode(), round(picture.width * scale, 3), round(picture.height * scale, 3)
