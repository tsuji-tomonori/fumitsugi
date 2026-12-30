"""段落と校閲の所在を保ち、申請する範囲を表示済みの文字列から組み直す。"""

import re

from lxml import etree as xml

from packages.model.src import office_sections, office_word
from packages.model.src.office_create import SPACE, child, word_child, word_text
from packages.model.src.office_package import LIMITS, guard, local, q
from packages.model.src.office_review import CHANGES, Review

INVISIBLE = {
    "del",
    "moveFrom",
    "instrText",
    "delText",
    "commentReference",
    "rt",
    "drawing",
    "pict",
    "object",
    "fldData",
}
BREAKS = {"br": "\n", "cr": "\n", "tab": "\t", "noBreakHyphen": "‑"}
ATOMIC = {
    "drawing",
    "pict",
    "object",
    "ruby",
    "footnoteReference",
    "endnoteReference",
    "fldChar",
    "fldSimple",
    "sdt",
    "sectPr",
    "hyperlink",
    "oMath",
    "bookmarkStart",
    "commentReference",
    "tab",
    "br",
    "cr",
} | CHANGES
FIELDS = {
    "TOC",
    "REF",
    "PAGEREF",
    "PAGE",
    "NUMPAGES",
    "SECTION",
    "SECTIONPAGES",
    "SEQ",
    "NOTEREF",
    "INDEX",
    "XE",
    "TC",
    "DATE",
    "TIME",
    "CREATEDATE",
    "SAVEDATE",
    "PRINTDATE",
    "STYLEREF",
    "TITLE",
    "AUTHOR",
    "DOCPROPERTY",
    "BIBLIOGRAPHY",
    "CITATION",
    "MERGEFIELD",
    "IF",
    "FORMTEXT",
    "FORMCHECKBOX",
    "SYMBOL",
    "HYPERLINK",
    "=",
}


def enabled(node, ns):
    return node is not None and node.get(q(ns, "val"), "1") not in {"false", "off", "0"}


def first(parent, tag):
    ns = xml.QName(parent).namespace
    node = parent.find(q(ns, tag))
    if node is None:
        node = xml.Element(q(ns, tag))
        parent.insert(0, node)
    return node


def run_text(run):
    return "".join(n.text or "" for n in run.iterchildren("{*}t"))


def edit_text(p, old, new):
    if len(new) > 32767:
        raise ValueError("長い段落を分割してください。")
    if new == old:
        return
    start = 0
    while start < min(len(old), len(new)) and old[start] == new[start]:
        start += 1
    end = len(old)
    right = len(new)
    while end > start and right > start and old[end - 1] == new[right - 1]:
        end -= 1
        right -= 1
    if not old.isascii() or not new.isascii():
        before = {n.end() for n in office_word.GRAPHEME.finditer(old)}
        after = {n.end() for n in office_word.GRAPHEME.finditer(new)}
        while start and (start not in before or start not in after):
            start -= 1
        while end < len(old) and ((end and end not in before) or (right and right not in after)):
            end += 1
            right += 1
    nodes = p.findall("{*}r/{*}t")
    if "".join(n.text or "" for n in nodes) != old:
        raise ValueError("単純な文字列だけを選択してください。")
    value = new[start:right]
    if not nodes:
        word_text(child(p, "r"), value)
        return
    offset = 0
    inserted = False
    for n in nodes:
        original = n.text or ""
        last = offset + len(original)
        if (
            last > start
            and offset < end
            or not inserted
            and offset <= start <= last
            and (start == end or start < last)
        ):
            prefix = original[: max(0, start - offset)]
            suffix = original[max(0, end - offset) :]
            n.text = prefix + ("" if inserted else value) + suffix
            n.set(SPACE, "preserve")
            inserted = True
        offset = last


def paragraph_range(region, total):
    value = region.upper().replace("P", "")
    start, sep, end = value.partition(":")
    low = int(start)
    high = int(end) if sep and end else total if sep else low
    if not 1 <= low <= high <= total:
        raise ValueError("実在する段落の範囲を指定してください。")
    return range(low, high + 1)


