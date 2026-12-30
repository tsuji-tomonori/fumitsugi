"""日本語の組版、ルビと行の折り返し。文字の単位は拡張書記素クラスタ。"""

import re
from copy import deepcopy
from unicodedata import east_asian_width

from lxml import etree as xml

from packages.model.src import office_sections as sections
from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_elements import choice, integer, limited
from packages.model.src.office_package import local, q
from packages.model.src.office_typography import describe

EMPHASIS = {"none": "なし", "dot": "傍点", "comma": "ごま点", "circle": "圏点", "underDot": "下に傍点"}
COMBINATION = {"none": "なし", "round": "丸かっこ", "square": "角かっこ", "angle": "山かっこ", "curly": "波かっこ"}
RUBY = {"add": "ルビを振る", "edit": "ルビと親文字を直す", "remove": "ルビを外す"}
ALIGNMENTS = {"center": "中央", "distributeLetter": "均等割付", "left": "左", "right": "右"}
OPEN = "（〔［｛〈《「『【〖〝‘“｟«([{"
CLOSE = "、。，．・：；？！゛゜ヽヾゝゞ々ーぁぃぅぇぉっゃゅょァィゥェォッャュョヵヶ）〕］｝〉》」』】〗〟’”｠»)]},.:;!?"
HANG = "、。，．,."
JAPANESE = re.compile(r"[\u3000-\u30ff\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af]")


def grid(doc, target, opts):
    section = sections.get(doc, target, edit=True)
    layout = sections.measure(section)
    vertical = w.attr(section.find("{*}textDirection")) == "tbRl"
    width = layout["width"] - layout["left"] - layout["right"] - layout["gutter"]
    height = layout["height"] - layout["top"] - layout["bottom"]
    if vertical:
        width, height = height, width
    if opts.get("action") == "clear":
        w.remove(section.find("{*}docGrid"))
        return
    columns = section.find("{*}cols")
    count = integer(w.attr(columns, "num", 1), 1, 8)
    gap = int(w.attr(columns, "space", 0)) / 20
    width = (width - (count - 1) * gap) / count
    pitch = round(height * 20 / integer(opts["lines"], 1, 200))
    points = int(opts.get("base", "21")) / 2
    if not 1 <= points <= 144 or not 100 <= pitch <= 10000:
        raise ValueError("既定の文字サイズと行数を確認してください。")
    characters = integer(opts["chars"], 1, 200)
    spacing = round((width / characters - points) * 4096)
    if width / characters < 4 or abs(spacing) > 204800:
        raise ValueError("用紙に合わせて文字数を調整してください。")
    w.set_prop(section, "docGrid", w.SECT, type="linesAndChars", linePitch=pitch, charSpace=spacing)


def east_asian(doc, target, opts):
    doc.pkg.edit(doc.pkg.main)
    p = doc.paragraph(target)
    for run in w.selected(doc, p, int(target), opts.get("span"), allow={"ruby", "sectPr"}):
        prop = w.properties(run, "rPr")
        if "em" in opts:
            w.set_prop(prop, "em", val=choice(opts["em"], EMPHASIS))
        if "width" in opts:
            w.set_prop(prop, "w", val=integer(opts["width"], 1, 600))
        if "combine" in opts or "vertical" in opts:
            layout = w.set_prop(prop, "eastAsianLayout", id=integer(target, 1, 25000))
            if "combine" in opts:
                brackets = choice(opts.get("brackets", "none"), COMBINATION)
                w.put(layout, combine=choice(opts["combine"], {"0", "1"}), combineBrackets=brackets)
            if "vertical" in opts:
                w.put(
                    layout,
                    vert=choice(opts["vertical"], {"0", "1"}),
                    vertCompress=choice(opts.get("compress", "1"), {"0", "1"}),
                )


def ruby(doc, target, value, opts):
    p = doc.paragraph(target)
    doc.pkg.edit(doc.pkg.main)
    action = choice(opts.get("action", "add"), RUBY)
    if action == "add":
        selected = w.selected(doc, p, int(target), opts.get("span"), allow={"ruby", "sectPr"})
        wrapper = xml.Element(q(doc.ns, "r"))
        selected[0].addprevious(wrapper)
        node = child(wrapper, "ruby")
        props = child(node, "rubyPr")
        word_child(props, "rubyAlign", val=choice(opts.get("align", "center"), ALIGNMENTS))
        word_child(props, "hps", val=integer(opts.get("size", "11"), 6, 100))
        word_child(props, "hpsRaise", val=integer(opts.get("raise", "22"), 1, 300))
        word_child(props, "hpsBaseText", val=integer(opts.get("baseSize", "21"), 2, 300))
        word_child(props, "lid", val="ja-JP")
        rt = child(node, "rt")
        base = child(node, "rubyBase")
        base.extend(selected)
    else:
        candidates = p.findall("{*}r/{*}ruby")
        node = candidates[integer(opts.get("index", "1"), 1, len(candidates)) - 1]
        rt = node.find("{*}rt")
        base = node.find("{*}rubyBase")
        if rt is None or base is None or not len(base) or any(local(n) != "r" for n in base):
            raise ValueError("ルビの構造を確認してください。")
        if action == "remove":
            parent = node.getparent()
            for run in list(base):
                parent.addprevious(run)
            w.remove(parent)
            return
        if text := opts.get("base"):
            if len(base) != 1 or any(local(n) not in {"rPr", "t"} for n in base[0]):
                raise ValueError("親文字の書式が混在しています。")
            base.replace(base[0], w.fragment(base[0], limited(text, 250)))
    if "\n" in value or "\t" in value:
        raise ValueError("ルビに改行やタブは使えません。")
    if len(rt) > 1 or (len(rt) and local(rt[0]) != "r"):
        raise ValueError("ルビの書式が混在しています。")
    if len(rt):
        rt.replace(rt[0], w.fragment(rt[0], limited(value, 250)))
    else:
        word_text(child(rt, "r"), limited(value, 250))


