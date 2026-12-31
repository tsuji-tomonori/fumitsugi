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
EMPHASIS = "|".join(re.escape(start) + r"[^\n]+?" + re.escape(end) for _, start, end in MARKUP)
CELL_MARKUP = re.compile(r"(?<!\\)(?:" + EMPHASIS + ")")
INLINE = re.compile(r"(?<!\\)(?:" + EMPHASIS + r"|\+\+[^\n]+?\+\+|(?<![a-zA-Z0-9_])_[^_\n]+?_(?![a-zA-Z0-9_]))")
STYLES = MARKUP + (("u", "++", "++"), ("em", "_", "_"))
HEADING = re.compile(r"^(#{2,6}) (\S.*)$")
ITEM = re.compile(r"^([-+*](?: \[[ xX]\])?|[0-9]+[.)]) (\S.*)$")
SEPARATOR = re.compile(r":?-{3,}:?")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
LINK = re.compile(r"(?<![!\\])\[([^\[\]\n]+)\]\((?:<([^>\n]+)>|([^()\s]+))\)")
CODE = re.compile(r"(\x60+)[^\n]*?\1")


def styled_ranges(masked, start=0, outer="span", depth=0):
    position = 0
    for match in INLINE.finditer(masked):
        if position < match.start():
            yield outer, start + position, start + match.start()
        for kind, opening, closing in STYLES:
            if match[0].startswith(opening) and match[0].endswith(closing):
                left, right = match.start() + len(opening), match.end() - len(closing)
                style = combined_markup(outer, kind)
                if kind == "code" or depth >= 3:
                    yield style, start + left, start + right
                else:
                    yield from styled_ranges(masked[left:right], start + left, style, depth + 1)
                break
        position = match.end()
    if position < len(masked):
        yield outer, start + position, start + len(masked)


def inline(text):
    return [(kind, text[left:right]) for kind, left, right in styled_ranges(text)]


def unmasked_links(text):
    skip = [span.span() for span in CODE.finditer(text)]
    for match in LINK.finditer(text):
        if not any(first <= match.start() < last for first, last in skip):
            yield match


def markup_source(text):
    """リンク内の書式記号が外側の本文を分割しないよう、リンク位置を同じ長さで保護する。"""
    masked = list(text)
    for link in unmasked_links(text):
        masked[link.start() : link.end()] = " " * (link.end() - link.start())
    return "".join(masked)


def body_inline(text):
    return [(kind, text[left:right]) for kind, left, right in styled_ranges(markup_source(text))]


def markdown_emphasis_runs(text):
    """変換時の明示意図用。既存Markdownの強調だけを、原文を変更せず安全な表示片へ射影する。"""
    if "**" not in text and "==" not in text:
        return []
    result, position = [], 0
    for match in CELL_MARKUP.finditer(markup_source(text)):
        for kind, start, end in MARKUP:
            if kind not in ("strong", "mark", "strong_mark"):
                continue
            if match[0].startswith(start) and match[0].endswith(end):
                if position < match.start():
                    result.append(("span", text[position : match.start()]))
                result.append((kind, text[match.start() + len(start) : match.end() - len(end)]))
                position = match.end()
                break
    if result and position < len(text):
        result.append(("span", text[position:]))
    return result


def visual_inline(text):
    for kind, part in body_inline(text):
        if kind == "code":
            yield kind, part, None
            continue
        position = 0
        for link in unmasked_links(part):
            if position < link.start():
                yield kind, part[position : link.start()], None
            address = link[2] or link[3]
            if inline_link(link[1], address):
                yield "link" if kind == "span" else "link_" + kind, link[1], address
            else:
                yield kind, link[0], None
            position = link.end()
        if position < len(part):
            yield kind, part[position:], None


def combined_markup(outer, inner):
    if outer == "span" or inner == "code":
        return inner
    if inner == "span" or outer == inner:
        return outer
    styles = set(outer.split("_") + inner.split("_"))
    return "_".join(tag for tag in ("strong", "em", "u", "mark") if tag in styles)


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


def table_cell_spans(line):
    """原文のセル境界を、縦棒・逆斜線のescapeと同じ規則で求める。"""
    if not line.startswith("|") or not line.endswith("|"):
        return []
    spans, start, i = [], 1, 1
    while i < len(line) - 1:
        char = line[i]
        if char == "\\":
            if i + 1 == len(line) - 1:
                return []
            i += 2
            continue
        if char == "|":
            spans.append((start, i))
            start = i + 1
        i += 1
    return [*spans, (start, len(line) - 1)]


def decode_table_piece(source):
    """表示文字と原文の境界を対応させ、escapeの途中には境界を設けない。"""
    value, positions, i = [], {0: 0}, 0
    while i < len(source):
        char = source[i]
        if char == "\\" and i + 1 < len(source) and source[i + 1] in ("|", "\\"):
            value.append(source[i + 1])
            i += 2
        else:
            value.append(char)
            i += 1
        positions[i] = len(value)
    return "".join(value), positions


def decode_table_cells(line):
    """縦棒と逆斜線のescapeを共通に処理し、隣のセルへ値を混ぜない。"""
    return [decode_table_piece(line[start:end])[0].strip() for start, end in table_cell_spans(line)]


def encode_table_cell(text):
    """改行以外のセル内容を同じMarkdownの列へ書き戻す。"""
    single_line = re.sub(r"\r\n|[\n\r\v\f\x1c-\x1e\x85\u2028\u2029]", " ", text)
    return single_line.replace("\\", "\\\\").replace("|", r"\|")


def cells(line):
    return decode_table_cells(line.strip())


def list_kind(raw):
    marker = ITEM.fullmatch(raw)[1]
    if marker[0].isdigit():
        return "number"
    if marker.endswith("]"):
        return "todo" if marker[-2] == " " else "done"
    return "bullet"


