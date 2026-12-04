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


def blocks(text):
    result = []
    for line in text.splitlines():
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
