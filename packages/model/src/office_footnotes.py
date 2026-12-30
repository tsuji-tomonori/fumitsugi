"""Word脚注と文末脚注を本文の出現順で番号付けし、注記部品と相互参照を更新する。"""

from lxml import etree as xml

from packages.model.src import (
    office_outline as outline,
)
from packages.model.src import (
    office_references as ref,
)
from packages.model.src import (
    office_sections as sec,
)
from packages.model.src import (
    office_word as w,
)
from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_elements import choice, integer, limited, ordered
from packages.model.src.office_package import WORD, local, q
from packages.model.src.office_paper import format_number

KINDS = {"footnote": "脚注", "endnote": "文末脚注"}
METHOD = {
    "edit": "注記を編集",
    "move": "移動",
    "convert": "脚注・文末脚注の変換",
    "reference": "注番号の相互参照",
    "unref": "注番号への参照を解除",
    "remove": "注を削除",
}
SEPARATOR = {"keep": "そのまま", "standard": "既定の区切り線", "none": "線を消す", "text": "指定文字"}
RESTART = {"continuous": "連番", "eachSect": "節ごと"}
TAGS = {"footnoteReference", "endnoteReference"}


def root(doc, kind, *, edit=False):
    pkg = doc.pkg
    name = kind + "s"
    paths = pkg.targets(pkg.main, name)
    if paths:
        return pkg.edit(paths[0]) if edit else pkg.trees[paths[0]]
    if not edit:
        return None
    element = xml.Element(q(doc.ns, name), nsmap={"w": doc.ns})
    pkg.attach(pkg.main, "word/" + name + ".xml", element, WORD + name + "+xml", name)
    props = ordered(sec.settings(doc), kind + "Pr", sec.SETTINGS)
    for item in props.findall("{*}" + kind):
        props.remove(item)
    for number, key in [(-1, "separator"), (0, "continuationSeparator")]:
        special = word_child(element, kind, type=key, id=number)
        child(child(child(special, "p"), "r"), key)
        word_child(props, kind, id=number)
    return element


def layout(doc, target, value, opts):
    kind = choice(opts["type"], KINDS)
    mode = choice(opts.get("restart", "continuous"), RESTART)
    style = choice(opts.get("number", "decimal"), sec.NUMBER)
    tags = ["pos", "numFmt", "numStart", "numRestart", kind]
    props = ordered(sec.get(doc, target, edit=True), kind + "Pr", w.SECT)
    w.set_prop(props, "numFmt", tags, val=style)
    w.set_prop(props, "numStart", tags, val=integer(opts.get("start", 1), 1, 9999))
    w.set_prop(props, "numRestart", tags, val=mode)
    line = choice(opts.get("separator", "keep"), SEPARATOR)
    if line != "keep":
        tree = root(doc, kind, edit=True)
        if tree is None:
            raise ValueError("注の区切り線がありません。")
        special = next((n for n in tree if w.attr(n, "type") == "separator"), None)
        if special is None or any(
            local(node) in {"drawing", "fieldChar", "tbl", "sdt"} for node in special.iter("*")
        ):
            raise ValueError("区切り線をWordで確認してください。")
        for p in list(special):
            special.remove(p)
        run = child(child(special, "p"), "r")
        if line == "standard":
            child(run, "separator")
        elif line == "text":
            word_text(run, limited(value, 100))
    refresh(doc)


def definitions(doc):
    result = {}
    for kind in KINDS:
        tree = root(doc, kind)
        if tree is None:
            continue
        for item in tree.iterchildren(q(doc.ns, kind)):
            key = (kind, w.attr(item, "id"))
            if key in result:
                raise ValueError("注の識別子が重複しています。")
            result[key] = item
    return result


def prop(doc, section, kind, key, default):
    source = doc.sections[section - 1]
    path = "{*}" + kind + "Pr/{*}" + key
    val = doc.val(source, path) if source is not None else None
    if val:
        return val
    for name in doc.pkg.targets(doc.pkg.main, "settings"):
        return doc.val(doc.pkg.trees[name], path) or default
    return default


def marked(run):
    left = run.getprevious()
    right = run.getnext()
    while left is not None and local(left) == "bookmarkEnd":
        left = left.getprevious()
    while right is not None and local(right) == "bookmarkStart":
        right = right.getnext()
    if (
        left is not None
        and right is not None
        and local(left) == "bookmarkStart"
        and local(right) == "bookmarkEnd"
        and w.attr(left, "id") == w.attr(right, "id")
    ):
        return [left, run, right]
    return [run]


def entries(doc):
    notes = definitions(doc)
    numbers: dict[tuple, int] = {}
    seen = set()
    n = 0
    for i, p in enumerate(doc.paragraphs, 1):
        if not TAGS.intersection(doc.blocks.get(i, ())):
            continue
        section = doc.section_index[i]
        for node in p.iter(q(doc.ns, "footnoteReference"), q(doc.ns, "endnoteReference")):
            kind = local(node).removesuffix("Reference")
            key = (kind, w.attr(node, "id"))
            if key not in notes or key in seen or w.attr(notes[key], "type", "normal") != "normal":
                raise ValueError("本文から注の参照先を特定できません。")
            seen.add(key)
            restart = prop(doc, section, kind, "numRestart", "continuous")
            style = prop(doc, section, kind, "numFmt", "decimal" if kind == "footnote" else "lowerRoman")
            group = kind, section if restart == "eachSect" else 0
            number = numbers.get(group, int(prop(doc, section, kind, "numStart", "1")))
            numbers[group] = number + 1
            run = node.getparent()
            group = marked(run)
            name = w.attr(group[0], "name", "") if len(group) == 3 else ""
            text = "\n".join(doc.text(p) for p in notes[key].findall("{*}p")).strip()
            n += 1
            yield (
                dict(
                    target=str(n),
                    paragraph=i,
                    section=section,
                    kind=kind,
                    number=format_number(number, style),
                    label=KINDS[kind],
                    text=text[:2000],
                    jump=name,
                ),
                node,
                notes[key],
            )


