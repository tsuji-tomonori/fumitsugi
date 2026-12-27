"""配備検証の利用者・所有者・閲覧範囲を照合し、その実行の合成データを片付ける。"""

import hashlib
import os
import re

import boto3
from botocore.config import Config

from packages.database.src.store import transaction


def native_receipt(db, marker, actors, doc, refs, events):
    key, current = doc["id"], doc.get("published")
    access = hashlib.sha256((key + "/" + actors[2]).encode()).hexdigest()
    request = db.get("access", access)
    if (
        len(refs) != 2
        or current not in refs
        or doc.get("latest") != current
        or doc.get("draft")
        or not request
        or request.get("document") != key
        or request.get("author") != actors[2]
        or request.get("status") != "取消済み"
        or {row["revision"] for row in events if row["kind"] == "公開"} != refs
    ):
        raise ValueError("検証文書の二版の公開と閲覧取消を確認できません。")
    [old] = refs - {current}
    previous, latest = (db.get("rev", revision) for revision in (old, current))
    if (
        previous.get("comparison_base") is not None
        or latest.get("comparison_base") != old
        or any(row.get("status") != "公開済み" or not row.get("spreadsheet_digest") for row in (previous, latest))
        or previous["spreadsheet_digest"] == latest["spreadsheet_digest"]
    ):
        raise ValueError("検証文書の表計算の改訂が一致しません。")
    return hashlib.sha256("/".join([marker, *actors, key, old, current, access]).encode()).hexdigest()


def cleanup(db, marker, actors, delete_body, *, strict_ids=False, prepare_bodies=None, native=False):
    """従来の3人・版集合の全件を検証してから、DB操作と原本削除を行う。

    外部原本の削除とDBcommitには共通トランザクションがない。
    途中失敗は成功扱いしない。DBがrollbackして主体が存続中なら同じ対象を再確認できる。
    """
    if (
        not re.fullmatch(r"FT-[a-f0-9]{32}", marker)
        or len(actors) != 3
        or any(not isinstance(actor, str) or not actor for actor in actors)
        or len(set(actors)) != 3
    ):
        raise ValueError("検証実行または独立した検証利用者が不正です。")
    owner, approver, reader = actors
    audience_name, project_name = marker + "-閲覧", marker + "-執筆"
    all_groups = db.rows("group")
    matches = [row for row in all_groups if row["name"] in (project_name, audience_name)]
    groups = {row["name"]: row for row in matches}
    if len(groups) != len(matches):
        raise ValueError("検証用のグループ名が重複しています。")
    audience = groups.get(audience_name)
    project = groups.get(project_name)
    if audience and (audience["leaders"] != [owner] or sorted(audience["members"]) != sorted([approver, reader])):
        raise ValueError("検証閲覧グループの構成が異なります。")
    if project and (
        not audience
        or sorted(project["leaders"]) != sorted([owner, approver])
        or project["members"]
        or project["viewers"] != [audience["id"]]
    ):
        raise ValueError("検証プロジェクトの構成が異なります。")
    group_ids = {row["id"] for row in matches}
    if len(group_ids) != len(matches) or any(
        row["id"] not in group_ids
        and (row.get("parent") in group_ids or group_ids.intersection(row.get("viewers", [])))
        for row in all_groups
    ):
        raise ValueError("検証グループを別の組織が参照しています。")
    docs = db.rows("doc")
    targets, revisions, audits = [], set(), set()
    receipt = None
    if project:
        for doc in docs:
            if doc["project"] != project["id"]:
                continue
            if doc["owner"] != owner or doc["viewers"] != [audience["id"]]:
                raise ValueError("検証文書の所有者または閲覧範囲が異なります。")
            refs = {doc.get("latest"), doc.get("draft"), doc.get("published")} - {None}
            # 新版の承認後は文書から旧版への直接参照が外れる。
            latest = doc.get("latest")
            base = (db.get("rev", latest) or {}).get("comparison_base") if latest else None
            if base:
                refs.add(base)
            if refs & revisions:
                raise ValueError("検証版を別の文書も参照しています。")
            for rev in sorted(refs):
                if strict_ids and not re.fullmatch(r"[a-f0-9]{32}", rev):
                    raise ValueError("検証版の形式が不正です。")
                row = db.get("rev", rev)
                if (
                    not row
                    or row["id"] != rev
                    or row["document"] != doc["id"]
                    or row["author"] != owner
                    or row["title"] != marker
                ):
                    raise ValueError("検証版が一致しません。")
            events = list(db.document_audit(doc["id"]))
            event_ids = {event["id"] for event in events}
            if (
                len(event_ids) != len(events)
                or event_ids & audits
                or any(
                    event["document"] != doc["id"]
                    or (strict_ids and event.get("actor") not in actors)
                    or (event.get("revision") is not None and event["revision"] not in refs)
                    for event in events
                )
            ):
                raise ValueError("検証監査の主体・版・参照が異なります。")
            if base and (
                base == latest or not any(e.get("kind") == "公開" and e["revision"] == base for e in events)
            ):
                raise ValueError("検証文書の比較元が公開済みの旧版ではありません。")
            if native:
                receipt = native_receipt(db, marker, actors, doc, refs, events)
            targets.append((doc["id"], sorted(refs), sorted(event_ids)))
            revisions.update(refs)
            audits.update(event_ids)
    if native and (len(targets) != 1 or receipt is None):
        raise ValueError("表計算の検証文書が一意ではありません。")
    target_ids = {target[0] for target in targets}
    if any(
        doc["id"] not in target_ids
        and (
            doc["project"] in group_ids
            or group_ids.intersection(doc.get("viewers", []))
            or revisions.intersection({doc.get("latest"), doc.get("draft"), doc.get("published")})
        )
        for doc in docs
    ):
        raise ValueError("検証対象を別の文書が参照しています。")
    if prepare_bodies is not None:
        prepare_bodies(sorted(revisions))
    # ここまでDB書込み・原本削除は行わない。DB操作の失敗も原本削除に先行させる。
    for key, refs, events in targets:
        for rev in refs:
            for kind in ("outbox", "notice", "index", "rev"):
                db.remove(kind, rev)
        for event in events:
            db.remove("audit", event)
        db.remove("access", hashlib.sha256((key + "/" + reader).encode()).hexdigest())
        db.remove("doc", key)
    for group in groups.values():
        db.remove("group", group["id"])
    for rev in sorted(revisions):
        delete_body(rev)
    return receipt


