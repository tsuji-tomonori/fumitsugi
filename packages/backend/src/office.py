"""共同編集の対象を世代と位置で照合し、提出済みの版と独立に保存する。"""

import base64
import time
from collections.abc import Mapping
from dataclasses import asdict, field
from typing import TYPE_CHECKING, Annotated, Literal

from pydantic import ConfigDict, Field, StrictBool, StringConstraints, create_model
from pydantic.dataclasses import dataclass

from packages.backend.src import office_letters, schemas
from packages.backend.src import office_versions as versions
from packages.backend.src.errors import now, require
from packages.backend.src.organization_changes import administrators
from packages.backend.src.responses.common import Output
from packages.backend.src.schemas import DocumentKey, JsonInteger, Text
from packages.model.src import office_pdf, office_template
from packages.model.src import office_workspace as workspace
from packages.model.src.office_catalog import catalog
from packages.model.src.office_create import address, base_version, blank, coords
from packages.model.src.office_package import LIMITS, budgets, digest

Checksum = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{64}$")]
WRITES = {"import", "create", "edit", "undo", "redo", "restore"}
SNAPSHOT = ("format", "source_format", "original", "current", "owner")
HISTORY = 50
EMBEDDED = {"wordChart", "wordSeries", "chartData", "saveTemplate", "mailMerge"}


