"""規程と判定の再現のHTTP操作。"""

from fastapi import FastAPI

from packages.backend.src.authentication import W
from packages.backend.src.responses import knowledge as know_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.reviews import Reviews
from packages.backend.src.schemas import (
    Evaluation,
    Rule,
)
from packages.backend.src.wiki import Wiki


def rules(w: Wiki = W):
    return Reviews(w).rules()


def new_rule(body: Rule, w: Wiki = W):
    return Reviews(w).rule(body.model_dump())


def approve_rule(key: str, w: Wiki = W):
    return Reviews(w).approve(key)


def evaluate(key: str, body: Evaluation, w: Wiki = W):
    return Reviews(w).evaluate(key, body.model_dump()["facts"])


def replay(key: str, w: Wiki = W):
    return Reviews(w).replay(key)


def register(app: FastAPI):
    app.add_api_route("/api/rules", rules, methods=["GET"], response_model=list[know_out.RuleRecord])
    app.add_api_route(
        "/api/rules", new_rule, methods=["POST"], status_code=201, response_model=know_out.RuleRecord
    )
    app.add_api_route(
        "/api/rules/{key}/approve",
        approve_rule,
        methods=["POST"],
        response_model=know_out.RuleRecord,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/rules/{key}/reviews",
        evaluate,
        methods=["POST"],
        status_code=201,
        response_model=know_out.ReviewRecord,
    )
    app.add_api_route("/api/reviews/{key}", replay, methods=["GET"], response_model=know_out.ReviewRecord)
