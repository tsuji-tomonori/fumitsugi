"""宛先との接続を持たないWord差し込みフィールドと、確定値だけの印刷物。"""

import json
import re
from dataclasses import dataclass
from math import floor

from lxml import etree as xml

from packages.model.src import office_pdf as pdf
from packages.model.src import office_recipients as recipients
from packages.model.src import office_references as ref
from packages.model.src import office_word as w
from packages.model.src.office_create import child, document, word_text
from packages.model.src.office_document import Document
from packages.model.src.office_elements import choice
from packages.model.src.office_package import LIMITS, Package, archive, digest, guard, local
from packages.model.src.office_word import paragraph_range

LAYOUTS = {
    "letter": "案内状（A4）",
    "envelope": "封筒（長形3号、横置き）",
    "label": "ラベル（90 × 55 mm・1枚ずつ）",
}
DIMENSIONS = {
    "letter": (210, 297, 25, 25, 11, 18),
    "envelope": (235, 120, 32, 22, 14, 23),
    "label": (90, 55, 6, 6, 10, 15),
}
OUTPUTS = {"docx": "DOCX", "pdf": "PDF"}
BUNDLES = {"batch": "全件を一括", "perRecord": "1件ごとに分けてZIPに格納"}
EXAMPLE = """郵便=郵便番号|郵便
宛名=氏名
敬称=敬称|敬称|様
参加日=日付|日付
会費=金額|金額
会場=区分|条件|本社|第1会議室|オンライン"""
LETTER = """〒{{郵便}}　{{住所}}
{{宛名}} {{敬称}}

説明会のご案内
日付　{{参加日}}
会場　{{会場}}
参加費　{{会費}}"""
FIELD = re.compile(r'MERGEFIELD\s+(?:"([\w]{1,40})"|([\w]{1,40}))(?:\s+\\\*\s+MERGEFORMAT)?', re.I)
TOKEN = re.compile(r"\{\{(\w{1,40})\}\}")
UNSUPPORTED = (
    "通常の本文と差し込みフィールドだけを選択してください。校閲・画像・表や他のフィールドを含む範囲は対象外です。"
)


def write(doc, target, value, opts):
    p = doc.paragraph(target)
    if p.getparent() != doc.body:
        raise ValueError(UNSUPPORTED)
    if opts.get("action", "new") == "replace":
        if int(target) in doc.blocks:
            raise ValueError(UNSUPPORTED)
        for run in list(p.findall("{*}r")):
            p.remove(run)
    else:
        p.addnext(xml.Element(p.tag))
        p = p.getnext()
    if (
        not value.strip()
        or len(value.splitlines()) > 36
        or not TOKEN.search(value)
        or any(c in TOKEN.sub("", value) for c in "{}")
    ):
        raise ValueError("項目を {{氏名}} のように二重の波括弧で囲み、36行以内で記入してください。")
    doc.pkg.edit(doc.pkg.main)
    for i, line in enumerate(value.splitlines()):
        if i:
            p.addnext(xml.Element(p.tag))
            p = p.getnext()
        for index, part in enumerate(TOKEN.split(line)):
            if index % 2:
                ref.simple(p, "MERGEFIELD " + part, "«" + part + "»")
            elif part:
                word_text(child(p, "r"), part)


def field_name(node):
    match = FIELD.fullmatch(node.command)
    if not match or node.first != node.last:
        raise ValueError(UNSUPPORTED)
    return match[1] or match[2]


def parts(doc, p, markers):
    closed = None
    for element in p.iterchildren("*"):
        if closed is not None:
            if element == closed:
                closed = None
            continue
        if element in markers:
            field = markers[element]
            yield True, field_name(field)
            if not field.simple:
                closed = field.closed.getparent()
            continue
        if local(element) in {"pPr", "proofErr", "bookmarkStart", "bookmarkEnd"}:
            continue
        if local(element) != "r" or any(local(c) not in {"rPr", "t"} for c in element.iterchildren("*")):
            raise ValueError(UNSUPPORTED)
        yield False, doc.text(element)
    if closed is not None:
        raise ValueError(UNSUPPORTED)


def pattern(doc, target):
    area = paragraph_range("1:" if target == "*" else target, len(doc.lines))
    markers = {(f.start if f.simple else f.start.getparent()): f for f in ref.fields(doc) if f.first in area}
    names: list[str] = []
    template = []
    if len(area) > 36 or doc.pkg.unknown or doc.pkg.locked:
        raise ValueError("ひな形の本文を36段落以内に絞ってください。")
    for i in area:
        p = doc.paragraph(i)
        if p.getparent() != doc.body or set(doc.blocks.get(i, ())) - {
            "field",
            "fldSimple",
            "fldChar",
            "bookmarkStart",
        }:
            raise ValueError(UNSUPPORTED)
        line = list(parts(doc, p, markers))
        for field, name in line:
            if field and name not in names:
                names.append(name)
        template.append(line)
    if not 1 <= len(names) <= 30:
        raise ValueError("ひな形の差し込み項目を1〜30種類にしてください。")
    return names, template


def expand(lines, values):
    result = []
    for line in lines:
        text = "".join(values[name] if field else name for field, name in line)
        if len(text) > 500:
            raise ValueError("1行が長すぎます。ひな形を分けてください。")
        result.append(text)
    if not any(s.strip() for s in result):
        raise ValueError("差し込み結果が空の明細があります。")
    return result


def dimensions(layout):
    width, height, x, y, size, leading = DIMENSIONS[layout]
    return width * pdf.MM, height * pdf.MM, x * pdf.MM, y * pdf.MM, size, leading


