"""文字・段落の直接指定と、スタイル定義による一括変更を分ける。"""

import re
from copy import deepcopy
from decimal import Decimal

from lxml import etree as xml

from packages.model.src import office_word as w
from packages.model.src.office_create import word_child
from packages.model.src.office_document import paragraph_range
from packages.model.src.office_elements import choice, color, dimension, integer, limited, ordered
from packages.model.src.office_package import WORD, guard, local, q

ALIGN = {"left": "左", "center": "中央", "right": "右", "both": "両端", "distribute": "均等割付"}
HIGHLIGHT = {
    "none": "なし",
    "yellow": "黄",
    "green": "緑",
    "cyan": "水色",
    "magenta": "赤紫",
    "blue": "青",
    "red": "赤",
    "lightGray": "薄い灰",
}
UNDERLINE = {
    "none": "解除",
    "single": "一重",
    "double": "二重",
    "dotted": "点線",
    "dash": "破線",
    "wave": "波線",
    "thick": "太線",
    "words": "単語のみ",
}
BASELINE = {"baseline": "標準", "superscript": "上付き", "subscript": "下付き"}
BORDERS = {"single": "実線", "double": "二重", "dashed": "破線", "dotted": "点線", "nil": "なし"}
LEADERS = {"none": "なし", "dot": "点", "hyphen": "ハイフン", "underscore": "下線", "middleDot": "中点"}
TABS = {"left": "左", "center": "中央", "right": "右", "decimal": "小数点", "bar": "縦線", "clear": "解除"}
THEME = {"major": "見出し", "minor": "本文"}
ACTIONS = {
    "apply": "直接指定",
    "clear": "直接指定を解除",
    "copy": "別段落から書式をコピー",
    "style": "スタイル定義を更新",
}
STYLE_ACTIONS = {
    "create": "スタイルを作成",
    "modify": "基準と次のスタイルを変更",
    "apply": "適用",
    "reset": "標準に戻す",
}


def style_root(doc):
    paths = doc.pkg.targets(doc.pkg.main, "styles")
    if len(paths) > 1:
        raise ValueError("スタイル定義が重複しています。")
    if paths:
        return doc.pkg.edit(paths[0])
    root = xml.Element(q(doc.ns, "styles"), nsmap={"w": doc.ns})
    directory = doc.pkg.main.rsplit("/", 1)[0]
    doc.pkg.attach(doc.pkg.main, directory + "/styles.xml", root, WORD + "styles+xml", "styles")
    return root


def ensure_style(doc, key, kind):
    if key not in doc.styles or w.attr(doc.styles[key], "type") != kind:
        raise ValueError("スタイルの識別子と種類を確認してください。")
    return doc.styles[key]


def define(doc, key, name, opts):
    root = style_root(doc)
    kind = choice(opts.get("type", "paragraph"), {"paragraph", "character"})
    if opts["action"] == "create":
        if not re.fullmatch(r"[\w.-]{1,64}", key) or key.casefold() in {n.casefold() for n in doc.styles}:
            raise ValueError("一意なスタイルの識別子を指定してください。")
        item = word_child(root, "style", type=kind, styleId=key, customStyle=1)
        doc.styles[key] = item
        word_child(item, "name", val=limited(name or key))
        word_child(item, "qFormat")
    else:
        item = ensure_style(doc, key, kind)
        if name:
            w.set_prop(item, "name", w.STYLE, val=limited(name))
    for prop in ("basedOn", "next"):
        if not (target := opts.get(prop)):
            continue
        if target == "-":
            w.remove(item.find("{*}" + prop))
            continue
        if prop == "next" and kind != "paragraph":
            raise ValueError("次の段落には段落スタイルを選んでください。")
        ensure_style(doc, target, kind)
        w.set_prop(item, prop, w.STYLE, val=target)
    list(w.hierarchy(doc, key))
    if level := opts.get("level"):
        if kind != "paragraph":
            raise ValueError("見出しは段落スタイルを選択してください。")
        props = w.properties(item, "pPr")
        w.set_prop(props, "outlineLvl", w.PPR, val=(integer(level, 0, 9) or 10) - 1)


def apply_style(doc, target, value, opts):
    kind = opts.get("type", "paragraph")
    action = choice(opts["action"], STYLE_ACTIONS)
    if action in {"create", "modify"}:
        define(doc, target, value, opts)
        return
    if action == "apply":
        ensure_style(doc, value, kind)
    doc.pkg.edit(doc.pkg.main)
    for i in paragraph_range(target, len(doc.lines)):
        p = doc.paragraph(i)
        if kind == "paragraph":
            props = w.properties(p, "pPr")
            w.remove(props.find("{*}outlineLvl"))
            if action == "reset":
                w.remove(props.find("{*}pStyle"))
            else:
                w.set_prop(props, "pStyle", w.PPR, val=value)
        else:
            choice(kind, {"character"})
            for run in w.selected(doc, p, i, opts.get("span")):
                props = w.properties(run, "rPr")
                if action == "reset":
                    w.remove(props.find("{*}rStyle"))
                else:
                    w.set_prop(props, "rStyle", val=value)
        guard(doc.pkg.start)