def source_blocks(text):
    result = []
    for kind, raw, content in visual_blocks(text):
        if kind == "blank":
            continue
        if kind == "table":
            rows = raw.split("\n")
            result.append(
                ("table", [[body_inline(value) for value in row] for row in content[1]], [rows[0], *rows[2:]])
            )
        elif kind == "list":
            tag = "ol" if list_kind(raw) == "number" else "ul"
            if not result or result[-1][0] != tag:
                result.append((tag, [], []))
            result[-1][1].append(body_inline(content[1]))
            result[-1][2].append(raw)
        elif kind.startswith("h"):
            result.append(("h" + str(min(int(kind[1:]) + 1, 6)), body_inline(content), raw))
        elif kind == "raw" and FENCE.match(raw):
            result.append(("pre", [("span", raw)], raw))
        else:
            result.append(("p", body_inline(raw), raw))
    return result


def blocks(text, *, list_markers=False):
    result = []
    for tag, entries, raw in source_blocks(text):
        if list_markers and tag in ("ul", "ol"):
            entries = [(list_kind(line), pieces) for line, pieces in zip(raw, entries, strict=True)]
        result.append((tag, entries))
    return result


def outline(source):
    line = 0
    for kind, raw, content in visual_blocks(source):
        if kind == "h2":
            yield line, content.strip()
        line += 1 + raw.count("\n")


def unique_quote(text, excerpt):
    if not excerpt:
        return None
    start = text.find(excerpt)
    return (start, start + len(excerpt)) if start >= 0 and text.find(excerpt, start + 1) < 0 else None


def display_offset(source, offset):
    """同じinline規則で原文の位置を表示文字の位置に変換する。"""
    return sum(max(0, min(offset, last) - first) for _, first, last in styled_ranges(markup_source(source)))


def link_label_projection(label, selected=None):
    pieces = inline(label)
    bounds = None
    if selected:
        first, last = selected
        left, right = display_offset(label, first), display_offset(label, last)
        if 0 <= left < right <= sum(len(text) for _, text in pieces):
            bounds = (left, right)
    return pieces, bounds


def quote_range(raw, excerpt, start=0, end=None, *, cell=False, literal=False):
    if not (match := unique_quote(raw, excerpt)):
        return None
    end = len(raw) if end is None else end
    first, last = max(start, match[0]), min(end, match[1])
    if first >= last:
        return None
    source, prefix, selection = raw[start:end], raw[start:first], raw[first:last]
    if cell:
        # セル表示と同じcodecを使い、escapeの途中で切る曖昧な引用は強調しない。
        source, positions = decode_table_piece(source)
        if first - start not in positions or last - start not in positions:
            return None
        left, right = positions[first - start], positions[last - start]
    else:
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
    offset = len(raw) - len(raw.lstrip())
    bounds = []
    for start, end in table_cell_spans(raw.strip()):
        start, end = start + offset, end + offset
        cell = raw[start:end]
        bounds.append(
            quote_range(
                raw, excerpt, start + len(cell) - len(cell.lstrip()), start + len(cell.rstrip()), cell=True
            )
        )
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


NATIVE_NULL_DEFAULTS = frozenset(
    {
        "font",
        "font_size",
        "italic",
        "underline",
        "strikethrough",
        "vertical",
        "indent",
        "wrap",
        "orientation",
        "negative",
        "zero",
        "hidden",
        "source_sheet",
        "calculation_version",
        "calculation_at",
        "calculation_zone",
        "layout_version",
        "initial_sheet",
    }
)
NATIVE_FALSE_DEFAULTS = frozenset({"hidden", "table_formula"})
NATIVE_EMPTY_DEFAULTS = frozenset(
    {
        "pivot_views",
        "data_tables",
        "validation_rules",
        "format_rules",
        "protections",
        "removed_rules",
        "removed_sheets",
        "chart_views",
        "chart_placements",
        "removed_charts",
        "removed_tables",
    }
)


def omitted_native_default(key, value):
    return (
        (value is None and key in NATIVE_NULL_DEFAULTS)
        or (value is False and key in NATIVE_FALSE_DEFAULTS)
        or (isinstance(value, list) and not value and key in NATIVE_EMPTY_DEFAULTS)
    )


def submitted_content_matches(sent, saved):
    """正規化で追加される既定値を許し、送信した全フィールドと配列長・値を比較する。"""
    if isinstance(sent, dict):
        return isinstance(saved, dict) and all(
            submitted_content_matches(value, saved[key]) if key in saved else omitted_native_default(key, value)
            for key, value in sent.items()
        )
    if isinstance(sent, list):
        return (
            isinstance(saved, list)
            and len(sent) == len(saved)
            and all(submitted_content_matches(left, right) for left, right in zip(sent, saved, strict=True))
        )
    if type(sent) is bool or type(saved) is bool:
        return type(sent) is type(saved) and sent == saved
    return sent == saved


def draft_response_matches(body, saved):
    """送った下書きを確定した応答だけで未確定の再送を終了する。"""
    return (
        isinstance(saved, dict)
        and type(saved.get("generation")) is int
        and saved["generation"] == body["generation"] + 1
        and type(saved.get("expected")) is int
        and saved["expected"] == body["expected"]
        and all(saved.get(key) == body.get(key) for key in ("title", "text", "reason"))
        and isinstance(saved.get("attachments"), list)
        and all(
            saved.get(key) == body[key] for key in ("attachments", "metadata", "cover_attachment") if key in body
        )
        and (
            isinstance(saved.get("spreadsheet"), dict)
            and submitted_content_matches(body["spreadsheet"], saved["spreadsheet"])
            if "spreadsheet" in body
            else saved.get("spreadsheet") is None
        )
    )
