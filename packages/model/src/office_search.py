"""元の文字境界と書式をたどり、対象を確認した段落だけを一括置換する。"""

import json
import re
from bisect import bisect_right
from copy import deepcopy
from unicodedata import normalize

import regex
from lxml import etree as xml

from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_text
from packages.model.src.office_package import LIMITS, digest, guard, local
from packages.model.src.office_word import paragraph_range

PARA = "\v"
MARKS = {"^p": PARA, "^l": "\n", "^t": "\t", "^^": "^"}
ALLOWED = {"tab", "br", "cr", "block"}


def decode(text):
    return re.sub(r"\^[plt^]", lambda m: MARKS[m[0]], text.replace("\r\n", "\n").replace("\r", "\n"))


def spelling(text, options):
    if options.get("width") == "1":
        text = normalize("NFKC", text)
    if options.get("kana") == "1":
        text = "".join(chr(ord(c) - 96) if "ァ" <= c <= "ヶ" else c for c in text)
    return text.casefold() if options.get("case") == "1" else text


def pattern(term, options):
    search = spelling(decode(term), options)
    if not search or len(search) > 500:
        raise ValueError("検索文字列は1〜500文字で指定してください。")
    if options.get("wildcard") != "1" or ("?" not in search and "*" not in search):
        return search
    if search.count("*") > 1:
        raise ValueError("繰り返し記号は1個までです。")
    token = r"(?:(?![\n\v])\X)"
    source = regex.escape(search).replace(r"\?", token).replace(r"\*", token + "{0,256}")
    return regex.compile(source)


def matches(text, rule):
    if isinstance(rule, str):
        end = 0
        while (start := text.find(rule, end)) != -1:
            end = start + len(rule)
            yield start, end
        return
    try:
        for hit in rule.finditer(text, timeout=0.4):
            yield hit.span()
    except TimeoutError as error:
        raise ValueError("検索条件または範囲を絞ってください。") from error


def spans(text, rule, options):
    parts = []
    boundaries = {0: 0}
    pos = 0
    for match in w.GRAPHEME.finditer(text):
        value = spelling(match[0], options)
        pos += len(value)
        boundaries[pos] = match.end()
        parts.append(value)
    for a, b in matches("".join(parts), rule):
        if a != b and a in boundaries and b in boundaries:
            yield boundaries[a], boundaries[b]


def eligible(doc, i):
    if set(doc.blocks.get(i, ())) - ALLOWED:
        return False
    p = doc.paragraph(i)
    if any(local(c) not in {"r", "pPr"} for c in p.iterchildren("*")):
        return False
    for r in p.findall("{*}r"):
        for c in r.iterchildren("*"):
            if (
                local(c) not in {"t", "rPr", "cr", "tab", "br"}
                or local(c) == "br"
                and w.attr(c, "type", "textWrapping") != "textWrapping"
            ):
                return False
    return True


def groups(doc, indices, together, style):
    group: list[int] = []
    previous = None
    for i in indices:
        p = doc.paragraph(i)
        if group and (not together or p.getprevious() != previous or p.getparent() != doc.body):
            yield group
            group = []
        if not eligible(doc, i) or style and doc.val(p, "{*}pPr/{*}pStyle") != style:
            previous = None
            continue
        group.append(i)
        previous = p
    if group:
        yield group


def accepts(doc, p, r, opts):
    if not opts.keys() & {"color", "b", "i", "east"}:
        return True
    props = w.effective(doc, p, r)
    for key in ("b", "i"):
        if key in opts and w.on(props.get(key)) != (opts[key] == "1"):
            return False
    if opts.get("color") and (w.attr(props.get("color")) or "").upper() != opts["color"].upper():
        return False
    return not opts.get("east") or w.attr(props.get("rFonts"), "eastAsia") == opts["east"]


def ranges(doc, indices, opts):
    position = 0
    for idx, i in enumerate(indices):
        p = doc.paragraph(i)
        if idx:
            yield (position, position + 1, i - 1, PARA, p, True)
            position += 1
        for r in p.findall("{*}r"):
            text = doc.text(r)
            if text:
                end = position + len(text)
                yield position, end, i, text, r, accepts(doc, p, r, opts)
                position = end


def copy_text(p, run, text):
    if not text:
        return
    if run is not None and local(run) == "r":
        p.append(w.fragment(run, text))
    else:
        word_text(child(p, "r"), text)


def next_paragraph(original, keep=False):
    new = xml.Element(original.tag)
    if keep:
        new.attrib.update(original.attrib)
    if (props := original.find("{*}pPr")) is not None:
        new.append(deepcopy(props))
    return new


