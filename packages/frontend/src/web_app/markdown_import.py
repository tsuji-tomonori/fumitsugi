"""取り込むファイルを保存前に照合し、同梱したファイルへのリンクだけを拾う。"""

import re
from typing import NamedTuple
from unicodedata import normalize
from urllib.parse import unquote, urlsplit

TITLE = re.compile(r"#(?!#)[ \t]+(.+)")
LINK = re.compile(r"(?<![!\\])\[([^\[\]\n]+)\]\((?:<([^>\n]+)>|([^()\s]+))\)")
CODE = re.compile(r"(\x60+)[^\n]*?\1")
FENCE = re.compile(r"^[ ]{0,3}(\x60{3,}|~{3,})(.*)$")
MISSING_ATTACHMENT = "リンク先の添付を追加してください。"


def name_key(name):
    return normalize("NFC", name).casefold()


def attachments_by_key(names):
    result = {}
    for name in names:
        key = name_key(name)
        result[key] = None if key in result else name
    return result


def relative_path(href):
    try:
        target = urlsplit(href)
        if target.scheme or target.netloc or target.query or target.fragment or not target.path:
            return ()
        parts = tuple(unquote(segment, errors="strict") for segment in target.path.split("/"))
    except ValueError:
        return ()
    if any(not p or p == ".." or "/" in p or "\\" in p or any(ord(c) < 32 for c in p) for p in parts):
        return ()
    return tuple(p for p in parts if p != ".")


def unmasked_links(text):
    skip = [span.span() for span in CODE.finditer(text)]
    for match in LINK.finditer(text):
        if not any(first <= match.start() < last for first, last in skip):
            yield match


def links(text):
    for match in unmasked_links(text):
        path = relative_path(match[2] or match[3])
        if path:
            yield match, path


def draft_attachment_names(kept, imported, added):
    """保存前の表示と保存処理で、選択されている添付名を同じ順序で扱う。"""
    return [*kept, *(item["name"] for item in imported), *added]


def reader_ranges(text, names, external=None):
    matched = attachments_by_key(names)
    position = 0
    for match in unmasked_links(text):
        target = match[2] or match[3]
        path = relative_path(target)
        if path and (filename := matched.get(name_key(path[-1]))):
            kind, href = "attachment", filename
        elif external and (href := external(target)):
            kind = "external"
        else:
            continue
        if position < match.start():
            yield text[position : match.start()], None, None, (position, match.start())
        yield match[1], kind, href, match.span(1)
        position = match.end()
    if position < len(text):
        yield text[position:], None, None, (position, len(text))


def attachment_ranges(text, names):
    for label, _, name, position in reader_ranges(text, names):
        yield label, name, position


def attachment_spans(text, names):
    for label, name, _ in attachment_ranges(text, names):
        yield "span", label, name


def body_lines(text):
    fence = ""
    for line in text.splitlines():
        marker = FENCE.fullmatch(line)
        if marker and not fence:
            fence = marker[1]
        elif fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = ""
        else:
            yield line


def missing_links(text, names):
    matched = attachments_by_key(names)
    seen = {}
    for line in body_lines(text):
        for _, path in links(line):
            seen.setdefault(name_key(path[-1]), set()).add(tuple(normalize("NFC", p) for p in path))
    problems = []
    for key, paths in seen.items():
        if len(paths) > 1 or not matched.get(key):
            reason = "相対リンクの対応先が複数あります。" if len(paths) > 1 else MISSING_ATTACHMENT
            problems.extend(("/".join(path), reason) for path in sorted(paths))
    return problems


class FileProblem(NamedTuple):
    """選んだ順番で対象ファイルを特定する。全体に関わる問題には番号を付けない。"""

    name: str
    message: str
    index: int | None = None
    choose: bool = False


def linked_file_problems(body, attachment_names, source_index):
    """不足はファイル選択、相対リンクのあいまいさはMarkdownの行で案内する。"""
    # 重複は check_files が後から選んだ行で案内する。追加を促すのは未選択の添付だけ。
    selected = {name_key(name): name for name in attachment_names}
    return [
        FileProblem(name, message, choose=True)
        if message == MISSING_ATTACHMENT
        else FileProblem(name, message, source_index)
        for name, message in missing_links(body, selected.values())
    ]


def check_files(files, limits, *, intake=True):
    markdown, errors, seen, total = [], [], set(), 0
    limit = limits["text_bytes"] + 4 * (limits["title"] + 8 + limits["sections"] * (limits["heading"] + 8))
    count = 0
    for index, (name, size) in enumerate(files):
        key = name_key(name)
        if key in seen:
            errors.append(FileProblem(name, "名前が重複しています。", index))
        seen.add(key)
        if not re.fullmatch(limits["attachment_pattern"], name) or name in (".", ".."):
            errors.append(FileProblem(name, "ファイル名を変更してください。", index))
        if intake and key.endswith(".md"):
            markdown.append((name, index))
            if size > limit:
                errors.append(FileProblem(name, f"Markdownが大きすぎます（{limit:,}バイトまで）。", index))
        else:
            count += 1
            total += size
            if count > limits["attachments"]:
                errors.append(FileProblem(name, f"添付は{limits['attachments']}件以内です。", index))
            if 4 * ((size + 2) // 3) > limits["attachment_base64"]:
                size_limit = 3 * (limits["attachment_base64"] // 4)
                errors.append(FileProblem(name, f"添付1件は{size_limit:,}バイト以内です。", index))
    if intake and len(markdown) != 1:
        for name, index in markdown or [("Markdown", None)]:
            errors.append(FileProblem(name, ".mdファイルを1件だけ選んでください。", index))
    if total > limits["attachment_bytes"]:
        errors.append(FileProblem("添付", f"添付の合計は{limits['attachment_bytes']:,}バイト以内です。"))
    return errors


def outline(text, parse_sections, limits):
    lines = text.lstrip("\ufeff").splitlines()
    start = next((index for index, line in enumerate(lines) if line.strip()), None)
    match = TITLE.fullmatch(lines[start]) if start is not None else None
    if not match:
        raise ValueError("Markdownの先頭に「# 文書名」を入力してください。")
    title = re.sub(r"[ \t]+#+[ \t]*$", "", match[1]).strip()
    if not title or len(title) > limits["title"]:
        raise ValueError(f"文書名は1〜{limits['title']}文字で入力してください。")
    body = "\n".join(lines[start + 1 :]).lstrip("\n")
    if body and not body.startswith("## "):
        body = "## 概要\n" + body
    validate_sections(parse_sections(body), limits)
    return title, body


def validate_sections(sections, limits):
    """取り込みと公開で節数・文字数・本文のバイト数を同じ契約から照合する。"""
    if not sections:
        raise ValueError("本文を入力してください。")
    if len(sections) > limits["sections"]:
        raise ValueError(f"本文は{limits['sections']}節以内です。")
    for section in sections:
        if len(section["heading"]) > limits["heading"]:
            raise ValueError(f"見出しは{limits['heading']}文字以内です。")
        if len(section["text"]) > limits["section"]:
            raise ValueError(f"各節の本文は{limits['section']}文字以内です。")
    if sum(len(section["text"].encode("utf-8")) for section in sections) > limits["text_bytes"]:
        raise ValueError(f"本文は{limits['text_bytes']:,}バイト以内です。")
