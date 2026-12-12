"""配備検証の利用者・所有者・閲覧範囲を照合し、その実行の合成データを片付ける。"""

import hashlib
import os
import re

import boto3
from botocore.config import Config

from packages.database.src.store import transaction


def cleanup(db, marker, actors, delete_body):
    owner, approver, reader = actors
    audience_name, project_name = marker + "-閲覧", marker + "-執筆"
    matches = [row for row in db.rows("group") if row["name"] in (project_name, audience_name)]
    groups = {row["name"]: row for row in matches}
    if len(groups) != len(matches):
        raise ValueError("検証用のグループ名が重複しています。")
    audience = groups.get(audience_name)
    project = groups.get(project_name)
    if audience and (set(audience["leaders"]) != {owner} or set(audience["members"]) != {approver, reader}):
        raise ValueError("検証閲覧グループの構成が異なります。")
    if project and (
        not audience
        or set(project["leaders"]) != {owner, approver}
        or project["members"]
        or project["viewers"] != [audience["id"]]
    ):
        raise ValueError("検証プロジェクトの構成が異なります。")
    if project:
        for doc in db.rows("doc"):
            if doc["project"] != project["id"]:
                continue
            if doc["owner"] != owner or doc["viewers"] != [audience["id"]]:
                raise ValueError("検証文書の所有者または閲覧範囲が異なります。")
            for rev in {doc.get("latest"), doc.get("draft"), doc.get("published")} - {None}:
                row = db.get("rev", rev)
                if not row or row["document"] != doc["id"] or row["author"] != owner or row["title"] != marker:
                    raise ValueError("検証版が一致しません。")
                delete_body(rev)
                for kind in ("outbox", "notice", "index", "rev"):
                    db.remove(kind, rev)
            for event in db.document_audit(doc["id"]):
                db.remove("audit", event["id"])
            db.remove("access", hashlib.sha256((doc["id"] + "/" + reader).encode()).hexdigest())
            db.remove("doc", doc["id"])
    for group in groups.values():
        db.remove("group", group["id"])


def handler(event, context):
    marker = event["marker"]
    if not re.fullmatch(r"FT-[a-f0-9]{32}", marker) or len(event["users"]) != 3:
        raise ValueError("検証実行が不正です。")
    cognito = boto3.client(
        "cognito-idp", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
    )
    actors = []
    for username in event["users"]:
        if not re.fullmatch(r"fumitsugi-e2e-[0-9]+-[0-9]+-[a-f0-9]{32}@example\.invalid", username):
            raise ValueError("検証利用者を指定してください。")
        user = cognito.admin_get_user(UserPoolId=os.environ["POOL"], Username=username)
        actors.append(next(p["Value"] for p in user["UserAttributes"] if p["Name"] == "sub"))
    if len(set(actors)) != 3:
        raise ValueError("独立した検証利用者が必要です。")
    client = boto3.client(
        "s3", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
    )
    bucket = os.environ["BODY_BUCKET"]

    def delete_body(revision):
        if not re.fullmatch(r"[a-f0-9]{32}", revision):
            raise ValueError("検証版の形式が不正です。")
        key = "revisions/" + revision
        for page in client.get_paginator("list_object_versions").paginate(Bucket=bucket, Prefix=key):
            for obj in [*page.get("Versions", []), *page.get("DeleteMarkers", [])]:
                if obj["Key"] == key:
                    client.delete_object(Bucket=bucket, Key=key, VersionId=obj["VersionId"])

    with transaction(write=True) as db:
        cleanup(db, marker, actors, delete_body)
    return {"removed": True}
