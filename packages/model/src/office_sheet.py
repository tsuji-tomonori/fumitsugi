"""シートの並べ替えと参照の書き換えを、ブック内の参照先に限定する。"""

import re
from copy import deepcopy

from lxml import etree as xml

from packages.model.src.office_create import ADDRESS, child, quoted, sheet_title
from packages.model.src.office_elements import WORKBOOK, integer, ordered, part_name
from packages.model.src.office_formula import NAME, tokens
from packages.model.src.office_package import LIMITS, SHEET, guard, local, q

REFERENCES = (
    "f",
    "formula",
    "formula1",
    "formula2",
    "definedName",
    "calculatedColumnFormula",
    "totalsRowFormula",
    "hyperlink",
    "worksheetSource",
    "location",
)
TOKEN = re.compile(r'"(?:[^"]|"")*"|' + r"'(?:[^']|'')+'!|" + rf"{NAME}!")


def renamed(expression, old, new):
    def replace(match):
        value = match[0]
        if value.startswith('"'):
            return value
        name = value[1:-2].replace("''", "'") if value.startswith("'") else value[:-1]
        return quoted(new) if name.casefold() == old.casefold() else value

    return TOKEN.sub(replace, expression)


def references(book, name, new):
    targets = []
    for path, tree in book.pkg.trees.items():
        for node in tree.iter(*("{*}" + key for key in REFERENCES)):
            tag = local(node)
            attribute = {"hyperlink": "location", "worksheetSource": "sheet"}.get(tag)
            value = node.get(attribute) if attribute else node.text
            if not value:
                continue
            if attribute == "sheet":
                if value.casefold() != name.casefold():
                    continue
                replacement = new
            else:
                if "!" not in value:
                    continue
                replacement = renamed(value, name, new)
                if replacement == value:
                    continue
            parent = node.getparent()
            location = (
                (parent.get("r") if parent is not None else "") or node.get("ref") or node.get("name") or tag
            )
            targets.append((path, node, attribute, replacement, location))
        guard(book.pkg.start)
    return targets


def impact(book, name):
    if name not in book.sheets:
        raise ValueError("変更するシートを選んでください。")
    path = book.sheets[name]
    refs = references(book, name, "#参照先#")
    clauses = [
        ("ブック" if source == book.pkg.main else next((s for s, p in book.sheets.items() if p == source), source))
        + " ・ "
        + label
        for source, _, _, _, label in refs[:100]
    ]
    attached = [kind for kind, _ in book.pkg.links.get(path, {}).values()]
    return dict(
        source="\n".join(
            [
                f"{name} を参照する箇所 {len(refs)}件",
                *clauses,
                "関連部品　" + ("、".join(attached) or "なし"),
                "参照の残るシートは削除できません。",
            ]
        ),
        references=len(refs),
        parts=attached,
    )


def update_names(book, old_order, order, action, name, new):
    holder = book.root.find("{*}definedNames")
    if holder is None:
        return
    for node in list(holder):
        if "localSheetId" not in node.attrib:
            continue
        scope = old_order[int(node.attrib["localSheetId"])]
        if scope == name and action == "delete":
            holder.remove(node)
            continue
        if scope == name and action == "copy":
            replica = deepcopy(node)
            replica.set("localSheetId", str(order.index(new)))
            replica.text = renamed(node.text or "", name, new)
            holder.append(replica)
        node.set("localSheetId", str(order.index(new if scope == name and action == "rename" else scope)))
    if not len(holder):
        book.root.remove(holder)


def insert_sheet(book, sheets, original, name, title, copy):
    pkg = book.pkg
    path = book.sheets[name]
    if copy:
        if pkg.links.get(path):
            raise ValueError("関連部品を持つシートは単独で複製できません。参照の影響を確認してください。")
        page = deepcopy(pkg.trees[path])
        for view in page.findall("{*}sheetViews/{*}sheetView"):
            view.attrib.pop("tabSelected", None)
        for node in page.iter("{*}f", "{*}formula", "{*}formula1", "{*}formula2", "{*}hyperlink"):
            if local(node) == "hyperlink" and "location" in node.attrib:
                node.set("location", renamed(node.attrib["location"], name, title))
            elif node.text:
                node.text = renamed(node.text, name, title)
    else:
        page = xml.Element(q(book.x, "worksheet"), nsmap={None: book.x, "r": pkg.namespaces["r"]})
        child(page, "sheetData")
    for node in page.iter("*"):
        for attr in list(node.attrib):
            if attr.endswith("}uid") or attr == "codeName":
                del node.attrib[attr]
    rid = pkg.attach(pkg.main, part_name(pkg, "worksheets/", "sheet"), page, SHEET + "worksheet+xml", "worksheet")
    identifier = max(int(item.attrib["sheetId"]) for item in sheets) + 1
    entry = xml.Element(q(book.x, "sheet"), name=title, sheetId=str(identifier))
    entry.set(book.rid, rid)
    original.addnext(entry)


