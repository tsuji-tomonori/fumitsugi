import base64
import hashlib
import json
import re
import secrets
from urllib.parse import parse_qs, urlencode

from js import window
from pyodide.http import pyfetch

store = window.sessionStorage


def origin():
    return str(window.location.origin) + "/"


async def request(path, method="GET", data=None):
    options = {"method": method, "headers": {"Authorization": "Bearer " + str(store.getItem("access") or "")}}
    if data is not None:
        options["headers"]["Content-Type"] = "application/json"
        options["body"] = json.dumps(data)
    response = await pyfetch("/api/" + path, **options)
    if response.status == 401:
        store.removeItem("access")
        raise ValueError("ログインの有効期限が切れました。再度ログインしてください。")
    if not response.ok:
        try:
            message = (await response.json())["detail"]
        except Exception:
            message = f"操作に失敗しました（{response.status}）"
        raise ValueError(str(message))
    return await response.json()


def shared_document():
    match = re.fullmatch(r"#document/([0-9a-f]{32})", str(window.location.hash))
    return match[1] if match else None


def login(config):
    store.setItem("return-document", shared_document() or "")
    verifier = secrets.token_urlsafe(48)
    state = secrets.token_urlsafe(24)
    store.setItem("verifier", verifier)
    store.setItem("state", state)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
    params = {
        "response_type": "code",
        "client_id": config["client"],
        "redirect_uri": origin(),
        "scope": "openid",
        "state": state,
        "code_challenge": challenge,
        "code_challenge_method": "S256",
    }
    window.location.assign(config["domain"] + "/oauth2/authorize?" + urlencode(params))


async def callback(config):
    params = parse_qs(str(window.location.search).lstrip("?"))
    if not params:
        return
    window.history.replaceState(None, "", origin())
    state, verifier = store.getItem("state"), store.getItem("verifier")
    store.removeItem("state")
    store.removeItem("verifier")
    if not verifier or not state or params.get("state") != [state] or not params.get("code"):
        raise ValueError("ログインをやり直してください。")
    reply = await pyfetch(
        config["domain"] + "/oauth2/token",
        method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        body=urlencode(
            {
                "grant_type": "authorization_code",
                "client_id": config["client"],
                "redirect_uri": origin(),
                "code": params["code"][0],
                "code_verifier": verifier,
            }
        ),
    )
    if not reply.ok:
        raise ValueError("ログインに失敗しました。")
    store.setItem("access", (await reply.json())["access_token"])
    key = store.getItem("return-document")
    store.removeItem("return-document")
    if key and re.fullmatch(r"[0-9a-f]{32}", str(key)):
        window.history.replaceState(None, "", origin() + "#document/" + str(key))


def logout(config):
    store.removeItem("access")
    params = {"client_id": config["client"], "logout_uri": origin()}
    window.location.assign(config["domain"] + "/logout?" + urlencode(params))