def plan(layout, lines):
    width, height, x, y, size, leading = dimensions(layout)
    page = pdf.page(width, height)
    if len(lines) > floor((height - 2 * y) / leading):
        raise ValueError("指定の用紙に収まるように行数を減らしてください。")
    for i, line in enumerate(lines):
        if pdf.width_of(line, size) * 1.08 > width - 2 * x:
            raise ValueError("用紙幅を超える行があります。ひな形で改行するか、配置を変えてください。")
        pdf.line(page, x, y + i * leading + size, size, line)
    return page


def word(layout, records):
    width, height, x, y, size, leading = dimensions(layout)
    doc = Document(Package(document([(0, text) for record in records for text in record]), "docx"))
    doc.pkg.edit(doc.pkg.main)
    first = 0
    for record in records:
        for i, _ in enumerate(record):
            p = doc.paragraph(first + i + 1)
            props = w.properties(p, "pPr")
            if i == 0 and first:
                w.set_prop(props, "pageBreakBefore", w.PPR)
            for tag in ("widowControl", "autoSpaceDE", "autoSpaceDN", "snapToGrid"):
                w.set_prop(props, tag, w.PPR, val=0)
            w.set_prop(props, "spacing", w.PPR, before=0, after=0, line=20 * leading, lineRule="exact")
            for r in p.findall("{*}r"):
                fmt = w.properties(r, "rPr")
                w.set_prop(fmt, "rFonts", ascii="Yu Gothic", eastAsia="游ゴシック", hAnsi="Yu Gothic")
                w.set_prop(fmt, "sz", val=size * 2)
        first += len(record)
    section = doc.sections[0]
    w.put(
        section.find("{*}pgSz"),
        w=round(width * 20),
        h=round(height * 20),
        orient="landscape" if width > height else "portrait",
    )
    w.put(
        section.find("{*}pgMar"),
        top=round(y * 20),
        bottom=round(y * 20),
        left=round(x * 20),
        right=round(x * 20),
        header=0,
        footer=0,
    )
    raw = doc.pkg.save()
    saved = Document(Package(raw, "docx"))
    if saved.page_count != len(records) or saved.fields or saved.pkg.locked or saved.pkg.unknown:
        raise ValueError("差し込んだ文書のページ境界を確認できません。")
    return raw


@dataclass
class Batch:
    layout: str
    records: list[list[str]]
    preview: dict
    fmt: str = "docx"
    bundle: str = "batch"

    def export(self, confirmed):
        fmt = self.fmt
        if confirmed != self.preview["fingerprint"]:
            raise ValueError("版、宛先、件数と差し込み結果を再確認してください。")

        def result(start, end):
            if fmt == "pdf":
                return pdf.render(self.preview["pages"][start:end])
            return word(self.layout, self.records[start:end])

        if self.bundle == "batch":
            return fmt, result(0, len(self.records))
        files = {}
        volume = 0
        for i in range(len(self.records)):
            data = result(i, i + 1)
            volume += len(data)
            if volume > LIMITS["expanded"]:
                raise ValueError("出力容量を超えました。件数を絞ってください。")
            files[f"{i + 1:03d}." + fmt] = data
        return "zip", archive(files)


def prepare(doc, target, rows, source, value, opts, *, columns=False):
    headers, data = recipients.table(rows)
    names, template = pattern(doc, target)
    if columns:
        return Batch(
            "",
            [],
            dict(
                headers=headers,
                fields=names,
                rows=len(data),
                source="列名　" + "、".join(headers) + "\n差し込み項目　" + "、".join(names),
            ),
        )
    rules = recipients.mapping(value, names, headers)
    numbers, duplicates = recipients.selection(data, opts)
    records = []
    plans = []
    blanks = []
    layout = choice(opts.get("layout", "letter"), LAYOUTS)
    fmt = choice(opts.get("output", "docx"), OUTPUTS)
    bundle = choice(opts.get("bundle", "batch"), BUNDLES)
    visible = []
    for i in numbers:
        item = recipients.values(data[i], rules)
        lines = expand(template, item)
        plans.append(plan(layout, lines))
        records.append(lines)
        missing = [k for k, (col, _, _) in rules.items() if not data[i][col].strip()]
        if missing:
            blanks.append(str(i) + "（" + "、".join(missing) + "）")
        visible.append("明細" + str(i) + "\n" + "\n".join(lines))
        guard(doc.pkg.start)
    notices = [
        f"明細 {len(data)}件中 {len(records)}件　{LAYOUTS[layout]}　{OUTPUTS[fmt]}・{BUNDLES[bundle]}",
        "重複 " + str(len(duplicates)) + "件　" + ("、".join(map(str, duplicates)) or "なし"),
        "空欄のある行 " + str(len(blanks)) + "件　" + ("、".join(blanks) or "なし"),
        "1件ずつ改ページします。選んだ本文と差し込み値だけを使用し、元の書式・欄・他の部品・接続情報は出力しません。",
        *visible,
    ]
    preview = pdf.describe(plans, notices)
    key = [
        digest(doc.pkg.raw),
        target,
        source,
        value,
        {k: v for k, v in opts.items() if k != "confirm"},
        numbers,
        preview["fingerprint"],
    ]
    preview.update(
        fingerprint=digest(json.dumps(key, sort_keys=True).encode()),
        records=numbers,
        duplicates=duplicates,
        blanks=blanks,
        merge=True,
    )
    return Batch(layout, records, preview, fmt, bundle)
