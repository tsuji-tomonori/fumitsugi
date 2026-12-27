"""実Native版・添付の独立許可表と証跡の受領。"""

import json
import re
from xml.etree.ElementTree import parse

# actor, operation, revision label, expected HTTP result
CASES = {
    "before-reader-old": ("reader", "native_read", "old", 200),
    "before-reader-draft": ("reader", "native_read", "new", 404),
    "before-reader-attachment-old": ("reader", "native_attachment", "old", 200),
    "before-reader-attachment-draft": ("reader", "native_attachment", "new", 404),
    "before-editor-archive-draft": ("editor", "native_archive", "new", 404),
    "after-reader-new": ("reader", "native_read", "new", 200),
    "after-reader-old": ("reader", "native_read", "old", 404),
    "after-reader-attachment-new": ("reader", "native_attachment", "new", 200),
    "after-reader-attachment-old": ("reader", "native_attachment", "old", 404),
    "after-owner-attachment-old": ("owner", "native_attachment", "old", 404),
    "after-reader-archive-old": ("reader", "native_archive", "old", 403),
    "after-editor-archive-old": ("editor", "native_archive", "old", 200),
    "after-editor-archive-current": ("editor", "native_archive", "new", 200),
    "after-outsider-read": ("outsider", "native_read", "new", 404),
    "revoked-reader-new": ("reader", "native_read", "new", 404),
    "revoked-reader-attachment": ("reader", "native_attachment", "new", 404),
    "removed-editor-archive": ("editor", "native_archive", "old", 403),
    "removed-editor-attachment": ("editor", "native_attachment", "new", 404),
}
ATTRIBUTE_SOURCES = {
    "actor": "実HTTPの合成認証主体",
    "members": "groupの現在のleaders/members",
    "leaders": "groupの現在のleaders",
    "grant": "現accessのauthor/status/epoch/steps/votes",
    "epoch": "確定doc.access_epoch",
    "route": "確定doc.access_steps（この固定条件ではproject_leader）",
    "published": "確定doc.published",
    "selected": "HTTPで選択した版ID",
    "released": "対象文書の公開監査と版所有",
}


def validate(rows):
    seen = set()
    for row in rows:
        key = row["case"]
        if key not in CASES or key in seen:
            raise ValueError("Native認可ケースが不明または重複")
        seen.add(key)
        actor, operation, revision, status = CASES[key]
        if (
            (row["operation"], row["revision"], row["status"]) != (operation, revision, status)
            or row["allowed"] is not (status == 200)
            or row["changed"] != (["audit", "audit-trace"] if status == 200 else [])
            or row["objects_changed"] is not False
        ):
            raise ValueError("Native認可の独立期待・確定行が不一致")
        f = row["facts"]
        if (
            set(f) != set(ATTRIBUTE_SOURCES)
            or f["actor"] != actor
            or (f["selected"] == f["published"])
            is not (
                (revision == "old" and key.startswith("before-"))
                or (revision == "new" and not key.startswith("before-"))
            )
            or type(f["released"]) is not bool
            or f["released"] is (revision == "new" and key.startswith("before-"))
            or f["route"] != ["project_leader"]
            or type(f["epoch"]) is not int
            or not isinstance(f["members"], list)
            or not isinstance(f["leaders"], list)
            or ("editor" in f["members"]) is key.startswith("removed-")
            or not set(f["leaders"]) <= set(f["members"])
            or set(f["leaders"]) != {"owner", "lead"}
            or set(f["members"])
            != ({"owner", "lead"} if key.startswith("removed-") else {"owner", "lead", "editor"})
            or not all(re.fullmatch("[0-9a-f]{32}", f[label]) for label in ("published", "selected"))
        ):
            raise ValueError("Native認可の確定属性が不一致")
        grant = f["grant"]
        if actor == "reader":
            if (
                not grant
                or set(grant) != {"author", "status", "epoch", "steps", "votes"}
                or (
                    grant["author"] != actor
                    or grant["epoch"] != f["epoch"]
                    or grant["steps"] != f["route"]
                    or grant["votes"] != ["lead"]
                    or grant["status"] != ("取消済み" if key.startswith("revoked-") else "承認済み")
                )
            ):
                raise ValueError("Native認可の付与属性が不足")
        elif grant is not None:
            raise ValueError("Native認可の別主体付与属性が混入")
    if seen != CASES.keys():
        raise ValueError("Native認可ケースが欠落")
    return rows


def extract_native96(path):
    props = parse(path).findall(".//property[@name='native_observations96']")
    if len(props) != 1:
        raise ValueError("Native認可ケースが欠落または重複")
    return {"rows": validate(json.loads(props[0].attrib["value"])), "attribute_sources": ATTRIBUTE_SOURCES}
