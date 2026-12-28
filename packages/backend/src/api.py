"""文書ポータルAPI。

入出力：HTTP要求と認証済み利用者を受け取り、文書や承認の操作結果を返す。
副作用：更新系の操作は文書・承認状態・監査履歴を保存する。
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from packages.backend.src.apis import (
    announcements,
    approvals,
    documents,
    inquiries,
    knowledge,
    organizations,
    profiles,
    publication,
    regulations,
    reports,
)
from packages.backend.src.authentication import principal
from packages.backend.src.browser_session import origin_allowed
from packages.backend.src.event_log import Operation, emit, failure_kind, scope, session_id
from packages.backend.src.operations import api_result
from packages.backend.src.responses.common import ErrorDetail
from packages.backend.src.responses.security import session_contract
from packages.backend.src.wiki import Problem
from packages.database.src.store import Conflict

__all__ = ["app", "handler", "principal"]

app = FastAPI(
    title="文継",
    servers=[{"url": "/"}],
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
    responses={401: {"model": ErrorDetail, "description": "ログインが必要です。"}},
)

app.openapi = session_contract(app.openapi, app.routes)


@app.exception_handler(Exception)
async def unexpected(_, exc):
    emit(Operation.API, 500, failure_kind(exc))
    return JSONResponse({"detail": "処理中に障害が発生しました。"}, status_code=500)


@app.exception_handler(Problem)
async def problem(_, exc):
    return JSONResponse({"detail": str(exc)}, status_code=exc.code)


@app.exception_handler(Conflict)
async def conflict(_, exc):
    return JSONResponse({"detail": "同時に更新されました。再読み込みしてください。"}, status_code=409)


profiles.register(app)
approvals.register(app)
organizations.register(app)
documents.register(app)
inquiries.register(app)
knowledge.register(app)
reports.register(app)
publication.register(app)
announcements.register(app)
regulations.register(app)


def handler(event, context):
    from mangum import Mangum

    if not origin_allowed(event):
        return {"statusCode": 403, "body": ""}
    with scope(context, session=session_id(event)):
        try:
            result = Mangum(app, lifespan="off")(event, context)
        except Exception:
            api_result(event, context, 500)
            raise
        api_result(event, context, result["statusCode"])
        return result
