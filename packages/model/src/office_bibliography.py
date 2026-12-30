"""Wordの引用元リストと本文のCITATION・BIBLIOGRAPHYフィールド。"""

import re
from copy import deepcopy
from uuid import uuid4

from lxml import etree as xml

from packages.model.src import office_references as ref
from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_text
from packages.model.src.office_elements import choice, integer, limited
from packages.model.src.office_package import PREFIX, local, q, relation_file

B = "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
DS = "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
MIME = PREFIX + "customXmlProperties+xml"
STYLES = {
    "APA": ("APASixthEditionOfficeOnline.xsl", "6"),
    "IEEE": ("IEEE2006OfficeOnline.xsl", "2006"),
    "SIST02": ("SIST02.XSL", ""),
}
NAMES = {"APA": "APA 第6版", "IEEE": "IEEE 番号式", "SIST02": "SIST02"}
ACTION = {"save": "出典を登録・更新", "remove": "出典を削除", "style": "引用形式だけ変更"}
CITE = {"add": "引用を追加", "remove": "引用を解除", "list": "文献一覧を追加・更新"}
BIB = set(
    "Source Tag SourceType Guid Title Year Author NameList Person Last First Middle Corporate Pages LCID RefOrder City Publisher Edition Month Day CountryRegion JournalName Volume Issue BookTitle YearAccessed MonthAccessed DayAccessed Comments StandardNumber ShortTitle".split()
)


def candidate(pkg, path, mime):
    if pkg.xlsx or not path.startswith("customXml/"):
        return False
    return bool(
        (mime == "application/xml" and re.fullmatch(r"customXml/item\d+\.xml", path))
        or (mime == MIME and re.fullmatch(r"customXml/itemProps\d+\.xml", path))
        or (
            mime == "application/vnd.openxmlformats-package.relationships+xml"
            and re.fullmatch(r"customXml/_rels/item\d+\.xml\.rels", path)
        )
    )


def valid_source(tree):
    return (
        tree.tag == q(B, "Sources")
        and tree.get("StyleName", "") in {"", *STYLES}
        and re.fullmatch(r"[0-9.]{0,10}", tree.get("Version", ""))
        and not set(tree.attrib) - {"SelectedStyle", "StyleName", "Version"}
        and (tree.get("SelectedStyle", "") in {"", *("\\" + name for name, _ in STYLES.values())})
        and all(n.tag == q(B, local(n)) and local(n) in BIB and not n.attrib for n in tree.iterdescendants("*"))
    )


def valid_props(tree):
    return (
        tree.tag == q(DS, "datastoreItem")
        and len(tree) == 1
        and len(tree[0]) == 1
        and set(tree.attrib) == {q(DS, "itemID")}
        and not tree[0].attrib
        and set(tree[0][0].attrib) == {q(DS, "uri")}
        and tree[0].tag == q(DS, "schemaRefs")
        and tree[0][0].tag == q(DS, "schemaRef")
        and tree[0][0].get(q(DS, "uri")) == B
        and len(tree[0][0]) == 0
        and re.fullmatch(r"\{[0-9a-fA-F\-]{36}\}", tree.get(q(DS, "itemID"), ""))
    )


def verify(pkg):
    parts = {k for k, v in pkg.types.items() if candidate(pkg, k, v)}
    sources = pkg.targets(pkg.main, "customXml")
    if not parts and not sources:
        return
    if len(sources) == 1:
        name = sources[0]
        props = pkg.targets(name, "customXmlProps")
        if (
            len(props) == 1
            and len(pkg.links[name]) == 1
            and parts == {name, props[0], relation_file(name)}
            and valid_source(pkg.trees[name])
            and valid_props(pkg.trees[props[0]])
        ):
            return
    pkg.warn(
        "customXml",
        "引用文献以外のデータまたは未確認の引用形式",
        "拒否",
        "文書内の書誌情報と引用形式を確認してください。",
    )


def guid():
    return "{" + str(uuid4()).upper() + "}"


