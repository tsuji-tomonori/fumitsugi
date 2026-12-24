"""編集・読取で共通のMarkdown表示要素を、許可した種類と文字列に限る。"""

import re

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


def inline_link(label, target):
    if not label.strip() or any(c in label for c in "]\n") or not target:
        return None
    if any(c in target for c in "\r\n<>\\") or not (
        re.fullmatch(r"https?://[^\s/?#]+(?:[/?#][^\s]*)?", target) or re.fullmatch(r"\./[^/?#]+", target)
    ):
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


def blocks(text):
    result = []
    for kind, raw, content in visual_blocks(text):
        if kind == "blank":
            continue
        if kind == "table":
            result.append(("table", [[inline(value) for value in row] for row in content[1]]))
        elif kind == "list":
            tag = "ul" if content[0] in ("-", "+", "*") else "ol"
            if not result or result[-1][0] != tag:
                result.append((tag, []))
            result[-1][1].append(inline(content[1]))
        elif kind.startswith("h"):
            result.append(("h" + str(min(int(kind[1:]) + 1, 6)), inline(content)))
        elif kind == "raw" and FENCE.match(raw):
            result.append(("pre", [("span", raw)]))
        else:
            result.append(("p", inline(raw)))
    return result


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
