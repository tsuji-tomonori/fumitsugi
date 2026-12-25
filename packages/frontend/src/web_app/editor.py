"""編集・読取で共通のMarkdown表示要素を、許可した種類と文字列に限る。"""

import re
from urllib.parse import urlsplit

MARKUP = (
    ("strong_mark", "**==", "==**"),
    ("strong_mark", "==**", "**=="),
    ("strong", "**", "**"),
    ("mark", "==", "=="),
    ("code", "`", "`"),
)
INLINE = re.compile(
    r"(?<!\\)(" + "|".join(re.escape(start) + r"[^\n]+?" + re.escape(end) for _, start, end in MARKUP) + r")"
)
LINK = re.compile(r"(?<!\\)\[([^\]\n]+)\]\((?:<([^<>\n]+)>|([^()\s]+))\)")
HEADING = re.compile(r"^(#{2,6}) (\S.*)$")
ITEM = re.compile(r"^([-+*]|[0-9]+[.)]) (\S.*)$")
SEPARATOR = re.compile(r":?-{3,}:?")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def inline(text):
    result = []
    for i, part in enumerate(INLINE.split(text)):
        if not part:
            continue
        if i % 2:
            for kind, start, end in MARKUP:
                if part.startswith(start) and part.endswith(end):
                    result.append((kind, part[len(start) : -len(end)]))
                    break
        else:
            result.append(("span", part))
    return result


def visual_inline(text):
    position = 0
    for link in LINK.finditer(text):
        yield from ((kind, part, None) for kind, part in inline(text[position : link.start()]))
        address = link[2] or link[3]
        if inline_link(link[1], address):
            yield "link", link[1], address
        else:
            yield "span", link[0], None
        position = link.end()
    yield from ((kind, part, None) for kind, part in inline(text[position:]))


def external_href(target):
    if not re.fullmatch(r"https?://[^\s/?#]+(?:[/?#][^\s]*)?", target or "") or any(
        char in "<>\\" or ord(char) < 32 or ord(char) == 127 for char in target
    ):
        return None
    try:
        url = urlsplit(target)
        # ブラウザーの解釈と別の認証先を見せない。無効なポートも受け付けない。
        if not url.hostname or url.username is not None or url.password is not None:
            return None
        if url.port is not None and not 1 <= url.port <= 65535:
            return None
    except ValueError:
        return None
    return target


def inline_link(label, target):
    if not label.strip() or any(c in label for c in "]\n") or not target:
        return None
    if any(c in target for c in "\r\n<>\\") or not (external_href(target) or re.fullmatch(r"\./[^/?#]+", target)):
        return None
    if target in ("./.", "./.."):
        return None
    destination = f"<{target}>" if any(c in target for c in " ()") else target
    return f"[{label}]({destination})"


def visual_blocks(source):
    lines = source.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if fence := FENCE.match(line):
            start = i - 1
            while i < len(lines):
                closing = FENCE.match(lines[i])
                i += 1
                if closing and closing[1][0] == fence[1][0] and len(closing[1]) >= len(fence[1]):
                    if not lines[i - 1][closing.end() :].strip():
                        break
            yield "raw", "\n".join(lines[start:i]), None
        elif not line:
            yield "blank", line, None
        elif heading := HEADING.fullmatch(line):
            yield "h" + str(len(heading[1])), line, heading[2]
        elif item := ITEM.fullmatch(line):
            yield "list", line, [item[1], item[2]]
        elif "|" in line and i < len(lines) and (head := cells(line)) and all(head):
            alignment = cells(lines[i])
            if len(head) != len(alignment) or not all(SEPARATOR.fullmatch(cell) for cell in alignment):
                yield "raw", line, None
                continue
            start = i - 1
            i += 1
            rows = [head]
            while i < len(lines):
                row = cells(lines[i])
                if len(row) != len(head):
                    break
                rows.append(row)
                i += 1
            yield "table", "\n".join(lines[start:i]), [alignment, rows]
        elif line.startswith((" ", "\t", ">", "#", "<", "![", "[^", "---", "***", "___", "|")) or re.match(
            r"^\[[^\]]+\]:", line
        ):
            yield "raw", line, None
        else:
            yield "p", line, line


def cells(line):
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return []
    return [cell.strip().replace(r"\|", "|") for cell in re.split(r"(?<!\\)\|", stripped[1:-1])]


