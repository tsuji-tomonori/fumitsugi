"""校閲の採否、元の書式と変更対象の復元。"""

from copy import deepcopy
from datetime import UTC, datetime
from hashlib import sha256

from packages.model.src.office_package import local, q

CHANGES = {
    "ins",
    "del",
    "moveFrom",
    "moveTo",
    "rPrChange",
    "pPrChange",
    "tblPrChange",
    "trPrChange",
    "tcPrChange",
    "sectPrChange",
    "tblGridChange",
}
AUTHOR = "文継（校閲）"


def timestamp():
    return datetime.now(UTC).isoformat(timespec="seconds").replace("+00:00", "Z")


def unique_id(used, seed):
    for i in range(len(used) + 1):
        key = f"{int(sha256(f'{seed}/{i}'.encode()).hexdigest()[:8], 16) & 0x7FFFFFFF:08X}"
        if key not in used:
            return key
    raise ValueError("校閲識別子が不足しています。")


def unwrap(node):
    parent = node.getparent()
    index = parent.index(node)
    for item in list(node):
        parent.insert(index, item)
        index += 1
    parent.remove(node)


def text_of(item):
    return "".join(n.text or "" for n in item.iter("{*}t", "{*}delText"))


def change_list(root, ns):
    tags = {q(ns, t) for t in CHANGES}
    return [n for n in root.iter("*") if n.tag in tags]


def decision(node, accept, ns):
    kind = local(node)
    parent = node.getparent()
    if kind.endswith("Change"):
        if accept:
            parent.remove(node)
        elif len(node) == 1 and node[0].tag == parent.tag:
            parent.getparent().replace(parent, deepcopy(node[0]))
        else:
            raise ValueError("書式の変更前の状態がありません。")
        return
    keep = accept == (kind in {"ins", "moveTo"})
    if local(parent) == "trPr":
        if keep:
            parent.remove(node)
        else:
            row = parent.getparent()
            if len(row.getparent().findall("{*}tr")) <= 1 or any(
                local(n) in {"commentReference", "bookmarkStart", "vMerge"} for n in row.iter("*")
            ):
                raise ValueError("参照や結合を失う行はWordで採否を確認してください。")
            row.getparent().remove(row)
        return
    if local(parent) in {"rPr", "pPr"}:
        raise ValueError("段落境界の変更はWordで採否を決めてください。")
    if keep:
        for item in node.iter(q(ns, "delText"), q(ns, "delInstrText")):
            item.tag = q(ns, "t" if local(item) == "delText" else "instrText")
        unwrap(node)
    else:
        if any(local(item).startswith("comment") for item in node.iter("*")):
            raise ValueError("コメントの範囲を失うため、先に指摘を確認してください。")
        parent.remove(node)