def visible_runs(p):
    for node in p.iterchildren("{*}r", "{*}sdt"):
        if local(node) == "r":
            yield node
        elif not w.on(node.find("{*}sdtPr/{*}showingPlcHdr")):
            yield from node.findall("{*}sdtContent/{*}r")


def run_style(doc, p, run):
    props = w.effective(doc, p, run)
    style = describe(props)
    if (east := props.get("eastAsianLayout")) is not None:
        style.update(
            vertical=w.attr(east, "vert") in {"true", "1"}, combine=w.attr(east, "combine") in {"true", "1"}
        )
    return style


def segments(doc, p):
    for run in visible_runs(p):
        style = run_style(doc, p, run)
        for item in run.iterchildren("*"):
            name = local(item)
            if name == "ruby":
                base = item.find("{*}rubyBase")
                pronunciation = item.find("{*}rt")
                if base is None or pronunciation is None:
                    raise ValueError("ルビの親文字または読みを確認してください。")
                parent = base.find("{*}r")
                fmt = describe(w.effective(doc, p, parent)) if parent is not None else style
                yield {"text": doc.text(base), "ruby": "".join(doc.text(n) for n in pronunciation), "style": fmt}
            elif name == "t" and not doc.invisible(run):
                yield {"text": item.text or "", "style": style}
            elif name in {"br", "cr", "tab"}:
                yield {
                    "text": "\t" if name == "tab" else "\n",
                    "style": style,
                    "break": w.attr(item, "type", "textWrapping"),
                }


def gap(previous, char, options, size):
    if not previous or previous.isascii() == char.isascii():
        return 0
    left, right = (previous, char) if JAPANESE.match(previous) else (char, previous)
    if (
        JAPANESE.match(left)
        and right.isascii()
        and right.isalnum()
        and options.get("autoSpaceDN" if right.isdigit() else "autoSpaceDE", True)
    ):
        return size * 0.25
    return 0


def glyphs(segments, options, *, step=0.0, vertical=False):
    previous = ""
    for segment in segments:
        style = segment["style"]
        size = float(style.get("size", 10.5))
        width = float(style.get("w", 100)) / 100
        spacing = float(style.get("spacing", 0)) / 20
        text = segment["text"]
        if "ruby" in segment or style.get("combine") or style.get("vertical"):
            chars = [text]
        elif not options.get("wordWrap", False):
            chars = []
            for token in re.split("([A-Za-z0-9]+)", text):
                if token.isascii() and token.isalnum() and len(token) <= 32:
                    chars.append(token)
                else:
                    chars.extend(w.characters(token))
        else:
            chars = w.characters(text)
        for char in chars:
            if not char:
                continue
            advance = 0.0
            for unit in char if len(char) == 1 else w.characters(char):
                factor = 1 if vertical or east_asian_width(unit[0]) in {"F", "W", "A"} else 0.5
                advance += max(0.5, (step or size) * factor * width + spacing)
            if style.get("vertical") and vertical:
                advance = size
            elif style.get("combine"):
                advance = max(size, advance / 2)
            elif char == "\t":
                advance = size * 2
            advance += gap(previous, char[0], options, size)
            yield {**segment, "text": char, "size": size, "advance": advance}
            previous = char[-1]


def wrap(segments, options, width, *, step=0.0, vertical=False):
    line: list[dict] = []
    used = 0.0
    kinsoku = options.get("kinsoku", True)
    ended = False
    for item in glyphs(segments, options, step=step, vertical=vertical):
        text = item["text"]
        if text == "\n":
            yield line, item.get("break", "textWrapping")
            line = []
            used = 0
            ended = True
            continue
        ended = False
        if line and used + item["advance"] > width + 0.01:
            if text in HANG and options.get("overflowPunct"):
                yield line + [item], "wrap"
                line = []
                used = 0
                continue
            carry: list[dict] = []
            if kinsoku:
                if text[0] in CLOSE and len(line) > 1:
                    carry.insert(0, line.pop())
                while len(line) > 1 and (line[-1]["text"][-1] in OPEN or (carry and carry[0]["text"][0] in CLOSE)):
                    carry.insert(0, line.pop())
            yield line, "wrap"
            line = carry
            used = sum(it["advance"] for it in carry)
        line.append(item)
        used += item["advance"]
    if line or ended:
        yield line, "end"


def visible(doc, i, p, mode="after"):

    if set(doc.blocks.get(i, ())) - {"ruby", "sectPr", "tab", "br", "cr", "rPrChange", "pPrChange", "sdt"}:
        return {}
    if {"pPrChange", "rPrChange"} & set(doc.blocks.get(i, ())):
        from packages.model.src.office_changes import decision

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
