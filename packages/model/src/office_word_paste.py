"""クリップボードから許可した文字・段落書式を取り出し、Word本文に適用する。"""

import re
from copy import deepcopy

from lxml import etree as xml

from packages.model.src import office_paste as paste
from packages.model.src import office_typography as ty
from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_elements import choice
from packages.model.src.office_package import guard, q

MODE = {
    "plain": "テキストのみ",
    "destination": "貼り付け先の書式",
    "source": "元の書式（HTMLの文字・配置・見出し）",
}
ACTIONS = {"after": "段落の後に追加", "replace": "段落を差し替え", "append": "段落の末尾に追加"}
BLOCK = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "li"}
DIRECT = {"b", "i", "color", "strike", "u"}


def styles(node, css):
    attr = paste.font_styles(node, css)
    opts = {k: v for k, v in attr.items() if k in DIRECT}
    for key, name in [("sz", "size"), ("fill", "shading"), ("name", "east")]:
        if key in attr:
            opts[name] = attr[key]
    if "east" in opts:
        opts["latin"] = opts["east"]
    own = node.get("style", "").lower()
    if node.tag == "u" or "underline" in own:
        opts["u"] = "single"
    if node.tag == "s" or "line-through" in own:
        opts["strike"] = "1"
    return opts


def hidden(node, css):
    raw = ";".join(css.get(c, "") for c in node.get("class", "").split()) + ";" + node.get("style", "")
    return node.tag in {"style", "head", "title", "xml", "del", "o:p", "meta"} or (
        re.search(
            r"(?i)display\s*:\s*none|visibility\s*:\s*hidden|mso-(hide|element)\s*:|MsoComment",
            raw + ";" + node.get("class", ""),
        )
        or node.get("hidden") is not None
    )


def walk(node, css, parent, depth=0):
    if depth > 32:
        raise ValueError("貼り付ける書式の入れ子を減らしてください。")
    if hidden(node, css):
        return
    attrs = parent | styles(node, css)
    if node.tag == "br":
        yield "\n", attrs
    if node.text:
        yield node.text.replace("\xa0", " "), attrs
    for child_node in node.iterchildren("*"):
        yield from walk(child_node, css, attrs, depth + 1)
        if child_node.tail:
            yield child_node.tail.replace("\xa0", " "), attrs


def source(value):
    body, css = paste.fragment(value, "body")
    if body.find(".//table") is not None:
        raise ValueError("表はWord表またはテキストで貼り付けてください。")
    blocks = [n for n in body.iter("*") if n.tag in BLOCK]
    if any(any(p.tag in BLOCK for p in n.iterancestors()) for n in blocks):
        raise ValueError("段落の入れ子はテキストで貼り付けてください。")
    for node in blocks or [body]:
        if hidden(node, css) or any(hidden(p, css) for p in node.iterancestors()):
            continue
        tag = str(node.tag)
        level = int(tag[-1]) if tag.startswith("h") else 0
        if heading := re.fullmatch("MsoHeading([1-9])", node.get("class", "")):
            level = int(heading[1])
        align = paste.font_styles(node, css).get("horizontal")
        yield level, align, list(walk(node, css, {}))


def import_text(doc, target, value, opts):
    mode = choice(opts.get("mode", "plain"), MODE)
    action = choice(opts.get("action", "after"), ACTIONS)
    p = doc.paragraph(target, plain=action != "after")
    if p.getparent() != doc.body:
        raise ValueError("本文の段落を選んでください。")
    if opts.get("html") == "1":
        if mode != "source":
            raise ValueError("書式の貼り付け方法を確認してください。")
        rows = list(source(value))
    elif mode == "source":
        raise ValueError("元書式の情報がありません。テキストまたは貼り付け先の書式を選んでください。")
    else:
        rows = [
            (0, None, [(part.replace("\v", "\n"), {})])
            for part in value.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        ]
    if not rows or len(rows) > 500 or not any(text for _, _, runs in rows for text, fmt in runs):
        raise ValueError("貼り付ける本文は1〜500段落で指定してください。")
    doc.pkg.edit(doc.pkg.main)
    basis = p.find("{*}pPr")
    origin = p.find("{*}r/{*}rPr")
    anchor = p
    for index, (level, align, runs) in enumerate(rows):
        if not index and action == "append":
            line = p
        else:
            line = xml.Element(q(doc.ns, "p"))
            if not index and action == "replace":
                doc.body.replace(p, line)
            else:
                anchor.addnext(line)
            anchor = line
            if mode == "destination" and basis is not None:
                props = deepcopy(basis)
                w.remove(props.find("{*}sectPr"))
                line.append(props)
            if level:
                w.set_heading(doc, line, level)
            if align:
                word_child(w.properties(line, "pPr"), "jc", val="both" if align == "justify" else align)
        for word, attrs in runs:
            if not word:
                continue
            run = child(line, "r")
            if mode == "destination" and origin is not None:
                run.append(deepcopy(origin))
            if mode == "source" and attrs:
                ty.fonts(child(run, "rPr"), attrs)
            word_text(run, word)
        guard(doc.pkg.start)
