"""通常のWord書誌情報だけをカスタムXMLとして許可する。"""

import re

from packages.model.src.office_opc import PREFIX, local, q, relation_file

B = "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
DS = "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
MIME = PREFIX + "customXmlProperties+xml"
STYLES = {
    "APA": ("APASixthEditionOfficeOnline.xsl", "6"),
    "IEEE": ("IEEE2006OfficeOnline.xsl", "2006"),
    "SIST02": ("SIST02.XSL", ""),
}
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
