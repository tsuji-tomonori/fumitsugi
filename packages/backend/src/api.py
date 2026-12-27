"""文書ポータルAPI。

入出力：HTTP要求と認証済み利用者を受け取り、文書や承認の操作結果を返す。
副作用：更新系の操作は文書・承認状態・監査履歴を保存する。
"""

import base64
import hmac
import json
import os
from datetime import date, datetime
from typing import Annotated, Literal
from urllib.parse import quote
from uuid import UUID

from fastapi import Depends, FastAPI, Header, Path, Request
from fastapi import Query as Parameter
from fastapi.responses import JSONResponse, Response

from packages.agent.src.candidates import rank_keys, section_key
from packages.agent.src.retrieval import extract
from packages.backend.src import (
    activity,
    catalog,
    directory,
    insights,
    messages,
    native_evidence,
    organization_changes,
    outbox,
    spreadsheet,
)
from packages.backend.src.browser_session import COOKIE, origin_allowed, proof
from packages.backend.src.event_log import Operation, emit, failure_kind, scope, session_id
from packages.backend.src.operations import api_result
from packages.backend.src.responses import documents as docs_out
from packages.backend.src.responses import governance as gov_out
from packages.backend.src.responses import knowledge as know_out
from packages.backend.src.responses.common import CONFLICT, ErrorDetail
from packages.backend.src.responses.security import session_contract
from packages.backend.src.reviews import Reviews
from packages.backend.src.schemas import (
    CUSTOM_METADATA_KEY,
    AccessVote,
    AnswerQuery,
    ApprovalPreview,
    Bulletin,
    ConfirmChange,
    Document,
    DocumentKey,
    Evaluation,
    ExpectedGeneration,
    Group,
    InquiryAction,
    Invitation,
    MetadataField,
    OrganizationChange,
    PersonalDraft,
    ProfileUpdate,
    PublicationControl,
    Query,
    Revision,
    RouteSettings,
    Rule,
    ShelfChange,
    Vote,
)
from packages.backend.src.wiki import Problem, Wiki
from packages.database.src.store import Conflict, Objects, transaction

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


def jwt_claims(request: Request):
    return (
        request.scope.get("aws.event", {})
        .get("requestContext", {})
        .get("authorizer", {})
        .get("jwt", {})
        .get("claims", {})
    )


def principal(request: Request):
    claims = jwt_claims(request)
    if not claims.get("sub") or claims.get("token_use") != "access":
        raise Problem(401, "ログインが必要です。")
    scheme, _, access = request.headers.get("authorization", "").partition(" ")
    signed = request.cookies.get(COOKIE, "")
    if (
        scheme.lower() != "bearer"
        or not access
        or not signed
        or not hmac.compare_digest(signed.encode(), proof(access).encode())
    ):
        raise Problem(401, "再度ログインしてください。")
    raw = claims.get("cognito:groups", [])
    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except ValueError:
            raw = raw.strip("[]").replace(",", " ").split()
    return claims["sub"], "auditors" in raw, "admins" in raw


def session(request: Request, actor=Depends(principal)):
    pattern = request.scope["route"].path_format
    paged_read = request.method == "GET" and pattern in {
        "/api/catalog",
        "/api/documents",
        "/api/notices",
        "/api/messages",
        "/api/shelf",
        "/api/access-requests",
        "/api/groups",
        "/api/groups/{key}/members",
        "/api/profile",
    }
    handoff = (
        paged_read
        or pattern in {"/api/search", "/api/answers"}
        or (
            request.method == "GET"
            and pattern in {"/api/documents/{key}", "/api/documents/{key}/attachments/{name}", "/api/profile"}
        )
    )
    handoff = handoff or (request.method == "GET" and pattern == "/api/documents/{key}/versions/{revision}")
    read_only_preview = pattern == "/api/documents/{key}/approval-preview"
    with transaction(
        write=not handoff and not read_only_preview and (request.method != "GET" or "/documents/" in pattern)
    ) as db:
        wiki = Wiki(db, Objects(), *actor)

        initial_admin = wiki.admin

        def reload_role():
            roles = organization_changes.administrators(db)
            if wiki.me in roles.get("disabled", []):
                raise Problem(403, "このアカウントの利用は停止されています。")
            wiki.admin = roles["roles"].get(wiki.me, initial_admin)

        def renew():
            if paged_read:
                db.renew_read(write=False)
            else:
                db.renew_read()
            reload_role()

        reload_role()
        if handoff:
            wiki.refresh = renew
        yield wiki
    if wiki.pending:
        outbox.dispatch(wiki.pending)
    elif pattern == "/api/me":
        outbox.recover()


