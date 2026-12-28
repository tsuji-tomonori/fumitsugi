"""利用状況と監査記録のHTTP操作。"""

from datetime import date, datetime
from typing import Annotated
from uuid import UUID

from fastapi import FastAPI
from fastapi import Query as Parameter

from packages.backend.src import insights
from packages.backend.src.authentication import W
from packages.backend.src.responses import documents as docs_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.wiki import Wiki


def usage_summary(start: date | None = None, end: date | None = None, w: Wiki = W):
    return insights.report(w, start, end)


def audit_records(
    start: date | None = None,
    end: date | None = None,
    trace: UUID | None = None,
    document: str | None = None,
    operation: str | None = None,
    as_of: datetime | None = None,
    snapshot: str | None = None,
    page: Annotated[int, Parameter(ge=1)] = 1,
    limit: Annotated[int, Parameter(ge=1, le=100)] = 50,
    w: Wiki = W,
):
    return insights.audit_page(w, start, end, trace, document, operation, as_of, snapshot, page, limit)


def audit_export(
    start: date | None = None,
    end: date | None = None,
    trace: UUID | None = None,
    document: str | None = None,
    operation: str | None = None,
    as_of: datetime | None = None,
    snapshot: str | None = None,
    w: Wiki = W,
):
    return insights.export(w, start, end, trace, document, operation, as_of, snapshot)


def register(app: FastAPI):
    app.add_api_route("/api/usage", usage_summary, methods=["GET"], response_model=list[docs_out.Usage])
    app.add_api_route(
        "/api/audit-records", audit_records, methods=["GET"], response_model=docs_out.AuditPage, responses=CONFLICT
    )
    app.add_api_route(
        "/api/audit-export",
        audit_export,
        methods=["POST"],
        response_model=list[docs_out.ExportedEvent],
        responses=CONFLICT,
    )