def handler(event, context):
    marker = event["marker"]
    if not re.fullmatch(r"FT-[a-f0-9]{32}", marker) or len(event["users"]) != 3:
        raise ValueError("検証実行が不正です。")
    users = event["users"]
    parsed = [
        re.fullmatch(r"fumitsugi-e2e-([0-9]+)-([0-9]+)-[a-f0-9]{32}@example\.invalid", username)
        if isinstance(username, str)
        else None
        for username in users
    ]
    if not all(parsed) or len(set(users)) != 3 or len({match.groups() for match in parsed}) != 1:
        raise ValueError("同じ検証実行・試行の独立した検証利用者を指定してください。")
    cognito = boto3.client(
        "cognito-idp", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
    )
    actors = []
    for username in users:
        user = cognito.admin_get_user(UserPoolId=os.environ["POOL"], Username=username)
        subjects = [p["Value"] for p in user["UserAttributes"] if p["Name"] == "sub"]
        if len(subjects) != 1 or not isinstance(subjects[0], str) or not subjects[0]:
            raise ValueError("検証利用者の主体を一意に確認できません。")
        actors.append(subjects[0])
    if len(set(actors)) != 3:
        raise ValueError("独立した検証利用者が必要です。")
    client = boto3.client(
        "s3", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
    )
    bucket = os.environ["BODY_BUCKET"]

    planned = {}
    native = event.get("native") is True

    def prepare_bodies(revisions):
        # すべてのexact keyと全ページの版一覧を確認する。隣接prefixは削除しない。
        for revision in revisions:
            key = "revisions/" + revision
            versions = []
            for page in client.get_paginator("list_object_versions").paginate(Bucket=bucket, Prefix=key):
                for obj in [*page.get("Versions", []), *page.get("DeleteMarkers", [])]:
                    if obj["Key"] != key:
                        continue
                    version = obj.get("VersionId")
                    if not isinstance(version, str) or not version or version in versions:
                        raise ValueError("検証原本の版一覧が不正です。")
                    versions.append(version)
            if native and not versions:
                raise ValueError("検証原本が見つかりません。")
            planned[revision] = versions

    def delete_body(revision):
        key = "revisions/" + revision
        for version in planned[revision]:
            client.delete_object(Bucket=bucket, Key=key, VersionId=version)
        if native:
            for page in client.get_paginator("list_object_versions").paginate(Bucket=bucket, Prefix=key):
                if any(obj["Key"] == key for obj in [*page.get("Versions", []), *page.get("DeleteMarkers", [])]):
                    raise ValueError("検証原本の削除を確認できません。")

    with transaction(write=True) as db:
        receipt = cleanup(
            db, marker, actors, delete_body, strict_ids=True, prepare_bodies=prepare_bodies, native=native
        )
    return {"removed": True, "native_revisions": receipt} if native else {"removed": True}
