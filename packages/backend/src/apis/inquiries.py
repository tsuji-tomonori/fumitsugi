"""利用履歴と問い合わせのHTTP操作。"""

from typing import Annotated, Literal
from uuid import UUID

from fastapi import FastAPI, Header, Request

from packages.backend.src import activity
from packages.backend.src.authentication import W
from packages.backend.src.responses import documents as docs_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.schemas import InquiryAction
from packages.backend.src.wiki import Problem, Wiki


def activity_list(scope: Literal["self", "organization"] = "self", w: Wiki = W):
    return activity.history(w, scope)


def activity_detail(trace: UUID, scope: Literal["self", "organization"] = "self", w: Wiki = W):
    return activity.history(w, scope, str(trace))


def submit_inquiry(
    trace: UUID,
    request: Request,
    scope: Literal["self", "organization"] = "self",
    w: Wiki = W,
    answer_proof: Annotated[
        str | None,
        Header(
            alias="X-Fumitsugi-Answer",
            description="回答から発行された受付情報。誤った証明値や他人の値は履歴不存在として扱います。",
        ),
    ] = None,
):
    if request.headers.get("transfer-encoding") or request.headers.get("content-length", "0") != "0":
        raise Problem(422, "本文は受け付けません。")
    return activity.inquire(w, str(trace), scope, answer_proof)


def operator_inbox(w: Wiki = W):
    return activity.inbox(w)


def inquiry_threads(w: Wiki = W):
    return activity.threads(w)


def inquiry_action(key: str, body: InquiryAction, w: Wiki = W):
    return activity.transition(w, key, body)


def register(app: FastAPI):
    app.add_api_route("/api/activity", activity_list, methods=["GET"], response_model=list[docs_out.Activity])
    app.add_api_route(
        "/api/activity/{trace}", activity_detail, methods=["GET"], response_model=list[docs_out.Activity]
    )
    app.add_api_route(
        "/api/activity/{trace}/inquiries",
        submit_inquiry,
        methods=["POST"],
        response_model=docs_out.Inquiry,
        description="問い合わせ本文は受け付けません。履歴のない回答からは本人用の受付情報が必要です。",
        openapi_extra={
            "x-answer-proof": {
                "scope": "self",
                "bound_to": ["subject", "trace"],
                "invalid_status": 404,
                "request_body": False,
            }
        },
    )
    app.add_api_route("/api/inquiries", operator_inbox, methods=["GET"], response_model=list[docs_out.Inquiry])
    app.add_api_route(
        "/api/inquiry-threads", inquiry_threads, methods=["GET"], response_model=list[docs_out.InquiryThread]
    )
    app.add_api_route(
        "/api/inquiry-threads/{key}",
        inquiry_action,
        methods=["POST"],
        response_model=docs_out.InquiryThread,
        responses=CONFLICT,
    )