W = Depends(session, scope="function")


@app.get("/api/me", response_model=gov_out.Identity, response_model_exclude_none=True)
def me(w: Wiki = W, catalog: bool = False):
    return {
        "subject": w.me,
        "auditor": w.auditor,
        "admin": w.admin,
        "approval_graph_enabled": True if os.environ.get("FUMITSUGI_APPROVAL_GRAPH_ENABLED") == "1" else None,
        "native_spreadsheets": True if spreadsheet.native_enabled() else None,
        **({"catalog_paging": True, "catalog_views": True} if catalog else {}),
    }


@app.get(
    "/api/profile",
    response_model=gov_out.OwnProfileContact,
    responses={200: {"headers": {"Cache-Control": {"schema": {"const": "private, no-store"}}}}, **CONFLICT},
)
def my_profile(request: Request, response: Response, contact: bool = False, w: Wiki = W):
    response.headers["Cache-Control"] = "private, no-store"
    if not contact:
        return catalog.stable_read(w, lambda: directory.own_profile(w))
    address = directory.verified_contact(w, jwt_claims(request).get("username"))
    # 外部確認中に利用停止が確定していれば、連絡先を含む応答は返さない。
    w.refresh()
    return catalog.stable_read(w, lambda: directory.own_profile(w)) | {
        "contact_status": "確認済み" if address else "未確認",
        "verified_contact": address,
    }


@app.put("/api/profile", response_model=gov_out.OwnProfile, responses=CONFLICT)
def save_profile(body: ProfileUpdate, w: Wiki = W):
    return directory.own_profile(w, body)


@app.get("/api/metadata", response_model=list[gov_out.FieldDefinition])
def metadata(w: Wiki = W):
    return list(w.fields().values())


@app.put("/api/metadata/{key}", response_model=gov_out.FieldDefinition, responses=CONFLICT)
def configure_metadata(
    key: Annotated[str, Path(pattern=rf"^(部署|プロジェクト|{CUSTOM_METADATA_KEY})$")],
    body: MetadataField,
    w: Wiki = W,
):
    return w.configure("field", key, body.model_dump())


@app.get("/api/approval-policy", response_model=gov_out.Policy)
def approval_policy(w: Wiki = W):
    if not w.admin:
        raise Problem(403, "管理者権限が必要です。")
    return w.policy()


@app.put("/api/approval-policy", response_model=gov_out.Policy, responses=CONFLICT)
def set_policy(body: RouteSettings, w: Wiki = W):
    return w.configure("policy", "workflow", body.model_dump())


@app.get("/api/access-requests", response_model=list[gov_out.AccessTask], responses=CONFLICT)
def requests(w: Wiki = W):
    return catalog.stable_read(w, w.access_requests)


@app.post(
    "/api/documents/{key}/access-requests",
    status_code=201,
    response_model=gov_out.AccessRequest,
    responses=CONFLICT,
)
def request_access(key: str, w: Wiki = W):
    return w.request_access(key)


@app.post("/api/access-requests/{key}/votes", response_model=gov_out.AccessRequest, responses=CONFLICT)
def access_vote(key: str, body: AccessVote, w: Wiki = W):
    return w.access_vote(key, body.expected, body.accept, body.reason, body.stage_id)


@app.post("/api/access-requests/{key}/withdrawal", response_model=gov_out.AccessRequest, responses=CONFLICT)
def withdraw_access(key: str, body: ExpectedGeneration, w: Wiki = W):
    return w.withdraw_access(key, body.expected)


@app.post("/api/documents/{key}/withdrawal", response_model=docs_out.DocumentRecord, responses=CONFLICT)
def withdraw_publication(key: str, body: ExpectedGeneration, w: Wiki = W):
    return w.withdraw_publication(key, body.expected)


