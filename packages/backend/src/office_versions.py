"""原本、編集用、承認した配布用を別々の不変なオブジェクトに固定する。"""

import base64
import json
import os
import re
from contextlib import contextmanager

from packages.backend.src import spreadsheet
from packages.backend.src.errors import Problem, require
from packages.model.src import office_workspace as workspace
from packages.model.src.office_package import LIMITS, MARKDOWN, digest

STALE = "Office下書きが変わりました。最新の内容と未送信の内容を比較してください。"
MISSING = "Officeの原本または版を復元できません。直前の正常な版を保持します。"


def require_writable():
    require(
        os.getenv("FUMITSUGI_OFFICE_MODE", "edit") == "edit",
        503,
        "Officeは読取専用です。入力を残したまま、保存の再開後に再試行してください。",
    )


@contextmanager
def checked():
    try:
        yield
    except ValueError as exc:
        message = str(exc)[:250]
        if not re.search("[ぁ-んァ-ヶ一-龠]", message):
            message = "形式、位置または入力値を確認してください。"
        raise Problem(422, message) from exc
    except (LookupError, TypeError, ArithmeticError, AttributeError, RecursionError, StopIteration) as exc:
        raise Problem(422, "部品の構造、操作の項目または位置を確認してください。") from exc


def fingerprint(data):
    return digest(json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode())


def encoded(raw):
    return base64.b64encode(raw).decode("ascii")


def object_key(key, identifier):
    return "office-" + fingerprint([key, identifier])


def storage_errors(wiki):
    if getattr(wiki.objects, "bucket", None):
        from botocore.exceptions import BotoCoreError, ClientError

        return (ClientError, BotoCoreError, OSError)
    return (OSError,)


def read_bytes(wiki, key, identifier):
    try:
        payload = wiki.objects.read(object_key(key, identifier))
        raw = base64.b64decode(payload["data"], validate=True)
        require(
            payload["document"] == key and digest(raw) == identifier and len(raw) <= LIMITS["bytes"], 409, MISSING
        )
        return raw
    except (*storage_errors(wiki), ValueError, TypeError, KeyError) as exc:
        raise Problem(409, MISSING) from exc


def store(wiki, key, raw):
    require(0 < len(raw) <= LIMITS["bytes"], 422, "保存容量が上限を超えています。範囲を分けてください。")
    identifier = digest(raw)
    try:
        wiki.objects.save(object_key(key, identifier), {"document": key, "data": encoded(raw)})
    except storage_errors(wiki) as exc:
        response = getattr(exc, "response", None) or {}
        code = response.get("Error", {}).get("Code")
        if not isinstance(exc, FileExistsError) and code not in {"PreconditionFailed", "412"}:
            raise Problem(503, "保存を確認できませんでした。入力を残したまま再試行してください。") from exc
        require(read_bytes(wiki, key, identifier) == raw, 409, MISSING)
    return identifier


def draft(wiki, key):
    return wiki.db.get("office-draft", key) or {"id": key, "generation": 0, "history": [], "undo": [], "redo": []}


def current(wiki, key, version):
    require(version.get("current"), 404, "Office下書きがありません。")
    raw = read_bytes(wiki, key, version["current"])
    return workspace.opened(raw, version["format"])


def preview(wiki, key, row, sheet, area):
    model = current(wiki, key, row)
    raw, public = workspace.project(model, sheet, area)
    manifest = {
        "document": key,
        "generation": row["generation"],
        "current": row["current"],
        "original": row["original"],
        "source_format": row["source_format"],
        "owner": row["owner"],
        "format": row["format"],
        "distribution": digest(raw),
        "area": area,
        "sheet": sheet,
        "count": len(public["sections"]),
        "content": fingerprint(public["sections"]),
    }
    binding = {
        "sheet": sheet,
        "area": area,
        "generation": row["generation"],
        "receipt": fingerprint(manifest),
    }
    return raw, manifest, public | {"binding": binding}