def fonts(props, opts):
    if theme := opts.get("theme"):
        mode = choice(theme, THEME)
        w.set_prop(
            props,
            "rFonts",
            asciiTheme=mode + "HAnsi",
            hAnsiTheme=mode + "HAnsi",
            eastAsiaTheme=mode + "EastAsia",
            ascii=None,
            hAnsi=None,
            eastAsia=None,
        )
    if east := opts.get("east"):
        w.set_prop(props, "rFonts", eastAsia=limited(east, 63), eastAsiaTheme=None)
    if latin := opts.get("latin"):
        w.set_prop(props, "rFonts", ascii=limited(latin, 63), hAnsi=latin, asciiTheme=None, hAnsiTheme=None)
    if size := opts.get("size"):
        half = Decimal(dimension(size, 1, 1638)) * 2
        if int(half) != half:
            raise ValueError("文字サイズは0.5ポイント単位です。")
        w.set_prop(props, "sz", val=int(half))
        w.set_prop(props, "szCs", val=int(half))
    if rgb := opts.get("color"):
        w.set_prop(props, "color", val=color(rgb), themeColor=None, themeTint=None, themeShade=None)
    for key in ("b", "i", "strike", "snapToGrid"):
        if key in opts:
            w.set_prop(props, key, val=choice(opts[key], {"0", "1"}))
            if key == "strike":
                w.remove(props.find("{*}dstrike"))
    for key, choices in (("u", UNDERLINE), ("vertAlign", BASELINE), ("highlight", HIGHLIGHT)):
        if key in opts:
            w.set_prop(props, key, val=choice(opts[key], choices))
    if space := opts.get("spacing"):
        w.set_prop(props, "spacing", val=w.twips(space, -100, 100))
    if pct := opts.get("width"):
        w.set_prop(props, "w", val=integer(pct, 1, 600))
    if fill := opts.get("shading"):
        w.set_prop(props, "shd", val="clear", fill=color(fill), themeFill=None)
    if border := opts.get("border"):
        w.set_prop(
            props,
            "bdr",
            val=choice(border, BORDERS),
            sz=integer(opts.get("borderSize", "4"), 2, 96),
            color=color(opts.get("borderColor", "000000")),
        )


def tabs(props, text):
    items = ordered(props, "tabs", w.PPR)
    for node in list(items):
        items.remove(node)
    if text == "-":
        w.remove(items)
        return
    last = -1
    for entry in text.split(","):
        fields = entry.split("/")
        if len(fields) != 3 or len(items) >= 32:
            raise ValueError("タブは位置/種類/リーダーをカンマで区切ります。")
        position, kind, leader = fields
        current = int(w.twips(position))
        if current <= last:
            raise ValueError("タブ位置は昇順で指定してください。")
        last = current
        word_child(items, "tab", val=choice(kind, TABS), pos=current, leader=choice(leader, LEADERS))


def paragraph(props, opts):
    if alignment := opts.get("align"):
        w.set_prop(props, "jc", w.PPR, val=choice(alignment, ALIGN))
    if "firstLine" in opts and "hanging" in opts:
        raise ValueError("字下げとぶら下げは片方だけ指定してください。")
    for key in ("left", "right", "firstLine", "hanging"):
        if key in opts:
            item = w.set_prop(
                props,
                "ind",
                w.PPR,
                **{key: w.twips(opts[key], -720 if key in {"left", "right"} else 0), key + "Chars": None},
            )
            if key in {"firstLine", "hanging"}:
                other = "firstLine" if key == "hanging" else "hanging"
                w.put(item, **{other: None, other + "Chars": None})
            else:
                other = "start" if key == "left" else "end"
                w.put(item, **{other: None, other + "Chars": None})
    for key in ("before", "after"):
        if key in opts:
            w.set_prop(
                props, "spacing", w.PPR, **{key: w.twips(opts[key]), key + "Lines": None, key + "Autospacing": "0"}
            )
    if line := opts.get("line"):
        rule = choice(opts.get("lineRule", "auto"), {"auto", "exact", "atLeast"})
        amount = round(Decimal(dimension(line, 0.1, 50)) * 240) if rule == "auto" else w.twips(line, 0.5)
        w.set_prop(props, "spacing", w.PPR, line=amount, lineRule=rule)
    if tab := opts.get("tabs"):
        tabs(props, tab)
    for prop in (
        "keepNext",
        "keepLines",
        "widowControl",
        "pageBreakBefore",
        "kinsoku",
        "wordWrap",
        "overflowPunct",
        "autoSpaceDE",
        "autoSpaceDN",
        "snapToGrid",
    ):
        if prop in opts:
            w.set_prop(props, prop, w.PPR, val=choice(opts[prop], {"0", "1"}))


