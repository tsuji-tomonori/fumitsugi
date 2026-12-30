"""Wordのブックマークとフィールド命令を保存済みの表示結果から分けて扱う。"""

import json
import re
from datetime import date

from lxml import etree as xml

from packages.model.src import office_outline as outline
from packages.model.src import office_word as w
from packages.model.src.office_create import SPACE, child, word_child, word_text
from packages.model.src.office_document import paragraph_range
from packages.model.src.office_elements import choice, integer, limited
from packages.model.src.office_package import digest, guard, local, q

REFERENCES = {
    "REF": "本文",
    "PAGEREF": "ページ番号",
    "NUMBER": "段落番号",
    "PAGE": "現在のページ",
    "NUMPAGES": "総ページ数",
    "DATE": "日付",
}
CONTENTS = {"TOC": "目次", "figures": "図表目次", "INDEX": "索引"}
BOOKMARK = {"mark": "追加", "remove": "ブックマークのみ解除"}
ALLOWED = {"bookmarkStart", "sectPr", "tab", "br", "cr", "block", "hyperlink", "fldSimple", "fldChar", "field"}


def identifier(value):
    if not re.fullmatch(r"[^\W\d_]\w{0,39}", value):
        raise ValueError("先頭は文字で、ブックマーク名は40字以内にしてください。")
    return value


def mark(parent, name, number, runs):
    ns = xml.QName(parent).namespace
    start = w.put(xml.Element(q(ns, "bookmarkStart")), id=number, name=name)
    end = w.put(xml.Element(q(ns, "bookmarkEnd")), id=number)
    runs[0].addprevious(start)
    runs[-1].addnext(end)


def bookmark(doc, target, value, opts):
    doc.pkg.edit(doc.pkg.main)
    p = doc.paragraph(target)
    if choice(opts.get("action", "mark"), BOOKMARK) == "remove":
        if doc.markers.get(value) != int(target):
            raise ValueError("ブックマークの位置を確認してください。")
        start = next(n for n in p.iter("{*}bookmarkStart") if w.attr(n, "name") == value)
        end = [n for n in doc.root.iter("{*}bookmarkEnd") if w.attr(n, "id") == w.attr(start, "id")]
        if len(end) != 1:
            raise ValueError("ブックマークの終点を特定できません。")
        w.remove(start)
        w.remove(end[0])
        return
    identifier(value)
    if any(value.casefold() == name.casefold() for name in doc.markers):
        raise ValueError("同名のブックマークがあります。")
    runs = w.selected(doc, p, int(target), opts.get("span"), allow={"sectPr", "block", "bookmarkStart"})
    mark(p, value, outline.next_id_for_mark(doc), runs)


def anchor(doc, target):
    p = doc.paragraph(target)
    if set(doc.blocks.get(int(target), ())) - ALLOWED:
        raise ValueError("校閲、入力欄、図などがある段落を選択できません。")
    doc.pkg.edit(doc.pkg.main)
    return p


def hyperlink(doc, target, value, opts):
    p = anchor(doc, target)
    address = opts["url"]
    item = child(p, "hyperlink")
    if address.startswith("#"):
        if not doc.markers.get(address[1:]):
            raise ValueError("移動先のブックマークがありません。")
        w.put(item, anchor=address[1:])
    else:
        rid = doc.pkg.link(doc.pkg.main, address, "hyperlink", web=True)
        item.set(q(doc.pkg.namespaces["r"], "id"), rid)
    run = child(item, "r")
    props = child(run, "rPr")
    word_child(props, "color", val="135397")
    word_child(props, "u", val="single")
    word_text(run, limited(value, 500))


def links(doc, indices):
    result = []
    for i in indices:
        for link in doc.paragraph(i).iter("{*}hyperlink"):
            name = w.attr(link, "anchor")
            dest = doc.markers.get(name) if name else None
            result.append(
                dict(
                    paragraph=i,
                    label=doc.text(link)[:100],
                    name=name or "",
                    target=dest,
                    kind="外部リンク（接続なし）" if not name else "内部リンク" if dest else "参照切れ",
                )
            )
            if len(result) >= 100:
                return result
    return result


