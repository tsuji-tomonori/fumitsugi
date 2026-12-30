import base64
import hashlib
import json
import re
import secrets
from urllib.parse import parse_qs, urlencode

from js import window
from pyodide.ffi import JsException
from pyodide.http import pyfetch
from routing.navigation import decode, valid_detail

CLIENT_ERRORS = (JsException, OSError, ValueError)
store = window.localStorage
login_state = window.sessionStorage
bound_access = None


class ServiceUnavailable(ValueError):
    pass


class ResponseDeadline(ServiceUnavailable):
    pass


class ResourceUnavailable(ValueError):
    pass


class StaleDecision(ValueError):
    pass


def bind_session():
    global bound_access
    bound_access = store.getItem("access")
    return bound_access


def current_access():
    if not bound_access or store.getItem("access") != bound_access:
        raise ValueError("ログイン状態が変わりました。画面を開き直してください。")
    return bound_access


def origin():
    return str(window.location.origin) + "/"


async def request(path, method="GET", data=None, *, binary=False, answer_proof=None, fresh=False):
    access = current_access()
    options = {"method": method, "headers": {"Authorization": "Bearer " + str(access or "")}}
    if fresh:
        options["cache"] = "no-store"
    if answer_proof:
        options["headers"]["X-Fumitsugi-Answer"] = answer_proof
    if data is not None:
        options["headers"]["Content-Type"] = "application/json"
        options["body"] = json.dumps(data)
    try:
        response = await pyfetch("/api/" + path, **options)
    except (JsException, OSError) as exc:
        raise ServiceUnavailable("通信を確認できませんでした。再試行してください。") from exc
    current_access()
    if response.status == 401:
        store.removeItem("access")
        raise ValueError("ログインの有効期限が切れました。再度ログインしてください。")
    if not response.ok:
        try:
            message = (await response.json())["detail"]
        except Exception:
            message = f"操作に失敗しました（{response.status}）"
        if response.status == 504:
            raise ResponseDeadline(str(message))
        if response.status >= 500:
            raise ServiceUnavailable(str(message))
        if response.status == 409:
            raise StaleDecision(str(message))
        if response.status == 403 and message == "このアカウントの利用は停止されています。":
            store.removeItem("access")
            raise ValueError(str(message))
        if response.status in (403, 404):
            raise ResourceUnavailable(str(message))
        raise ValueError(str(message))
    try:
        result = await response.bytes() if binary else await response.json()
    except CLIENT_ERRORS as exc:
        raise ServiceUnavailable("応答内容を確認できませんでした。再試行してください。") from exc
    current_access()
    return result


def return_route(fragment):
    page, key, params = decode(fragment)
    if not fragment.startswith(("#/", "#document/")) or not page:
        return ""
    if key and not valid_detail(page, key, params):
        return ""
    return fragment


def login(config):
    login_state.setItem("return-route", return_route(str(window.location.hash)))
    verifier = secrets.token_urlsafe(48)
    state = secrets.token_urlsafe(24)
    login_state.setItem("verifier", verifier)
    login_state.setItem("state", state)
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
    state, verifier = login_state.getItem("state"), login_state.getItem("verifier")
    login_state.removeItem("state")
    login_state.removeItem("verifier")
    if not verifier or not state or params.get("state") != [state] or not params.get("code"):
        raise ValueError("ログインをやり直してください。")
    reply = await pyfetch(
        "/login/session",
        method="POST",
        headers={"Content-Type": "application/json"},
        body=json.dumps({"code": params["code"][0], "verifier": verifier}),
    )
    if not reply.ok:
        raise ValueError("ログインに失敗しました。")
    store.setItem("access", (await reply.json())["access_token"])
    fragment = return_route(str(login_state.getItem("return-route") or ""))
    login_state.removeItem("return-route")
    key = login_state.getItem("return-document")
    login_state.removeItem("return-document")
    if not fragment and key and re.fullmatch(r"[0-9a-f]{32}", str(key)):
        fragment = "#document/" + str(key)
    if fragment:
        window.history.replaceState(None, "", origin() + fragment)


async def logout(config):
    current_access()
    result = await pyfetch("/login/session", method="DELETE")
    current_access()
    if not result.ok:
        raise ValueError("ログアウトできませんでした。もう一度お試しください。")
    store.removeItem("access")
    params = {"client_id": config["client"], "logout_uri": origin()}
    window.location.assign(config["domain"] + "/logout?" + urlencode(params))