@app.post("/api/access-requests/{key}/revocation", response_model=gov_out.AccessRequest, responses=CONFLICT)
def revoke_access(key: str, body: ExpectedGeneration, w: Wiki = W):
    return w.revoke_access(key, body.expected)


@app.get("/api/groups", response_model=list[gov_out.VisibleGroup], responses=CONFLICT)
def groups(w: Wiki = W):
    return catalog.stable_read(w, w.groups)


@app.post("/api/organization-changes/preview", response_model=gov_out.ChangeImpact)
def preview_change(body: OrganizationChange, w: Wiki = W):
    return organization_changes.preview(w, body)


@app.post("/api/organization-changes", response_model=gov_out.ChangeAudit, responses=CONFLICT)
def commit_change(body: ConfirmChange, w: Wiki = W):
    return organization_changes.apply(w, body.change, body.receipt)


@app.post("/api/invitations", status_code=201, response_model=gov_out.Profile, responses=CONFLICT)
def invite_member(body: Invitation, w: Wiki = W):
    return directory.invite(w, body)


@app.get("/api/groups/{key}/members", response_model=list[gov_out.Membership], responses=CONFLICT)
def group_members(
    key: str,
    w: Wiki = W,
    limit: Annotated[int | None, Parameter(ge=1, le=100)] = None,
    offset: Annotated[int, Parameter(ge=0)] = 0,
):
    return catalog.stable_read(w, lambda: directory.roster(w, key, limit, offset))


@app.post("/api/groups", status_code=201, response_model=gov_out.GroupRecord)
def group_new(body: Group, w: Wiki = W):
    return w.group(body.model_dump())


@app.put("/api/groups/{key}", response_model=gov_out.GroupRecord, responses=CONFLICT)
def group_edit(key: str, body: Group, w: Wiki = W):
    return w.group(body.model_dump(), key)


@app.post("/api/documents", status_code=201, response_model=docs_out.NewDocument)
def doc_new(body: Document, w: Wiki = W):
    doc = w.document(body.model_dump())
    return {**doc, "publication_plan": w.publication_plan(doc)}


def document_settings_values(body: Document):
    return body.model_dump(exclude_unset=True) | {
        "viewers": body.viewers,
        "steps": body.model_dump()["steps"],
        "expected": body.expected,
    }


@app.put("/api/documents/{key}/settings", response_model=docs_out.DocumentRecord, responses=CONFLICT)
def doc_settings(key: str, body: Document, w: Wiki = W):
    return w.document(document_settings_values(body), key)


@app.post("/api/documents/{key}/approval-preview", response_model=gov_out.ApprovalPreview, responses=CONFLICT)
def approval_preview(key: str, body: ApprovalPreview, w: Wiki = W):
    return w.approval_preview(key, body.applicant, document_settings_values(body.settings))


@app.get("/api/documents", response_model=list[docs_out.DocumentSummary], responses=CONFLICT)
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


@app.get("/api/catalog", response_model=docs_out.CatalogPage, responses=CONFLICT)
def catalog_page(
    w: Wiki = W,
    number: Annotated[int, Parameter(ge=0, le=99999999)] = 0,
    metadata: str = "",
    space: str = "",
    references: Annotated[list[DocumentKey] | None, Parameter(max_length=200)] = None,
    view: Literal["public", "workspace", "metrics"] = "public",
):
    return catalog.stable_read(w, lambda: catalog.page(w, number, metadata, space, references or [], view=view))


@app.get("/api/shelf", response_model=list[docs_out.DocumentSummary], responses=CONFLICT)
def personal_shelf(kind: Literal["最近", "お気に入り"], w: Wiki = W):
    return catalog.stable_read(w, lambda: activity.shelf(w, kind))


@app.put("/api/shelf/{key}", response_model=docs_out.Favorite, responses=CONFLICT)
def change_shelf(key: str, body: ShelfChange, w: Wiki = W):
    return activity.bookmark(w, key, body)


@app.get("/api/documents/{key}", response_model=docs_out.DocumentVersion, responses=CONFLICT)
def doc_read(
    key: str,
    workspace: bool = False,
    revision: DocumentKey | None = None,
    source: Literal["検索"] | None = None,
    w: Wiki = W,
):
    return w.read(key, workspace, revision=revision, source=source)


