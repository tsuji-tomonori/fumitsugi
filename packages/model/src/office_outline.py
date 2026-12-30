"""段落番号と章の範囲をWordの見出し・番号定義に結び付ける。"""

import re
from copy import deepcopy

from lxml import etree as xml

from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_child
from packages.model.src.office_document import paragraph_range
from packages.model.src.office_elements import choice, integer, ordered, part_name
from packages.model.src.office_package import WORD, guard, local, q

KANA = "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン"
FORMATS = {
    "outline": "第1章 → 第1条 → (1) → ア",
    "nested": "1 → 1.1 → 1.1.1",
    "decimal": "1. 2. 3.",
    "bullet": "箇条書き",
    "kana": "ア イ ウ",
}
LIST_ACTION = {
    "new": "新規リスト",
    "continue": "番号を継続",
    "restart": "開始番号を指定して再開",
    "level": "階層変更",
    "clear": "解除",
}
CHAPTER = {"move": "移動", "copy": "複製", "remove": "削除"}
NUM_ORDER = ["numPicBullet", "abstractNum", "num", "numIdMacAtCleanup"]


def numbering(doc, edit=False):
    pkg = doc.pkg
    parts = pkg.targets(pkg.main, "numbering")
    if parts:
        return pkg.edit(parts[0]) if edit else pkg.trees[parts[0]]
    if not edit:
        return None
    root = xml.Element(q(doc.ns, "numbering"), nsmap={"w": doc.ns})
    pkg.attach(pkg.main, part_name(pkg, "", "numbering"), root, WORD + "numbering+xml", "numbering")
    return root


def format_level(kind, n):
    token = "%" + str(n)
    if kind == "outline":
        if n <= 3:
            return "decimal", ["第%1章", "第%2条", "(%3)"][n - 1]
        return "aiueoFullWidth", token
    if kind == "nested":
        return "decimal", ".".join("%" + str(i) for i in range(1, n + 1))
    if kind == "bullet":
        return "bullet", "・"
    return ("aiueoFullWidth", token) if kind == "kana" else ("decimal", token + ".")


def next_id(root, tag, key):
    return max((int(str(w.attr(item, key))) for item in root.findall("{*}" + tag)), default=0) + 1


def define(doc, root, style, headings):
    key = next_id(root, "abstractNum", "abstractNumId")
    abstract = w.put(ordered(root, "abstractNum", NUM_ORDER, multiple=True), abstractNumId=key)
    word_child(abstract, "multiLevelType", val="multilevel")
    for n in range(1, 10):
        fmt, token = format_level(style, n)
        item = word_child(abstract, "lvl", ilvl=n - 1)
        word_child(item, "start", val=1)
        word_child(item, "numFmt", val=fmt)
        if headings and (name := w.heading_style(doc, n)):
            word_child(item, "pStyle", val=name)
        word_child(item, "suff", val="space")
        word_child(item, "lvlText", val=token)
        word_child(item, "lvlJc", val="left")
        word_child(child(item, "pPr"), "ind", left=280 * n, hanging=280)
    return str(key)


def paragraph_number(doc, p):
    value = level = None
    for props in w.style_properties(doc, p):
        if props is None or (item := props.find("{*}numPr")) is None:
            continue
        if value is None:
            value = doc.val(item, "{*}numId")
        if level is None:
            level = doc.val(item, "{*}ilvl")
    if level is None:
        level = max(0, doc.heading(p) - 1)
    return value or "0", integer(level, 0, 8)


