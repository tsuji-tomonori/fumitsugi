"""Wordの校閲記録。認証者や文書の承認状態と外部の著者表示を混同しない。"""

from copy import deepcopy
from datetime import UTC, datetime
from hashlib import sha256

from lxml import etree as xml

from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_package import WORD, local, q

W14 = "http://schemas.microsoft.com/office/word/2010/wordml"
W15 = "http://schemas.microsoft.com/office/word/2012/wordml"
CID = "http://schemas.microsoft.com/office/word/2016/wordml/cid"
CEX = "http://schemas.microsoft.com/office/word/2018/wordml/cex"
OFFICE = "http://schemas.microsoft.com/office/"
PARTS = {
    "comments": ("w", None, "comments", ""),
    "commentsExtended": ("w15", W15, "commentsEx", OFFICE + "2011/relationships/"),
    "commentsIds": ("w16cid", CID, "commentsIds", OFFICE + "2016/09/relationships/"),
    "commentsExtensible": ("w16cex", CEX, "commentsExtensible", OFFICE + "2018/08/relationships/"),
}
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


class Review:
    def __init__(self, pkg):
        self.author = AUTHOR
        self.pkg = pkg
        self.ns = pkg.namespaces["w"]
        self.id_attr = q(self.ns, "id")
        self.root = pkg.trees[pkg.main]
        self.parts = {name: targets[0] for name in PARTS if (targets := pkg.targets(pkg.main, name))}
        self.comments: dict[str, xml._Element] = {}
        self.entries = {}
        self.parents = {}
        if "comments" in self.parts:
            container = pkg.trees[self.parts["comments"]]
            for node in container.iterchildren(q(self.ns, "comment")):
                identifier = node.attrib[self.id_attr]
                if identifier in self.comments:
                    raise ValueError("重複したコメント識別子です。")
                self.comments[identifier] = node
                key = self.para_id(node)
                if key:
                    self.parents[key] = identifier
        if "commentsExtended" in self.parts:
            for item in pkg.trees[self.parts["commentsExtended"]].iter(q(W15, "commentEx")):
                self.entries[item.get(q(W15, "paraId"))] = item
        self.anchors = {}
        for node in self.root.iter(q(self.ns, "commentReference")):
            identifier = node.attrib[self.id_attr]
            if identifier not in self.comments:
                raise ValueError("コメントの関連先がありません。")
            self.anchors[identifier] = node
        self.changes = change_list(self.root, self.ns)

    @staticmethod
    def para_id(node):
        return next((n.get(q(W14, "paraId")) for n in reversed(node.findall("{*}p"))), None)

    def part(self, kind):
        if kind not in self.parts:
            prefix, ns, tag, uri = PARTS[kind]
            ns = ns or self.ns
            path = self.pkg.main.rpartition("/")[0] + "/" + kind + ".xml"
            tree = xml.Element(q(ns, tag), nsmap={prefix: ns})
            self.pkg.attach(self.pkg.main, path, tree, WORD + kind + "+xml", uri + kind)
            self.parts[kind] = path
        return self.pkg.edit(self.parts[kind])

    def open_threads(self):
        def active(node):
            entry = self.entries.get(self.para_id(node))
            return (
                entry is None
                or not entry.get(q(W15, "paraIdParent"))
                and entry.get(q(W15, "done")) not in ("true", "1")
            )

        return sum(active(node) for node in self.comments.values())

    def summary(self):
        from packages.model.src import office_tracking as tracking

        rows = []
        for key, node in list(self.comments.items())[:100]:
            entry = self.entries.get(self.para_id(node))
            parent = self.parents.get(entry.get(q(W15, "paraIdParent"))) if entry is not None else None
            rows.append(
                {
                    "id": key,
                    "text": text_of(node)[:500],
                    "replyTo": parent,
                    "resolved": entry is not None and entry.get(q(W15, "done")) in ("true", "1"),
                    "anchored": (parent or key) in self.anchors,
                    "author": node.get(q(self.ns, "author"), "")[:100],
                    "date": node.get(q(self.ns, "date"), "")[:40],
                }
            )
        changes = [
            dict(
                id=n.attrib[self.id_attr],
                type=local(n),
                text=tracking.label(n),
                category=tracking.category(n),
                author=n.get(q(self.ns, "author"), "")[:100],
                date=n.get(q(self.ns, "date"), "")[:40],
            )
            for n in self.changes[:100]
        ]
        return dict(
            comments=rows,
            changes=changes,
            pending=len(self.changes),
            threads=len(self.comments),
            unresolved=self.open_threads(),
        )

    def entry(self, comment):
        paragraph = comment.findall("{*}p")[-1]
        identifier = paragraph.get(q(W14, "paraId"))
        if not identifier:
            identifier = unique_id(self.parents, comment.attrib[self.id_attr])
            self.part("comments")
            paragraph.set(q(W14, "paraId"), identifier)
            self.parents[identifier] = comment.attrib[self.id_attr]
        tree = self.part("commentsExtended")
        if identifier not in self.entries:
            node = xml.SubElement(tree, q(W15, "commentEx"))
            node.set(q(W15, "paraId"), identifier)
            node.set(q(W15, "done"), "0")
            self.entries[identifier] = node
        return self.entries[identifier]

    def add_comment(self, value, *, paragraph=None, reply=None, runs=None):
        if not value.strip() or len(value) > 4000:
            raise ValueError("4000文字以内でコメントを入力してください。")
        container = self.part("comments")
        index = str(
            max([int(k) for k in self.comments] + [int(c.attrib[self.id_attr]) for c in self.changes] + [-1]) + 1
        )
        now = timestamp()
        comment = word_child(container, "comment", id=index, author=self.author, date=now)
        line = child(comment, "p")
        word_child(child(line, "r"), "annotationRef")
        word_text(child(line, "r"), value)
        entry = self.entry(comment)
        if reply is not None:
            if reply not in self.comments or reply not in self.anchors:
                raise ValueError("返信先の範囲が見つかりません。")
            parent = self.entry(self.comments[reply])
            entry.set(q(W15, "paraIdParent"), parent.attrib[q(W15, "paraId")])
            self.pkg.edit(self.pkg.main)
            start = next(
                (
                    item
                    for item in self.root.iter(q(self.ns, "commentRangeStart"))
                    if item.get(self.id_attr) == reply
                ),
                None,
            )
            origin = self.anchors[reply].getparent()
            if start is not None:
                marker = deepcopy(start)
                marker.set(self.id_attr, index)
                start.addnext(marker)
            run = xml.Element(q(self.ns, "r"))
            if (style := origin.find("{*}rPr")) is not None:
                run.append(deepcopy(style))
            word_child(run, "commentReference", id=index)
            origin.addnext(run)
            if start is not None:
                end = xml.Element(q(self.ns, "commentRangeEnd"))
                end.set(self.id_attr, index)
                run.addprevious(end)
        elif paragraph is not None:
            self.pkg.edit(self.pkg.main)
            marker = word_child(paragraph, "commentRangeStart", id=index)
            end = word_child(paragraph, "commentRangeEnd", id=index)
            ref = child(paragraph, "r")
            word_child(ref, "commentReference", id=index)
            if runs:
                runs[0].addprevious(marker)
                runs[-1].addnext(end)
                end.addnext(ref)
            else:
                paragraph.insert(int(paragraph.find("{*}pPr") is not None), marker)
        else:
            raise ValueError("コメント対象を指定してください。")
        if "commentsIds" in self.parts:
            ids = self.part("commentsIds")
            used = {n.get(q(CID, "durableId")) for n in ids}
            durable = unique_id(used, "comment/" + index)
            tag = xml.SubElement(ids, q(CID, "commentId"))
            tag.set(q(CID, "paraId"), self.para_id(comment) or "")
            tag.set(q(CID, "durableId"), durable)
            if "commentsExtensible" in self.parts:
                info = xml.SubElement(self.part("commentsExtensible"), q(CEX, "commentExtensible"))
                info.set(q(CEX, "durableId"), durable)
                info.set(q(CEX, "dateUtc"), now)

    def resolve(self, identifier, done):
        if identifier not in self.comments:
            raise ValueError("コメントを選択してください。")
        entry = self.entry(self.comments[identifier])
        entry.set(q(W15, "done"), "1" if done else "0")

    def propose(self, paragraph, old, new):
        from packages.model.src import office_tracking as tracking

        if old == new or len(new) > 8000 or change_list(paragraph, self.ns):
            raise ValueError("既存の変更を確認し、変更する文字列を入力してください。")
        if not old:
            self.pkg.edit(self.pkg.main)
            change = tracking.mark(paragraph, "ins", self, tracking.ids(self), timestamp())
            word_text(child(change, "r"), new)
            return
        found = [n for n in paragraph.iter(q(self.ns, "t")) if old in (n.text or "")]
        if len(found) != 1 or found[0].text.count(old) != 1:
            raise ValueError("変更箇所を一意に選択できません。")
        run = found[0].getparent()
        if (
            run.getparent() != paragraph
            or any(local(c) not in {"t", "rPr"} for c in run)
            or len(run.findall("{*}t")) != 1
        ):
            raise ValueError("リンクや複数の書式にまたがる変更です。")
        self.pkg.edit(self.pkg.main)
        begin, end = found[0].text.split(old, 1)
        offset = paragraph.index(run)
        seq = tracking.ids(self)
        at = timestamp()
        for kind, content in (("", begin), ("del", old), ("ins", new), ("", end)):
            if not content:
                continue
            node = xml.Element(q(self.ns, "r"))
            if (prop := run.find("{*}rPr")) is not None:
                node.append(deepcopy(prop))
            word_text(node, content)
            if kind:
                if kind == "del":
                    for item in node.iter(q(self.ns, "t")):
                        item.tag = q(self.ns, "delText")
                change = tracking.mark(paragraph, kind, self, seq, at)
                change.append(node)
                node = change
            paragraph.insert(offset, node)
            offset += 1
        paragraph.remove(run)
