"""API・公開・索引で共有する、業務データを含まないログ項目と相関ID。"""

import hashlib
import json
import logging
from contextlib import contextmanager
from contextvars import ContextVar
from enum import StrEnum
from typing import Annotated
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class Operation(StrEnum):
    API = "api"
    PUBLICATION = "publication"
    INDEX = "index"


class Failure(StrEnum):
    APPLICATION = "処理"
    DATABASE = "データベース"
    TIMEOUT = "タイムアウト"
    DEPENDENCY = "外部依存"
    ASYNC = "非同期"


def failure_kind(exc):
    from botocore.exceptions import BotoCoreError, ClientError

    if isinstance(exc, TimeoutError):
        return Failure.TIMEOUT
    if type(exc).__module__.split(".")[0] in ("psycopg", "sqlite3"):
        return Failure.DATABASE
    if isinstance(exc, (BotoCoreError, ClientError, ConnectionError)):
        return Failure.DEPENDENCY
    return Failure.APPLICATION


class Event(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    operation: Operation = Field(title="処理", description="API処理・公開・索引の種別")
    trace: UUID = Field(title="要求相関ID", description="要求から公開と索引まで引き継ぐランダム識別子")
    requestId: UUID | None = Field(title="実行ID", description="このLambdaのAWSリクエストID")
    session: Annotated[str, StringConstraints(pattern=r"^[a-f0-9]{24}$")] | None = Field(
        title="認証セッション", description="同一利用者の同一認証系列だけを結び付けるハッシュ"
    )
    failure: Failure | None = Field(default=None, title="障害分類", description="通知に使用する障害種別")
    status: int = Field(
        ge=100, le=599, strict=True, title="結果", description="APIまたは処理結果に対応するHTTPステータス"
    )


active = ContextVar("request_trace", default=None)


def identifier(value):
    try:
        return UUID(str(value))
    except ValueError:
        return None


def session_id(event):
    claims = event.get("requestContext", {}).get("authorizer", {}).get("jwt", {}).get("claims", {})
    subject, origin = claims.get("sub"), claims.get("origin_jti")
    if not all(isinstance(v, str) and v for v in (subject, origin)):
        return None
    return hashlib.sha256(json.dumps([subject, origin], separators=(",", ":")).encode()).hexdigest()[:24]


@contextmanager
def scope(context=None, *, trace=None, session=None):
    request_id = identifier(getattr(context, "aws_request_id", None))
    data = Event(
        operation=Operation.API,
        trace=identifier(trace) or request_id or uuid4(),
        requestId=request_id,
        session=session,
        status=200,
    )
    token = active.set(data)
    try:
        yield data
    finally:
        active.reset(token)


def emit(operation, status, failure=None):
    data = active.get()
    if data is None:
        with scope():
            return emit(operation, status, failure)
    record = Event(**(data.model_dump() | {"operation": operation, "status": status, "failure": failure}))
    logging.getLogger(__name__).log(logging.ERROR if status >= 500 else logging.INFO, record.model_dump_json())
    return record