def sheet_operation(book, name, action, value):
    if name not in book.sheets:
        raise ValueError("変更するシートを選んでください。")
    if action in {"add", "copy", "rename"}:
        sheet_title(value)
        if any(tab.casefold() == value.casefold() and (tab != name or action != "rename") for tab in book.sheets):
            raise ValueError("同名のシートがあります。")
        if action != "rename" and len(book.sheets) >= LIMITS["sheets"]:
            raise ValueError("シート数が上限を超えます。")
    pkg = book.pkg
    root = pkg.edit(pkg.main)
    sheets = root.find("{*}sheets")
    old = list(book.sheets)
    original = sheets[old.index(name)]
    path = book.sheets[name]
    if action == "move":
        index = integer(value, 1, len(old)) - 1
        sheets.remove(original)
        sheets.insert(index, original)
    elif action == "rename":
        for source, node, attr, rewritten, _ in references(book, name, value):
            pkg.edit(source)
            if attr:
                node.set(attr, rewritten)
            else:
                node.text = rewritten
        original.set("name", value)
    elif action in {"add", "copy"}:
        insert_sheet(book, sheets, original, name, value, action == "copy")
    elif action == "delete":
        for source, node, _, _, _ in references(book, name, "#削除#"):
            if source != path and not (
                local(node) == "definedName" and node.get("localSheetId") == str(old.index(name))
            ):
                raise ValueError("他のシート・名前・部品から参照されています。削除前に参照先を変更してください。")
        if path in pkg.protected:
            raise ValueError("保護されたシートは削除できません。")
        pkg.remove_part(pkg.main, path)
        sheets.remove(original)
    elif action in {"visible", "hidden", "veryHidden"}:
        original.set("state", action)
        if action != "visible":
            for view in pkg.edit(path).findall("{*}sheetViews/{*}sheetView"):
                view.attrib.pop("tabSelected", None)
    else:
        raise ValueError("シートの操作を選んでください。")
    order = [s.attrib["name"] for s in sheets]
    visible = [s.attrib["name"] for s in sheets if s.get("state", "visible") == "visible"]
    if not visible:
        raise ValueError("表示するシートを1枚以上残してください。")
    update_names(book, old, order, action, name, value)
    for view in root.findall("{*}bookViews/{*}workbookView"):
        for prop in ("activeTab", "firstSheet"):
            selected = old[int(view.get(prop, "0"))]
            if action == "rename" and selected == name:
                selected = value
            view.set(prop, str(order.index(selected if selected in visible else visible[0])))
    for chain in pkg.targets(pkg.main, "calcChain"):
        pkg.remove_part(pkg.main, chain)


def define(book, sheet, name, value, scope):
    if (
        not re.fullmatch(NAME, name)
        or ADDRESS.fullmatch(name.upper())
        or name.upper() in {"R", "C", "TRUE", "FALSE"}
        or len(name) > 255
    ):
        raise ValueError("名前はセル番地と重ならない255文字以内で指定してください。")
    if value:
        tokens(value.removeprefix("="))
    collection = ordered(book.pkg.edit(book.pkg.main), "definedNames", WORKBOOK)
    index = str(list(book.sheets).index(sheet)) if scope == "sheet" else None
    entry = next(
        (
            n
            for n in collection
            if n.get("localSheetId") == index and n.attrib["name"].casefold() == name.casefold()
        ),
        None,
    )
    if value:
        if entry is None:
            entry = child(collection, "definedName", name=name)
            if index is not None:
                entry.set("localSheetId", index)
        entry.text = value.removeprefix("=")
    elif entry is None:
        raise ValueError("削除する名前がありません。")
    else:
        collection.remove(entry)
        if not len(collection):
            book.root.remove(collection)