def change(doc, target, opts):
    region = paragraph_range(target, len(doc.lines))
    action = choice(opts.get("action", "new"), LIST_ACTION)
    level = integer(opts["level"], 1, 9) - 1 if opts.get("level") else None
    headings = opts.get("headings") == "1"
    root = numbering(doc, edit=True)
    if root is None:
        raise ValueError("番号の定義がありません。")
    doc.pkg.edit(doc.pkg.main)
    identifier = "0"
    if action != "clear":
        if action == "new":
            key = define(doc, root, choice(opts.get("format", "outline"), FORMATS), headings)
        else:
            start = region.start if action == "level" else region.start - 1
            identifier = opts.get("id") or next(
                (key for i in range(start, 0, -1) if (key := paragraph_number(doc, doc.paragraph(i))[0]) != "0"),
                "0",
            )
            source = next((n for n in root.findall("{*}num") if w.attr(n, "numId") == identifier), None)
            if source is None:
                raise ValueError("継続するリストの番号を確認してください。")
            key = doc.val(source, "{*}abstractNumId")
        if action in {"new", "restart"}:
            identifier = str(next_id(root, "num", "numId"))
            num = w.put(ordered(root, "num", NUM_ORDER, multiple=True), numId=identifier)
            word_child(num, "abstractNumId", val=key)
            if action == "restart" or "start" in opts:
                item = word_child(num, "lvlOverride", ilvl=level or 0)
                word_child(item, "startOverride", val=integer(opts.get("start", 1), 1, 32767))
    for i in region:
        p = doc.paragraph(i)
        if i in doc.fields or "sdt" in doc.blocks.get(i, ()):
            raise ValueError("目次や入力欄を除いて指定してください。")
        n = level if level is not None else max(doc.heading(p) - 1, 0)
        if headings and action != "clear":
            w.set_heading(doc, p, n + 1)
        props = w.properties(p, "pPr")
        item = w.set_prop(props, "numPr", w.PPR)
        if item.find("{*}numberingChange") is not None:
            raise ValueError("番号の変更履歴を先に処理してください。")
        if action == "clear":
            w.remove(item.find("{*}ilvl"))
        else:
            w.set_prop(item, "ilvl", ["ilvl", "numId", "numberingChange", "ins"], val=n)
        w.set_prop(item, "numId", ["ilvl", "numId", "numberingChange", "ins"], val=identifier)
        if i % 200 == 0:
            guard(doc.pkg.start)


def convert(number, fmt):
    from packages.model.src.office_paper import format_number

    if fmt in {"aiueo", "aiueoFullWidth", "upperLetter", "lowerLetter"}:
        letters = KANA if fmt.startswith("aiueo") else "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        value = ""
        while number > 0:
            number, offset = divmod(number - 1, len(letters))
            value = letters[offset] + value
        return value.lower() if fmt == "lowerLetter" else value
    return format_number(number, fmt)


def definitions(doc, root):
    templates = {
        w.attr(n, "abstractNumId"): {int(str(w.attr(item, "ilvl"))): item for item in n.findall("{*}lvl")}
        for n in root.findall("{*}abstractNum")
    }
    result = {}
    for num in root.findall("{*}num"):
        key = w.attr(num, "numId")
        levels = templates.get(doc.val(num, "{*}abstractNumId"), {}).copy()
        overrides = {}
        for item in num.findall("{*}lvlOverride"):
            n = int(str(w.attr(item, "ilvl")))
            if (level := item.find("{*}lvl")) is not None:
                levels[n] = level
            if start := doc.val(item, "{*}startOverride"):
                overrides[n] = int(start)
        result[key] = (levels, overrides)
    return result


def labels(doc):
    root = numbering(doc)
    if root is None:
        return {}
    lists = definitions(doc, root)
    counters: dict[str, dict[int, int]] = {}
    result = {}
    for i, p in enumerate(doc.paragraphs, 1):
        key, n = paragraph_number(doc, p)
        if key not in lists or key == "0":
            continue
        levels, overrides = lists[key]
        if n not in levels:
            continue
        counts = counters.setdefault(key, {})
        for depth in list(counts):
            source = levels.get(depth)
            restart = int(doc.val(source, "{*}lvlRestart") or depth) if source is not None else depth
            if depth > n and n < restart:
                del counts[depth]
        formatted = {}
        for depth in range(n + 1):
            level = levels.get(depth)
            if level is None:
                continue
            start = integer(overrides.get(depth, doc.val(level, "{*}start") or "1"), 0, 2**31 - 1)
            if depth == n:
                counts[n] = counts.get(n, start - 1) + 1
            formatted[str(depth + 1)] = convert(counts.get(depth, start), doc.val(level, "{*}numFmt") or "decimal")
        pattern = doc.val(levels[n], "{*}lvlText") or ""
        if len(pattern) > 200:
            raise ValueError("番号の表示形式が長すぎます。")
        result[i] = {
            "list": key,
            "level": n + 1,
            "label": re.sub(r"%([1-9])", lambda m, values=formatted: values.get(m[1], ""), pattern),
        }
        if i % 200 == 0:
            guard(doc.pkg.start)
    return result