@app.get(
    "/api/documents/{key}/attachments/{name}",
    response_class=Response,
    description="取得の都度閲覧権限を確認します。権限取消が確定すると次の取得から拒否します。取得済みのコピーは回収できません。",
    responses={
        200: {"content": {"application/octet-stream": {"schema": {"type": "string", "format": "binary"}}}},
        **CONFLICT,
    },
)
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


@app.post(
    "/api/documents/{key}/revisions", status_code=201, response_model=docs_out.DocumentRecord, responses=CONFLICT
)
def revision(key: str, body: Revision, w: Wiki = W):
    return w.revise(key, body.model_dump())


@app.post("/api/documents/{key}/votes", response_model=docs_out.DocumentRecord, responses=CONFLICT)
def vote(key: str, body: Vote, w: Wiki = W):
    return w.vote(key, body.revision, body.accept, body.expected, body.reason, body.stage_id)


@app.get("/api/documents/{key}/metrics", response_model=docs_out.Metrics)
def metrics(key: str, start: date | None = None, end: date | None = None, by_group: bool = False, w: Wiki = W):
    return w.metrics(key, start=start, end=end, by_group=by_group)


@app.get("/api/documents/{key}/audit", response_model=list[docs_out.AuditEvent])
def audit(key: str, start: date | None = None, end: date | None = None, w: Wiki = W):
    return w.metrics(key, detail=True, start=start, end=end)


@app.get("/api/activity", response_model=list[docs_out.Activity])
def activity_list(scope: Literal["self", "organization"] = "self", w: Wiki = W):
    return activity.history(w, scope)


@app.get("/api/activity/{trace}", response_model=list[docs_out.Activity])
def activity_detail(trace: UUID, scope: Literal["self", "organization"] = "self", w: Wiki = W):
    return activity.history(w, scope, str(trace))


