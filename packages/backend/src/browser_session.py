"""ブラウザーセッション。

入出力：認可コードと検証子を交換し、アクセストークンとセッション用Cookieを返す。
副作用：認証サービスに問い合わせ、ログアウト時にはCookieの削除を指示する。
"""

import hmac
import json
import os
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

COOKIE = "__Host-fumitsugi-session"


def origin_allowed(event):
    """生成済みの入口秘密値が設定されている場合だけ、同じ値の要求を許す。"""
    secret = os.environ.get("ORIGIN_SECRET", "")
    supplied = (event.get("headers") or {}).get("x-fumitsugi-origin")
    return bool(
        secret.strip() and isinstance(supplied, str) and hmac.compare_digest(supplied.encode(), secret.encode())
    )


def proof(access):
    return hmac.digest(
        os.environ["ORIGIN_SECRET"].encode(), b"browser-session\0" + access.encode(), "sha256"
    ).hex()


def reply(status, body, cookie=None):
    response = {
        "statusCode": status,
        "headers": {"content-type": "application/json", "cache-control": "no-store"},
        "body": json.dumps(body),
    }
    if cookie is not None:
        response["cookies"] = [
            f"{COOKIE}={cookie}; Path=/; Secure; HttpOnly; SameSite=Strict" + ("; Max-Age=0" if not cookie else "")
        ]
    return response


def handler(event, context):
    headers = event.get("headers", {})
    origin = os.environ["PORTAL_URL"]
    if not origin_allowed(event) or headers.get("origin") != origin.rstrip("/"):
        return reply(403, {"detail": "接続元を確認してください。"})
    method = event["requestContext"]["http"]["method"]
    if method == "DELETE":
        return reply(200, {"closed": True}, "")
    if method != "POST":
        return reply(405, {"detail": "ログイン方法を確認してください。"})
    try:
        payload = json.loads(event.get("body") or "{}")
        code, verifier = payload["code"], payload["verifier"]
        if (
            not isinstance(code, str)
            or not 1 <= len(code) <= 2048
            or not isinstance(verifier, str)
            or not re.fullmatch(r"[A-Za-z0-9._~-]{43,128}", verifier)
        ):
            raise ValueError()
    except KeyError, TypeError, ValueError:
        return reply(400, {"detail": "ログインをやり直してください。"})
    form = urlencode(
        {
            "grant_type": "authorization_code",
            "client_id": os.environ["BROWSER_CLIENT"],
            "redirect_uri": origin,
            "code": code,
            "code_verifier": verifier,
        }
    )
    request = Request(
        os.environ["TOKEN_ENDPOINT"],
        data=form.encode(),
        method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    try:
        with urlopen(request, timeout=8) as response:
            access = json.load(response)["access_token"]
        if not isinstance(access, str) or not access:
            raise ValueError()
    except HTTPError as exc:
        return reply(401 if exc.code in (400, 401) else 503, {"detail": "認証を完了できませんでした。"})
    except URLError, TimeoutError, TypeError, ValueError, KeyError:
        return reply(503, {"detail": "認証サービスに接続できません。"})
    return reply(200, {"access_token": access}, proof(access))
