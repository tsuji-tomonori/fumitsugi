"""本人と分類項目のHTTP操作。"""

import os
from typing import Annotated

from fastapi import FastAPI, Path, Request
from fastapi.responses import Response

from packages.backend.src import (
    catalog,
    directory,
    spreadsheet,
)
from packages.backend.src.authentication import W, jwt_claims
from packages.backend.src.responses import governance as gov_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.schemas import (
    CUSTOM_METADATA_KEY,
    MetadataField,
    ProfileUpdate,
)
from packages.backend.src.wiki import Wiki


def me(w: Wiki = W, catalog: bool = False):
    display_name = directory.own_profile(w)["display_name"] if catalog else None
    return {
        "subject": w.me,
        **({"display_name": display_name} if display_name else {}),
        "auditor": w.auditor,
        "admin": w.admin,
        "approval_graph_enabled": True if os.environ.get("FUMITSUGI_APPROVAL_GRAPH_ENABLED") == "1" else None,
        "native_spreadsheets": True if spreadsheet.native_enabled() else None,
        **({"catalog_paging": True, "catalog_views": True} if catalog else {}),
    }


def my_profile(request: Request, response: Response, contact: bool = False, w: Wiki = W):
    response.headers["Cache-Control"] = "private, no-store"
    if not contact:
        return catalog.stable_read(w, lambda: directory.own_profile(w))
    address = directory.verified_contact(w, jwt_claims(request).get("username"))
    # 外部確認中に利用停止が確定していれば、連絡先を含む応答は返さない。
    if w.refresh is None:
        raise RuntimeError("連絡先を再照合できません。")
    w.refresh()
    return catalog.stable_read(w, lambda: directory.own_profile(w)) | {
        "contact_status": "確認済み" if address else "未確認",
        "verified_contact": address,
    }


def save_profile(body: ProfileUpdate, w: Wiki = W):
    return directory.own_profile(w, body)


def metadata(w: Wiki = W):
    return list(w.fields().values())


def configure_metadata(
    key: Annotated[str, Path(pattern=rf"^(部署|プロジェクト|{CUSTOM_METADATA_KEY})$")],
    body: MetadataField,
    w: Wiki = W,
):
    return w.configure("field", key, body.model_dump())


def register(app: FastAPI):
    app.add_api_route(
        "/api/me", me, methods=["GET"], response_model=gov_out.Identity, response_model_exclude_none=True
    )
    app.add_api_route(
        "/api/profile",
        my_profile,
        methods=["GET"],
        response_model=gov_out.OwnProfileContact,
        responses={200: {"headers": {"Cache-Control": {"schema": {"const": "private, no-store"}}}}, **CONFLICT},
    )
    app.add_api_route(
        "/api/profile", save_profile, methods=["PUT"], response_model=gov_out.OwnProfile, responses=CONFLICT
    )
    app.add_api_route("/api/metadata", metadata, methods=["GET"], response_model=list[gov_out.FieldDefinition])
    app.add_api_route(
        "/api/metadata/{key}",
        configure_metadata,
        methods=["PUT"],
        response_model=gov_out.FieldDefinition,
        responses=CONFLICT,
    )
