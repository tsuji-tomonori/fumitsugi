"""見出し・図表番号・索引語から目次の表示と内部リンクを組み直す。"""

import re
from copy import deepcopy

from lxml import etree as xml

from packages.model.src import office_outline as outline
from packages.model.src import office_references as ref
from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_package import local, q


def collect(doc, item, entries, page):
    def row(i, text):
        return dict(paragraph=i, text=text, page=page[i])

    if item.kind == "INDEX":
        terms: dict[str, list[int]] = {}
        for entry in entries:
            if entry.kind == "XE" and (match := re.fullmatch(r'XE\s+"([^"]+)"', entry.command, re.I)):
                terms.setdefault(match[1], []).append(entry.first)
        return [
            dict(paragraph=n[0], text=k, page=", ".join(dict.fromkeys(page[i] for i in n)))
            for k, n in sorted(terms.items())
        ]
    if label := re.search(r'\\c\s+"?(\w+)', item.command):
        return [row(e.first, doc.lines[e.first]) for e in entries if e.kind == "SEQ" and e.arg == label[1]]
    match = re.search(r'\\o\s+"([1-9])-([1-9])"', item.command)
    if not match:
        return None
    low, high = map(int, match.groups())
    result = []
    for i, p in enumerate(doc.paragraphs, 1):
        if p.getparent() != doc.body:
            continue
        if low <= doc.heading(p) <= high and doc.lines[i]:
            label = doc.numbers.get(i, {}).get("label", "")
            result.append(row(i, (label + " " if label else "") + doc.lines[i]))
    return result


def link_target(doc, n, sequence):
    p = doc.paragraph(n)
    for mark in p.findall("{*}bookmarkStart"):
        name = w.attr(mark, "name")
        if name and name.startswith("_Toc") and doc.markers.get(name, n) == n:
            return name
    runs = [r for r in p.iterchildren("*") if local(r) not in {"pPr", "bookmarkStart", "bookmarkEnd"}]
    if not runs:
        return None
    number = next(sequence)
    name = "_TocF" + str(number)
    while name in doc.markers:
        number = next(sequence)
        name = "_TocF" + str(number)
    ref.mark(p, name, number, runs)
    doc.markers[name] = n
    return name


def framed(nodes, item):
    return (
        item.kind == "INDEX"
        and len(nodes) >= 4
        and nodes[0].find("{*}pPr/{*}sectPr") is not None
        and nodes[-2].find("{*}pPr/{*}sectPr") is not None
    )


def validate(doc, item):
    if item.simple or item.divider is None:
        raise ValueError("目次のフィールド構造をWordで確認してください。")
    nodes = doc.paragraphs[item.first - 1 : item.last]
    if (
        any(p.getparent() != doc.body for p in nodes)
        or list(doc.body)[doc.body.index(nodes[0]) : doc.body.index(nodes[-1]) + 1] != nodes
    ):
        raise ValueError("表や入力欄内の目次はWordで更新してください。")
    if any(
        set(doc.blocks.get(i, ())) - {"field", "hyperlink", "fldChar", "tab", "fldSimple", "sectPr"}
        for i in range(item.first, item.last + 1)
    ):
        raise ValueError("注釈や校閲を含む目次はWordで確認してください。")
    if any(p.find("{*}pPr/{*}sectPr") is not None for p in (nodes[1:-2] if framed(nodes, item) else nodes[:-1])):
        raise ValueError("節をまたぐ目次はWordで更新してください。")
    if any(
        w.on(n, "fldLock") and w.attr(n, "fldLock") is not None
        for p in nodes
        for n in p.iter("{*}fldChar", "{*}fldSimple")
    ):
        raise ValueError("目次内にロックされたフィールドがあります。")
    first = list(nodes[0])
    tail = list(nodes[-1])
    if (
        item.start.getparent() not in first
        or item.closed.getparent() not in tail
        or any(local(n) != "pPr" for n in first[: first.index(item.start.getparent())])
        or tail[-1] != item.closed.getparent()
    ):
        raise ValueError("目次前後の文章を別の段落に分けてください。")
    return nodes


def render(doc, item, rows):
    nodes = validate(doc, item)
    retain = framed(nodes, item)
    if retain:
        nodes = nodes[1:-2]
    top = nodes[0]
    last = nodes[-1]
    props = top.find("{*}pPr")
    section = last.find("{*}pPr/{*}sectPr")
    sequence = iter(range(outline.next_id_for_mark(doc), 2**31))
    if len(rows) > 1000:
        raise ValueError("項目を1,000件以下に絞ってください。")
    for i, row in enumerate(rows or [None]):
        p = xml.Element(q(doc.ns, "p"))
        if props is not None:
            base = deepcopy(props)
            w.remove(base.find("{*}sectPr"))
            p.append(base)
        else:
            tabs = child(child(p, "pPr"), "tabs")
            word_child(tabs, "tab", val="right", leader="dot", pos=8300)
        if i == 0 and not retain:
            ref.begin(p, item.command)
        if row:
            link = link_target(doc, row["paragraph"], sequence) if item.kind == "TOC" else None
            outer = word_child(p, "hyperlink", anchor=link) if link else p
            word_text(child(outer, "r"), row["text"] + (", " if item.kind == "INDEX" else "\t"))
            if link and item.kind == "TOC":
                ref.begin(outer, "PAGEREF " + link + r" \h")
            word_text(child(outer, "r"), row["page"])
            if link and item.kind == "TOC":
                ref.end(outer)
        else:
            word_text(child(p, "r"), "該当なし")
        top.addprevious(p)
    if section is not None:
        p = xml.Element(q(doc.ns, "p"))
        child(p, "pPr").append(deepcopy(section))
        top.addprevious(p)
    if not retain:
        ref.end(p)
    for n in nodes:
        doc.body.remove(n)
