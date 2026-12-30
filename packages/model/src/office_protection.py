"""Wordが許した操作だけを、保護設定を維持したまま実行する。"""

from contextlib import contextmanager

from lxml import etree as xml

from packages.model.src import office_sections as sections
from packages.model.src import office_word as w
from packages.model.src.office_create import word_child
from packages.model.src.office_document import paragraph_range
from packages.model.src.office_elements import choice
from packages.model.src.office_package import local, q, relation_file
from packages.model.src.office_review import PARTS

MODES = {
    "forms": "入力欄のみ",
    "trackedChanges": "変更履歴を付けた提案のみ",
    "comments": "コメント・返信のみ",
    "readOnly": "読み取り専用（指定した例外段落を除く）",
}
LABELS = MODES | {"": "制限なし", "unsupported": "再現できない制限のため編集を停止"}
FORM_INPUTS = {"control", "controlImage"}
REFUSED = "文書の編集制限により、この操作はできません。制限はWordで確認してください。"


def mode(doc):
    pkg = doc.pkg
    if not pkg.protected:
        return ""
    settings = pkg.targets(pkg.main, "settings")
    if len(settings) != 1 or pkg.protected != set(settings):
        return "unsupported"
    root = pkg.trees[settings[0]]
    protections = root.findall(q(doc.ns, "documentProtection"))
    if len(protections) != 1 or root.find(".//{*}writeProtection") is not None:
        return "unsupported"
    item = protections[0]
    key = w.attr(item, "edit")
    if (
        key not in MODES
        or w.attr(item, "enforcement") not in {"1", "true", "on"}
        or w.attr(item, "formatting", "0") not in {"0", "off", "false"}
    ):
        return "unsupported"
    return key


def exceptions(doc):
    starts = list(doc.root.iter(q(doc.ns, "permStart")))
    ends = list(doc.root.iter(q(doc.ns, "permEnd")))
    if not starts or len(starts) != len(ends):
        return []
    first = {w.attr(item, "id"): item for item in starts}
    last = {w.attr(item, "id"): item for item in ends}
    if first.keys() != last.keys() or len(first) != len(starts):
        return []
    selected = set()
    for key, start in first.items():
        end = last[key]
        p = start.getparent()
        if (
            not key
            or p.getparent() != doc.body
            or local(p) != "p"
            or end.getparent() != p
            or w.attr(start, "edGrp") != "everyone"
            or w.attr(start, "ed") is not None
            or w.attr(start, "colFirst")
            or w.attr(start, "colLast")
        ):
            return []
        parts = [n for n in p.iterchildren("*") if local(n) != "pPr"]
        if len(parts) < 3 or parts[0] != start or parts[-1] != end or any(local(n) != "r" for n in parts[1:-1]):
            return []
        selected.add(p)
    return [i for i, p in enumerate(doc.paragraphs, 1) if p in selected and i not in doc.blocks]


def restrict(doc, target, opts):
    value = choice(opts["type"], MODES)
    if doc.pkg.protected or any(True for _ in doc.root.iter("{*}permStart", "{*}permEnd")):
        raise ValueError("制限または例外が設定済みです。Wordで確認してください。")
    if value == "readOnly" and target != "-":
        doc.pkg.edit(doc.pkg.main)
        for i in paragraph_range(target, len(doc.lines)):
            p = doc.paragraph(i, plain=True)
            runs = p.findall("{*}r")
            if not runs or any(local(n) not in {"r", "pPr"} for n in p.iterchildren("*")):
                raise ValueError("例外範囲には通常の本文段落を選んでください。")
            runs[0].addprevious(word_child(p, "permStart", id=i, edGrp="everyone"))
            word_child(p, "permEnd", id=i)
    if value == "forms" and doc.body.find(".//{*}sdt") is None:
        raise ValueError("最初に入力欄を作成してください。")
    settings = sections.settings(doc)
    if value == "trackedChanges":
        w.set_prop(settings, "trackRevisions", sections.SETTINGS, val=1)
    w.set_prop(settings, "documentProtection", sections.SETTINGS, edit=value, enforcement=1)


def input_parts(doc):
    return {doc.pkg.main, "[Content_Types].xml", relation_file(doc.pkg.main)}


def permitted(doc, kind, target):
    key = mode(doc)
    if not key:
        return set()
    if key == "forms" and kind in FORM_INPUTS:
        return input_parts(doc)
    if key == "comments" and kind in {"comment", "reply"}:
        return (
            input_parts(doc)
            | set(doc.review.parts.values())
            | {doc.pkg.main.rpartition("/")[0] + "/" + name + ".xml" for name in PARTS}
        )
    if key == "trackedChanges" and kind == "propose":
        return {doc.pkg.main}
    if key == "readOnly" and kind == "paragraph" and int(target) in exceptions(doc):
        return {doc.pkg.main}
    raise ValueError(REFUSED)


@contextmanager
def allow(doc, parts):
    previous = doc.pkg.word_parts
    doc.pkg.word_parts = parts
    try:
        yield
    finally:
        doc.pkg.word_parts = previous


def structures(doc):
    return [
        xml.tostring(node, method="c14n", exclusive=True)
        for tree in doc.pkg.trees.values()
        for node in tree.iter(q(doc.ns, "sdt"))
        if not any(local(n) == "sdt" for n in node.iterancestors())
    ]


@contextmanager
def operation(doc, change):
    kind = change["kind"]
    scope = permitted(doc, kind, change["target"])
    before = None if kind in FORM_INPUTS or kind == "addControl" else structures(doc)
    with allow(doc, scope):
        yield
        if before is not None and structures(doc) != before:
            raise ValueError("入力欄を含む構造の変更はできません。専用の操作で記入してください。")
