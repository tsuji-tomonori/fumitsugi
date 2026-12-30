"""Wordのコンテンツコントロールに型、候補、初期表示と記入条件を残す。"""

import base64
from datetime import date
from io import BytesIO

from lxml import etree as xml
from PIL import Image

from packages.model.src import office_media as media
from packages.model.src import office_protection as protection
from packages.model.src import office_typography as typography
from packages.model.src import office_word as w
from packages.model.src.office_create import child, word_child, word_text
from packages.model.src.office_elements import choice, discard, limited, ordered
from packages.model.src.office_package import WORD, guard, local, q
from packages.model.src.office_review import W14, W15

KINDS = {
    "text": "テキスト",
    "richText": "リッチテキスト",
    "checkbox": "チェックボックス",
    "date": "日付",
    "dropDownList": "ドロップダウン",
    "picture": "画像",
    "repeatingSection": "繰り返し",
}
LOCKS = {
    "sdtLocked": "欄の削除を禁止",
    "unlocked": "制限なし",
    "contentLocked": "記入を禁止",
    "sdtContentLocked": "記入と削除を禁止",
}
FROZEN = {"sdtContentLocked", "contentLocked"}
REQUIRED = "文継・必須"
ITEM = "repeatingSectionItem"
PR_ORDER = ["rPr", "alias", "tag", "id", "lock", "placeholder", "showingPlcHdr", *KINDS]
UNSUPPORTED = "この入力欄はWordで確認してください。"
DEFAULTS = {
    "date": "日付を選択",
    "dropDownList": "選択してください",
    "picture": "画像を選択",
    "repeatingSection": "項目を入力",
}
LIMIT = 200


def kind_of(props):
    ignored = {"rPr", "id", "alias", "tag", "lock", "placeholder", "showingPlcHdr", "color", "appearance"}
    keys = [local(c) for c in props.iterchildren("*") if local(c) not in ignored]
    if not keys:
        return "richText"
    if len(keys) == 1 and keys[0] in {*KINDS, ITEM}:
        return keys[0]
    return "unknown"


def glossary(doc, create=False):
    pkg = doc.pkg
    paths = pkg.targets(pkg.main, "glossaryDocument")
    if paths:
        if len(paths) != 1:
            raise ValueError(UNSUPPORTED)
        root = pkg.edit(paths[0]) if create else pkg.trees[paths[0]]
        return root.find("{*}docParts")
    if create:
        root = xml.Element(q(doc.ns, "glossaryDocument"), nsmap={"w": doc.ns})
        path = pkg.main.rpartition("/")[0] + "/glossary/document.xml"
        pkg.attach(pkg.main, path, root, WORD + "document.glossary+xml", "glossaryDocument")
        return child(root, "docParts")
    return None


def new_prompt(doc, props, prompt, identifier):
    parts = glossary(doc, True)
    name = "FumitsugiPrompt" + identifier
    if parts is None or any(doc.val(p, "{*}docPartPr/{*}name") == name for p in parts):
        raise ValueError("初期表示の識別子を確認してください。")
    ref = child(props, "placeholder")
    word_child(ref, "docPart", val=name)
    item = child(parts, "docPart")
    meta = child(item, "docPartPr")
    word_child(meta, "name", val=name)
    family = child(meta, "category")
    word_child(family, "name", val="全般")
    word_child(family, "gallery", val="placeholder")
    word_child(child(meta, "types"), "type", val="bbPlcHdr")
    word_child(child(meta, "behaviors"), "behavior", val="content")
    word_text(child(child(child(item, "docPartBody"), "p"), "r"), prompt)


def prompts(doc):
    parts = glossary(doc)
    return (
        {
            doc.val(p, "{*}docPartPr/{*}name"): "".join(n.text or "" for n in p.iter(q(doc.ns, "t")))[:255]
            for p in parts
        }
        if parts is not None
        else {}
    )


def empty_image():
    data = BytesIO()
    with Image.new("RGB", (100, 75), "#E0E8EE") as img:
        img.save(data, "PNG")
    return base64.b64encode(data.getvalue()).decode()


