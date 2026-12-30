"""文書と改訂・承認・添付のHTTP操作。"""

import base64
from datetime import date
from typing import Annotated, Literal
from urllib.parse import quote

from fastapi import FastAPI
from fastapi import Query as Parameter
from fastapi.responses import Response

from packages.backend.src import (
    activity,
    catalog,
    office,
)
from packages.backend.src.authentication import W
from packages.backend.src.responses import documents as docs_out
from packages.backend.src.responses import governance as gov_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.schemas import (
    ApprovalPreview,
    Document,
    DocumentKey,
    ShelfChange,
    Vote,
)
from packages.backend.src.wiki import Wiki


def doc_new(body: Document, w: Wiki = W):
    doc = w.document(body.model_dump())
    return {**doc, "publication_plan": w.publication_plan(doc)}


def document_settings_values(body: Document):
    return body.model_dump(exclude_unset=True) | {
        "viewers": body.viewers,
        "steps": body.model_dump()["steps"],
        "expected": body.expected,
    }


def doc_settings(key: str, body: Document, w: Wiki = W):
    return w.document(document_settings_values(body), key)


def approval_preview(key: str, body: ApprovalPreview, w: Wiki = W):
    return w.approval_preview(key, body.applicant, document_settings_values(body.settings))


def documents(
    workspace: bool = False,
    metadata: str | None = None,
    w: Wiki = W,
    limit: Annotated[int | None, Parameter(ge=1, le=100)] = None,
    after: str = "",
    document: DocumentKey | None = None,
):
    def fetch():
        if document:
            doc = w.db.get("doc", document)
            return w.listing(workspace, metadata, [doc] if doc else [])
        return w.page(limit, after, workspace, metadata) if limit or after else w.listing(workspace, metadata)

    return catalog.stable_read(w, fetch)


def catalog_page(
    w: Wiki = W,
    number: Annotated[int, Parameter(ge=0, le=99999999)] = 0,
    metadata: str = "",
    space: str = "",
    references: Annotated[list[DocumentKey] | None, Parameter(max_length=200)] = None,
    view: Literal["public", "workspace", "metrics"] = "public",
):
    return catalog.stable_read(w, lambda: catalog.page(w, number, metadata, space, references or [], view=view))


def personal_shelf(kind: Literal["最近", "お気に入り"], w: Wiki = W):
    return catalog.stable_read(w, lambda: activity.shelf(w, kind))


def change_shelf(key: str, body: ShelfChange, w: Wiki = W):
    return activity.bookmark(w, key, body)


def doc_read(
    key: str,
    workspace: bool = False,
    revision: DocumentKey | None = None,
    source: Literal["検索"] | None = None,
    w: Wiki = W,
):
    return w.read(key, workspace, revision=revision, source=source)


def download(
    key: str,
    name: str,
    workspace: bool = False,
    revision: DocumentKey | None = None,
    purpose: Literal["download", "cover"] = "download",
    w: Wiki = W,
):
    item = w.read(key, workspace, name, revision=revision, purpose=purpose)
    return Response(
        content=base64.b64decode(item["data"]),
        media_type="application/octet-stream",
        headers={
            "Cache-Control": "private, no-store",
            "Content-Disposition": "attachment; filename*=UTF-8''" + quote(item["name"], safe=""),
        },
    )


def revision(key: str, body: office.Revision, w: Wiki = W):
    return w.revise(key, body.model_dump())


def office_file(key: str, body: office.OfficeCommand, response: Response, w: Wiki = W):
    response.headers["Cache-Control"] = "private, no-store"
    return office.handle(w, key, body)


def vote(key: str, body: Vote, w: Wiki = W):
    return w.vote(key, body.revision, body.accept, body.expected, body.reason, body.stage_id)


def metrics(key: str, start: date | None = None, end: date | None = None, by_group: bool = False, w: Wiki = W):
    return w.metrics(key, start=start, end=end, by_group=by_group)


def audit(key: str, start: date | None = None, end: date | None = None, w: Wiki = W):
    return w.metrics(key, detail=True, start=start, end=end)


def register(app: FastAPI):
    app.add_api_route(
        "/api/documents", doc_new, methods=["POST"], status_code=201, response_model=docs_out.NewDocument
    )
    app.add_api_route(
        "/api/documents/{key}/settings",
        doc_settings,
        methods=["PUT"],
        response_model=docs_out.DocumentRecord,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/documents/{key}/approval-preview",
        approval_preview,
        methods=["POST"],
        response_model=gov_out.ApprovalPreview,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/documents",
        documents,
        methods=["GET"],
        response_model=list[docs_out.DocumentSummary],
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/catalog", catalog_page, methods=["GET"], response_model=docs_out.CatalogPage, responses=CONFLICT
    )
    app.add_api_route(
        "/api/shelf",
        personal_shelf,
        methods=["GET"],
        response_model=list[docs_out.DocumentSummary],
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/shelf/{key}", change_shelf, methods=["PUT"], response_model=docs_out.Favorite, responses=CONFLICT
    )
    app.add_api_route(
        "/api/documents/{key}",
        doc_read,
        methods=["GET"],
        response_model=docs_out.DocumentVersion,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/documents/{key}/attachments/{name}",
        download,
        methods=["GET"],
        response_class=Response,
        description="取得の都度閲覧権限を確認します。権限取消が確定すると次の取得から拒否します。取得済みのコピーは回収できません。",
        responses={
            200: {"content": {"application/octet-stream": {"schema": {"type": "string", "format": "binary"}}}},
            **CONFLICT,
        },
    )
    app.add_api_route(
        "/api/documents/{key}/office",
        office_file,
        methods=["POST"],
        response_model=office.OfficeResult,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/documents/{key}/revisions",
        revision,
        methods=["POST"],
        status_code=201,
        response_model=docs_out.DocumentRecord,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/documents/{key}/votes",
        vote,
        methods=["POST"],
        response_model=docs_out.DocumentRecord,
        responses=CONFLICT,
    )
    app.add_api_route("/api/documents/{key}/metrics", metrics, methods=["GET"], response_model=docs_out.Metrics)
    app.add_api_route(
        "/api/documents/{key}/audit", audit, methods=["GET"], response_model=list[docs_out.AuditEvent]
    )
