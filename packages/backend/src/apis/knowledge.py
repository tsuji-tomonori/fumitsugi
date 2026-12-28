"""検索と出典付き回答のHTTP操作。"""

from fastapi import FastAPI

from packages.agent.src.retrieval import extract
from packages.backend.src import activity
from packages.backend.src.authentication import W
from packages.backend.src.core.citations import current_hits, matches, public_hit
from packages.backend.src.responses import knowledge as know_out
from packages.backend.src.schemas import (
    AnswerQuery,
    Query,
)
from packages.backend.src.wiki import Wiki


def search(body: Query, w: Wiki = W):
    hits = matches(w, body.query)[:20]
    return [public_hit(hit) for hit in current_hits(w, hits)]


def answer(body: AnswerQuery, w: Wiki = W):
    result = extract(body.query, matches(w, body.query, body.document))
    if current_hits(w, result["citations"]) != result["citations"]:
        result = extract(body.query, [])
    for hit in result["citations"]:
        w.event(
            "回答参照",
            {"id": hit["document"]},
            hit["revision"],
            section=hit["section"],
            **({"native": hit["native"]} if hit.get("native") else {}),
        )
    return {**result, "citations": [public_hit(hit) for hit in result["citations"]], **activity.answer_receipt(w)}


def register(app: FastAPI):
    app.add_api_route(
        "/api/search",
        search,
        methods=["POST"],
        response_model=list[know_out.Citation],
        response_model_exclude_none=True,
    )
    app.add_api_route(
        "/api/answers", answer, methods=["POST"], response_model=know_out.Answer, response_model_exclude_none=True
    )
