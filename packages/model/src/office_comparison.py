"""同じ本文に対する校閲者ごとの提案を比較し、未決の変更と重ならない文字列だけを統合する。"""

from difflib import SequenceMatcher

from packages.model.src import office_tracking as track
from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_text
from packages.model.src.office_document import paragraph_range
from packages.model.src.office_package import digest, guard, local, q
from packages.model.src.office_review import timestamp


def spans(before, after):
    a = w.characters(before)
    b = w.characters(after)
    prefix = 0
    while prefix < min(len(a), len(b)) and a[prefix] == b[prefix]:
        prefix += 1
    last, end = len(a), len(b)
    while prefix < min(last, end) and a[last - 1] == b[end - 1]:
        last -= 1
        end -= 1
    left, right = a[prefix:last], b[prefix:end]
    offset = len("".join(a[:prefix]))
    if max(len(left), len(right)) > 1200:
        yield offset, offset + len("".join(left)), "".join(right)
        return
    for code, i, j, k, stop in SequenceMatcher(None, left, right, autojunk=False).get_opcodes():
        if code != "equal":
            yield offset, offset + len("".join(left[i:j])), "".join(right[k:stop])
        offset += len("".join(left[i:j]))


def locate(doc, p, a, b):
    offset = 0
    match = None
    for item in p.iterchildren("*"):
        tag = local(item)
        if tag == "pPr":
            continue
        end = offset + len(doc.text(item, "before"))
        if tag == "r":
            if offset <= a <= b <= end and end > offset:
                if all(local(n) in {"rPr", "t"} for n in item.iterchildren("*")):
                    match = (item, a - offset, b - offset)
        elif tag == "ins" and offset == a == b or tag == "del" and a < end and offset < b:
            return None
        offset = end
    if not offset and a == b == 0 and not len(p.findall("{*}ins")):
        return (None, 0, 0)
    return match


def apply_span(doc, p, point, new, seq, at):
    run, a, b = point
    before = doc.text(run) if run is not None else ""
    offset = p.index(run) if run is not None else len(p)
    for kind, text in (("", before[:a]), ("del", before[a:b]), ("ins", new), ("", before[b:])):
        if not text:
            continue
        if run is None:
            fragment = child(p, "r")
            word_text(fragment, text)
        else:
            fragment = w.fragment(run, text)
        node = fragment
        if kind:
            node = track.mark(p, kind, doc.review, seq, at)
            if kind == "del":
                for part in fragment.iter(q(doc.ns, "t")):
                    part.tag = q(doc.ns, "delText")
            node.append(fragment)
        p.insert(offset, node)
        offset += 1
    if run is not None:
        p.remove(run)


def unaligned(doc, other):
    if max(len(doc.lines), len(other.lines)) > 2000:
        raise ValueError("段落数の異なる長文は節ごとに比較してください。")
    lines = ["段落の増減があります。対応が不確かなため自動統合できません。"]
    changes = SequenceMatcher(None, list(doc.lines.values()), list(other.lines.values()))
    for tag, a, b, c, d in changes.get_opcodes():
        if tag == "equal":
            continue
        lines.append(f"本書 {a + 1}から{b - a}段落　比較先 {c + 1}から{d - c}段落")
        for data, x, y, prefix in [(doc, a, b, "−"), (other, c, d, "＋")]:
            lines.extend(prefix + data.lines[i][:120] for i in range(x + 1, min(y, x + 3) + 1))
        if len(lines) > 500:
            lines.append("残りの差分は範囲を絞って確認してください。")
            break
    return {"source": "\n".join(lines), "conflicts": len(lines) - 1}


def compare(doc, other, target, opts, *, preview):
    if other is None or other.pkg.xlsx or other.pkg.format != "docx" or other.pkg.unknown or other.pkg.protected:
        raise ValueError("比較用に通常の保護なしDOCXを選んでください。")
    if len(doc.lines) != len(other.lines):
        if preview:
            return unaligned(doc, other)
        raise ValueError("段落の増減があります。統合できません。")
    indices = paragraph_range("1:" if target == "*" else target, len(doc.lines))
    label = opts.get("label", "校閲者")[:60]
    binding = digest(repr([digest(doc.pkg.raw), digest(other.pkg.raw), target, label]).encode())
    if not preview and opts.get("cells") != binding:
        raise ValueError("比較の対象を確認し直してください。")
    lines = [
        "本文の文字差分を変更履歴に追加します。外部の作成者は表示名です。書式・コメント・図は本書の内容を維持します。"
    ]
    pending = []
    warnings = 0
    for i in indices:
        guard(doc.pkg.start)
        p, proposal = doc.paragraph(i), other.paragraph(i)
        before = doc.text(p, "before")
        incoming = other.lines[i]
        if before == incoming or doc.lines[i] == incoming:
            continue
        authors = {w.attr(k, "author", "") for k in proposal.iter("{*}ins", "{*}del")}
        owner = "外部表示（" + ("・".join(sorted(authors))[:60] or label) + "）"
        lines.append(f"P{i}　{owner}　{before[:180]} → {incoming[:180]}")
        if (set(doc.blocks.get(i, ())) | set(other.blocks.get(i, ()))) - {"commentReference", "ins", "del"} or (
            authors and before != other.text(proposal, "before")
        ):
            lines.append("構造または変更前の本文が異なります。")
            warnings += 1
            continue
        for a, b, new in spans(before, incoming):
            point = locate(doc, p, a, b)
            if point is None:
                lines.append(f"位置{a + 1}　未決の変更と重なるか、書式の境界をまたぎます。")
                warnings += 1
            else:
                pending.append((p, a, b, new, owner))
        if len(lines) > 501 or len(pending) > 1000:
            raise ValueError("差分の多い文書は段落範囲を絞って比較してください。")
    if warnings or not pending:
        if not preview:
            raise ValueError("対象を絞り、未決の箇所を確認してください。")
        lines.append(
            f"統合を見送ります。要確認 {warnings}件。" if warnings else "追加する文字の差分はありません。"
        )
        return {"source": "\n".join(lines), "conflicts": warnings}
    if not preview:
        doc.pkg.edit(doc.pkg.main)
        seq = track.ids(doc.review)
        at = timestamp()
        for p, a, b, new, owner in reversed(pending):
            doc.review.author = owner
            point = locate(doc, p, a, b)
            if point is None:
                raise ValueError("変更位置が一致しません。再度比較してください。")
            apply_span(doc, p, point, new, seq, at)
            guard(doc.pkg.start)
    return {
        "cells": binding,
        "source": "\n".join(lines) + f"\n追加する変更箇所 {len(pending)}件。",
        "conflicts": 0,
    }
