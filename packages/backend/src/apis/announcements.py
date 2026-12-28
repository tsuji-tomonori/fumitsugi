"""連絡と通知のHTTP操作。"""

from typing import Annotated

from fastapi import FastAPI
from fastapi import Query as Parameter

from packages.backend.src import (
    catalog,
    messages,
)
from packages.backend.src.authentication import W
from packages.backend.src.responses import documents as docs_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.schemas import Bulletin
from packages.backend.src.wiki import Wiki


def messages_list(w: Wiki = W):
    return catalog.stable_read(w, lambda: messages.feed(w))


def read_message(key: str, w: Wiki = W):
    return messages.feed(w, key)


def send_bulletin(body: Bulletin, w: Wiki = W):
    return messages.bulletin(w, body)


def notices(w: Wiki = W, limit: Annotated[int | None, Parameter(ge=1, le=100)] = None, after: str = ""):
    return catalog.stable_read(w, lambda: w.page(limit, after, notices=True))


def register(app: FastAPI):
    app.add_api_route(
        "/api/messages", messages_list, methods=["GET"], response_model=docs_out.Feed, responses=CONFLICT
    )
    app.add_api_route("/api/messages/{key}/read", read_message, methods=["PUT"], response_model=docs_out.Feed)
    app.add_api_route(
        "/api/bulletins",
        send_bulletin,
        methods=["POST"],
        response_model=docs_out.BulletinPreview,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/notices", notices, methods=["GET"], response_model=list[docs_out.DocumentSummary], responses=CONFLICT
    )
