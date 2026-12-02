import base64
import hmac
import json
import os
from typing import Annotated
from urllib.parse import quote

from fastapi import Depends, FastAPI, Path, Request
from fastapi.responses import JSONResponse, Response

from packages.agent.src.embeddings import similar
from packages.agent.src.retrieval import extract
from packages.backend.src.operations import api_result
from packages.backend.src.reviews import Reviews
from packages.backend.src.schemas import (
    AccessVote,
    Document,
    Evaluation,
    ExpectedGeneration,
    Group,
    MetadataField,
    Query,
    Revision,
    RouteSettings,
    Rule,
    Vote,
)
from packages.backend.src.wiki import Problem, Wiki
from packages.database.src.store import Conflict, Objects, transaction

app = FastAPI(
    title="文継",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
    responses={401: {"description": "ログインが必要です。"}},
)


@app.exception_handler(Problem)
async def problem(_, exc):
    return JSONResponse({"detail": str(exc)}, status_code=exc.code)


@app.exception_handler(Conflict)
async def conflict(_, exc):
    return JSONResponse({"detail": "同時に更新されました。再読み込みしてください。"}, status_code=409)


def principal(request: Request):
    claims = (
        request.scope.get("aws.event", {})
        .get("requestContext", {})
        .get("authorizer", {})
        .get("jwt", {})
        .get("claims", {})
    )
    if not claims.get("sub") or claims.get("token_use") != "access":
        raise Problem(401, "ログインが必要です。")
    raw = claims.get("cognito:groups", [])
    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except ValueError:
            raw = raw.strip("[]").replace(",", " ").split()
    return claims["sub"], "auditors" in raw, "admins" in raw


def session(request: Request, actor=Depends(principal)):
    with transaction(write=request.method != "GET" or "/documents/" in request.url.path) as db:
        yield Wiki(db, Objects(), *actor)


W = Depends(session, scope="function")


@app.get("/api/me")
def me(actor=Depends(principal)):
    return {"subject": actor[0], "auditor": actor[1], "admin": len(actor) > 2 and actor[2]}


@app.get("/api/metadata")
def metadata(w: Wiki = W):
    return list(w.fields().values())


@app.put("/api/metadata/{key}")
def configure_metadata(
    key: Annotated[str, Path(pattern=r"^(部署|プロジェクト|[a-z][a-z0-9-]{0,62})$")],
    body: MetadataField,
    w: Wiki = W,
):
    return w.configure("field", key, body.model_dump())


@app.get("/api/approval-policy")
def approval_policy(w: Wiki = W):
    if not w.admin:
        raise Problem(403, "管理者権限が必要です。")
    return w.policy()


@app.put("/api/approval-policy")
def set_policy(body: RouteSettings, w: Wiki = W):
    return w.configure("policy", "workflow", body.model_dump())


@app.get("/api/access-requests")
def requests(w: Wiki = W):
    return w.access_requests()


@app.post("/api/documents/{key}/access-requests", status_code=201)
def request_access(key: str, w: Wiki = W):
    return w.request_access(key)


@app.post("/api/access-requests/{key}/votes")
def access_vote(key: str, body: AccessVote, w: Wiki = W):
    return w.access_vote(key, body.expected, body.accept)


@app.post("/api/access-requests/{key}/revocation")
def revoke_access(key: str, body: ExpectedGeneration, w: Wiki = W):
    return w.revoke_access(key, body.expected)


@app.get("/api/groups")
def groups(w: Wiki = W):
    return w.groups()


@app.post("/api/groups", status_code=201)
def group_new(body: Group, w: Wiki = W):
    return w.group(body.model_dump())


@app.put("/api/groups/{key}")
def group_edit(key: str, body: Group, w: Wiki = W):
    return w.group(body.model_dump(), key)


@app.post("/api/documents", status_code=201)
def doc_new(body: Document, w: Wiki = W):
    return w.document(body.model_dump())


@app.put("/api/documents/{key}/settings")
def doc_settings(key: str, body: Document, w: Wiki = W):
    return w.document(
        body.model_dump(exclude_unset=True)
        | {"viewers": body.viewers, "steps": body.steps, "expected": body.expected},
        key,
    )


@app.get("/api/documents")
def documents(workspace: bool = False, metadata: str | None = None, w: Wiki = W):
    return w.listing(workspace, metadata)


@app.get("/api/documents/{key}")
def doc_read(key: str, workspace: bool = False, w: Wiki = W):
    return w.read(key, workspace)


@app.get("/api/documents/{key}/attachments/{name}")
def download(key: str, name: str, workspace: bool = False, w: Wiki = W):
    item = w.read(key, workspace, name)
    return Response(
        content=base64.b64decode(item["data"]),
        media_type="application/octet-stream",
        headers={"Content-Disposition": "attachment; filename*=UTF-8''" + quote(item["name"], safe="")},
    )


@app.post("/api/documents/{key}/revisions", status_code=201)
def revision(key: str, body: Revision, w: Wiki = W):
    return w.revise(key, body.model_dump())


@app.post("/api/documents/{key}/votes")
def vote(key: str, body: Vote, w: Wiki = W):
    return w.vote(key, body.revision, body.accept, body.expected)


@app.get("/api/documents/{key}/metrics")
def metrics(key: str, w: Wiki = W):
    return w.metrics(key)


@app.get("/api/documents/{key}/audit")
def audit(key: str, w: Wiki = W):
    return w.metrics(key, detail=True)


def matches(w, query):
    scores = {}
    sections = list(w.evidence_sections(scores))
    return similar(query, sections, scores)


@app.post("/api/search")
def search(body: Query, w: Wiki = W):
    return matches(w, body.query)[:20]


@app.post("/api/answers")
def answer(body: Query, w: Wiki = W):
    result = extract(body.query, matches(w, body.query))
    for hit in result["citations"]:
        w.event("回答参照", {"id": hit["document"]}, hit["revision"], section=hit["section"])
    return result


@app.get("/api/notices")
def notices(w: Wiki = W):
    visible = {d["revision"]: d for d in w.listing() if d["revision"]}
    return [visible[n["id"]] for n in w.db.rows("notice") if n["id"] in visible]


@app.get("/api/rules")
def rules(w: Wiki = W):
    return Reviews(w).rules()


@app.post("/api/rules", status_code=201)
def new_rule(body: Rule, w: Wiki = W):
    return Reviews(w).rule(body.model_dump())


@app.post("/api/rules/{key}/approve")
def approve_rule(key: str, w: Wiki = W):
    return Reviews(w).approve(key)


@app.post("/api/rules/{key}/reviews", status_code=201)
def evaluate(key: str, body: Evaluation, w: Wiki = W):
    return Reviews(w).evaluate(key, body.model_dump()["facts"])


@app.get("/api/reviews/{key}")
def replay(key: str, w: Wiki = W):
    return Reviews(w).replay(key)


def handler(event, context):
    from mangum import Mangum

    secret = os.environ["ORIGIN_SECRET"]
    if not hmac.compare_digest(event.get("headers", {}).get("x-fumitsugi-origin", ""), secret):
        return {"statusCode": 403, "body": ""}
    result = Mangum(app, lifespan="off")(event, context)
    api_result(event, context, result["statusCode"])
    return result