def source_blocks(text):
    result = []
    for kind, raw, content in visual_blocks(text):
        if kind == "blank":
            continue
        if kind == "table":
            rows = raw.split("\n")
            result.append(
                ("table", [[inline(value) for value in row] for row in content[1]], [rows[0], *rows[2:]])
            )
        elif kind == "list":
            tag = "ul" if content[0] in ("-", "+", "*") else "ol"
            if not result or result[-1][0] != tag:
                result.append((tag, [], []))
            result[-1][1].append(inline(content[1]))
            result[-1][2].append(raw)
        elif kind.startswith("h"):
            result.append(("h" + str(min(int(kind[1:]) + 1, 6)), inline(content), raw))
        elif kind == "raw" and FENCE.match(raw):
            result.append(("pre", [("span", raw)], raw))
        else:
            result.append(("p", inline(raw), raw))
    return result


def blocks(text):
    return [(tag, entries) for tag, entries, _ in source_blocks(text)]


def unique_quote(text, excerpt):
    if not excerpt:
        return None
    start = text.find(excerpt)
    return (start, start + len(excerpt)) if start >= 0 and text.find(excerpt, start + 1) < 0 else None


def display_offset(source, offset):
    """同じinline規則で原文の位置を表示文字の位置に変換する。"""
    position = total = 0
    for match in INLINE.finditer(source):
        if offset <= match.start():
            return total + offset - position
        total += match.start() - position
        for _, opening, closing in MARKUP:
            if match[0].startswith(opening) and match[0].endswith(closing):
                left, right = match.start() + len(opening), match.end() - len(closing)
                total += max(0, min(offset, right) - left)
                break
        if offset <= match.end():
            return total
        position = match.end()
    return total + offset - position


def quote_range(raw, excerpt, start=0, end=None, *, cell=False, literal=False):
    if not (match := unique_quote(raw, excerpt)):
        return None
    end = len(raw) if end is None else end
    first, last = max(start, match[0]), min(end, match[1])
    if first >= last:
        return None
    source, prefix, selection = raw[start:end], raw[start:first], raw[first:last]
    if cell:
        # セルの表示規則と同じエスケープを使う。エスケープの途中で切る引用は曖昧なので強調しない。
        if any(raw[boundary - 1 : boundary + 1] == r"\|" for boundary in (first, last) if boundary):
            return None
        source, prefix, selection = (value.replace(r"\|", "|") for value in (source, prefix, selection))
    left, right = len(prefix), len(prefix) + len(selection)
    if not literal:
        left, right = display_offset(source, left), display_offset(source, right)
    return (left, right) if left < right else None


def structured_quote(raw, excerpt, tag):
    start = 0
    if tag in ("ul", "ol") and (match := ITEM.fullmatch(raw)):
        start = match.start(2)
    elif tag.startswith("h") and (match := HEADING.fullmatch(raw)):
        start = match.start(2)
    return quote_range(raw, excerpt, start, literal=tag == "pre")


def table_quotes(raw, excerpt):
    delimiters = [match.start() for match in re.finditer(r"(?<!\\)\|", raw)]
    bounds = []
    for a, b in zip(delimiters, delimiters[1:]):
        cell = raw[a + 1 : b]
        start, end = a + 1 + len(cell) - len(cell.lstrip()), a + 1 + len(cell.rstrip())
        bounds.append(quote_range(raw, excerpt, start, end, cell=True))
    return bounds


def sections(source):
    result = []
    section = []
    chunks = []
    for _, raw, _ in visual_blocks(source):
        # フェンス全体は1つの原文ブロックなので内部の「##」を節として扱わない。
        if section and raw.startswith("## ") and "\n" not in raw:
            chunks.append("\n".join(section))
            section = []
        section.append(raw)
    chunks.append("\n".join(section))
    for block in chunks:
        heading, _, body = block.removeprefix("## ").partition("\n")
        if not heading.strip() or not body.strip():
            raise ValueError("各節に見出しと本文を入力してください。")
        result.append({"heading": heading.strip(), "text": body.strip()})
    return result


def validate_title(title, maximum):
    if not title.strip() or len(title.strip()) > maximum:
        raise ValueError(f"文書名は1〜{maximum}文字で入力してください。")
    return title.strip()


def suggestions(text, groups):
    from unicodedata import normalize

    def form(s):
        return normalize("NFKC", s).casefold().strip()

    source = form(text)
    matches = {}
    for row in groups:
        if row["kind"] in ("部署", "プロジェクト") or any(
            form(term) in source for term in row.get("exclusions", [])
        ):
            continue
        for term in [row["name"], *row.get("aliases", []), *row.get("keywords", [])]:
            if form(term) and form(term) in source:
                matches[row["id"]] = term
                break
    return matches
