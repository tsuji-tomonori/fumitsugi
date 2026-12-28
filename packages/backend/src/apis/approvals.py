"""閲覧と公開の承認経路のHTTP操作。"""

from fastapi import FastAPI

from packages.backend.src import catalog
from packages.backend.src.authentication import W
from packages.backend.src.responses import documents as docs_out
from packages.backend.src.responses import governance as gov_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.schemas import (
    AccessVote,
    ExpectedGeneration,
    RouteSettings,
)
from packages.backend.src.wiki import Problem, Wiki


def approval_policy(w: Wiki = W):
    if not w.admin:
        raise Problem(403, "管理者権限が必要です。")
    return w.policy()


def set_policy(body: RouteSettings, w: Wiki = W):
    return w.configure("policy", "workflow", body.model_dump())


def requests(w: Wiki = W):
    return catalog.stable_read(w, w.access_requests)


def request_access(key: str, w: Wiki = W):
    return w.request_access(key)


def access_vote(key: str, body: AccessVote, w: Wiki = W):
    return w.access_vote(key, body.expected, body.accept, body.reason, body.stage_id)


def withdraw_access(key: str, body: ExpectedGeneration, w: Wiki = W):
    return w.withdraw_access(key, body.expected)


def withdraw_publication(key: str, body: ExpectedGeneration, w: Wiki = W):
    return w.withdraw_publication(key, body.expected)


def revoke_access(key: str, body: ExpectedGeneration, w: Wiki = W):
    return w.revoke_access(key, body.expected)


def register(app: FastAPI):
    app.add_api_route("/api/approval-policy", approval_policy, methods=["GET"], response_model=gov_out.Policy)
    app.add_api_route(
        "/api/approval-policy", set_policy, methods=["PUT"], response_model=gov_out.Policy, responses=CONFLICT
    )
    app.add_api_route(
        "/api/access-requests",
        requests,
        methods=["GET"],
        response_model=list[gov_out.AccessTask],
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/documents/{key}/access-requests",
        request_access,
        methods=["POST"],
        status_code=201,
        response_model=gov_out.AccessRequest,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/access-requests/{key}/votes",
        access_vote,
        methods=["POST"],
        response_model=gov_out.AccessRequest,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/access-requests/{key}/withdrawal",
        withdraw_access,
        methods=["POST"],
        response_model=gov_out.AccessRequest,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/documents/{key}/withdrawal",
        withdraw_publication,
        methods=["POST"],
        response_model=docs_out.DocumentRecord,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/access-requests/{key}/revocation",
        revoke_access,
        methods=["POST"],
        response_model=gov_out.AccessRequest,
        responses=CONFLICT,
    )
