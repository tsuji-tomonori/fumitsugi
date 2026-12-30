"""記入値と校閲の情報を持ち越さず、同じ定型部分から独立した申請書を作る。"""

from copy import deepcopy

from packages.model.src import office_form as form
from packages.model.src import office_protection as protection
from packages.model.src import office_sections, office_word
from packages.model.src.office_changes import CHANGES
from packages.model.src.office_create import custom_property, document
from packages.model.src.office_document import Document
from packages.model.src.office_elements import limited
from packages.model.src.office_package import FORMATS, Package, archive, digest, guard, local, q, serialize
from packages.model.src.office_review import PARTS

TITLE = "FumitsugiTemplateTitle"
VERSION = "FumitsugiTemplateVersion"
STATIC = {"title", "subject", "category", "version", "revision", "language"}
NOTES = set(PARTS) | {"people", "person", "persons"}
ANNOTATIONS = {"commentReference", "commentRangeStart", "commentRangeEnd", "annotationRef"}
REFUSE = "ひな形に残せない履歴や個別データがあります。入力欄以外の本文、変更履歴と文書情報を確認してください。"


def properties(pkg):
    return {"title": custom_property(pkg, TITLE) or "", "version": custom_property(pkg, VERSION) or ""}


def basic():
    from packages.model.src.office_create import child, word_child

    doc = Document(
        Package(
            document(
                [
                    (1, "出張申請書"),
                    (0, "旅費規程に基づき、出張の承認を申請します。"),
                    (0, "申請者　"),
                    (0, "申請日　"),
                    (0, "区分　"),
                    (0, "目的　"),
                    (0, "規程を確認しました　"),
                ]
            ),
            "docx",
        )
    )
    doc.pkg.edit(doc.pkg.main)
    word_child(child(doc.paragraph(1), "r"), "br", type="page")
    custom_property(doc.pkg, TITLE, "出張申請書")
    custom_property(doc.pkg, VERSION, "1.0")
    office_sections.header(doc, 1, "総務　出張申請書　第1版", dict(story="header"))
    doc = Document(Package(doc.pkg.save(), "docx"))
    for i, (kind, label) in enumerate(
        [
            ("text", "申請者"),
            ("date", "申請日"),
            ("dropDownList", "区分"),
            ("richText", "目的"),
            ("checkbox", "規程を確認"),
        ],
        3,
    ):
        form.add(doc, i, label, {"required": "1", "type": kind, "list": "国内\n海外"})
    protection.restrict(doc, "-", dict(type="forms"))
    return doc.pkg.save()


def validate(doc, items):
    pkg = doc.pkg
    if pkg.unknown or pkg.locked or protection.mode(doc) == "unsupported" or pkg.dirty:
        raise ValueError("検査済みのひな形と対応する編集制限を確認してください。")
    if protection.mode(doc) not in ("", "forms") and any(has_value(item) for item in items):
        raise ValueError(protection.REFUSED)
    if any("hidden" in tags for tags in doc.blocks.values()):
        raise ValueError(REFUSE)
    if len(items) != len(
        [s for s in doc.root.iter(q(doc.ns, "sdt")) if s.find("{*}sdtPr/{*}repeatingSectionItem") is None]
    ):
        raise ValueError("入れ子または識別子のない入力欄を確認してください。")
    for name, tree in pkg.trees.items():
        guard(pkg.start)
        if (
            name.startswith("customXml/")
            or local(tree) in {"footnotes", "endnotes"}
            and any((n.text or "").strip() for n in tree.iter(q(doc.ns, "t")))
        ):
            raise ValueError(REFUSE)
        if any(
            True
            for _ in tree.iter(
                *[q(doc.ns, k) for k in CHANGES | {"docVars", "delText", "altChunk", "recipientData"}]
            )
        ):
            raise ValueError(REFUSE)
        if tree is not doc.root and tree.find(".//{*}sdt") is not None:
            raise ValueError("本文以外の入力欄はWordで初期化してください。")
        for command in tree.iter("{*}instrText", "{*}fldSimple"):
            instruction = (command.text or office_word.attr(command, "instr", "")).strip().upper()
            if tree is doc.root and instruction.startswith("MERGEFIELD "):
                continue
            if instruction not in {"PAGE", "NUMPAGES", "SECTIONPAGES"}:
                raise ValueError("参照結果を含むフィールドを取り除いてください。")
    for item in items:
        if item["kind"] not in form.KINDS or not item["editable"] and has_value(item):
            raise ValueError("初期化できない入力欄です。Wordで値を消してからひな形を作成してください。")