def bind(wiki, doc, previous, body, revision, binding):
    if not binding:
        require(
            not previous.get("office_stamp"), 409, "この文書にはOffice版があります。公開範囲を確認してください。"
        )
        return
    require_writable()
    key = doc["id"]
    row = draft(wiki, key)
    require(binding["consent"], 422, "変換して配布する内容を確認してください。")
    require(row["generation"] == binding["generation"], 409, STALE)
    with checked():
        raw, manifest, public = preview(wiki, key, row, binding.get("sheet"), binding["area"])
        require(fingerprint(manifest) == binding["receipt"], 409, "公開範囲の変換結果を再確認してください。")
        sections = body["sections"] + public["sections"]
        require(
            len(sections) <= MARKDOWN["sections"]
            and sum(len(row["text"].encode()) for row in sections) <= LIMITS["output"],
            422,
            "公開範囲と本文を合わせて50節・50 KB以内にしてください。",
        )
        spreadsheet.validate_sections(sections, body.get("spreadsheet"))
    wiki.db.put("office-draft", row)
    store(wiki, key, raw)
    body.update(sections=sections, office=manifest)
    revision["office_stamp"] = fingerprint([revision["id"], manifest])


def verify(body, revision):
    require(isinstance(body, dict), 409, MISSING)
    manifest = body.get("office")
    if manifest is None and "office_stamp" not in revision:
        return None
    require(
        isinstance(manifest, dict)
        and revision.get("office_stamp") == fingerprint([revision["id"], manifest])
        and manifest.get("document") == revision["document"]
        and isinstance(body.get("sections"), list)
        and type(manifest.get("count")) is int
        and 0 < manifest["count"] <= len(body["sections"])
        and manifest.get("content") == fingerprint(body["sections"][-manifest["count"] :]),
        409,
        MISSING,
    )
    return manifest


def describe(body, revision):
    if item := verify(body, revision):
        return {"office": {"format": item["format"], "count": item["count"]}}
    return {}


def confirm(wiki, body, revision):
    if manifest := verify(body, revision):
        require_writable()
        for name in {"original", "current", "distribution"}:
            read_bytes(wiki, revision["document"], manifest[name])


def released(wiki, doc, revision):
    require(
        revision
        and any(
            entry["kind"] == "公開" and entry["revision"] == revision
            for entry in wiki.db.document_audit(doc["id"])
        ),
        404,
        "公開した版を選んでください。",
    )
    rev = wiki.row("rev", revision)
    require(rev["document"] == doc["id"], 404, "該当する版がありません。")
    result = verify(spreadsheet.load_body(wiki.objects, revision), rev)
    if not result:
        raise Problem(404, "Office版がありません。")
    return result


def downloadable(wiki, doc, version, action):
    if action == "original":
        require(wiki.manages_document(doc), 403, "原本の取得には文書の管理権限が必要です。")
    else:
        require(
            wiki.editor(doc) and (wiki.manages_document(doc) or version.get("owner") == wiki.me),
            403,
            "全シート・全段落を含む編集用ファイルは文書の管理者または取込者が取得できます。公開範囲だけの配布用を選んでください。",
        )


def file_result(raw, fmt, action):
    names = {"original": "原本", "editable": "編集用", "distribution": "配布用"}
    return {"file": {"name": names[action] + "." + fmt, "data": encoded(raw), "fingerprint": digest(raw)}}


def distribution(wiki, key, revision, *, pdf=False):
    doc, rev = wiki.readable_revision(key, False)
    require(rev["id"] == revision, 404, "現在の公開版を選んでください。")
    manifest = verify(spreadsheet.load_body(wiki.objects, revision), rev)
    if not manifest:
        raise Problem(404, "配布用ファイルがありません。")
    raw = read_bytes(wiki, key, manifest["distribution"])
    with checked():
        model = workspace.opened(raw, manifest["format"])
        if pdf:
            from packages.model.src import office_pdf

            preview = workspace.print_preview(model, None, "-")
            raw = office_pdf.render(preview["pages"])
    if wiki.refresh:
        wiki.refresh()
    doc, latest = wiki.readable_revision(key, False)
    require(
        latest["id"] == revision and latest.get("office_stamp") == rev["office_stamp"],
        404,
        "公開版が変更されました。",
    )
    wiki.event("Office配布用取得", doc, revision)
    return file_result(raw, "pdf" if pdf else manifest["format"], "distribution")


def available(body, revision):
    try:
        verify(body, revision)
        return True
    except Problem:
        return False
