"""組織と名簿のHTTP操作。"""

from typing import Annotated

from fastapi import FastAPI
from fastapi import Query as Parameter

from packages.backend.src import (
    catalog,
    directory,
    organization_changes,
)
from packages.backend.src.authentication import W
from packages.backend.src.responses import governance as gov_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.schemas import (
    ConfirmChange,
    Group,
    Invitation,
    OrganizationChange,
)
from packages.backend.src.wiki import Wiki


def groups(w: Wiki = W):
    return catalog.stable_read(w, w.groups)


def preview_change(body: OrganizationChange, w: Wiki = W):
    return organization_changes.preview(w, body)


def commit_change(body: ConfirmChange, w: Wiki = W):
    return organization_changes.apply(w, body.change, body.receipt)


def invite_member(body: Invitation, w: Wiki = W):
    return directory.invite(w, body)


def group_members(
    key: str,
    w: Wiki = W,
    limit: Annotated[int | None, Parameter(ge=1, le=100)] = None,
    offset: Annotated[int, Parameter(ge=0)] = 0,
):
    return catalog.stable_read(w, lambda: directory.roster(w, key, limit, offset))


def group_new(body: Group, w: Wiki = W):
    return w.group(body.model_dump())


def group_edit(key: str, body: Group, w: Wiki = W):
    return w.group(body.model_dump(), key)


def register(app: FastAPI):
    app.add_api_route(
        "/api/groups", groups, methods=["GET"], response_model=list[gov_out.VisibleGroup], responses=CONFLICT
    )
    app.add_api_route(
        "/api/organization-changes/preview", preview_change, methods=["POST"], response_model=gov_out.ChangeImpact
    )
    app.add_api_route(
        "/api/organization-changes",
        commit_change,
        methods=["POST"],
        response_model=gov_out.ChangeAudit,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/invitations",
        invite_member,
        methods=["POST"],
        status_code=201,
        response_model=gov_out.Profile,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/groups/{key}/members",
        group_members,
        methods=["GET"],
        response_model=list[gov_out.Membership],
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/groups", group_new, methods=["POST"], status_code=201, response_model=gov_out.GroupRecord
    )
    app.add_api_route(
        "/api/groups/{key}", group_edit, methods=["PUT"], response_model=gov_out.GroupRecord, responses=CONFLICT
    )
