"""承認範囲を選ぶ前に、出力と同じ座標を紙面で確認する。"""

import re

from components.ui import browser

SVG = "http://www.w3.org/2000/svg"


def part(parent, tag, **attrs):
    item = browser.document.createElementNS(SVG, tag)
    for name, value in attrs.items():
        item.setAttribute(name, str(value))
    parent.appendChild(item)
    return item


def show(node, plans, fingerprint):
    root = node("pages")
    root.dataset.confirm = fingerprint
    root.replaceChildren()
    for i, plan in enumerate(plans, 1):
        page = part(root, "svg", viewBox=f"0 0 {plan['width']} {plan['height']}", role="group")
        page.setAttribute("aria-label", f"{i}ページ")
        if stamp := plan.get("watermark"):
            x, y, point = plan["stamp"]
            mark = part(
                page, "text", transform=f"translate({x} {y}) rotate(-45)", x=0, y=point * 0.34, fill="#e6e6e6"
            )
            mark.setAttribute("text-anchor", "middle")
            mark.setAttribute("font-size", str(point))
            mark.textContent = stamp
        for x, y, w, h in plan["boxes"]:
            part(page, "rect", x=x, y=y, width=w, height=h, stroke="#8f9499", fill="none").setAttribute(
                "stroke-width", ".45"
            )
        for x, y, width, height, borders, fill in plan.get("cells", []):
            part(page, "rect", x=x, y=y, width=width, height=height, fill="#" + fill if fill else "none")
            for edge, kind, size, color in borders:
                horizontal = edge in {"top", "bottom"}
                for delta in (-size, size) if kind == "double" else (0,):
                    a = x + (width if edge == "right" else 0) + (0 if horizontal else delta)
                    b = y + (height if edge == "bottom" else 0) + (delta if horizontal else 0)
                    line = part(
                        page,
                        "line",
                        x1=a,
                        y1=b,
                        x2=a + (width if horizontal else 0),
                        y2=b + (0 if horizontal else height),
                        stroke="#" + color,
                    )
                    line.setAttribute("stroke-width", str(size))
                    if kind in {"dotted", "dashed"}:
                        line.setAttribute("stroke-dasharray", "1,2" if kind == "dotted" else "4,3")
        for x, y, w, h, encoded in plan["images"]:
            part(page, "image", x=x, y=y, width=w, height=h, href="data:image/png;base64," + encoded)
        for index, (x, y, size, text) in enumerate(plan["lines"]):
            span = part(page, "text", x=x, y=y, fill="#17242a")
            fmt = plan.get("appearance", {}).get(str(index), {})
            if fmt.get("b"):
                span.setAttribute("font-weight", "bold")
            if fmt.get("i"):
                span.setAttribute("font-style", "italic")
            if fmt.get("u") and fmt["u"] != "none":
                span.setAttribute("text-decoration", "underline")
            if re.fullmatch("[a-fA-F0-9]{6}", str(fmt.get("color", ""))):
                span.setAttribute("fill", "#" + fmt["color"])
            span.setAttribute("font-size", str(size))
            span.textContent = text
    node("print-box").hidden = False


def clear(node):
    node("pages").replaceChildren()
    node("pages").dataset.confirm = ""
    node("print-box").hidden = True
