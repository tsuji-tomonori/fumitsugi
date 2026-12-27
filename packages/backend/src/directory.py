"""招待された利用者の氏名と、閲覧できる組織の直接・継承所属を扱う。"""

import json
import os
import re
from contextlib import closing

from packages.backend.src.errors import Problem, require
from packages.backend.src.organization_changes import administrators


def unique_attributes(rows):
    actual = {item["Name"]: item["Value"] for item in rows}
    return actual if len(actual) == len(rows) else {}


def provision(event, context):
    import boto3
    from botocore.config import Config
    from botocore.exceptions import ClientError

    pool = os.environ["POOL"]
    client = boto3.client(
        "cognito-idp", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
    )
    if event.get("operation") == "verified_contact":
        # 招待と同じ限定ロールで、自分のsubjectと照合した確認済み連絡先だけ返す。
        record = client.admin_get_user(UserPoolId=pool, Username=event["username"])
        actual = unique_attributes(record["UserAttributes"])
        if actual.get("sub") != event["subject"] or record.get("Enabled") is not True:
            return {"conflict": True}
        address = actual.get("email")
        return {
            "subject": actual["sub"],
            "contact": address if actual.get("email_verified") == "true" and valid_contact(address) else None,
        }
    email = event["email"]
    values = {"email": email, "name": event["name"], "nickname": event["display_name"]}
    try:
        response = client.admin_create_user(
            UserPoolId=pool,
            Username=email,
            UserAttributes=[{"Name": k, "Value": v} for k, v in values.items()],
            DesiredDeliveryMediums=["EMAIL"],
        )["User"]
        attributes = response["Attributes"]
    except ClientError as exc:
        if exc.response["Error"]["Code"] != "UsernameExistsException":
            raise
        response = client.admin_get_user(UserPoolId=pool, Username=email)
        attributes = response["UserAttributes"]
    actual = unique_attributes(attributes)
    if response.get("Enabled") is not True or not all(actual.get(key) == value for key, value in values.items()):
        return {"conflict": True}
    return {"subject": actual["sub"]}


def valid_contact(value):
    return isinstance(value, str) and len(value) <= 254 and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value)


def directory_request(payload, unavailable):
    import boto3
    from botocore.config import Config
    from botocore.exceptions import BotoCoreError, ClientError

    try:
        response = boto3.client(
            "lambda", config=Config(connect_timeout=2, read_timeout=14, retries={"total_max_attempts": 1})
        ).invoke(
            FunctionName=os.environ["INVITE_FUNCTION"],
            Payload=json.dumps(payload).encode(),
        )
        require(isinstance(response, dict), 503, unavailable)
        stream = response.get("Payload")
        require(
            callable(getattr(stream, "read", None)) and callable(getattr(stream, "close", None)), 503, unavailable
        )
        with closing(stream):
            require(not response.get("FunctionError"), 503, unavailable)
            identity = json.load(stream)
    except (BotoCoreError, ClientError, KeyError, TypeError, ValueError, OSError) as exc:
        raise Problem(503, unavailable) from exc
    require(isinstance(identity, dict), 503, unavailable)
    require("conflict" not in identity or type(identity["conflict"]) is bool, 503, unavailable)
    return identity


def verified_contact(wiki, username):
    unavailable = "確認済みの連絡先を取得できません。"
    require(isinstance(username, str) and 0 < len(username) <= 128, 503, unavailable)
    identity = directory_request(
        {"operation": "verified_contact", "username": username, "subject": wiki.me}, unavailable
    )
    require(not identity.get("conflict") and identity.get("subject") == wiki.me, 503, unavailable)
    require("contact" in identity, 503, unavailable)
    contact = identity["contact"]
    require(contact is None or valid_contact(contact), 503, unavailable)
    return contact


def invite(wiki, invitation):
    require(wiki.admin)
    unavailable = "招待の結果を取得できません。同じ内容で再度お試しください。"
    identity = directory_request(invitation.model_dump(), unavailable)
    require(not identity.get("conflict"), 409, "登録済みの利用者情報と一致しません。")
    subject = identity.get("subject")
    require(
        isinstance(subject, str)
        and 0 < len(subject) <= 100
        and subject.isascii()
        and all(char.isalnum() or char in "-_" for char in subject),
        503,
        unavailable,
    )
    profile = {"id": subject, "name": invitation.name, "display_name": invitation.display_name}
    if current := wiki.db.get("profile", profile["id"]):
        require(
            not current.get("disabled") and all(current[k] == v for k, v in profile.items()),
            409,
            "既存の利用者情報を確認してください。",
        )
        return profile
    return wiki.db.put("profile", profile)


def roster(wiki, key, limit=None, offset=0):
    groups = {row["id"]: row for row in wiki.db.rows("group") if row["kind"] in ("部署", "プロジェクト")}
    root = groups.get(key)
    require(root is not None, 404, "所属一覧が見つかりません。")

    def lineage(row):
        while row:
            yield row
            row = groups.get(row.get("parent"))

    def manages(row):
        return any(wiki.me in dep["leaders"] and wiki.me in dep.get("verified", []) for dep in lineage(row))

    require(wiki.admin or wiki.member(root) or manages(root), 404, "所属一覧が見つかりません。")
    result = []
    ordered_groups = sorted(groups.values(), key=lambda group: (group["id"] != key, group["name"], group["id"]))
    for group in ordered_groups:
        direct = group["id"] == key
        if not direct and (
            key not in {g["id"] for g in lineage(group)}
            or not (wiki.admin or manages(group) or wiki.member(group))
        ):
            continue
        verified = set(group.get("verified", []))
        leaders = set(group["leaders"])
        can_see_verified = wiki.admin or wiki.me in verified or manages(group)
        for subject in sorted(leaders.union(group["members"])):
            visible_profile = wiki.admin or subject == wiki.me or (subject in verified and can_see_verified)
            if not visible_profile and wiki.me not in leaders:
                continue
            if offset:
                offset -= 1
                continue
            result.append(
                {
                    "subject": subject,
                    "show_profile": visible_profile,
                    "source": group["name"],
                    "group": group["id"],
                    "membership": "直接" if direct else "継承",
                    "role": "リーダー" if subject in leaders else "メンバー",
                }
            )
            if limit is not None and len(result) >= limit:
                break
        if limit is not None and len(result) >= limit:
            break
    wiki.db.prefetch("profile", (p["subject"] for p in result if p["show_profile"]))
    stopped = set(administrators(wiki.db).get("disabled", []))
    for person in result:
        person["status"] = "利用停止" if person["subject"] in stopped else "有効"
        data = (wiki.db.get("profile", person["subject"]) or {}) if person.pop("show_profile") else {}
        person.update(name=data.get("name"), display_name=data.get("display_name"))
    return result


def own_profile(w, command=None):
    old = w.db.get("profile", w.me) or {"id": w.me, "name": "", "display_name": ""}
    current = {k: old[k] for k in ("id", "name", "display_name")}
    current["generation"] = old.get("generation", 0)
    if command:
        require(
            command.expected == current["generation"], 409, "プロフィールが変更されました。再度確認してください。"
        )
        current.update(name=command.name, display_name=command.display_name, generation=command.expected + 1)
        w.db.put("profile", {**old, **current})
    return current
