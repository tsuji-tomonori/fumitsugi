"""確認画面と入力済み数式の静止画を同じPNGから作る。"""

from lxml import etree as xml

from packages.model.src import office_raster as art


def raster(expr):
    if len(str(expr)) > 350:
        raise ValueError("静止画に収まる数式を指定してください。")
    picture = art.canvas(2800, 1300)
    ink = "#172737"
    normal, small, large = 48, 31, 76
    right = bottom = 0

    def size(s, f=normal):
        return art.advance(s, f)

    def write(x, y, value, f=normal, anchor="lm"):
        nonlocal right, bottom
        right = max(right, x + size(value, f) * (1 if anchor == "lm" else 0.5))
        bottom = max(bottom, y + f * 0.76)
        if right >= 2795 or bottom > 1300:
            raise ValueError("静止画の寸法を超えます。")
        art.caption(picture, value, x, y, f, ink, anchor == "mm")

    def rule(path, edge, base):
        nonlocal right, bottom
        right = max(right, edge)
        bottom = max(bottom, base)
        xml.SubElement(picture, "path", {"d": path, "stroke": ink, "fill": "none", "stroke-width": "3"})

    kind, *fields = expr
    if kind == "matrix":
        rows = fields[0]
        x = 25
        h = len(rows) * 70 + 20
        if h > 1250:
            raise ValueError("行列の行数を減らしてください。")
        rule(f"M{x} 10 H8 V{h} H{x}", x, h)
        for column in zip(*rows, strict=True):
            width = max(size(v) for v in column) + 35
            for i, v in enumerate(column):
                write(x + width / 2, 50 + i * 70, v, normal, "mm")
            x += width
        rule(f"M{x} 10 H{x + 17} V{h} H{x}", x + 17, h)
    elif kind == "f":
        wide = max(map(size, fields)) + 30
        write(wide / 2, 40, fields[0], normal, "mm")
        rule(f"M3 77 H{wide}", wide, 77)
        write(wide / 2, 112, fields[1], normal, "mm")
    elif kind == "rad":
        a, b = fields
        x = 10 + size(a, small)
        write(6, 31, a, small)
        write(x, 62, "√", large)
        write(x + 50, 65, b)
        rule(f"M{x + 46} 28 H{x + 56 + size(b)}", x + 56 + size(b), 28)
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
    w, h = round(right + 8), round(bottom + 7)
    if w > 2800 or h > 1300:
        raise ValueError("数式を画像に収められません。")
    picture.set("width", str(w))
    picture.set("height", str(h))
    scale = min(0.09, 145 / w)
    return art.encoded(picture), round(w * scale, 3), round(h * scale, 3)
