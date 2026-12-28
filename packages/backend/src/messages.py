"""通知を要求時の所属と作業状態から組み立てる。"""

import hashlib
import json

from packages.backend.src.activity import threads
from packages.backend.src.errors import now, require


def stamp(*parts):
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False).encode()).hexdigest()


def bulletin(w, body):
    require(w.admin)
    group = w.row("group", body.target)
    require(group["kind"] in ("部署", "プロジェクト"), 422, "宛先を確認してください。")
    people = sorted(set(group["leaders"] + group["members"]))
    key = stamp(w.me, group["id"], group["name"], people, body.title, body.nonce)
    preview = dict(
        target=group["name"], kind=group["kind"], count=len(people), title=body.title, receipt=key, sent=False
    )
    if body.receipt:
        require(body.receipt == key, 409, "周知の対象が変わりました。もう一度確認してください。")
        if not w.db.get("bulletin", key):
            w.db.put(
                "bulletin",
                dict(id=key, target=body.target, people=people, title=body.title, time=now(), actor=w.me),
            )
        preview["sent"] = True
    return preview


def items(w):
    groups = {g["id"]: g for g in w.groups() if g["is_member"]}
    for row in w.db.rows("bulletin"):
        if row["target"] in groups and w.me in row["people"]:
            yield "周知", row["id"], row["title"], False, None
    notices = {n["id"] for n in w.db.rows("notice")}
    # 公開・作業一覧は同じ取引で観測した文書原本を使い、認可・版判定はそれぞれ実行する。
    documents = w.db.rows("doc")
    for row in w.listing(source=documents):
        if row["revision"] in notices:
            yield "公開", row["revision"], row["title"], False, row["id"]
    for row in w.listing(True, source=documents):
        task = row.get("progress")
        if task and task["can_vote"]:
            yield "公開承認依頼", stamp(row["id"], row["sequence"]), row["title"], True, row["id"]
        elif task and task["status"] == "差戻し" and row["applicant"] == w.me:
            yield "公開差戻し", row["revision"], row["title"], True, row["id"]
    for row in w.access_requests():
        if row["can_vote"] or (row["author"] == w.me and row["status"] == "差戻し"):
            kind = "閲覧承認依頼" if row["can_vote"] else "閲覧差戻し"
            yield kind, stamp(row["id"], row["generation"]), row["title"], True, row["id"]
    for row in threads(w):
        if row["reporter"] == w.me and row["status"] == "回答済み":
            yield "問い合わせ回答", row["id"], "回答を確認してください", True, None


def feed(w, mark=None):
    rows = []
    keys = {r["id"] for r in w.db.rows("read-receipt") if r["owner"] == w.me}
    for kind, ref, title, action, target in items(w):
        key = stamp(w.me, kind, ref)
        if key == mark and key not in keys:
            w.db.put("read-receipt", dict(id=key, owner=w.me))
            keys.add(key)
        rows.append(dict(id=key, kind=kind, title=title, action=action, target=target, read=key in keys))
    if mark is not None:
        require(any(row["id"] == mark for row in rows), 404, "対象の通知がありません。")
    rows.sort(key=lambda r: (not r["action"], r["read"], r["id"]))
    return dict(items=rows, unread=sum(not r["read"] for r in rows), pending=sum(r["action"] for r in rows))