@app.post(
    "/api/activity/{trace}/inquiries",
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


@app.get("/api/inquiries", response_model=list[docs_out.Inquiry])
def operator_inbox(w: Wiki = W):
    return activity.inbox(w)


@app.get("/api/inquiry-threads", response_model=list[docs_out.InquiryThread])
def inquiry_threads(w: Wiki = W):
    return activity.threads(w)


@app.post("/api/inquiry-threads/{key}", response_model=docs_out.InquiryThread, responses=CONFLICT)
def inquiry_action(key: str, body: InquiryAction, w: Wiki = W):
    return activity.transition(w, key, body)


def matches(w, query, document=None):
    scores = {}
    sections = list(w.evidence_sections(scores, document))
    permitted = {section_key(section): section for section in sections}
    ranked = rank_keys(query, sections, scores)
    return [permitted[key] for key in dict.fromkeys(ranked) if key in permitted]


@app.post("/api/search", response_model=list[know_out.Citation], response_model_exclude_none=True)
def search(body: Query, w: Wiki = W):
    hits = matches(w, body.query)[:20]
    return [public_hit(hit) for hit in current_hits(w, hits)]


def public_hit(hit):
    return {key: value for key, value in hit.items() if key not in ("_native_stamp", "_indexed_text")}


def verified_index_hits(w, hits):
    # 索引は順位の候補にすぎない。引用する版だけの原本を一度読んで表示本文を照合する。
    sources = {}
    for hit in hits:
        if not hit.get("_indexed_text"):
            yield hit
            continue
        key = hit["document"], hit["revision"]
        if key not in sources:
            doc = w.db.get("doc", key[0])
            rev = w.db.get("rev", key[1])
            source = None
            if doc and w.visible(doc) and native_evidence.fixed_publication(doc, rev):
                body, _ = native_evidence.available(w.objects, rev)
                if body is not None:
                    source = native_evidence.public_text(body["sections"])
            sources[key] = source
        sections = sources[key]
        section = hit["section"]
        if sections is not None and 1 <= section <= len(sections):
            original = sections[section - 1]
            if (original["heading"], original["text"]) == (hit["heading"], hit["text"]):
                yield hit


def current_hits(w, hits):
    hits = list(verified_index_hits(w, hits))
    if w.refresh:
        w.refresh()
    permitted = {}
    for key in dict.fromkeys(hit["document"] for hit in hits):
        doc = w.db.get("doc", key)
        if doc and w.visible(doc) and doc["published"]:
            permitted[(key, doc["published"])] = doc
    w.db.prefetch("rev", (revision for _, revision in permitted))
    result = []
    for hit in hits:
        doc = permitted.get((hit["document"], hit["revision"]))
        if doc is None:
            continue
        rev = w.db.get("rev", hit["revision"])
        if not native_evidence.fixed_publication(doc, rev):
            continue
        if "_native_stamp" in hit and (rev.get("spreadsheet_digest"), rev.get("native_derivation")) != hit.get(
            "_native_stamp"
        ):
            continue
        result.append(hit)
    return result


@app.post("/api/answers", response_model=know_out.Answer, response_model_exclude_none=True)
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


@app.get("/api/usage", response_model=list[docs_out.Usage])
def usage_summary(start: date | None = None, end: date | None = None, w: Wiki = W):
    return insights.report(w, start, end)


@app.get("/api/audit-records", response_model=docs_out.AuditPage, responses=CONFLICT)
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


@app.post("/api/audit-export", response_model=list[docs_out.ExportedEvent], responses=CONFLICT)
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


@app.get("/api/documents/{key}/personal-draft", response_model=docs_out.DraftLookup)
def draft_read(key: str, w: Wiki = W):
    return dict(draft=w.personal_draft(key))


@app.put("/api/documents/{key}/personal-draft", response_model=docs_out.SavedDraft, responses=CONFLICT)
def draft_store(key: str, body: PersonalDraft, w: Wiki = W):
    return w.personal_draft(key, body)


@app.get("/api/documents/{key}/versions", response_model=list[docs_out.PublishedVersion])
def public_history(key: str, w: Wiki = W):
    return w.published_versions(key)


@app.get(
    "/api/documents/{key}/versions/{revision}",
    response_model=docs_out.ArchivedVersion,
    responses=CONFLICT,
    description="編集権限と実際の公開履歴を確認し、固定された旧版本文・表計算だけを返す。通常の閲覧・添付の旧版リンクは許可しない。",
)
def archived_version(key: str, revision: DocumentKey, w: Wiki = W):
    return w.archive(key, revision)


@app.post("/api/documents/{key}/publication", response_model=docs_out.DocumentRecord, responses=CONFLICT)
def publication_control(key: str, body: PublicationControl, w: Wiki = W):
    return w.control(key, body)


@app.get("/api/messages", response_model=docs_out.Feed, responses=CONFLICT)
def messages_list(w: Wiki = W):
    return catalog.stable_read(w, lambda: messages.feed(w))


@app.put("/api/messages/{key}/read", response_model=docs_out.Feed)
def read_message(key: str, w: Wiki = W):
    return messages.feed(w, key)


@app.post("/api/bulletins", response_model=docs_out.BulletinPreview, responses=CONFLICT)
def send_bulletin(body: Bulletin, w: Wiki = W):
    return messages.bulletin(w, body)


@app.get("/api/notices", response_model=list[docs_out.DocumentSummary], responses=CONFLICT)
def notices(w: Wiki = W, limit: Annotated[int | None, Parameter(ge=1, le=100)] = None, after: str = ""):
    return catalog.stable_read(w, lambda: w.page(limit, after, notices=True))


@app.get("/api/rules", response_model=list[know_out.RuleRecord])
def rules(w: Wiki = W):
    return Reviews(w).rules()


@app.post("/api/rules", status_code=201, response_model=know_out.RuleRecord)
def new_rule(body: Rule, w: Wiki = W):
    return Reviews(w).rule(body.model_dump())


@app.post("/api/rules/{key}/approve", response_model=know_out.RuleRecord, responses=CONFLICT)
def approve_rule(key: str, w: Wiki = W):
    return Reviews(w).approve(key)


@app.post("/api/rules/{key}/reviews", status_code=201, response_model=know_out.ReviewRecord)
def evaluate(key: str, body: Evaluation, w: Wiki = W):
    return Reviews(w).evaluate(key, body.model_dump()["facts"])


@app.get("/api/reviews/{key}", response_model=know_out.ReviewRecord)
def replay(key: str, w: Wiki = W):
    return Reviews(w).replay(key)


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
