"""合成CRUDの項目と参照先。s 文字列、i 整数、b 真偽値、a 配列、o 辞書、n null、? 省略可能。"""

from collections import Counter

TYPES = {str: "s", dict: "o", bool: "b", int: "i", float: "f", bytes: "x", list: "a", type(None): "n"}
TICKET = "author document epoch:i generation:i id rejected_by? status steps:a time votes:a"
MARK = "document id owner time"
FIELDS = {
    "office-draft": "current format generation:i history:a id original owner paragraphs:i redo:a sheets:a source_format undo:a",
    "office-operation": "id request",
    "office-presence": "id people:a",
    "access": TICKET,
    "access-history": TICKET,
    "audit": "actor applicant? decision_key? document id kind reason_recorded?:b revision section?:i status? step? time trace",
    "audit-export": "actor as_of count:i id snapshot time trace",
    "audit-trace": "event id",
    "bulletin": "actor id people:a target time title",
    "decision": "actor author document event id reason reason_recorded:b result revision time",
    "doc": "access_epoch?:i access_steps?:a current_release?:o draft:ns id latest? owner paused?:b project published:ns request_access?:b sequence:i steps:a viewers:a",
    "favorite": MARK,
    "field": "generation:i id label visibility",
    "governance": "disabled?:a generation:i id roles:o",
    "group": "access_steps:a aliases:a auto_values:a exclusions:a generation:i id keywords:a kind leaders:a members:a name parent:ns steps:a verified:a viewers:a",
    "hidden-view": MARK,
    "index": "encoder:n id model_embeddings:a native_projection?:o native_source?:o sections:a",
    "inquiry": "answer? assignee? generation?:i history?:a id reporter status time trace",
    "inquiry-audit": "actor id operation time trace",
    "inquiry-notice": "id recipient time",
    "notice": "document id",
    "org-audit": "actor command:o id impact:o time",
    "outbox": "document id retry_at:i trace",
    "personal-draft": "attachment_slots:a cover_attachment:ns expected:i generation:i id metadata:n reason:n text title",
    "personal-draft-file": "data id name",
    "policy": "access_steps:a auto_values?:a generation:i id steps:a",
    "profile": "disabled?:b display_name generation?:i id name",
    "read-receipt": "id owner",
    "rev": "author comparison_base:ns created document id metadata:a native_derivation?:o number:i office_stamp? rejected_by? spreadsheet_digest? status steps:a title vote_stages?:a votes:a",
    "review": "id project reviewer rule time trace:a verdict",
    "rule": "approved_by:ns author checks:a id project title",
}
REFERENCES = {
    "document": "doc",
    "revision": "rev",
    "parent": "group",
    "project": "group",
    "rule": "rule",
    "latest": "rev",
    "draft": "rev",
    "published": "rev",
    "comparison_base": "rev",
    "event": "audit",
}
KEYS = {*REFERENCES, "id", "access", "source", "original", "inquiry", "edit_project"}


def validate(kind, key, row, records):
    allowed = {}
    fields = FIELDS[kind]
    if kind == "audit" and row.get("kind") in {"Office下書き保存", "Office原本取得", "Office編集用取得"}:
        fields = fields.replace(" revision ", " revision:ns ")
        if row["kind"] == "Office下書き保存":
            fields += " generation:i"
    if kind == "personal-draft-file":
        parent = records["personal-draft", key.rsplit("/", 1)[0]][1]
        if key not in parent["attachment_slots"]:
            fields = "id"
    for definition in fields.split():
        name, _, types = definition.partition(":")
        field = name.removesuffix("?")
        if name == field and field not in row:
            raise ValueError(f"必須項目が欠落しています。{kind}.{field}")
        allowed[field] = types or "s"
    if row["id"] != key or not key or row.keys() - allowed.keys():
        raise ValueError(f"許可されていない項目または対象IDです。{kind}")
    for field, value in row.items():
        if TYPES.get(type(value), "?") not in allowed[field]:
            raise ValueError(f"項目の型・NULLが異なります。{kind}.{field}")
        if field in REFERENCES and value is not None:
            target = (REFERENCES[field], value)
            if target not in records:
                raise ValueError(f"参照先がありません。{kind}.{field}")
            revision = records[target][1]
            if target[0] == "rev" and revision["document"] != (key if kind == "doc" else row["document"]):
                raise ValueError(f"別文書の版です。{kind}.{field}")
    if kind in {"outbox", "notice", "index"} and (
        ("rev", key) not in records or kind != "index" and row["document"] != records["rev", key][1]["document"]
    ):
        raise ValueError(f"非同期処理と版の対応が異なります。{kind}")


def projection(value, origins):
    fields, refs = Counter(), Counter()

    def read(item, path):
        fields[f"{path} {TYPES[type(item)]}"] += 1
        if isinstance(item, list):
            for child in item:
                read(child, path + "[]")
        if isinstance(item, dict):
            for key, child in item.items():
                read(child, path + "." + key)
        if isinstance(item, str) and item in origins and path.rsplit(".", 1)[-1] in KEYS:
            refs[f"{path} {origins[item]}"] += 1

    read(value, "$")
    return dict(fields), dict(refs)


def modified(before, after, pairs):
    changes = {}
    for pair in pairs:
        if pair not in after:
            continue
        kind, key = pair
        row = after[pair][1]
        validate(kind, key, row, after)
        old = before.get(pair, (0, {}))[1]
        fields = sorted(
            field
            for field in row.keys() | old.keys()
            if field not in row
            or field not in old
            or type(row[field]) is not type(old[field])
            or row[field] != old[field]
        )
        changes.setdefault(kind, []).append(fields)
    return {kind: sorted(rows) for kind, rows in changes.items()}
