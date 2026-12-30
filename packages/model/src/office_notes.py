"""Excelのメモ、スレッド、リンクと移動前後のセルを照合する。"""

from uuid import uuid4

from lxml import etree as xml

from packages.model.src.office_book import positions
from packages.model.src.office_changes import AUTHOR, timestamp
from packages.model.src.office_create import address, child, coords, quoted
from packages.model.src.office_drawing import sub
from packages.model.src.office_elements import WORKSHEET, choice, limited, ordered, part_name
from packages.model.src.office_formula import qualifier, tokens
from packages.model.src.office_package import PREFIX, SHEET, guard, q
from packages.model.src.office_rules import contains

THREAD = "http://schemas.microsoft.com/office/spreadsheetml/2018/threadedcomments"
REL = "http://schemas.microsoft.com/office/2017/10/relationships/"
VML = "urn:schemas-microsoft-com:vml"
EXCEL = "urn:schemas-microsoft-com:office:excel"
OFFICE = "urn:schemas-microsoft-com:office:office"
NOTES = {
    "note": "メモを記入",
    "thread": "コメントを開始",
    "reply": "コメントに返信",
    "resolve": "解決",
    "reopen": "再開",
    "remove": "メモを削除",
}


def unique():
    return "{" + str(uuid4()).upper() + "}"


def annotations(book, sheet):
    source = book.sheets[sheet]
    pkg = book.pkg
    for path in pkg.targets(source, "comments"):
        root = pkg.trees[path]
        authors = root.find("{*}authors")
        for n in root.findall("{*}commentList/{*}comment"):
            yield (
                path,
                n,
                dict(
                    kind="note",
                    target=n.attrib["ref"],
                    author=authors[int(n.get("authorId"))].text or "",
                    text="".join(x.text or "" for x in n.iter("{*}t")),
                ),
            )
    people = {
        p.get("id"): p.get("displayName", "") for path in pkg.targets(pkg.main, "person") for p in pkg.trees[path]
    }
    for path in pkg.targets(source, "threadedComment"):
        for n in pkg.trees[path].findall("{*}threadedComment"):
            yield (
                path,
                n,
                dict(
                    kind="reply" if n.get("parentId") else "thread",
                    id=n.attrib["id"],
                    author=people[n.get("personId")],
                    target=n.attrib["ref"],
                    date=n.get("dT", ""),
                    resolved=n.get("done") in ("1", "true"),
                    parent=n.get("parentId", ""),
                    text=n.findtext("{*}text") or "",
                ),
            )
    for n in pkg.trees[source].findall("{*}hyperlinks/{*}hyperlink"):
        yield source, n, dict(kind="link", target=n.attrib["ref"], text=n.get("location", ""))


def notes_view(book, sheet):
    rows = []
    for _, _, item in annotations(book, sheet):
        rows.append({**item, "text": str(item["text"])[:1024]})
        if len(rows) == 100:
            break
    return rows


def anchors(book, sheet):
    for path in book.pkg.targets(book.sheets[sheet], "vmlDrawing"):
        tree = book.pkg.trees[path]
        for data in tree.findall('.//{*}ClientData[@ObjectType="Note"]'):
            row, col = (int(data.findtext(q(EXCEL, k))) for k in ("Row", "Column"))
            yield path, data, address(row + 1, col + 1)


def vml(book, sheet, ref):
    pkg = book.pkg
    source = book.sheets[sheet]
    paths = pkg.targets(source, "vmlDrawing")
    if paths:
        tree = pkg.edit(paths[0])
    else:
        tree = xml.Element("xml", nsmap={"v": VML, "x": EXCEL, "o": OFFICE})
        name = part_name(pkg, "drawings/", "vmlDrawing", "vml")
        rid = pkg.attach(source, name, tree, PREFIX + "vmlDrawing", "vmlDrawing")
        ordered(pkg.edit(source), "legacyDrawing", WORKSHEET).set(book.rid, rid)
    if tree.find('{*}shapetype[@id="_x0000_t202"]') is None:
        typ = sub(
            tree, VML, "shapetype", id="_x0000_t202", coordsize="21600,21600", path="m,l,21600r21600,l21600,xe"
        )
        typ.set(q(OFFICE, "spt"), "202")
        sub(typ, VML, "stroke", joinstyle="miter")
        sub(typ, VML, "path", gradientshapeok="t").set(q(OFFICE, "connecttype"), "rect")
    ids = {n.get("id") for n in tree}
    identifier = next("_x0000_s" + str(n) for n in range(1025, 1026 + len(ids)) if "_x0000_s" + str(n) not in ids)
    shape = sub(
        tree,
        VML,
        "shape",
        id=identifier,
        type="#_x0000_t202",
        style="position:absolute;width:120pt;height:60pt;visibility:hidden",
        fillcolor="#ffffe1",
    )
    xml.SubElement(sub(shape, VML, "textbox"), "div")
    data = sub(shape, EXCEL, "ClientData", ObjectType="Note")
    child(data, "MoveWithCells")
    child(data, "SizeWithCells")
    child(data, "AutoFill").text = "False"
    row, col = coords(ref)
    child(data, "Row").text = str(row - 1)
    child(data, "Column").text = str(col - 1)