def field_safety(pkg):
    ns = pkg.namespaces["w"]
    for name, root in pkg.trees.items():
        if xml.QName(root).namespace != ns:
            continue
        stack: list[list[str]] = []
        commands = [node.get(q(ns, "instr"), "") for node in root.iter(q(ns, "fldSimple"))]
        if any(command.strip().upper().startswith("XE ") for command in commands):
            pkg.warn(
                name,
                "簡易形式の索引語はWordで文書が崩れるおそれがあります。",
                "拒否",
                "Wordで索引語を登録し直してください。",
            )
        for node in root.iter(q(ns, "fldChar"), q(ns, "instrText"), q(ns, "delInstrText")):
            kind = node.get(q(ns, "fldCharType"))
            if kind == "begin":
                stack.append([])
            elif kind == "end" and stack:
                commands.append("".join(stack.pop()))
            elif node.tag != q(ns, "fldChar"):
                if stack:
                    stack[-1].append(node.text or "")
                else:
                    commands.append(node.text or "")
        if stack:
            raise ValueError("フィールド命令が閉じていません。")
        for command in commands:
            key = command.strip().split(" ", 1)[0].upper()
            if key.startswith("="):
                from packages.model.src.office_table_text import NUMERIC

                if NUMERIC.fullmatch(command.strip()):
                    continue
            if (
                key not in FIELDS
                or key == "HYPERLINK"
                and not re.match(r'^\s*HYPERLINK\s+\\l\s+"?[\w-]+"?\s*$', command, re.I)
            ):
                pkg.warn(
                    name, "外部または未確認のフィールド", "拒否", "参照元を確認し、外部命令を除いてください。"
                )