@dataclass(config=ConfigDict(extra="forbid"), kw_only=True)
class OfficeSource:
    name: schemas.AttachmentName
    data: Annotated[
        str, Field(max_length=4 * ((LIMITS["bytes"] + 2) // 3), json_schema_extra={"contentEncoding": "base64"})
    ]
    fingerprint: Checksum | None = None


@dataclass(config=ConfigDict(extra="forbid"), kw_only=True)
class OfficeChange:
    kind: Text
    target: Text
    value: Annotated[str, StringConstraints(max_length=32767)] = ""
    options: Annotated[dict[Text, Annotated[str, StringConstraints(max_length=8192)]], Field(max_length=24)] = (
        field(default_factory=dict)
    )


@dataclass(config=ConfigDict(extra="forbid"), kw_only=True)
class OfficeCommand:
    action: Literal[
        "open",
        "sync",
        "inspect",
        "import",
        "create",
        "edit",
        "undo",
        "redo",
        "preview",
        "analyze",
        "original",
        "editable",
        "distribution",
        "restore",
    ]
    generation: JsonInteger = 0
    revision: DocumentKey | None = None
    retry_id: DocumentKey | None = None
    source: OfficeSource | None = None
    change: OfficeChange | None = None
    sheet: Text | None = None
    area: Text | None = None
    format: Literal["xlsx", "docx"] | None = None
    mode: Literal["before", "after", "all"] = "after"
    consent: StrictBool = False


@dataclass(config=ConfigDict(extra="forbid"), kw_only=True)
class OfficeBinding:
    generation: JsonInteger
    sheet: Text | None = None
    area: Text
    receipt: Checksum
    consent: StrictBool


if TYPE_CHECKING:
    Revision = schemas.Revision
else:
    Revision = create_model("Revision", __base__=schemas.Revision, office=(OfficeBinding | None, None))

OfficeResult = create_model("OfficeResult", __base__=Output, action=(str, ...), generation=(int, ...))


def editor(wiki, key):
    doc = wiki.row("doc", key)
    require(wiki.editor(doc))
    return doc


def position(body):
    change = body.change
    if body.action == "edit" and change is not None:
        if change.kind == "cell":
            return (body.sheet or "") + "!" + address(*coords(change.target))
        if change.kind == "paragraph":
            return "P" + str(int(change.target))
    return "*"


def compatible(row, generation, target):
    if generation == row["generation"]:
        return True
    if target == "*" or not 0 < generation < row["generation"]:
        return False
    after = [entry for entry in row["history"] if entry["generation"] > generation]
    return len(after) == row["generation"] - generation and all(
        entry["position"] not in {"*", target} for entry in after
    )


def decoded(source):
    require(source, 422, "ファイルを選んでください。")
    return base64.b64decode(source.data, validate=True)


def source_bytes(source):
    raw = decoded(source)
    report, model = workspace.inspection(raw, source.name)
    return raw, report, model


def imported(body):
    raw, report, model = source_bytes(body.source)
    require(report["original"], 422, report.get("guidance", "取込対象外です。"))
    if model is None:
        raise ValueError("取込元の形式を確認してください。")
    require(body.consent and body.source.fingerprint == digest(raw), 409, "取込前の確認をやり直してください。")
    fmt = report["format"]
    if fmt in {"xltx", "dotx"}:
        model = workspace.opened(*office_template.instantiate(model.pkg))
    return raw, fmt, model


def snapshot(row):
    return {k: row[k] for k in SNAPSHOT}


def step(wiki, row, action):
    own, other = ("undo", "redo") if action == "undo" else ("redo", "undo")
    require(row[own] and row[own][-1]["actor"] == wiki.me, 409, "ほかの編集者の変更は取り消せません。")
    selected = row[own].pop()
    row[other].append({"actor": wiki.me, **snapshot(row)})
    row.update(snapshot(selected))


def apply(wiki, doc, row, body):
    key, action = doc["id"], body.action
    raw = None
    existed = bool(row["generation"])
    if existed and action not in {"undo", "redo"}:
        row["undo"] = [*row["undo"], {"actor": wiki.me, **snapshot(row)}][-HISTORY:]
        row["redo"] = []
    if action in {"import", "create"}:
        require(not existed or body.consent, 422, "現在の下書きを差し替えることを確認してください。")
        if action == "import":
            raw, fmt, model = imported(body)
            baseline = base_version(model.pkg)
            require(
                not baseline or baseline == versions.fingerprint([key, row.get("current")]),
                409,
                "Officeで編集を始めた時点の版と一致しません。現在の下書きと比較してください。",
            )
        else:
            fmt = body.format
            if body.change and body.change.kind == "application":
                require(fmt == "docx", 422, "申請書にはWord文書を指定してください。")
                raw = workspace.office_template.basic()
            else:
                raw = blank(fmt)
            model = workspace.opened(raw, fmt)
        row.update(format=model.pkg.format, source_format=fmt, original=digest(raw), owner=wiki.me)
    elif action == "edit":
        require(body.change, 422, "編集操作を選んでください。")
        change = asdict(body.change)
        if body.change.kind == "compare":
            change["incoming"] = source_bytes(body.source)[2]
        elif body.source is not None:
            require(
                body.change.kind in {"shape", "picture", "controlImage"}
                and (body.change.kind != "shape" or body.change.options.get("shape") == "picture"),
                422,
                "画像の編集操作を選んでください。",
            )
            change["value"] = body.source.data
        current = versions.current(wiki, key, row)
        if isinstance(current, workspace.Document):
            current.review.author = "文継（" + wiki.me[:72] + "）"
        model = workspace.changed(current, body.sheet, change)
    else:
        if action == "restore":
            require(body.consent, 422, "過去の公開版から別の下書きを作ることを確認してください。")
            row.update(snapshot(versions.released(wiki, doc, body.revision)))
        else:
            step(wiki, row, action)
        model = versions.current(wiki, key, row)
    row["current"] = digest(model.pkg.raw)
    return raw, model


def analyze(model, body):
    change = body.change
    require(change, 422, "確認する操作を指定してください。")
    if change.kind == "printPreview":
        preview = workspace.print_preview(model, body.sheet, change.target)
        if body.consent:
            return office_pdf.download(preview, change.options.get("confirm"))
        return preview
    if model.pkg.xlsx:
        return workspace.book_analysis(model, body.sheet, asdict(change))
    if change.kind == "proofread":
        return workspace.office_proof.check(model, change.target, change.value)
    if change.kind == "saveTemplate":
        raw, result = workspace.office_template.prepare(
            model, "dotx", title=change.value, version=change.options.get("version", "")
        )
        if body.consent:
            require(
                change.options.get("confirm") == result["fingerprint"], 409, "ひな形に残る内容を確認してください。"
            )
            return versions.file_result(raw, "dotx", "editable")
        return result
    if change.kind == "accessibility":
        return workspace.office_proof.accessibility(model)
    if change.kind == "reviewInfo":
        return workspace.office_tracking.query(model, change.target, change.options)
    if change.kind == "mathPicture":
        return workspace.office_equation.convert(model, change.target, change.options, preview=True)
    if change.kind == "compare":
        return workspace.office_comparison.compare(
            model, source_bytes(body.source)[2], change.target, change.options, preview=True
        )
    if change.kind == "formatInfo":
        return workspace.office_typography.inspect(model, change.target, change.options)
    if change.kind == "wordChart":
        return workspace.office_word_chart.preview(model, change.target, change.value, change.options)
    if change.kind == "chartData":
        return workspace.office_word_chart.data(model, change.target)
    if change.kind == "convertTable":
        return workspace.office_table_text.dry_run(model, change.target, change.options, preview=True)
    if change.kind == "updateFields":
        return workspace.office_field_update.reproduce(model, change.target, change.options, preview=True)
    if change.kind == "replace" and not model.pkg.xlsx:
        return model.replace(change.target, change.options["old"], change.value, change.options, preview=True)
    if change.kind == "markdown" and not model.pkg.xlsx:
        output = model.markdown(change.target)
        if body.consent:
            require(
                change.options.get("confirm") == output["fingerprint"],
                409,
                "書き出し範囲と欠落する要素を再確認してください。",
            )
            return versions.file_result(output["source"].encode(), "md", "editable")
        return output
    raise ValueError("確認する操作を選んでください。")


def view(wiki, doc, row, body, model=None):
    if not row["generation"]:
        return {"limits": budgets()}
    if model is None:
        model = versions.current(wiki, doc["id"], row)
    sheet, area = (body.sheet, body.area) if body.action in {"open", "edit"} else (None, None)
    if body.action == "edit" and isinstance(model, workspace.Document) and area:
        from packages.model.src.office_word import paragraph_range

        try:
            paragraph_range(area, len(model.lines))
        except ValueError:
            area = None
    if body.action == "edit" and isinstance(model, workspace.Book) and sheet not in model.sheets:
        sheet = body.change.value if body.change.value in model.sheets else None
    result = workspace.status(model, sheet, area, "markup" if body.mode == "all" else body.mode)
    result["report"]["state"] = "原本と同一" if row["original"] == row["current"] else "原本から派生した版"
    if body.action not in {"edit"}:
        result.update(catalog(model.pkg.xlsx))
    return result | {
        "limits": budgets(),
        "history": row["history"][-10:],
        "original": wiki.manages_document(doc),
        "editable": wiki.manages_document(doc) or wiki.me == row["owner"],
        "undo": bool(row["undo"] and row["undo"][-1]["actor"] == wiki.me),
        "redo": bool(row["redo"] and row["redo"][-1]["actor"] == wiki.me),
    }


def retry(wiki, key, body):
    require(body.retry_id, 422, "再試行を識別するIDを指定してください。")
    key = versions.fingerprint([wiki.me, key, body.retry_id])
    entry = {"id": key, "request": versions.fingerprint(asdict(body))}
    previous = wiki.db.get("office-operation", key)
    require(not previous or previous == entry, 409, "同じ再試行IDで内容を変更できません。")
    return entry, bool(previous)


def recheck(wiki, key, generation):
    if wiki.refresh:
        wiki.refresh()
    doc = editor(wiki, key)
    require(versions.draft(wiki, key)["generation"] == generation, 409, versions.STALE)
    return doc


def save(wiki, doc, row, body):
    key = doc["id"]
    initial = row["generation"]
    entry, done = retry(wiki, key, body)
    if done:
        result = view(wiki, doc, row, body)
        recheck(wiki, key, initial)
        return result | {"repeated": True}
    versions.require_writable()
    target = position(body)
    require(compatible(row, body.generation, target), 409, versions.STALE)
    embedded = body.action == "edit" and body.change and body.change.kind in EMBEDDED
    if embedded:
        versions.downloadable(wiki, doc, row, "editable")
    source, model = apply(wiki, doc, row, body)
    row["generation"] += 1
    update = dict(position=target, actor=wiki.me, generation=row["generation"], time=now())
    row["history"] = [*row["history"], update][-HISTORY:]
    result = view(wiki, doc, row, body, model)
    row["sheets"] = result["view"].get("sheets", [])
    row["paragraphs"] = result["view"].get("count", 0)
    doc = recheck(wiki, key, initial)
    if embedded:
        versions.downloadable(wiki, doc, row, "editable")
    wiki.fence(doc)
    if source and source != model.pkg.raw:
        versions.store(wiki, key, source)
    versions.store(wiki, key, model.pkg.raw)
    wiki.db.put("office-draft", row)
    wiki.db.put("office-operation", entry)
    wiki.event("Office下書き保存", doc, None, generation=row["generation"])
    return result | {"merged": body.generation != initial}


def download(wiki, doc, row, body):
    key, action = doc["id"], body.action
    version = versions.released(wiki, doc, body.revision) if body.revision else row
    versions.downloadable(wiki, doc, version, action)
    require(version.get("current"), 404, "対象のOffice版がありません。")
    fmt = version["source_format"] if action == "original" else version["format"]
    raw = versions.read_bytes(wiki, key, version["original" if action == "original" else "current"])
    model = workspace.opened(raw, fmt)
    if (
        action == "editable"
        and not model.pkg.unknown
        and (
            not model.pkg.protected
            or isinstance(model, workspace.Document)
            and workspace.office_protection.mode(model) == "forms"
        )
    ):
        with workspace.office_protection.allow(
            model,
            {
                "[Content_Types].xml",
                "_rels/.rels",
                "docProps/custom.xml",
                *model.pkg.targets("", "custom-properties"),
            },
        ):
            base_version(model.pkg, versions.fingerprint([key, version["current"]]))
        raw = model.pkg.save()
        workspace.opened(raw, fmt)
    else:
        model.pkg.save()
    doc = recheck(wiki, key, row["generation"])
    versions.downloadable(wiki, doc, version, action)
    if body.revision:
        require(versions.released(wiki, doc, body.revision) == version, 409, versions.STALE)
    wiki.event("Office原本取得" if action == "original" else "Office編集用取得", doc, body.revision)
    return versions.file_result(raw, fmt, action)


def presence(wiki, doc, row, body):
    key = doc["id"]
    disabled = set(administrators(wiki.db).get("disabled", []))
    now_seconds = int(time.time())
    session = wiki.db.get("office-presence", key) or {"id": key, "people": []}
    active = [
        entry
        for entry in session["people"]
        if entry["expires"] > now_seconds
        and entry["actor"] != wiki.me
        and entry["generation"] == row["generation"]
        and entry["actor"] not in disabled
        and wiki.belongs(doc["project"], entry["actor"])
        and wiki.audience_for(doc, entry["actor"])
    ]
    if body.change and row["generation"] and body.generation == row["generation"]:
        target = body.change.target
        if body.change.kind == "cell" and body.sheet in row.get("sheets", ()):
            location = body.sheet + "!" + address(*coords(target))
        elif body.change.kind == "paragraph" and 1 <= int(target) <= row.get("paragraphs", 0):
            location = "段落" + str(int(target))
        else:
            return active
        current = dict(actor=wiki.me, position=location, expires=now_seconds + 36, generation=row["generation"])
        session["people"] = [*active[-49:], current]
        wiki.db.put("office-presence", session)
    return active


def handle(wiki, key, body):
    result: Mapping[str, object]
    recipients = None
    action = body.action
    if action == "distribution":
        printable = body.change is not None and body.change.kind == "printPreview"
        return {
            "action": action,
            "generation": 0,
            **versions.distribution(wiki, key, body.revision, pdf=printable),
        }
    doc = editor(wiki, key)
    row = versions.draft(wiki, key)
    with versions.checked():
        if action in WRITES:
            result = save(wiki, doc, row, body)
        elif action in {"original", "editable"}:
            require(body.revision or body.generation == row["generation"], 409, versions.STALE)
            result = download(wiki, doc, row, body)
        else:
            if action == "inspect":
                raw = decoded(body.source)
                result = {"report": workspace.inspect(raw, body.source.name, body.sheet, body.area)}
            elif action == "sync":
                result = {"history": row["history"][-10:]}
            elif action == "open":
                result = view(wiki, doc, row, body)
            else:
                require(body.generation == row["generation"], 409, versions.STALE)
                if action == "preview":
                    result = {"preview": versions.preview(wiki, key, row, body.sheet, body.area)[2]}
                else:
                    if body.change and (
                        body.change.kind in EMBEDDED | {"printPreview"}
                        or body.change.kind == "markdown"
                        and body.consent
                    ):
                        versions.downloadable(wiki, doc, row, "editable")
                    model = versions.current(wiki, key, row)
                    if body.change and body.change.kind == "mailMerge":
                        output, recipients = office_letters.process(wiki, model, body)
                        result = {"analysis": output}
                    else:
                        result = {"analysis": analyze(model, body)}
            doc = recheck(wiki, key, row["generation"])
            office_letters.recheck(wiki, recipients)
            if (
                action == "analyze"
                and body.change
                and (
                    body.change.kind in EMBEDDED | {"printPreview"}
                    or body.change.kind == "markdown"
                    and body.consent
                )
            ):
                versions.downloadable(wiki, doc, row, "editable")
            if action == "sync":
                result = {**result, "people": presence(wiki, doc, row, body)}
    return {"action": action, "generation": row["generation"], **result}
