"""認証した本人の権限を確認し、要求ごとに独立した取引を開く。"""

import hmac
import json

from fastapi import Depends, Request

from packages.backend.src import (
    organization_changes,
    outbox,
)
from packages.backend.src.browser_session import COOKIE, proof
from packages.backend.src.wiki import Problem, Wiki
from packages.database.src.objects import Objects
from packages.database.src.store import transaction


def jwt_claims(request: Request):
    return (
        request.scope.get("aws.event", {})
        .get("requestContext", {})
        .get("authorizer", {})
        .get("jwt", {})
        .get("claims", {})
    )


def principal(request: Request):
    claims = jwt_claims(request)
    if not claims.get("sub") or claims.get("token_use") != "access":
        raise Problem(401, "ログインが必要です。")
    scheme, _, access = request.headers.get("authorization", "").partition(" ")
    signed = request.cookies.get(COOKIE, "")
    if (
        scheme.lower() != "bearer"
        or not access
        or not signed
        or not hmac.compare_digest(signed.encode(), proof(access).encode())
    ):
        raise Problem(401, "再度ログインしてください。")
    raw = claims.get("cognito:groups", [])
    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except ValueError:
            raw = raw.strip("[]").replace(",", " ").split()
    return claims["sub"], "auditors" in raw, "admins" in raw


PRINCIPAL = Depends(principal)


def session(request: Request, actor=PRINCIPAL):
    pattern = request.scope["route"].path_format
    paged_read = request.method == "GET" and pattern in {
        "/api/catalog",
        "/api/documents",
        "/api/notices",
        "/api/messages",
        "/api/shelf",
        "/api/access-requests",
        "/api/groups",
        "/api/groups/{key}/members",
        "/api/profile",
    }
    handoff = (
        paged_read
        or pattern in {"/api/search", "/api/answers", "/api/documents/{key}/office"}
        or (
            request.method == "GET"
            and pattern in {"/api/documents/{key}", "/api/documents/{key}/attachments/{name}", "/api/profile"}
        )
    )
    handoff = handoff or (request.method == "GET" and pattern == "/api/documents/{key}/versions/{revision}")
    read_only_preview = pattern == "/api/documents/{key}/approval-preview"
    with transaction(
        write=not handoff and not read_only_preview and (request.method != "GET" or "/documents/" in pattern)
    ) as db:
        wiki = Wiki(db, Objects(), *actor)

        initial_admin = wiki.admin

        def reload_role():
            roles = organization_changes.administrators(db)
            if wiki.me in roles.get("disabled", []):
                raise Problem(403, "このアカウントの利用は停止されています。")
            wiki.admin = roles["roles"].get(wiki.me, initial_admin)

        def renew():
            if paged_read:
                db.renew_read(write=False)
            else:
                db.renew_read()
            reload_role()

        reload_role()
        if handoff:
            wiki.refresh = renew
        yield wiki
    if wiki.pending:
        outbox.dispatch(wiki.pending)
    elif pattern == "/api/me":
        outbox.recover()


W = Depends(session, scope="function")
