"""編集・読取で共通のMarkdown表示要素を、許可した種類と文字列に限る。"""

import re

INLINE = re.compile(r"(\*\*[^*\n]+\*\*|`[^`\n]+`)")


def inline(text):
    result = []
    for part in INLINE.split(text):
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            result.append(("strong", part[2:-2]))
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            result.append(("code", part[1:-1]))
        elif part:
            result.append(("span", part))
    return result


def cells(line):
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return []
    return [cell.strip().replace(r"\|", "|") for cell in re.split(r"(?<!\\)\|", stripped[1:-1])]


def blocks(text):
    lines = text.splitlines()
    result = []
    position = 0
    while position < len(lines):
        line = lines[position]
        position += 1
        headers = cells(line)
        if headers and all(headers) and position < len(lines):
            pattern = cells(lines[position])
            if len(headers) == len(pattern) and all(re.fullmatch(r":?-{3,}:?", part) for part in pattern):
                position += 1
                table = [[inline(value) for value in headers]]
                while position < len(lines):
                    row = cells(lines[position])
                    if len(row) != len(headers):
                        break
                    table.append([inline(value) for value in row])
                    position += 1
                result.append(("table", table))
                continue
        if not line.strip():
            continue
        if line.startswith(("- ", "* ")):
            if not result or result[-1][0] != "ul":
                result.append(("ul", []))
            result[-1][1].append(inline(line[2:]))
        else:
            result.append(("p", inline(line)))
    return result


def sections(source):
    result = []
    for block in source.split("\n## "):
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
