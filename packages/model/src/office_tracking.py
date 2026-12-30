"""Wordの変更履歴を対象の段落・行と結び、移動元と移動先を一緒に処理する。"""

from copy import deepcopy

from lxml import etree as xml

from packages.model.src import office_typography as typography
from packages.model.src import office_word as w
from packages.model.src import office_word_table as table
from packages.model.src.office_create import word_child
from packages.model.src.office_elements import choice
from packages.model.src.office_package import local
from packages.model.src.office_review import decision, text_of, timestamp

CATEGORIES = {"ins": "挿入", "del": "削除", "move": "移動", "format": "書式", "table": "表"}
MOVES = {"moveFrom", "moveTo"}
RANGES = {k + "Range" + end for k in MOVES for end in ("Start", "End")}


def ids(review):
    used = {int(n.get(review.id_attr)) for n in review.root.iter("*") if n.get(review.id_attr)}
    used.update(int(k) for k in review.comments)
    first = max(used | {-1}) + 1
    if first >= 2**31 - 100000:
        raise ValueError("変更番号を確保できません。")
    return iter(range(first, 2**31))


def mark(parent, kind, review, seq, at):
    return word_child(parent, kind, id=next(seq), author=review.author, date=at)


def track_format(doc, target, opts):
    index = int(target)
    paragraph = doc.paragraph(index)
    doc.pkg.edit(doc.pkg.main)
    review = doc.review
    seq = ids(review)
    at = timestamp()
    selection = opts.get("span", "")
    for run in w.selected(doc, paragraph, index, selection, allow=("block",)):
        props = w.properties(run, "rPr")
        saved = deepcopy(props)
        typography.fonts(props, opts)
        if xml.tostring(saved) == xml.tostring(deepcopy(props)):
            raise ValueError("変更する文字書式を指定してください。")
        mark(props, "rPrChange", review, seq, at).append(saved)


def track_row(doc, target, value, opts):
    grid, region = table.locate(doc, target)
    i, _, _, _ = grid.region(region)
    anchor = grid.rows[i]
    if any(r != b for r, _, b, _ in grid.rect.values()):
        raise ValueError("縦に結合した表の行はWordで提案してください。")
    mode = choice(opts["action"], {"ins", "del"})
    grid.mutable()
    if mode == "ins":
        parts = value.split("\t")
        if len(parts) != len(grid.cols):
            raise ValueError("表の列数に合わせてタブで区切ってください。")
        table.dimensions(len(grid.rows) + 1, len(grid.cols))
        row = table.blank(doc.ns, "tr")
        for part, width in zip(parts, grid.widths, strict=True):
            cell = table.cell(doc.ns, part)
            word_child(table.props(cell), "tcW", w=width, type="dxa")
            row.append(cell)
        anchor.addnext(row)
    else:
        row = anchor
        if len(grid.rows) < 2 or any(
            local(n) in {"commentReference", "bookmarkStart", "tbl", "fldChar"} for n in row.iter("*")
        ):
            raise ValueError("参照や残す行を確認してください。")
    mark(w.properties(row, "trPr"), mode, doc.review, ids(doc.review), timestamp())


def track_move(doc, target, opts):
    index = int(target)
    start = doc.paragraph(index)
    dest = doc.paragraph(opts["to"], plain=True)
    if start == dest:
        raise ValueError("別の段落を移動先にしてください。")
    doc.pkg.edit(doc.pkg.main)
    runs = w.selected(doc, start, index, opts.get("span"))
    pos = start.index(runs[0])
    review = doc.review
    seq = ids(review)
    label = "mv" + str(next(seq))
    at = timestamp()
    for tag, p in (("moveFrom", start), ("moveTo", dest)):
        opening = mark(p, tag + "RangeStart", review, seq, at)
        w.put(opening, name=label)
        body = mark(p, tag, review, seq, at)
        for run in runs:
            body.append(deepcopy(run))
        last = word_child(p, tag + "RangeEnd", id=w.attr(opening, "id"))
        if tag == "moveFrom":
            for n in (opening, body, last):
                p.insert(pos, n)
                pos += 1
    for run in runs:
        start.remove(run)


