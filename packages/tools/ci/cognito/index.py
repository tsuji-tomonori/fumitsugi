"""配備検証専用の使い捨て利用者を作成し、同じ検証が作成した利用者だけを削除する。"""

import os
import re
import secrets

import boto3


def handler(event, context):
    run = event["run"]
    if not re.fullmatch(r"[0-9]{1,20}-[0-9]{1,5}-[a-f0-9]{32}", run):
        raise ValueError("検証実行IDが不正です。")
    name = f"fumitsugi-e2e-{run}@example.invalid"
    params = {"UserPoolId": os.environ["POOL"], "Username": name}
    client = boto3.client("cognito-idp")
    if event["action"] == "create":
        password = "F1!" + secrets.token_urlsafe(30) + "a"
        user = client.admin_create_user(
            **params,
            MessageAction="SUPPRESS",
            TemporaryPassword=password,
            UserAttributes=[{"Name": "email", "Value": name}, {"Name": "email_verified", "Value": "true"}],
        )["User"]
        return {"username": name, "password": password, "id": user["Username"]}
    if event["action"] == "remove":
        record = client.admin_get_user(**params)
        if record["Username"] != event["id"]:
            raise ValueError("検証利用者が一致しません。")
        client.admin_delete_user(**params)
        return {"removed": True}
    raise ValueError("未定義の検証操作です。")