def note(book, sheet, target, value, action, existing):
    pkg = book.pkg
    source = book.sheets[sheet]
    found = pkg.targets(source, "comments")
    if found:
        root = pkg.edit(found[0])
    else:
        root = xml.Element(q(book.x, "comments"), nsmap={None: book.x})
        child(root, "authors")
        child(root, "commentList")
        pkg.attach(source, part_name(pkg, "", "comments"), root, SHEET + "comments+xml", "comments")
    items = root.find("{*}commentList")
    if items is None:
        raise ValueError("メモの一覧が見つかりません。")
    if action == "remove":
        if existing is None:
            raise ValueError("削除するメモがありません。")
        items.remove(existing)
        for path, data, ref in anchors(book, sheet):
            if ref == target:
                pkg.edit(path)
                shape = data.getparent()
                shape.getparent().remove(shape)
        return
    if existing is None:
        authors = root.find("{*}authors")
        if authors is None:
            raise ValueError("メモの作成者一覧が見つかりません。")
        ids = [n.text for n in authors]
        if AUTHOR not in ids:
            child(authors, "author").text = AUTHOR
            ids.append(AUTHOR)
        existing = child(items, "comment", ref=target, authorId=ids.index(AUTHOR), shapeId=0)
        vml(book, sheet, target)
        child(child(existing, "text"), "t").text = limited(value, 32767)
    else:
        runs = existing.findall(".//{*}t")
        if len(runs) != 1:
            raise ValueError("複数書式のメモは原本を残して別のセルで記入してください。")
        runs[0].text = limited(value, 32767)


def author(book):
    pkg = book.pkg
    people = pkg.targets(pkg.main, "person")
    if people:
        root = pkg.edit(people[0])
    else:
        root = xml.Element(q(THREAD, "personList"), nsmap={None: THREAD})
        pkg.attach(
            pkg.main,
            part_name(pkg, "persons/", "person"),
            root,
            "application/vnd.ms-excel.person+xml",
            REL + "person",
        )
    person = next((p for p in root if p.get("displayName") == AUTHOR and p.get("providerId") == "None"), None)
    if person is None:
        key = unique()
        person = child(root, "person", displayName=AUTHOR, id=key, userId=key, providerId="None")
    return person.attrib["id"]


def change(book, sheet, ref, value, options):
    coords(ref)
    action = choice(options["action"], NOTES)
    source = book.sheets[sheet]
    pkg = book.pkg
    pkg.edit(source)
    nodes = {item["kind"]: n for _, n, item in annotations(book, sheet) if item["target"] == ref}
    if action in ("note", "remove"):
        if "thread" in nodes:
            raise ValueError("このセルはコメントのスレッドです。")
        note(book, sheet, ref, value, action, nodes.get("note"))
        return
    parent = nodes.get("thread")
    if action == "thread":
        if "note" in nodes or parent is not None:
            raise ValueError("メモまたはコメントがあるセルです。")
    elif parent is None:
        raise ValueError("返信または解決するコメントがありません。")
    paths = pkg.targets(source, "threadedComment")
    if paths:
        root = pkg.edit(paths[0])
    else:
        root = xml.Element(q(THREAD, "ThreadedComments"), nsmap={None: THREAD})
        name = part_name(pkg, "threadedComments/", "threadedComment")
        pkg.attach(source, name, root, "application/vnd.ms-excel.threadedcomments+xml", REL + "threadedComment")
    if parent is not None and action in ("resolve", "reopen"):
        parent.set("done", "1" if action == "resolve" else "0")
        return
    if parent is not None and parent.get("done") in ("1", "true"):
        raise ValueError("解決済みのコメントを再開してから返信してください。")
    current = child(root, "threadedComment", ref=ref, dT=timestamp(), personId=author(book), id=unique())
    if parent is not None:
        current.set("parentId", parent.attrib["id"])
    child(current, "text").text = limited(value, 32767)