def row_change(p):
    for row in p.iterancestors("{*}tr"):
        props = row.find("{*}trPr")
        if props is not None:
            for n in props.iterchildren("*"):
                if local(n) in {"ins", "del"}:
                    return local(n)
    return ""


def category(item):
    kind = local(item)
    if kind in MOVES:
        return "move"
    if local(item.getparent()) == "trPr" or kind.startswith(("tbl", "tr", "tc")):
        return "table"
    return "format" if kind.endswith("Change") else kind


def position(item, positions):
    paragraph = next(item.iterancestors("{*}p"), None)
    if paragraph is not None:
        return positions.get(paragraph, 0)
    parent = item.getparent().getparent()
    return positions.get(parent.find(".//{*}p"), 0)


def style_text(props):
    info = typography.describe({local(n): n for n in props.iterchildren("*") if local(n) != "rPrChange"})
    return "・".join(f"{k} {v}" for k, v in info.items()) or "既定"


def label(item):
    kind = local(item)
    if kind == "rPrChange" and len(item):
        return style_text(item[0]) + " → " + style_text(item.getparent())
    if category(item) == "table":
        return (
            {"ins": "行の追加", "del": "行の削除"}.get(kind, "表の変更")
            + "　"
            + text_of(item.getparent().getparent())[:150]
        )
    return text_of(item)[:300]


def moving(review):
    active = {}
    groups: dict[str, list] = {}
    links = {}
    for node in review.root.iter("*"):
        kind = local(node)
        if kind in RANGES:
            tag = kind.partition("Range")[0]
            if kind.endswith("Start"):
                name = w.attr(node, "name")
                if not name or tag in active:
                    raise ValueError("移動の範囲を一意に決められません。")
                active[tag] = (name, w.attr(node, "id"))
            else:
                name, number = active.pop(tag, ("", ""))
                if not name or number != w.attr(node, "id"):
                    raise ValueError("移動の終端を確認してください。")
            groups.setdefault(name, []).append(node)
        elif kind in MOVES and kind in active:
            name = active[kind][0]
            groups[name].append(node)
            links[node] = name
    return groups, links


def selected(doc, target, opts):
    from packages.model.src.office_document import paragraph_range

    positions = {p: i for i, p in enumerate(doc.paragraphs, 1)}
    wanted = set(target.split(","))
    span = target.upper().startswith("P")
    region = paragraph_range(target, len(positions)) if span else None
    items = []
    for item in doc.review.changes:
        if opts.get("author") and w.attr(item, "author") != opts["author"]:
            continue
        if opts.get("category") and opts["category"] != category(item):
            continue
        if region and position(item, positions) not in region:
            continue
        if not region and target != "*" and w.attr(item, "id") not in wanted:
            continue
        items.append(item)
    if not items or (not region and target != "*" and {w.attr(c, "id") for c in items} != wanted):
        raise ValueError("変更履歴の選択を確認してください。")
    return items, positions


def query(doc, target, opts):
    items, positions = selected(doc, target, opts)
    if len(items) > 500:
        raise ValueError("照会する変更を500件以内に絞ってください。")
    lines = []
    for item in items:
        title = CATEGORIES.get(category(item), local(item))
        lines.append(
            f"{w.attr(item, 'id')}　P{position(item, positions)}　{title}　{w.attr(item, 'author', '')[:100]}　{label(item)}"
        )
    return {"source": f"該当する変更 {len(items)}件。移動は元と先を一緒に処理します。\n" + "\n".join(lines)}


def decide(doc, target, opts, accept):
    items, _ = selected(doc, target, opts)
    review = doc.review
    doc.pkg.edit(doc.pkg.main)
    selected_items = set(items)
    boundaries: set = set()
    if any(local(item) in MOVES for item in items):
        groups, links = moving(review)
        for item in items:
            if local(item) in MOVES:
                group = groups.get(links.get(item, ""), [])
                if not MOVES | RANGES <= {local(n) for n in group}:
                    raise ValueError("移動の両端をWordで確認してください。")
                boundaries.update(n for n in group if local(n) in RANGES)
                selected_items.update(n for n in group if local(n) in MOVES)
    for node in reversed(review.changes):
        if node in selected_items:
            decision(node, accept, doc.ns)
    for node in boundaries:
        w.remove(node)
