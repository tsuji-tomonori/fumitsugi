"""宛先は現在の公開版に固定し、完成した全件の返却直前にも閲覧権限を照合する。"""

import base64
import re

from packages.backend.src import native_review, office_versions, spreadsheet
from packages.backend.src.errors import Problem, require
from packages.model.src import office_merge
from packages.model.src import office_recipients as recipients
from packages.model.src import office_workspace as workspace
from packages.model.src.office_elements import choice
from packages.model.src.office_package import digest, guard

STALE = "宛先の公開版またはデータが変わりました。差し込み結果を再確認してください。"


def stamp(key, rev):
    return key, rev["id"], rev.get("spreadsheet_digest"), rev.get("native_derivation"), rev.get("office_stamp")


def published(wiki, opts, kind):
    key = opts.get("document", "")
    require(re.fullmatch("[0-9a-f]{32}", key), 422, "宛先の文書IDを確認してください。")
    _, rev = wiki.readable_revision(key, False)
    version = rev["id"]
    require(not opts.get("version") or version == opts.get("version"), 409, STALE)
    body = spreadsheet.load_body(wiki.objects, version)
    office = office_versions.verify(body, rev)
    native = spreadsheet.read_revision_data(body, key, rev.get("spreadsheet_digest"))
    native_review.verify_derivation(native, body, rev)
    if kind == "native":
        require(native, 422, "現在の公開版に文継の表がありません。")
        table = recipients.native_rows(native, opts)
    else:
        if not office or office["format"] != "xlsx":
            raise Problem(422, "現在の公開版にExcelの配布用ファイルがありません。")
        data = office_versions.read_bytes(wiki, key, office["distribution"])
        table = recipients.excel_rows(workspace.opened(data, "xlsx"), opts)
    proof = stamp(key, rev)
    return table, office_versions.fingerprint([proof, table]), proof


def source(wiki, body):
    opts = body.change.options
    kind = choice(opts.get("type"), recipients.SOURCES)
    if kind in {"native", "published"}:
        require(body.source is None, 422, "公開版と添付ファイルは同時に指定できません。")
        return published(wiki, opts, kind)
    file = body.source
    require(file and file.name.lower().endswith("." + kind), 422, "指定した形式の宛先ファイルを選択してください。")
    data = base64.b64decode(file.data, validate=True)
    if kind == "csv":
        rows = recipients.csv_rows(data, opts.get("encoding", "utf-8-sig"))
    else:
        rows = recipients.excel_rows(workspace.opened(data, "xlsx"), opts)
    return rows, digest(data), None


def process(wiki, model, body):
    require(isinstance(model, workspace.Document), 422, "Wordの差し込みひな形を選択してください。")
    change = body.change
    table, identifier, proof = source(wiki, body)
    columns = change.options.get("columns") == "1"
    batch = office_merge.prepare(
        model, change.target, table, identifier, change.value, change.options, columns=columns
    )
    result = batch.preview
    if body.consent:
        require(not columns and change.options.get("confirm") == result["fingerprint"], 409, STALE)
        fmt, raw = batch.export(change.options.get("confirm"))
        result = {
            "file": {
                "name": "差し込み結果." + fmt,
                "data": office_versions.encoded(raw),
                "fingerprint": digest(raw),
            }
        }
    elif proof:
        result["source"] = f"宛先の公開版　{proof[1]}\n" + result["source"]
    guard(model.pkg.start)
    return result, proof


def recheck(wiki, proof):
    if proof:
        doc, rev = wiki.readable_revision(proof[0], False)
        require(stamp(doc["id"], rev) == proof, 409, STALE)