def available_id(doc):
    used = {doc.val(n, "{*}sdtPr/{*}id") for n in doc.body.iter(q(doc.ns, "sdt"))}
    return next(str(i) for i in range(1, len(used) + 2) if str(i) not in used)


def fields(doc):
    result = {}
    for node in doc.body.iter(q(doc.ns, "sdt")):
        if any(local(n) in {"sdt", "txbxContent", "Fallback", "del", "moveFrom"} for n in node.iterancestors()):
            continue
        props = node.find("{*}sdtPr")
        if props is None:
            continue
        ident = doc.val(props, "{*}id")
        if not ident or ident in result:
            raise ValueError("入力欄の識別子が重複または不足しています。")
        result[ident] = node
        if len(result) > LIMIT:
            raise ValueError("入力欄は200件までです。")
    return result


def control(doc, identifier):
    if identifier not in (items := fields(doc)):
        raise ValueError("記入する入力欄の識別子を確認してください。")
    return items[identifier]


def options(props):
    return [
        (w.attr(n, "displayText") or w.attr(n, "value", "")) for n in props.findall("{*}dropDownList/{*}listItem")
    ]


def checked(props):
    return w.on(props.find("{*}checkbox/{*}checked"))


def kind_value(doc, kind, props, content):
    if kind == "checkbox":
        return "1" if checked(props) else "0"
    if kind == "picture":
        return "画像あり" if content.find(".//{*}blip") is not None else ""
    if kind == "repeatingSection":
        return "\n".join(doc.text(n) for n in content.iter(q(doc.ns, "p")))
    if kind == "date":
        return w.attr(props.find("{*}date"), "fullDate", "")[:10]
    if content.find("{*}p") is not None:
        return "\n".join(doc.text(n) for n in content.findall("{*}p"))
    return doc.text(content)


def date_value(value):
    try:
        result = date.fromisoformat(value)
    except ValueError as error:
        raise ValueError("実在する日付を年-月-日で記入してください。") from error
    if result.year < 1601 or result.isoformat() != value:
        raise ValueError("1601年以降の日付を年-月-日で記入してください。")
    return value


def validate(kind, value, required, items):
    if not value.strip() or kind == "checkbox" and value == "0":
        if required:
            return "必須項目を記入してください。"
        return ""
    if kind == "dropDownList" and value not in items:
        return "候補の一覧から選択してください。"
    if kind == "date":
        try:
            date_value(value)
        except ValueError as exc:
            return str(exc)
    return ""


def rows(doc):
    key = protection.mode(doc)
    data = []
    defaults = prompts(doc)
    for ident, node in fields(doc).items():
        guard(doc.pkg.start)
        props = node.find("{*}sdtPr")
        content = node.find("{*}sdtContent")
        kind = kind_of(props)
        lock = doc.val(props, "{*}lock") or "unlocked"
        required = doc.val(props, "{*}tag") == REQUIRED
        waiting = w.on(props.find("{*}showingPlcHdr"))
        value = "" if waiting or content is None else kind_value(doc, kind, props, content)
        items = options(props)
        issue = validate(kind, value, required, items)
        editable = kind in KINDS and lock in LOCKS and lock not in FROZEN and key in {"", "forms"}
        prompt = defaults.get(doc.val(props, "{*}placeholder/{*}docPart")) or DEFAULTS.get(
            kind, "記入してください"
        )
        data.append(
            dict(
                target=ident,
                label=doc.val(props, "{*}alias") or "入力欄" + ident,
                kind=kind,
                type=KINDS.get(kind, "未検証の入力欄"),
                editable=editable,
                prompt=prompt,
                required=required,
                lock=LOCKS.get(lock, "未検証の制限"),
                value=value[:8192],
                choices=items,
                error=issue,
            )
        )
    return data


def describe(doc):
    key = protection.mode(doc)
    return dict(
        controls=rows(doc),
        restriction=protection.LABELS[key],
        exceptions=protection.exceptions(doc) if key == "readOnly" else [],
    )


def check(doc):
    for item in rows(doc):
        if item["error"]:
            raise ValueError(item["label"] + "　" + item["error"])