def has_value(item):
    return bool(item["value"]) and (item["kind"] != "checkbox" or item["value"] != "0")


def clean_metadata(doc):
    from packages.model.src import office_merge

    pkg = doc.pkg
    for kind, parts in (
        ("core-properties", STATIC),
        ("extended-properties", {"Application", "AppVersion"}),
        ("custom-properties", {TITLE, VERSION}),
    ):
        for path in pkg.targets("", kind):
            root = pkg.edit(path)
            for node in list(root):
                key = node.get("name") if kind == "custom-properties" else local(node)
                if key not in parts:
                    root.remove(node)
    for path in pkg.targets("", "thumbnail"):
        pkg.remove_part("", path)
    for kind in sorted(NOTES):
        for path in pkg.targets(pkg.main, kind):
            pkg.remove_part(pkg.main, path)
    root = pkg.edit(pkg.main)
    for field in office_merge.ref.fields(doc):
        if field.kind == "MERGEFIELD":
            name = office_merge.field_name(field)
            field.assign("«" + name + "»")
    for n in list(root.iter(*[q(doc.ns, k) for k in ANNOTATIONS])):
        n.getparent().remove(n)
    for n in root.iter("*"):
        for key in list(n.attrib):
            if key.startswith(q(doc.ns, "rsid")):
                n.attrib.pop(key)


def reset(doc, item):
    if not item["editable"]:
        return
    image = item["kind"] == "picture"
    if image:
        control = form.control(doc, item["target"])
        frames = control.findall(".//{*}inline")
        if len(frames) != 1:
            raise ValueError(form.UNSUPPORTED)
        before = form.media.image_part(doc, frames[0])
    form.change(doc, item["target"], "", {}, image=image, reset=True)
    if image and before in doc.pkg.files:
        raise ValueError("他の場所でも使っている記入画像をWordで分離してください。")


def prepare(original, fmt, *, title="", version=""):
    doc = Document(Package(original.pkg.raw, original.pkg.format))
    pkg = doc.pkg
    items = form.rows(doc)
    validate(doc, items)
    history = len(doc.review.comments)
    parts = protection.input_parts(doc) | {
        "_rels/.rels",
        *pkg.targets("", "core-properties"),
        *pkg.targets("", "extended-properties"),
        *pkg.targets("", "custom-properties"),
        "docProps/custom.xml",
    }
    with protection.allow(doc, parts):
        clean_metadata(doc)
        for item in items:
            reset(doc, item)
            guard(pkg.start)
        for field, value in [(TITLE, title), (VERSION, version)]:
            if value:
                custom_property(pkg, field, limited(value, 80))
        for part in pkg.edit("[Content_Types].xml"):
            if part.get("PartName") == "/" + pkg.main:
                part.set("ContentType", FORMATS[fmt])
    raw = pkg.save()
    instance = Document(Package(raw, fmt))
    if instance.pkg.unknown or instance.pkg.locked or instance.review.comments or instance.review.changes:
        raise ValueError(REFUSE)
    fixed = "".join(text + "\n" for text in instance.lines.values() if text.strip())
    reset_names = "、".join(s["target"] + " " + s["label"] for s in items)
    detail = properties(instance.pkg)
    message = (
        f"{detail['title']}　版 {detail['version']}\n"
        f"入力欄 {len(items)}件を初期化します。{reset_names}\nコメント {history}件、作成者、基準版、サムネイルとひな形専用以外のユーザー設定を除きます。"
        "\n定型の本文・表紙・ヘッダー・画像・スタイル・標題・版と編集制限は残ります。入力欄以外の個人情報は事前に削除してください。\n"
        + fixed[:5000]
    )
    return raw, dict(source=message, fingerprint=digest(raw), template=detail)


def inspection(doc, report):
    try:
        _, details = prepare(doc, "docx")
    except ValueError as exc:
        report.update(mode="拒否", original=False, guidance=str(exc))
    else:
        report.update(template=details["source"])


def instantiate(pkg):
    if pkg.format not in {"xltx", "dotx"} or pkg.locked or pkg.unknown or pkg.dirty:
        raise ValueError("検査済みのひな型を指定してください。")
    if not pkg.xlsx:
        return prepare(Document(pkg), "docx")[0], "docx"
    updated = "xlsx"
    manifest = deepcopy(pkg.trees["[Content_Types].xml"])
    for item in manifest:
        if item.get("PartName") == "/" + pkg.main:
            item.set("ContentType", FORMATS[updated])
            return archive(pkg.files | {"[Content_Types].xml": serialize(manifest)}), updated
    raise ValueError("ひな型の種類を確認してください。")