def simple(p, command, result, *, locked=False):
    n = word_child(p, "fldSimple", instr=" " + command + " ")
    if locked:
        w.put(n, fldLock=1)
    word_text(child(n, "r"), result)
    return n


def begin(p, code, locked=False, *, result=True):
    start = word_child(child(p, "r"), "fldChar", fldCharType="begin")
    if locked:
        w.put(start, fldLock=1)
    instr = child(child(p, "r"), "instrText")
    instr.text = " " + code.strip() + " "
    instr.set(SPACE, "preserve")
    if result:
        word_child(child(p, "r"), "fldChar", fldCharType="separate")


def end(p):
    word_child(child(p, "r"), "fldChar", fldCharType="end")


def insert(doc, kind, target, value, opts):
    p = anchor(doc, target)
    if kind == "reference":
        code = choice(opts["type"], REFERENCES)
        if code in {"REF", "PAGEREF", "NUMBER"}:
            name = opts["name"]
            if not doc.markers.get(name) or not re.fullmatch(r"\w{1,40}", name):
                raise ValueError("参照先を先に登録してください。")
            code = ("REF " + name + r" \n" if code == "NUMBER" else code + " " + name) + r" \h"
        elif code == "DATE":
            code = r'DATE \@ "yyyy-MM-dd"'
        simple(p, code, value or "未更新", locked=opts.get("lock") == "1")
    elif kind == "caption":
        label = identifier(opts.get("name", "表"))
        if doc.lines[int(target)].strip():
            raise ValueError("空の段落で図表番号を作成してください。")
        word_text(child(p, "r"), label + " ")
        simple(p, "SEQ " + label + r" \* ARABIC", "0")
        if value:
            word_text(child(p, "r"), "　" + value)
        if name := opts.get("mark"):
            if identifier(name) in doc.markers:
                raise ValueError("同名のブックマークがあります。")
            mark(p, name, outline.next_id_for_mark(doc), p.findall("{*}r")[:1] + p.findall("{*}fldSimple"))
    elif kind == "indexEntry":
        if not re.fullmatch(r"[\w 　・-]{1,100}", value):
            raise ValueError("索引に登録する用語を確認してください。")
        begin(p, 'XE "' + value + '"', result=False)
        end(p)
    else:
        if doc.lines[int(target)] or doc.blocks.get(int(target)) or p.getparent() != doc.body:
            raise ValueError("目次・索引は空の本文段落に挿入してください。")
        kind = choice(opts["type"], CONTENTS)
        if kind == "figures":
            code = 'TOC \\h \\c "' + identifier(opts.get("name", "表")) + '"'
        elif kind == "TOC":
            code = 'TOC \\o "1-' + str(integer(opts.get("level", 3), 1, 9)) + '" \\h \\u'
        else:
            code = r'INDEX \c "1"'
        for run in p.findall("{*}r"):
            if any(local(c) not in {"t", "rPr"} for c in run.iterchildren("*")):
                raise ValueError("目次の前に複合要素があります。")
            p.remove(run)
        begin(p, code)
        word_text(child(p, "r"), "未更新")
        end(p)


class Field:
    def __init__(self, node, i):
        self.start = node
        self.closed = node
        self.first = self.last = i
        self.divider = None
        self.simple = local(node) == "fldSimple"
        self.locked = w.on(node, "fldLock") if w.attr(node, "fldLock") else False
        self.parts: list[str] = [w.attr(node, "instr", "")]
        self.text: list[str] = []
        self.command = ""
        self.display = ""
        self.kind = ""
        self.arg = ""
        self.slot = 0

    def finish(self, n, i):
        self.closed = n
        self.last = i
        self.command = "".join(self.parts).strip()
        self.display = "".join(self.text).strip("\n")
        self.kind, _, args = self.command.partition(" ")
        self.kind = self.kind.upper()
        self.arg = args.strip().split(" ", 1)[0].strip('"')
        return self

    def assign(self, text):
        if self.simple:
            for item in list(self.start):
                self.start.remove(item)
            word_text(child(self.start, "r"), text)
            return
        if self.first != self.last or self.divider is None:
            raise ValueError("複数段落のフィールドはWordで更新してください。")
        start, end_run = self.divider.getparent(), self.closed.getparent()
        parent = start.getparent()
        if parent != end_run.getparent():
            raise ValueError("フィールド結果の両端を特定できません。")
        group = list(parent)[parent.index(start) + 1 : parent.index(end_run)]
        if any(
            local(r) != "r" or any(local(c) not in {"rPr", "t", "tab", "br"} for c in r.iterchildren("*"))
            for r in group
        ):
            raise ValueError("複合フィールドの結果を保持します。")
        replacement = w.fragment(group[0], text) if group else xml.Element(start.tag)
        if not group:
            word_text(replacement, text)
        for r in group:
            parent.remove(r)
        start.addnext(replacement)