def structure(node, kind):
    content = node.find("{*}sdtContent")
    if content is None:
        raise ValueError(UNSUPPORTED)
    if kind == "picture":
        if len(content.findall(".//{*}blip")) != 1 or len(content.findall(".//{*}inline")) != 1:
            raise ValueError(UNSUPPORTED)
        return content
    if kind == "repeatingSection":
        if not len(content) or any(
            local(n) != "sdt"
            or n.find("{*}sdtPr/{*}repeatingSectionItem") is None
            or w.attr(n.find("{*}sdtPr/{*}lock")) in FROZEN
            for n in content
        ):
            raise ValueError(UNSUPPORTED)
        for item in content:
            structure(item, ITEM)
        return content
    if any(
        local(n) not in {"r", "p", "pPr", "rPr", "t", "tab", "br", "cr", "proofErr"}
        and not any(local(a) in {"rPr", "pPr"} for a in n.iterancestors())
        for n in content.iterdescendants("*")
    ):
        raise ValueError("書式以外の構造を含む入力欄です。Wordで記入してください。")
    if content.find(".//{*}sectPr") is not None:
        raise ValueError(UNSUPPORTED)
    return content


def repeat(doc, content, values):
    if not 1 <= len(values) <= 50 or any(len(v) > 500 or not v.strip() for v in values):
        raise ValueError("空行を除いて500文字までの繰り返し項目を1〜50行で記入してください。")
    for index, text in enumerate(values):
        if index < len(content):
            item = content[index].find("{*}sdtContent")
            item.clear()
        else:
            sdt = child(content, "sdt")
            properties = child(sdt, "sdtPr")
            word_child(properties, "id", val=available_id(doc))
            word_child(properties, "lock", val="sdtLocked")
            xml.SubElement(properties, q(W15, ITEM), nsmap={"w15": W15})
            item = child(sdt, "sdtContent")
        word_text(child(child(item, "p"), "r"), text)
    for extra in list(content)[len(values) :]:
        content.remove(extra)


def flag(props, value):
    box = props.find("{*}checkbox")
    selected = choice(value or "0", {"0", "1"}) == "1"
    node = ordered(box, "checked", ["checked", "checkedState", "uncheckedState"], ns=W14)
    w.put(node, val=int(selected))
    key = "checkedState" if selected else "uncheckedState"
    code = w.attr(box.find("{*}" + key), "val", "2612" if selected else "2610")
    return chr(int(code, 16))


def set_date(props, value):
    node = props.find("{*}date")
    w.put(node, fullDate=date_value(value) + "T00:00:00Z" if value else None)
    if not value:
        return ""
    pattern = w.attr(node.find("{*}dateFormat"), "val", "yyyy-MM-dd")
    year, month, day = value.split("-")
    if pattern not in {"yyyy-MM-dd", "yyyy/MM/dd", "yyyy年M月d日", "yyyy年MM月dd日"}:
        raise ValueError("この日付の表示形式はWordで設定してください。")
    return (
        pattern.replace("yyyy", year)
        .replace("MM", month)
        .replace("dd", day)
        .replace("M", str(int(month)))
        .replace("d", str(int(day)))
    )


def set_image(doc, content, encoded, label):
    frame = content.find(".//{*}inline")
    index = media.figures(doc).index(frame) + 1
    media.picture(
        doc, index, encoded or empty_image(), {"action": "replace", "alt": label, "name": "記入画像" + str(index)}
    )
    media.graphic(frame).find("{*}pic/{*}nvPicPr/{*}cNvPr").set("name", "記入画像" + str(index))


