"""下書き・公開履歴と掲載停止のHTTP操作。"""

from fastapi import FastAPI

from packages.backend.src.authentication import W
from packages.backend.src.responses import documents as docs_out
from packages.backend.src.responses.common import CONFLICT
from packages.backend.src.schemas import (
    DocumentKey,
    PersonalDraft,
    PublicationControl,
)
from packages.backend.src.wiki import Wiki


def draft_read(key: str, w: Wiki = W):
    return dict(draft=w.personal_draft(key))


def draft_store(key: str, body: PersonalDraft, w: Wiki = W):
    return w.personal_draft(key, body)


def public_history(key: str, w: Wiki = W):
    return w.published_versions(key)


def archived_version(key: str, revision: DocumentKey, w: Wiki = W):
    return w.archive(key, revision)


def publication_control(key: str, body: PublicationControl, w: Wiki = W):
    return w.control(key, body)


def register(app: FastAPI):
    app.add_api_route(
        "/api/documents/{key}/personal-draft", draft_read, methods=["GET"], response_model=docs_out.DraftLookup
    )
    app.add_api_route(
        "/api/documents/{key}/personal-draft",
        draft_store,
        methods=["PUT"],
        response_model=docs_out.SavedDraft,
        responses=CONFLICT,
    )
    app.add_api_route(
        "/api/documents/{key}/versions",
        public_history,
        methods=["GET"],
        response_model=list[docs_out.PublishedVersion],
    )
    app.add_api_route(
        "/api/documents/{key}/versions/{revision}",
        archived_version,
        methods=["GET"],
        response_model=docs_out.ArchivedVersion,
        responses=CONFLICT,
        description="編集権限と実際の公開履歴を確認し、固定された旧版本文・表計算だけを返す。通常の閲覧・添付の旧版リンクは許可しない。",
    )
    app.add_api_route(
        "/api/documents/{key}/publication",
        publication_control,
        methods=["POST"],
        response_model=docs_out.DocumentRecord,
        responses=CONFLICT,
    )