def refresh(doc):
    lookup = {item["jump"]: item["number"] for item, _, _ in entries(doc) if item["jump"]}
    for field in ref.fields(doc):
        if (
            field.kind == "NOTEREF"
            and field.arg in lookup
            and not field.locked
            and field.display != lookup[field.arg]
        ):
            doc.pkg.edit(doc.pkg.main)
            field.assign(lookup[field.arg])


def anchor(doc, index):
    p = doc.paragraph(index)
    if set(doc.blocks.get(int(index), ())) - (TAGS | {"sectPr", "bookmarkStart", "block"}):
        raise ValueError("注を置ける本文を選択してください。")
    doc.pkg.edit(doc.pkg.main)
    return p


def number(tree):
    return max([int(str(w.attr(n, "id"))) for n in tree] + [0]) + 1


def content(note, kind, text):
    p = child(note, "p")
    run = child(p, "r")
    word_child(child(run, "rPr"), "vertAlign", val="superscript")
    child(run, kind + "Ref")
    word_text(child(p, "r"), " " + limited(text, 4000))


def add(doc, target, value, opts):
    kind = choice(opts.get("type", "footnote"), KINDS)
    p = anchor(doc, target)
    parent = root(doc, kind, edit=True)
    idx = number(parent)
    note = word_child(parent, kind, id=idx)
    content(note, kind, value)
    run = child(p, "r")
    word_child(child(run, "rPr"), "vertAlign", val="superscript")
    word_child(run, kind + "Reference", id=idx)
    name = "Note" + str(outline.next_id_for_mark(doc))
    if name in doc.markers:
        raise ValueError("注のしおり名が使用されています。")
    ref.mark(p, name, outline.next_id_for_mark(doc), [run])
    doc.blocks.setdefault(int(target), []).append(kind + "Reference")
    refresh(doc)


def change(doc, target, value, opts):
    all_notes = list(entries(doc))
    item, node, note = all_notes[integer(target, 1, len(all_notes)) - 1]
    action = choice(opts["action"], METHOD)
    kind = str(item["kind"])
    doc.pkg.edit(doc.pkg.main)
    root(doc, kind, edit=True)
    run = node.getparent()
    if local(run) != "r" or any(local(n) not in {"rPr", kind + "Reference"} for n in run.iterchildren("*")):
        raise ValueError("独立した注の参照記号を指定してください。")
    group = marked(run)
    if action == "edit":
        if len(note.findall("{*}p")) != 1 or any(
            local(n) not in {"p", "pPr", "r", "rPr", "t", kind + "Ref"}
            for n in note.iter("*")
            if n != note and not any(local(p) in {"pPr", "rPr"} for p in n.iterancestors())
        ):
            raise ValueError("複数段落や構造を含む注はWordで編集してください。")
        for entry in list(note):
            note.remove(entry)
        content(note, kind, value)
    elif action == "move":
        dest = anchor(doc, opts["to"])
        for element in group:
            dest.append(element)
        doc.blocks.setdefault(int(opts["to"]), []).append(kind + "Reference")
    elif action == "convert":
        new = "endnote" if kind == "footnote" else "footnote"
        parent = root(doc, new, edit=True)
        if parent is None:
            raise ValueError("変換先の注記がありません。")
        idx = number(parent)
        for element in note.iter("*"):
            if any(xml.QName(key).namespace == doc.pkg.namespaces["r"] for key in element.attrib):
                raise ValueError("関連部品のある注はWordで変換してください。")
            if local(element) == kind + "Ref":
                element.tag = q(doc.ns, new + "Ref")
        node.tag = q(doc.ns, new + "Reference")
        note.tag = q(doc.ns, new)
        w.put(node, id=idx)
        w.put(note, id=idx)
        parent.append(note)
    elif action == "reference":
        if not item["jump"]:
            name = "Note" + str(outline.next_id_for_mark(doc))
            if name in doc.markers:
                raise ValueError("注のしおり名が使用されています。")
            ref.mark(run.getparent(), name, outline.next_id_for_mark(doc), [run])
        else:
            name = str(item["jump"])
        p = anchor(doc, opts["to"])
        ref.simple(p, "NOTEREF " + name + r" \h", item["number"])
    elif action == "unref":
        found = [
            n
            for n in ref.fields(doc)
            if n.kind == "NOTEREF" and n.first == int(opts["to"]) and n.arg == item["jump"]
        ]
        if len(found) != 1:
            raise ValueError("指定した段落の相互参照を特定できません。")
        ref.erase(found[0])
    else:
        if item["jump"] and any(n.arg == item["jump"] for n in ref.fields(doc)):
            raise ValueError("注への相互参照を先に解除してください。")
        for element in [*group, note]:
            w.remove(element)
    refresh(doc)