def change(doc, identifier, value, opts, *, image=False, reset=False):
    node = control(doc, identifier)
    props = node.find("{*}sdtPr")
    kind = kind_of(props)
    if kind not in KINDS or (kind == "picture") != image:
        raise ValueError("欄の種類に対応する記入操作を選択してください。")
    lock = doc.val(props, "{*}lock") or "unlocked"
    if lock in FROZEN or lock not in LOCKS:
        raise ValueError("入力がロックされた欄です。")
    content = structure(node, kind)
    doc.pkg.edit(doc.pkg.main)
    default = prompts(doc).get(doc.val(props, "{*}placeholder/{*}docPart")) or DEFAULTS.get(
        kind, "記入してください"
    )
    blank = not value and kind != "checkbox"
    if blank:
        ordered(props, "showingPlcHdr", PR_ORDER)
    else:
        discard(props, "showingPlcHdr")
    if kind == "picture":
        if not value and not reset:
            raise ValueError("記入用の画像を選択してください。")
        set_image(doc, content, value, doc.val(props, "{*}alias") or "記入画像")
        return
    if kind == "repeatingSection":
        repeat(doc, content, value.splitlines() if value else [default])
        return
    if len(value) > 4000 or kind != "richText" and any(ch in value for ch in "\n\r\t"):
        raise ValueError("入力欄には4,000文字まで記入できます。改行とタブはリッチテキストで使えます。")
    if kind == "checkbox":
        value = flag(props, value)
    if kind == "date":
        value = set_date(props, value)
    if kind == "dropDownList":
        discard_value = props.find("{*}dropDownList")
        w.put(discard_value, lastValue=None)
        if value and value not in options(props):
            raise ValueError("候補の一覧から選択してください。")
    content.clear()
    parent = content if local(node.getparent()) == "p" else child(content, "p")
    run = child(parent, "r")
    if kind == "richText" and value:
        typography.fonts(child(run, "rPr"), opts)
    word_text(run, value or default)


def add(doc, target, label, opts):
    kind = choice(opts["type"], KINDS)
    lock = choice(opts.get("lock", "sdtLocked"), LOCKS)
    if opts.get("required") == "1" and lock in FROZEN:
        raise ValueError("記入必須の欄は入力可能にしてください。")
    p = doc.paragraph(target)
    if p.getparent() != doc.body or set(doc.blocks.get(int(target), ())) - {"sdt"}:
        raise ValueError("見出しまたは通常の本文段落を選択してください。")
    doc.pkg.edit(doc.pkg.main)
    ident = available_id(doc)
    node = child(p, "sdt")
    if kind == "repeatingSection":
        p.addnext(node)
    props = child(node, "sdtPr")
    word_child(props, "alias", val=limited(label, 64))
    if opts.get("required") == "1":
        word_child(props, "tag", val=REQUIRED)
    word_child(props, "id", val=ident)
    if lock != "unlocked":
        word_child(props, "lock", val=lock)
    content = child(node, "sdtContent")
    prompt = limited(opts.get("prompt", DEFAULTS.get(kind, "記入してください")), 100)
    if kind not in {"checkbox", "picture", "repeatingSection"}:
        new_prompt(doc, props, prompt, ident)
    if kind not in {"checkbox", "repeatingSection"}:
        child(props, "showingPlcHdr")
    if kind == "checkbox":
        check = xml.SubElement(props, q(W14, "checkbox"), nsmap={"w14": W14})
        for state, code in [("checked", "2612"), ("unchecked", "2610")]:
            word_child(check, state + "State", val=code, font="ＭＳ ゴシック")
        word_text(child(content, "r"), flag(props, "0"))
    elif kind == "repeatingSection":
        xml.SubElement(props, q(W15, kind), nsmap={"w15": W15})
        repeat(doc, content, [prompt])
        ordered(props, "showingPlcHdr", PR_ORDER)
    elif kind == "picture":
        child(props, "picture")
        frame = media.add_picture(doc, target, empty_image(), dict(width="28", alt=label))
        content.append(frame.getparent().getparent())
    else:
        field = child(props, kind)
        if kind == "date":
            for tag, v in [
                ("dateFormat", "yyyy-MM-dd"),
                ("lid", "ja-JP"),
                ("storeMappedDataAs", "dateTime"),
                ("calendar", "gregorian"),
            ]:
                word_child(field, tag, val=v)
        if kind == "dropDownList":
            items = [v.strip() for v in opts.get("list", "").splitlines()]
            if not 1 <= len(items) <= 50 or len(set(items)) != len(items):
                raise ValueError("選択肢は重複しない1〜50件を改行区切りで入力してください。")
            for text in items:
                word_child(field, "listItem", displayText=limited(text, 100), value=text)
        word_text(child(content, "r"), prompt)