class Document:
    def __init__(self, pkg):
        self.pkg = pkg
        self.ns = pkg.namespaces["w"]
        self.ns_run = q(self.ns, "r")
        self.root = pkg.trees[pkg.main]
        self.body = self.root.find(q(self.ns, "body"))
        if self.body is None:
            raise ValueError("Wordの本文がありません。")
        field_safety(pkg)
        self.review = Review(pkg)
        self.paragraphs = [
            p
            for p in self.body.iter(q(self.ns, "p"))
            if not any(local(n) in {"txbxContent", "Fallback"} for n in p.iterancestors())
        ]
        self.tables = list(self.body.iter(q(self.ns, "tbl")))
        if not 1 <= len(self.paragraphs) <= LIMITS["paragraphs"]:
            raise ValueError("段落数を確認してください。")
        self.styles = {}
        self.defaults = set()
        style_attr = q(self.ns, "styleId")
        for name in pkg.targets(pkg.main, "styles"):
            for item in pkg.trees[name].iter(q(self.ns, "style")):
                key = item.attrib[style_attr]
                self.styles[key] = item
                if item.get(q(self.ns, "default")) in {"true", "1"}:
                    self.defaults.add(key)
        self.hidden_styles = {key for key, node in self.styles.items() if self.invisible(node)}
        for _ in range(32):
            children = {
                key for key, node in self.styles.items() if self.val(node, "{*}basedOn") in self.hidden_styles
            }
            if children <= self.hidden_styles:
                break
            self.hidden_styles.update(children)
        else:
            raise ValueError("スタイルの継承が深すぎます。")
        self.fields = set()
        self.page_count = 1
        self.pages = []
        self.sections = office_sections.sections(self)
        self.section_index = {}
        self.vertical = {
            n for n, sect in enumerate(self.sections, 1) if office_sections.option(sect, "textDirection") == "tbRl"
        }
        self.parity = office_sections.switch(self, "evenAndOddHeaders") or office_sections.switch(
            self, "mirrorMargins"
        )
        current_section = 1
        self.markers: dict[str, int] = {}
        self.blocks = {}
        self.lines = {}
        field_depth = 0
        for i, node in enumerate(self.paragraphs, 1):
            tags = {local(c) for c in node.iter("*") if local(c) != "tab" or local(c.getparent()) == "r"}
            if field_depth or "fldSimple" in tags or "fldChar" in tags:
                self.fields.add(i)
            if "fldChar" in tags:
                for field in node.iter(q(self.ns, "fldChar")):
                    code = field.get(q(self.ns, "fldCharType"))
                    field_depth += (code == "begin") - (code == "end")
            reasons = tags & ATOMIC
            if i in self.fields:
                reasons.add("field")
            if node.getparent() != self.body:
                reasons.add("block")
                from packages.model.src.office_tracking import row_change

                if row_kind := row_change(node):
                    reasons.add(row_kind)
            for ancestor in node.iterancestors():
                if local(ancestor) == "sdt":
                    reasons.add("sdt")
            if self.invisible(node) or any(self.invisible(r) for r in node.iter(q(self.ns, "r"))):
                reasons.add("hidden")
            if reasons:
                self.blocks[i] = sorted(reasons)
            self.lines[i] = self.text(node)
            self.section_index[i] = current_section
            if i > 1 and enabled(node.find("{*}pPr/{*}pageBreakBefore"), self.ns):
                self.page_count += 1
            self.pages.append(self.page_count)
            self.page_count += sum(br.get(q(self.ns, "type")) == "page" for br in node.iter(q(self.ns, "br")))
            section = node.find("{*}pPr/{*}sectPr")
            if section is not None and node.getparent() == self.body:
                current_section += 1
                self.page_count = office_sections.next_page(
                    self.page_count, self.sections[current_section - 1], self.parity
                )
            for marker in node.iter(q(self.ns, "bookmarkStart")):
                name = marker.get(q(self.ns, "name"))
                if not name:
                    raise ValueError("ブックマーク名がありません。")
                self.markers[name] = 0 if name in self.markers else i
            if i % 200 == 0:
                guard(pkg.start)
        if self.review.changes:
            pkg.warn(pkg.main, "未処理の変更履歴", "変更せず保持", "校閲の採否は公開承認と別に決めてください。")
        from packages.model.src import office_outline

        self.numbers = office_outline.labels(self)

    def val(self, node, path):
        item = node.find(path)
        return item.get(q(self.ns, "val")) if item is not None else None

    def invisible(self, node):
        props = node.find("{*}rPr")
        hidden = props is not None and any(
            enabled(props.find("{*}" + kind), self.ns) for kind in ("vanish", "webHidden", "specVanish")
        )
        if hidden or not getattr(self, "hidden_styles", None):
            return hidden
        return any(
            self.val(node, path) in self.hidden_styles for path in ("{*}pPr/{*}pStyle", "{*}rPr/{*}rStyle")
        ) or bool(self.defaults & self.hidden_styles)

    def text(self, node, mode="after"):
        def collect(current):
            tag = local(current)
            if tag in {"rPr", "pPr", "sdtPr", "tblPr", "tcPr", "trPr"}:
                return ""
            if tag == "sdt" and office_word.on(current.find("{*}sdtPr/{*}showingPlcHdr")):
                return ""
            if (
                tag in {"ins", "moveTo"}
                and mode == "before"
                or tag in {"del", "delText", "moveFrom"}
                and mode == "after"
            ):
                return ""
            if tag in INVISIBLE - {"del", "delText", "moveFrom"} or current is not node and tag == "p":
                return ""
            if tag in {"r", "p"} and self.invisible(current):
                return ""
            if tag in {"t", "delText"} and xml.QName(current).namespace == self.ns:
                return current.text or ""
            if tag in BREAKS:
                return BREAKS[tag]
            value = "".join(collect(c) for c in current.iterchildren("*"))
            if mode == "markup" and tag in {"ins", "del", "moveTo", "moveFrom"}:
                return (
                    "［"
                    + {"ins": "追加", "del": "削除", "moveFrom": "移動元", "moveTo": "移動先"}[tag]
                    + " "
                    + value
                    + "］"
                )
            if mode == "markup" and tag == "r" and current.find("{*}rPr/{*}rPrChange") is not None:
                return "［書式変更 " + value + "］"
            return value

        value = collect(node)
        if local(node) == "p" and node.getparent() != self.body:
            from packages.model.src.office_tracking import row_change

            if any(office_word.on(n.find("{*}sdtPr/{*}showingPlcHdr")) for n in node.iterancestors("{*}sdt")):
                return ""

            change = row_change(node)
            if change:
                if mode == "markup":
                    return ("［行削除 " if change == "del" else "［行追加 ") + value + "］"
                if (change == "del") == (mode == "after"):
                    return ""
        return value

    def paragraph(self, target, *, plain=False):
        index = int(target)
        if index not in self.lines:
            raise ValueError("段落の位置を確認してください。")
        if plain and index in self.blocks:
            raise ValueError("構造がある段落です。校閲・表・フィールドなどの専用操作を使ってください。")
        return self.paragraphs[index - 1]

    def edit(self, target, value):
        node = self.paragraph(target, plain=self.blocks.get(int(target)) != ["bookmarkStart"])
        if int(target) in self.blocks:
            starts = [w for w in node.findall("{*}bookmarkStart")]
            ends = [w for w in node.findall("{*}bookmarkEnd")]
            runs = node.findall("{*}r")
            if (
                not runs
                or not starts
                or not ends
                or {office_word.attr(n, "id") for n in starts} != {office_word.attr(n, "id") for n in ends}
                or node.index(starts[-1]) > node.index(runs[0])
                or node.index(ends[0]) < node.index(runs[-1])
            ):
                raise ValueError("一部の文字へのブックマークを確認してください。")
        self.pkg.edit(self.pkg.main)
        edit_text(node, self.lines[int(target)], value)

    def append(self, target, value, level=0):
        self.pkg.edit(self.pkg.main)
        if not 0 <= level <= 9:
            raise ValueError("見出しは1〜9の階層を指定してください。")
        anchor = self.paragraph(target)
        if anchor.getparent() != self.body:
            raise ValueError("本文の段落を選択してください。")
        new = xml.Element(q(self.ns, "p"))
        if level:
            style = next(
                (
                    key
                    for key, style in self.styles.items()
                    if self.val(style, "{*}pPr/{*}outlineLvl") == str(level - 1)
                ),
                None,
            )
            if style:
                word_child(child(new, "pPr"), "pStyle", val=style)
            else:
                word_child(child(new, "pPr"), "outlineLvl", val=level - 1)
        word_text(child(new, "r"), value)
        anchor.addnext(new)

    def replace(self, region, term, value, options, *, preview=False):
        from packages.model.src import office_search

        return office_search.replace(self, region, term, value, options, preview=preview)

    def heading(self, node):
        style = self.val(node, "{*}pPr/{*}pStyle")
        level = self.val(node, "{*}pPr/{*}outlineLvl")
        if level is None and style in self.styles:
            for parent in office_word.hierarchy(self, style):
                level = self.val(parent, "{*}pPr/{*}outlineLvl")
                if level is not None:
                    break
        return int(level) + 1 if level in set("012345678") else 0

    def markdown(self, region):
        from packages.model.src import office_markdown

        return office_markdown.convert(self, region)

    def view(self, region, mode="after"):
        from packages.model.src import (
            office_bibliography,
            office_equation,
            office_footnotes,
            office_form,
            office_markdown,
            office_media,
            office_outline,
            office_references,
            office_table_text,
            office_typography,
        )

        indices = paragraph_range(region, len(self.lines))
        if len(indices) > 200 or sum(len(self.lines[i]) for i in indices) > 120000:
            raise ValueError("表示する段落を絞ってください。")
        rows = [
            {
                "target": str(i),
                "text": self.lines[i] if mode == "after" else self.text(self.paragraph(i), mode),
                "level": self.heading(self.paragraph(i)),
                "page": self.pages[i - 1],
                "style": self.val(self.paragraph(i), "{*}pPr/{*}pStyle") or "",
                "blocks": self.blocks.get(i, []),
                "number": self.numbers.get(i),
                **office_typography.visible(self, i, self.paragraph(i), mode),
            }
            for i in indices
        ]
        return dict(
            area=region,
            rows=rows,
            count=len(self.lines),
            pages=self.page_count,
            layout="明示の改ページ・節区切り",
            chars=sum(len(s) for s in self.lines.values()),
            structure=office_markdown.structure(self),
            tables=len(self.tables),
            wordTables=office_table_text.describe(self, indices) if self.tables else [],
            illustrations=office_media.features(self, indices),
            styles=list(self.styles)[:150],
            headings=[(i, self.lines[i][:120]) for i in self.lines if self.heading(self.paragraph(i))][:200],
            chapters=office_outline.chapters(self)[:200],
            links=office_references.links(self, indices),
            bibliography=office_bibliography.describe(self),
            equations=office_equation.describe(self, indices),
            footnotes=[item for item, _, _ in office_footnotes.entries(self) if item["paragraph"] in indices][
                :100
            ],
            **self.review.summary(),
            **office_form.describe(self),
        )

    def projection(self, region):
        result = []
        for index in paragraph_range(region, len(self.lines)):
            node = self.paragraph(index)
            if any(
                local(ancestor) in {"del", "moveFrom", "drawing", "pict", "txbxContent"}
                for ancestor in node.iterancestors()
            ):
                continue
            if set(self.blocks.get(index, ())) & CHANGES or any(local(ch) in CHANGES for ch in node.iter("*")):
                raise ValueError("公開範囲の変更の採否を先に決めてください。")
            if index in self.fields or not self.lines[index].strip():
                continue
            result.append((self.heading(node), self.lines[index]))
        if not result:
            raise ValueError("公開できる本文がありません。")
        return result

    def paper(self, target):
        from packages.model.src import office_paper

        return office_paper.preview(self, target)
