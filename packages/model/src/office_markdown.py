"""編集可能な段落だけをMarkdownに対応付け、残りは段落位置を固定して保持する。"""

import re

from packages.model.src import office_word as word
from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_document import edit_text, paragraph_range, run_text
from packages.model.src.office_package import digest, guard, local

PARTS = {
    "header": "ヘッダー",
    "footer": "フッター",
    "footnotes": "脚注",
    "endnotes": "文末脚注",
    "numbering": "番号",
    "comments": "コメント",
    "theme": "テーマ",
    "styles": "スタイル定義",
    "image": "画像",
    "chart": "グラフ",
}
INLINE = {"b": "**", "i": "_", "strike": "~~"}
PLACEHOLDER = "［構造を保持 P{}］"
TOKEN = re.compile(r"\\.|[*][*]|~~|_")
SPECIAL = re.compile(r"([\\*_~\x60#\[\]<>!|])")


def classify(doc, i):
    p = doc.paragraph(i)
    blocked = set(doc.blocks.get(i, ()))
    omitted: set[str] = set()
    if doc.heading(p) > 6:
        blocked.add("outlineLvl")
    for item in p.iterchildren("*"):
        tag = local(item)
        if tag == "pPr":
            omitted.update(local(n) for n in item.iterchildren("*") if local(n) not in {"pStyle", "outlineLvl"})
        elif tag == "r":
            for n in item.iterchildren("*"):
                if local(n) == "rPr":
                    omitted.update(
                        local(c) for c in n.iterchildren("*") if local(c) not in INLINE or not word.on(c)
                    )
                elif local(n) == "lastRenderedPageBreak":
                    omitted.add(local(n))
                elif local(n) != "t":
                    blocked.add(local(n))
        else:
            blocked.add(tag)
    return blocked, omitted


def source_line(doc, i):
    p = doc.paragraph(i)
    level = doc.heading(p)
    pieces = ["#" * level + " " if level else ""]
    active: list[str] = []
    for run in p.findall("{*}r"):
        marks = [flag for name, flag in INLINE.items() if word.on(run.find("{*}rPr/{*}" + name))]
        if active != marks:
            pieces.extend(reversed(active))
            pieces.extend(marks)
            active = marks
        pieces.append(SPECIAL.sub(r"\\\1", run_text(run)))
    pieces.extend(reversed(active))
    return "".join(pieces)


def structure(doc):
    counts: dict[str, int] = {}
    for links in doc.pkg.links.values():
        for kind, part in links.values():
            if part:
                counts[kind] = counts.get(kind, 0) + 1
    return {
        "runs": int(doc.body.xpath("count(.//w:r)", namespaces={"w": doc.ns})),
        "runProperties": int(doc.body.xpath("count(.//w:rPr)", namespaces={"w": doc.ns})),
        "sections": sum(1 for _ in doc.body.iter("{*}sectPr")),
        "styles": len(doc.styles),
        "blocks": len(doc.blocks),
        "relationships": counts,
    }


def convert(doc, region):
    indices = paragraph_range(region, len(doc.lines))
    if len(indices) > 200:
        raise ValueError("一度に編集する段落を200件以内に分けてください。")
    lines = []
    loss = []
    for i in indices:
        blocked, omitted = classify(doc, i)
        if blocked or omitted:
            loss.append({"paragraph": i, "features": sorted(blocked | omitted), "fixed": bool(blocked)})
        if blocked:
            lines.append(PLACEHOLDER.format(i))
        else:
            lines.append(source_line(doc, i))
        guard(doc.pkg.start)
    contents = "\n\n".join(lines)
    if len(contents) > 32767:
        raise ValueError("原文が長すぎます。対象の段落を絞ってください。")
    count = structure(doc)
    excluded = [f"{label} {n}件" for name, label in PARTS.items() if (n := count["relationships"].get(name))]
    if count["sections"]:
        excluded.append(f"用紙・節の設定 {count['sections']}件")
    return {
        "source": contents,
        "loss": loss,
        "excluded": excluded,
        "fingerprint": digest((digest(doc.pkg.raw) + region + contents).encode()),
    }


def inline(text):
    flags = {flag: name for name, flag in INLINE.items()}
    active: list[str] = []
    buffer = []
    previous = 0
    for match in TOKEN.finditer(text):
        symbol = match[0]
        buffer.append(text[previous : match.start()])
        previous = match.end()
        if symbol.startswith("\\"):
            buffer.append(symbol[1:])
            continue
        if part := "".join(buffer):
            yield tuple(active), part
        buffer = []
        tag = flags[symbol]
        if tag in active:
            if active.pop() != tag:
                raise ValueError("Markdownの装飾の対応を確認してください。")
        else:
            active.append(tag)
    if active:
        raise ValueError("Markdownの装飾を閉じてください。")
    if part := "".join(buffer) + text[previous:]:
        yield (), part


def change(doc, target, value):
    existing = convert(doc, target)
    original = existing["source"].split("\n\n")
    revised = value.replace("\r\n", "\n").split("\n\n")
    if len(revised) != len(original):
        raise ValueError("段落の数を維持してください。段落の追加には専用の操作を使います。")
    held = {item["paragraph"]: item["fixed"] for item in existing["loss"]}
    doc.pkg.edit(doc.pkg.main)
    indices = paragraph_range(target, len(doc.lines))
    for i, before, after in zip(indices, original, revised, strict=True):
        if before == after:
            continue
        if held.get(i) or "［構造を保持 P" in after:
            raise ValueError(f"構造を保持する段落 P{i} の参照を変更できません。")
        if re.search(r"[\n\r\t]", after):
            raise ValueError("段落間は空行で区切ってください。")
        p = doc.paragraph(i, plain=True)
        heading = re.match(r"^(#{1,6}) ", after)
        level = len(heading[1]) if heading else 0
        if level != doc.heading(p):
            word.set_heading(doc, p, level)
        replacement = after[heading.end() :] if heading else after
        if i in held:
            prior = list(inline(re.sub(r"^#{1,6} ", "", before)))
            fragments = list(inline(replacement))
            if any(f for f, _ in [*prior, *fragments]):
                raise ValueError("元の書式がある段落の装飾は、文字書式の操作で変更してください。")
            edit_text(p, doc.lines[i], "".join(t for _, t in fragments))
            continue
        for run in p.findall("{*}r"):
            p.remove(run)
        for flags, text in inline(replacement):
            run = child(p, "r")
            if flags:
                props = child(run, "rPr")
                for key in INLINE:
                    if key in flags:
                        word_child(props, key)
            word_text(run, text)
        guard(doc.pkg.start)