def fields(doc):
    result = []
    stack: list[Field] = []
    for i, p in enumerate(doc.paragraphs, 1):
        if i not in doc.fields:
            continue
        for field in stack:
            if field.divider is not None:
                field.text.append("\n")
        for n in p.iter("{*}fldChar", "{*}fldSimple", "{*}instrText", "{*}tab", "{*}t", "{*}br"):
            kind = local(n)
            event = w.attr(n, "fldCharType")
            if kind == "fldSimple":
                if not stack:
                    item = Field(n, i)
                    item.text = [doc.text(n)]
                    result.append(item.finish(n, i))
            elif event == "begin":
                if len(stack) > 20:
                    raise ValueError("入れ子のフィールドが多すぎます。")
                stack.append(Field(n, i))
            elif event == "end" and stack:
                item = stack.pop().finish(n, i)
                if not stack:
                    result.append(item)
            elif event == "separate" and stack:
                stack[-1].divider = n
            elif kind == "instrText" and stack:
                stack[-1].parts.append(n.text or "")
            elif (
                stack
                and stack[0].divider is not None
                and kind in {"tab", "br", "t"}
                and local(n.getparent()) == "r"
            ):
                stack[0].text.append(doc.text(n))
        if len(result) > 2000:
            raise ValueError("更新するフィールドが多すぎます。")
    for slot, item in enumerate(result, 1):
        item.slot = slot
    return result


def lock(doc, target, opts):
    entries = fields(doc)
    item = entries[integer(target, 1, len(entries)) - 1]
    doc.pkg.edit(doc.pkg.main)
    w.put(item.start, fldLock=choice(opts["lock"], {"0", "1"}))


def marked_text(doc, name):
    i = doc.markers[name]
    p = doc.paragraph(i)
    start = next(n for n in p.iter("{*}bookmarkStart") if w.attr(n, "name") == name)
    if start.getparent() != p:
        return None
    result = ""
    for n in start.itersiblings():
        if local(n) == "bookmarkEnd" and w.attr(n, "id") == w.attr(start, "id"):
            return result
        result += doc.text(n)
    return None


def calculate(doc, item, counts, page, opts):
    kind, arg = item.kind, item.arg
    if kind == "SEQ":
        counts[arg] = counts.get(arg, 0) + 1
        if not re.fullmatch(r"SEQ\s+\w+(?:\s+\\\*\s+ARABIC)?", item.command, re.I):
            return None
        return str(counts[arg])
    if kind == "DATE":
        if not opts.get("date") or item.command != r'DATE \@ "yyyy-MM-dd"':
            return None
        return date.fromisoformat(opts["date"]).isoformat()
    if kind == "PAGE":
        return page[item.first]
    if kind == "NOTEREF":
        from packages.model.src.office_footnotes import entries

        return next((note["number"] for note, _, _ in entries(doc) if note["jump"] == arg), "参照切れ")
    if kind == "NUMPAGES":
        return page[0]
    if kind in {"REF", "PAGEREF"}:
        target = doc.markers.get(arg)
        if not target:
            return "参照切れ"
        if kind == "PAGEREF":
            return page[target]
        if r"\n" in item.command:
            return doc.numbers.get(target, {}).get("label", "番号なし")
        return marked_text(doc, arg)
    return None


def page_numbers(doc):
    from packages.model.src.office_paper import format_number
    from packages.model.src.office_sections import option

    plan = doc.paper("-")["pages"]
    pages = {0: str(len(plan))}
    for p in plan:
        fmt = option(doc.sections[p["section"] - 1], "pgNumType", "fmt", "decimal")
        for i, _, _ in p["anchors"]:
            pages[i] = format_number(p["number"], fmt)
    for i, n in enumerate(doc.pages, 1):
        pages.setdefault(i, str(n))
    return pages