def hyperlink(book, sheet, target, value, opts):
    coords(target)
    root = book.pkg.edit(book.sheets[sheet])
    holder = ordered(root, "hyperlinks", WORKSHEET)
    for link in list(holder):
        if link.get("ref") == target:
            holder.remove(link)
    if value:
        source = opts.get("sheet", sheet)
        if source not in book.sheets or "://" in value:
            raise ValueError("ブック内のシートとセルだけを指定できます。外部リンクは開きません。")
        coords(value)
        child(holder, "hyperlink", ref=target, location=quoted(source) + value)
    elif not len(holder):
        root.remove(holder)


def impact(book, sheet, area):
    refs = [str(item["target"]) for _, _, item in annotations(book, sheet) if contains(area, item["target"])]
    return {"source": f"メモ・コメント・リンク {len(refs)}件　" + "、".join(refs[:100]), "count": len(refs)}


def relocate(book, sheet, mapping):
    for path, node, item in annotations(book, sheet):
        ref = item["target"]
        if ref in mapping:
            if mapping[ref] is None:
                raise ValueError(f"{ref} のメモ・コメントまたはリンクを失います。削除を中止しました。")
            book.pkg.edit(path)
            node.set("ref", mapping[ref])
    for path, data, ref in anchors(book, sheet):
        if ref not in mapping or not mapping[ref]:
            continue
        book.pkg.edit(path)
        old_row, old_col = coords(ref)
        row, col = coords(mapping[ref])
        data.find("{*}Row").text = str(row - 1)
        data.find("{*}Column").text = str(col - 1)
        origin = data.find("{*}Anchor")
        if origin is not None:
            values = list(map(int, origin.text.split(",")))
            for i, delta in ((0, col - old_col), (2, row - old_row), (4, col - old_col), (6, row - old_row)):
                values[i] = max(0, values[i] + delta)
            origin.text = ", ".join(map(str, values))


def moved_formula(text, sheet, here, mapping):
    if not text or not any(c.isdigit() for c in text):
        return text
    parts = tokens(text)
    start = 0
    chunks = []
    current = here
    for i, (kind, token, a, b) in enumerate(parts):
        if kind == "qualifier":
            current = qualifier(token)
        elif kind == "cell":
            ref = token.replace("$", "").upper()
            if current == sheet and ref in mapping:
                chunks.append(text[start:a])
                row, col = coords(mapping[ref])
                chunks.append(
                    ("$" if token.startswith("$") else "")
                    + address(row, col).rstrip("0123456789")
                    + ("$" if "$" in token[1:] else "")
                    + str(row)
                )
                start = b
            if i + 1 == len(parts) or parts[i + 1][1] != ":":
                current = here
        elif token != ":":
            current = here
    return "".join(chunks) + text[start:]


def move(book, sheet, target, value):
    from packages.model.src.office_formula import formula_parts

    grid = positions(target)
    row, col = coords(value)
    mapping = {ref: address(row + i, col + j) for i, line in enumerate(grid) for j, ref in enumerate(line)}
    used = set(mapping.values()) - set(mapping)
    if any((sheet, ref) in book.values or (sheet, ref) in book.cells for ref in used) or any(
        item["target"] in used for _, _, item in annotations(book, sheet)
    ):
        raise ValueError("移動先に値・書式またはコメントがあります。")
    if any(
        s == sheet and any(contains(area, ref) for ref in (*mapping, *used))
        for s, area, _, _ in book.tables.values()
    ):
        raise ValueError("テーブル内の移動は並べ替えを使ってください。")
    for key in mapping:
        if (sheet, key) in book.spill_cells or book.formula_types.get((sheet, key)) in ("array", "shared"):
            raise ValueError("配列または共有数式を含む範囲を移動できません。")
    for other, source in book.sheets.items():
        root = book.pkg.trees[source]
        for link in root.findall("{*}hyperlinks/{*}hyperlink"):
            text = link.get("location")
            updated = moved_formula(text, sheet, other, mapping)
            if text != updated:
                book.pkg.edit(source)
                link.set("location", updated)
    sheets = {source: s for s, source in book.sheets.items()}
    for path, node, text in formula_parts(book):
        updated = moved_formula(text, sheet, sheets.get(path), mapping)
        if text != updated:
            book.pkg.edit(path)
            node.text = updated
        guard(book.pkg.start)
    relocate(book, sheet, mapping)
    cells = {ref: book.cells.get((sheet, ref)) for ref in mapping}
    from copy import deepcopy

    snapshot = {ref: deepcopy(cell) for ref, cell in cells.items() if cell is not None}
    for ref, cell in cells.items():
        if cell is not None:
            book.put((sheet, ref), "", "blank")
            cell.attrib.pop("s", None)
    for ref, old in snapshot.items():
        key = sheet, mapping[ref]
        book.put(key, "", "blank")
        cell = book.cells[key]
        cell.clear()
        cell.attrib.update(old.attrib)
        cell.set("r", key[1])
        for item in old:
            cell.append(item)