def segments(pieces, ends, hits):
    first = last = 0
    matches: list[tuple[int, int]] = []
    for a, b in hits:
        start = pieces[bisect_right(ends, a)][2]
        part = pieces[bisect_right(ends, b - 1)]
        stop = part[2] + int(part[3] == PARA)
        if start > last:
            if matches:
                yield range(first, last + 1), matches
            first, matches = start, []
        last = stop
        matches.append((a, b))
    yield range(first, last + 1), matches


def rewrite(doc, group, pieces, ends, hits, value):
    original = doc.paragraph(group[0])
    paragraphs = [next_paragraph(original, True)]

    def retain(a, b):
        i = bisect_right(ends, a)
        while i < len(pieces) and pieces[i][0] < b:
            begin, stop, _, text, node, _ = pieces[i]
            if text == PARA:
                paragraphs.append(next_paragraph(node, True))
            elif begin >= a and stop <= b:
                paragraphs[-1].append(deepcopy(node))
            else:
                copy_text(paragraphs[-1], node, text[max(a - begin, 0) : b - begin])
            i += 1

    pos = 0
    for a, b in hits:
        retain(pos, a)
        begin = bisect_right(ends, a)
        part = pieces[begin]
        breaks = iter(piece[4] for piece in pieces[begin : bisect_right(ends, b - 1) + 1] if piece[3] == PARA)
        for j, section in enumerate(value.split(PARA)):
            if j:
                previous = next(breaks, None)
                paragraphs.append(
                    next_paragraph(previous, True)
                    if previous is not None
                    else next_paragraph(doc.paragraph(part[2]))
                )
            copy_text(paragraphs[-1], part[4], section)
        pos = b
    retain(pos, ends[-1])
    if any(len(doc.text(p)) > 32767 for p in paragraphs):
        raise ValueError("置換後の長い段落を分割してください。")
    parent = original.getparent()
    idx = parent.index(original)
    for i in group:
        parent.remove(doc.paragraph(i))
    for n, p in enumerate(paragraphs):
        parent.insert(idx + n, p)


def replace(doc, region, term, value, options, *, preview):
    if not term:
        raise ValueError("置換前の語を指定してください。")
    region = "1:" if region == "*" else region
    indices = paragraph_range(region, len(doc.lines))
    rule = pattern(term, options)
    value = decode(value)
    count = 0
    matches: list[int] = []
    samples: list[str] = []
    tasks = []
    term_breaks = decode(term).count(PARA)
    new_breaks = value.count(PARA)
    for group in groups(doc, indices, term_breaks, options.get("style")):
        guard(doc.pkg.start)
        text = PARA.join(doc.lines[i] for i in group)
        if len(text) > 500000:
            raise ValueError("段落をまたぐ検索は50万文字以内に絞ってください。")
        pieces = list(ranges(doc, group, options))
        ends = [t[1] for t in pieces]
        hits = []
        for a, b in spans(text, rule, options):
            start = bisect_right(ends, a)
            stop = bisect_right(ends, b - 1)
            if not all(item[5] for item in pieces[start : stop + 1]):
                continue
            i = pieces[start][2]
            hits.append((a, b))
            if not matches or matches[-1] != i:
                matches.append(i)
            if len(samples) < 50:
                found = text[a:b][:120].replace(PARA, "¶").replace("\n", "↵").replace("\t", "→")
                samples.append(f"段落{i}　{found}")
            count += 1
            if (
                count > 20000
                or count * len(value) > 1000000
                or count * (new_breaks - term_breaks) + len(doc.lines) > LIMITS["paragraphs"]
            ):
                raise ValueError("一括置換の件数または出力量を減らしてください。")
        if hits:
            tasks.append((pieces, ends, hits))
    fingerprint = digest(
        json.dumps(
            [
                digest(doc.pkg.raw),
                region,
                term,
                value,
                {k: v for k, v in options.items() if k not in {"cells", "count", "old"}},
            ],
            sort_keys=True,
        ).encode()
    )
    if not preview:
        if not count or options.get("cells") != fingerprint or int(options.get("count", -1)) != count:
            raise ValueError("置換件数と条件を再確認してください。")
        doc.pkg.edit(doc.pkg.main)
        for pieces, ends, hits in tasks:
            for unit, selected in segments(pieces, ends, hits):
                start = bisect_right(ends, selected[0][0])
                while start > 0 and pieces[start - 1][2] >= unit.start:
                    start -= 1
                offset = pieces[start][0]
                parts = list(ranges(doc, unit, {}))
                rewrite(
                    doc, unit, parts, [t[1] for t in parts], [(a - offset, b - offset) for a, b in selected], value
                )
                guard(doc.pkg.start)
    return {
        "count": count,
        "cells": fingerprint,
        "paragraphs": matches[:100],
        "source": f"一致 {count}件・{len(matches)}段落。先頭50件を表示します。校閲や図などを含む段落は除外します。\n"
        + "\n".join(samples),
    }