def round_fields(doc, target, opts):
    from packages.model.src import office_index

    entries = fields(doc)
    chosen = set(range(1, len(entries) + 1)) if target == "*" else set(paragraph_range(target, len(entries)))
    page = page_numbers(doc)
    counts: dict[str, int] = {}
    result = []
    updates = []
    for item in entries:
        value = calculate(doc, item, counts, page, opts)
        if item.slot not in chosen:
            continue
        lines = None
        if item.kind in {"TOC", "INDEX"}:
            lines = office_index.collect(doc, item, entries, page)
            if lines is not None:
                separator = ", " if item.kind == "INDEX" else "\t"
                value = "\n".join(f"{r['text']}{separator}{r['page']}" for r in lines) or "該当なし"
        status = (
            "参照切れ"
            if value == "参照切れ"
            else "ロック中"
            if item.locked
            else "保持"
            if value is None
            else "変更なし"
            if value == item.display
            else "更新"
        )
        result.append(
            dict(
                id=item.slot,
                paragraph=item.first,
                code=item.command,
                locked=item.locked,
                before=item.display,
                after=value if value is not None else item.display,
                status=status,
            )
        )
        if status == "更新":
            updates.append((item, value, lines))
        guard(doc.pkg.start)
    return result, updates


def reproduce(doc, target, opts, *, preview):
    from packages.model.src import office_index
    from packages.model.src.office_document import Document
    from packages.model.src.office_package import Package

    original = digest(doc.pkg.raw)
    work = Document(Package(doc.pkg.raw, doc.pkg.format))
    result, updates = round_fields(work, target, opts)
    changed = False
    for _ in range(6):
        if not updates:
            break
        changed = True
        work.pkg.edit(work.pkg.main)
        for item, value, lines in reversed(updates):
            if lines is None:
                item.assign(value)
            else:
                office_index.render(work, item, lines)
        work = Document(Package(work.pkg.save(), doc.pkg.format))
        fresh, updates = round_fields(work, target, opts)
        for row, new in zip(result, fresh, strict=True):
            if row["code"] != new["code"]:
                raise ValueError("更新前後で命令が変わりました。")
            if row["before"] != new["after"] and new["status"] in {"変更なし", "更新"}:
                row.update(after=new["after"], status="更新")
        guard(doc.pkg.start)
    if updates:
        raise ValueError("ページや相互参照が安定しないため更新を停止しました。")
    summary = "\n".join(
        f"{r['id']}番 段落{r['paragraph']}　{r['code']}　{r['status']}\n{r['before']} → {r['after']}"
        for r in result
    )
    if len(summary) > 120000:
        raise ValueError("フィールドの範囲を絞ってください。")
    fingerprint = digest(json.dumps([original, result], sort_keys=True).encode())
    if preview:
        return {"source": summary or "文書内にフィールドはありません。", "fields": result, "cells": fingerprint}
    if opts.get("cells") != fingerprint:
        raise ValueError("更新するフィールドの差分を再確認してください。")
    if not changed:
        raise ValueError("更新できるフィールドがありません。")
    doc.pkg = work.pkg
    return None


def erase(field):
    if field.locked:
        raise ValueError("ロックされたフィールドです。")
    if field.simple:
        w.remove(field.start)
        return
    head, last = field.start.getparent(), field.closed.getparent()
    parent = head.getparent()
    if parent != last.getparent():
        raise ValueError("複数の段落にまたがるフィールドです。")
    nodes = list(parent)[parent.index(head) : parent.index(last) + 1]
    if any(local(n) != "r" for n in nodes) or any(
        local(n) not in {"rPr", "fldChar"} for r in [head, last] for n in r
    ):
        raise ValueError("複合フィールドの解除はWordで確認してください。")
    if (
        local(parent) == "sdtContent"
        and len(nodes) == len(parent)
        and parent.getparent().find("{*}sdtPr/{*}citation") is not None
    ):
        w.remove(parent.getparent())
    else:
        for node in nodes:
            w.remove(node)
