"""目次、注番号、相互参照を改ページが安定するまで更新する。"""

import json
import re
from datetime import date

from packages.model.src import office_word as w
from packages.model.src.office_package import digest, guard, local
from packages.model.src.office_references import fields
from packages.model.src.office_word import paragraph_range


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
    from packages.model.src.office_sections import option
    from packages.model.src.office_word import format_number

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