def storage(doc, edit=False):
    pkg = doc.pkg
    roots = pkg.targets(pkg.main, "customXml")
    if roots:
        return pkg.edit(roots[0]) if edit else pkg.trees[roots[0]]
    if not edit:
        return None
    if pkg.strict:
        raise ValueError("Strict文書への出典追加は未検証です。")
    tree = xml.Element(q(B, "Sources"), nsmap={"b": B})
    path = "customXml/item1.xml"
    pkg.attach(pkg.main, path, tree, "application/xml", "customXml")
    props = xml.Element(q(DS, "datastoreItem"), nsmap={"ds": DS})
    props.set(q(DS, "itemID"), guid())
    child(child(props, "schemaRefs"), "schemaRef").set(q(DS, "uri"), B)
    pkg.attach(path, "customXml/itemProps1.xml", props, MIME, "customXmlProps")
    return tree


def index(tree):
    result = {}
    if tree is not None:
        for source in tree.findall(q(B, "Source")):
            key = source.findtext(q(B, "Tag"))
            if not key or key in result:
                raise ValueError("出典タグがないか重複しています。")
            result[key] = source
    return result


def record(key, node):
    author = "、".join(n.text or "" for n in node.iter(q(B, "Last"), q(B, "Corporate")))
    return dict(
        target=key,
        author=author[:150],
        title=node.findtext(q(B, "Title"), "")[:300],
        year=node.findtext(q(B, "Year"), "")[:20],
        pages=node.findtext(q(B, "Pages"), "")[:60],
    )


def describe(doc):
    root = storage(doc)
    if root is None:
        return {}
    return {
        "style": root.get("StyleName", "APA"),
        "sources": [record(k, node) for k, node in list(index(root).items())[:150]],
        "citations": [
            dict(target=str(item.first), tag=item.arg, display=item.display[:200])
            for item in ref.fields(doc)
            if item.kind == "CITATION"
        ][:150],
    }


def citation_text(source, style, position, pages):
    label = f"{source['author']}, {source['year']}"
    if style in {"IEEE", "SIST02"}:
        label = str(position)
    return "[" + label + (f", p. {pages}" if pages else "") + "]"


def listing(sources, style):
    lines = []
    for n, source in enumerate(sources, 1):
        prefix = f"[{n}] " if style != "APA" else ""
        lines.append(
            prefix
            + f"{source['author']}（{source['year']}）『{source['title']}』"
            + ("　p. " + source["pages"] if source["pages"] else "")
        )
    return "\n".join(lines) or "引用なし"


def numbered_table(tbl, lines):
    rows = tbl.findall("{*}tr")
    if not rows or any(len(r.findall("{*}tc")) != 2 for r in rows):
        raise ValueError("番号付き文献一覧の表を確認してください。")
    source = deepcopy(rows[0])
    for row in rows:
        tbl.remove(row)
    for i, text in enumerate(lines):
        row = deepcopy(rows[i]) if i < len(rows) else deepcopy(source)
        number, _, words = text.partition(" ")
        for tc, part in zip(row.findall("{*}tc"), (number, words), strict=True):
            p = tc.find("{*}p")
            if p is None or len(tc.findall("{*}p")) != 1:
                raise ValueError("セル内の文献情報を確認してください。")
            for run in p.findall("{*}r"):
                p.remove(run)
            word_text(child(p, "r"), part)
        tbl.append(row)


def replace_list(field, value):
    if field.first != field.last:
        first = field.divider.getparent().getparent()
        last = field.closed.getparent().getparent()
        if first.getparent() != last.getparent() or local(first) != "p" or last[-1] != field.closed.getparent():
            raise ValueError("複雑な文献一覧はWordで更新してください。")
        parent = first.getparent()
        rows = list(parent)[parent.index(first) + 1 : parent.index(last) + 1]
        if any(
            local(n) not in {"tbl", "p"}
            or any(
                local(t)
                in {
                    "ins",
                    "del",
                    "sdt",
                    "drawing",
                    "instrText",
                    "commentReference",
                    "bookmarkStart",
                    "sectPr",
                    "pict",
                    "footnoteReference",
                }
                for t in n.iter("*")
            )
            for n in rows
        ):
            raise ValueError("文献一覧の中に別の要素があります。")
        tables = [t for t in rows if local(t) == "tbl"]
        if tables and value.startswith("[1] ") and len(tables) == 1:
            numbered_table(tables[0], value.splitlines())
            return
        first.append(field.closed.getparent())
        for n in rows:
            parent.remove(n)
        field.last = field.first
    field.assign(value)