def direct(target, tag, source=None):
    keep = {"pStyle", "rStyle", "sectPr", "pPrChange", "rPrChange", "numPr"}
    dest = w.properties(target, tag)
    for item in list(dest):
        if local(item) not in keep:
            dest.remove(item)
    if source is None:
        return
    order = w.PPR if tag == "pPr" else w.RPR
    for item in source.iterchildren("*"):
        if local(item) in keep:
            continue
        if local(item) not in order:
            raise ValueError("未対応の書式があるためコピーを中止しました。")
        dest.replace(ordered(dest, local(item), order), deepcopy(item))


def update(doc, target, opts, *, runs):
    method = choice(opts.get("action", "apply"), ACTIONS)
    tag = "rPr" if runs else "pPr"
    formatter = fonts if runs else paragraph
    if method == "style":
        if target not in doc.styles or w.attr(doc.styles[target], "type") not in (
            {"character", "paragraph"} if runs else {"paragraph"}
        ):
            raise ValueError("変更するスタイルを選択してください。")
        style_root(doc)
        formatter(w.properties(doc.styles[target], tag), opts)
        return
    source = None
    if method == "copy":
        pos, _, span = opts["from"].partition("/")
        before = doc.paragraph(pos)
        if runs:
            chosen = w.selected(doc, before, int(pos), span, split=False)
            before = chosen[0]
            if len({xml.tostring(n.find("{*}rPr")) if n.find("{*}rPr") is not None else b"" for n in chosen}) > 1:
                raise ValueError("コピー元の文字書式が混在しています。")
        source = deepcopy(before.find("{*}" + tag))
    doc.pkg.edit(doc.pkg.main)
    for i in paragraph_range(target, len(doc.lines)):
        p = doc.paragraph(i)
        elements = w.selected(doc, p, i, opts.get("span")) if runs else [p]
        for element in elements:
            if method in {"clear", "copy"}:
                direct(element, tag, source)
            else:
                formatter(w.properties(element, tag), opts)
        guard(doc.pkg.start)


def describe(props):
    data = {}
    if props.get("rFonts") is not None:
        node = props["rFonts"]
        for key in ("ascii", "eastAsia", "asciiTheme", "eastAsiaTheme"):
            if family := w.attr(node, key):
                data[key] = family
    for key in (
        "b",
        "i",
        "strike",
        "keepNext",
        "keepLines",
        "widowControl",
        "kinsoku",
        "pageBreakBefore",
        "snapToGrid",
        "autoSpaceDE",
        "autoSpaceDN",
        "wordWrap",
        "overflowPunct",
    ):
        if key in props:
            data[key] = w.on(props[key])
    for key in ("color", "highlight", "u", "vertAlign", "w", "jc", "rStyle", "pStyle", "em"):
        if key in props:
            data[key] = w.attr(props[key])
    if "sz" in props:
        data["size"] = int(str(w.attr(props["sz"]))) / 2
    if "shd" in props:
        data["shading"] = w.attr(props["shd"], "fill")
    if "bdr" in props:
        data["border"] = w.attr(props["bdr"])
    for tag, names in (
        ("ind", ("left", "right", "hanging", "firstLine")),
        ("spacing", ("before", "after", "line", "lineRule", "val")),
    ):
        if tag in props:
            for key in names:
                if (value := w.attr(props[tag], key)) is not None:
                    data["spacing" if key == "val" else key] = value
    return data


def inspect(doc, target, opts):
    values = []
    for i in paragraph_range(target, len(doc.lines)):
        p = doc.paragraph(i)
        runs = w.selected(doc, p, i, opts.get("span"), split=False)
        for run in runs:
            values.append(describe(w.effective(doc, p, run)) | describe(w.effective(doc, p)))
        guard(doc.pkg.start)
    all_keys = sorted({k for r in values for k in r})
    combined = {
        k: values[0].get(k) if all(n.get(k) == values[0].get(k) for n in values) else "混在" for k in all_keys
    }
    return {"format": combined, "source": "　".join(f"{k} {v}" for k, v in combined.items()) or "文書の既定書式"}


def visible(doc, i, p, mode="after"):
    from packages.model.src.office_japanese import segments

    if set(doc.blocks.get(i, ())) - {"ruby", "sectPr", "tab", "br", "cr", "rPrChange", "pPrChange", "sdt"}:
        return {}
    if {"pPrChange", "rPrChange"} & set(doc.blocks.get(i, ())):
        from packages.model.src.office_review import decision

        if mode == "markup":
            return {}
        p = deepcopy(p)
        for change in list(p.iter("{*}rPrChange", "{*}pPrChange")):
            decision(change, mode == "after", doc.ns)
    data = []
    for r in segments(doc, p):
        data.append(r)
        if len(data) > 200:
            return {}
    if "".join(n["text"] for n in data) != doc.lines[i]:
        return {}
    return {
        "segments": data,
        "layout": describe(w.effective(doc, p)),
        "vertical": doc.section_index[i] in doc.vertical,
    }