def chapters(doc):
    entries = []
    stack: list[dict] = []
    for i, p in enumerate(doc.paragraphs, 1):
        level = doc.heading(p)
        if not level or p.getparent() != doc.body:
            continue
        while stack and stack[-1]["level"] >= level:
            stack.pop()["end"] = i - 1
        entry = dict(
            target=str(i),
            level=level,
            end=len(doc.lines),
            label=doc.lines[i][:120],
            number=doc.numbers.get(i, {}).get("label", ""),
        )
        entries.append(entry)
        stack.append(entry)
    return entries


def validate_chunk(doc, chunk, action):
    markers = set()
    end = set()
    for element in chunk:
        for item in element.iter("*"):
            name = local(item)
            if name == "bookmarkStart":
                markers.add(w.attr(item, "id"))
            elif name == "bookmarkEnd":
                end.add(w.attr(item, "id"))
            elif name == "sectPr" or name in {
                "commentRangeStart",
                "commentRangeEnd",
                "moveFrom",
                "moveTo",
                "ins",
                "del",
                "sdt",
            }:
                raise ValueError("節区切り・校閲中の範囲・入力欄を含む章は分割できません。")
            elif action != "move" and name in {"drawing", "footnoteReference", "endnoteReference", "pict"}:
                raise ValueError("図または脚注のある章は移動のみ可能です。")
    if markers != end:
        raise ValueError("章をまたぐブックマークを先に確認してください。")


def clone(doc, chunk):
    copies = [deepcopy(n) for n in chunk]
    next_number = next_id_for_mark(doc)
    mapping: dict[str, str] = {}
    keys = {}
    for item in copies:
        for n in item.iter("*"):
            for key in list(n.attrib):
                if xml.QName(key).localname in {"paraId", "textId"}:
                    n.attrib.pop(key)
            if local(n) == "bookmarkStart":
                name = str(w.attr(n, "name"))
                new = "Copy" + str(next_number) + "_" + name[:22]
                if new in doc.markers:
                    raise ValueError("複製先のブックマーク名が重複します。")
                mapping[name] = new
                keys[w.attr(n, "id")] = str(next_number)
                w.put(n, name=new, id=next_number)
                next_number += 1
    for item in copies:
        for n in item.iter("*"):
            if local(n) == "bookmarkEnd":
                w.put(n, id=keys[w.attr(n, "id")])
            elif local(n) == "hyperlink" and w.attr(n, "anchor") in mapping:
                w.put(n, anchor=mapping[str(w.attr(n, "anchor"))])
            elif local(n) in {"fldSimple", "instrText"}:
                original = w.attr(n, "instr", n.text or "")
                updated = re.sub(
                    r"(?i)(\b(?:REF|PAGEREF|NOTEREF)\s+)([\w]+)",
                    lambda m: m.group(1) + mapping.get(m.group(2), m.group(2)),
                    original,
                )
                if local(n) == "fldSimple":
                    w.put(n, instr=updated)
                else:
                    n.text = updated
    return copies


def next_id_for_mark(doc):
    return max((int(str(w.attr(n, "id"))) for n in doc.root.iter("{*}bookmarkStart")), default=0) + 1


def rearrange(doc, target, opts):
    key = choice(opts["action"], CHAPTER)
    entry = next((e for e in chapters(doc) if e["target"] == str(target)), None)
    if not entry:
        raise ValueError("移動する章の見出しを指定してください。")
    doc.pkg.edit(doc.pkg.main)
    first = doc.paragraph(target)
    last = doc.paragraph(entry["end"])
    while last.getparent() != doc.body:
        last = last.getparent()
    chunk = list(doc.body)[doc.body.index(first) : doc.body.index(last) + 1]
    validate_chunk(doc, chunk, key)
    if key == "remove":
        if entry["end"] - int(target) + 1 >= len(doc.paragraphs):
            raise ValueError("本文の全体は削除できません。")
        for item in chunk:
            doc.body.remove(item)
        return
    destination = opts.get("before", "-")
    anchor = doc.body.find("{*}sectPr") if destination == "-" else doc.paragraph(destination)
    if anchor is not None and (anchor.getparent() != doc.body or (anchor in chunk and key == "move")):
        raise ValueError("移動先に章の外の本文を指定してください。")
    for item in clone(doc, chunk) if key == "copy" else chunk:
        if anchor is None:
            doc.body.append(item)
        else:
            anchor.addprevious(item)