def refresh(doc, root, entries):
    sources = {k: record(k, n) for k, n in index(root).items()}
    order = list(dict.fromkeys(item.arg for item in entries if item.kind == "CITATION"))
    if any(k not in sources for k in order):
        raise ValueError("出典タグと引用の対応を確認してください。")
    doc.pkg.edit(doc.pkg.main)
    style = root.get("StyleName", "APA")
    for item in entries:
        if item.locked:
            raise ValueError("引用フィールドのロックを確認してください。")
        if item.kind == "CITATION":
            page = re.search(r'\\p\s+"?([\d,–-]+)', item.command)
            item.assign(
                citation_text(sources[item.arg], style, order.index(item.arg) + 1, page[1] if page else "")
            )
        else:
            replace_list(item, listing([sources[k] for k in order], style))
    return [sources[k] for k in order]


def fields(doc):
    return [item for item in ref.fields(doc) if item.kind in {"CITATION", "BIBLIOGRAPHY"}]


def save(doc, key, title, opts):
    root = storage(doc, True)
    if root is None:
        raise ValueError("出典部品を確認してください。")
    sources = index(root)
    entries = fields(doc)
    action = choice(opts.get("action", "save"), ACTION)
    if "style" in opts or not root.get("StyleName"):
        style = choice(opts.get("style", "APA"), STYLES)
        sheet, version = STYLES[style]
        root.attrib.update({"SelectedStyle": "\\" + sheet, "StyleName": style, "Version": version})
    if action == "remove":
        if key not in sources or any(e.arg == key for e in entries):
            raise ValueError("使用中の出典は引用を先に解除してください。")
        root.remove(sources[key])
    elif action == "save":
        if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,39}", key):
            raise ValueError("出典タグは英字から始まる40文字以内の英数字で指定してください。")
        title = limited(title, 300)
        author = limited(opts["author"], 150)
        year = str(integer(opts["year"], 1, 9999))
        for k, n in sources.items():
            item = record(k, n)
            if k != key and (title, author, year) == (item["title"], item["author"], item["year"]):
                raise ValueError("同じ出典があります。既存のタグを使用してください。")
        node = sources.get(key)
        if node is None:
            node = child(root, "Source")
            child(node, "Tag").text = key
            child(node, "SourceType").text = "Book"
            child(node, "Guid").text = guid()
            child(node, "LCID").text = "1041"
        for name, text in [("Title", title), ("Year", year), ("Pages", opts.get("pages", ""))]:
            if name == "Pages" and "pages" not in opts:
                continue
            w.remove(node.find(q(B, name)))
            if text:
                child(node, name).text = limited(text, 300)
        if record(key, node)["author"] != author:
            w.remove(node.find(q(B, "Author")))
            child(child(child(node, "Author"), "Author"), "Corporate").text = author
    refresh(doc, root, entries)


def cite(doc, target, value, opts):
    action = choice(opts.get("action", "add"), CITE)
    root = storage(doc)
    sources = index(root)
    if root is None or action != "list" and value not in sources:
        raise ValueError("登録した出典のタグを指定してください。")
    i = int(target)
    p = doc.paragraph(i)
    entries = fields(doc)
    found = [e for e in entries if e.first == i and e.kind == "CITATION" and e.arg == value]
    doc.pkg.edit(doc.pkg.main)
    if action == "remove":
        if len(found) != 1:
            raise ValueError("解除する引用を一つ指定してください。")
        ref.erase(found[0])
        entries.remove(found[0])
        refresh(doc, root, entries)
        return
    if action == "list":
        data = refresh(doc, root, entries)
        if any(e.kind == "BIBLIOGRAPHY" for e in entries):
            return
        if doc.lines[i] or i in doc.blocks:
            raise ValueError("文献一覧には空の段落を指定してください。")
        code = r"BIBLIOGRAPHY \l 1041"
        display = listing(data, root.get("StyleName", "APA"))
    else:
        if found:
            raise ValueError("同じ段落で同じ出典の引用が重複しています。")
        if set(doc.blocks.get(i, ())) - ref.ALLOWED:
            raise ValueError("引用先には本文を選択してください。")
        pages = opts.get("pages", "")
        if pages and not re.fullmatch(r"[\d,–-]{1,50}", pages):
            raise ValueError("引用ページを番号で指定してください。")
        code = "CITATION " + value + (r" \p " + pages if pages else "") + r" \l 1041"
        display = ""
    ref.begin(p, code)
    word_text(child(p, "r"), display)
    ref.end(p)
    doc.fields.add(i)
    if action == "add":
        refresh(doc, root, fields(doc))
