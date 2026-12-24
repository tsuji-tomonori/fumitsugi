"""公開経路の実体と生成したOpenAPIを照合する。"""

from fastapi.routing import APIRoute

from packages.backend.src.api import app, principal


def requires_principal(dependant):
    return dependant.call is principal or any(requires_principal(child) for child in dependant.dependencies)


def test_api_routes():
    """登録したすべてのHTTP操作は本人確認を通り、OpenAPIに一意に掲載される。"""
    routes = app.routes
    assert routes
    paths = app.openapi()["paths"]
    operations = []
    for route in routes:
        assert isinstance(route, APIRoute), route.path
        assert route.path.startswith("/api/"), route.path
        assert route.endpoint.__module__.startswith("packages.backend."), route.path
        assert requires_principal(route.dependant), route.path
        for method in route.methods:
            operations.append(paths[route.path_format][method.lower()]["operationId"])
    assert len(set(operations)) == len(operations)


def test_response_schema_contract(expected_error):
    """JSON応答と添付のバイナリ契約を登録し、誤った成功応答と未登録の操作を拒否する。"""
    from fastapi import FastAPI
    from fastapi.exceptions import ResponseValidationError
    from fastapi.testclient import TestClient

    from packages.backend.src.browser_session import COOKIE
    from packages.backend.src.responses.governance import Identity
    from packages.tools.ci.gates import catalog, public_operations, validate_registry

    spec = app.openapi()
    assert spec["servers"] == [{"url": "/"}]
    assert spec["security"] == [{"accessToken": [], "browserSession": []}]
    assert spec["components"]["securitySchemes"]["browserSession"]["name"] == COOKIE
    for route in app.routes:
        for method in route.methods:
            response = spec["paths"][route.path][method.lower()]["responses"][str(route.status_code or 200)][
                "content"
            ]
            if route.path.endswith("/attachments/{name}"):
                assert response["application/octet-stream"]["schema"]["format"] == "binary"
            else:
                schema = response["application/json"]["schema"]
                if schema.get("type") == "array":
                    schema = schema["items"]
                name = schema["$ref"].rsplit("/", 1)[1]
                assert spec["components"]["schemas"][name]["required"]
    fixture = FastAPI(openapi_url=None, docs_url=None, redoc_url=None)

    @fixture.get("/api/example", response_model=Identity)
    def invalid():
        return {"subject": "検証", "admin": "誤った形式", "auditor": False}

    with expected_error(ResponseValidationError):
        TestClient(fixture).get("/api/example")
    from pydantic import ValidationError

    from packages.backend.src.responses.common import ErrorDetail, Output
    from packages.backend.src.responses.knowledge import Answer, NativeCitation, ReviewRecord

    # 実応答型の委譲先Pydanticを通して厳密な型、列挙と旧応答の可変項目を独立に確認する。
    assert Output.model_validate({"extra": "保持"}).model_dump() == {"extra": "保持"}
    assert ErrorDetail.model_validate({"detail": "状態が変化しました。"}).model_dump() == {
        "detail": "状態が変化しました。"
    }
    for invalid in ({"detail": 2}, {"detail": "失敗", "private": "秘密"}):
        with expected_error(ValidationError):
            ErrorDetail.model_validate(invalid)
    native = {
        "kind": "pivot",
        "table": "t",
        "sheet": "s",
        "row": 1,
        "column": 2,
        "source_sheet": "sheet1",
        "source_sheet_name": "明細",
        "source_range": "A1:B2",
    }
    assert NativeCitation.model_validate(native).model_dump()["source_sheet_name"] == "明細"
    for altered in ({"kind": "unknown"}, {"row": "1"}, {"column": True}):
        with expected_error(ValidationError):
            NativeCitation.model_validate(native | altered)
    quote = {
        "document": "doc",
        "revision": "v1",
        "number": 1,
        "title": "手順",
        "section": 1,
        "heading": "明細",
        "text": "2000",
        "native": native,
    }
    answer = {
        "request_id": "trace",
        "inquiry_proof": "proof",
        "answer": "2000",
        "citations": [quote],
        "status": "引用",
    }
    assert Answer.model_validate(answer).model_dump()["citations"][0]["native"]["sheet"] == "s"
    with expected_error(ValidationError):
        Answer.model_validate(answer | {"status": "推測"})
    record = {
        "id": "r",
        "rule": "rule",
        "reviewer": "person",
        "time": "2026-12-25",
        "trace": [],
        "project": "p",
        "verdict": "根拠不足",
    }
    assert ReviewRecord.model_validate(record).verdict == "根拠不足"
    with expected_error(ValidationError):
        ReviewRecord.model_validate(record | {"verdict": "承認済み"})
    from packages.backend.src.responses.documents import ArchivedVersion, CatalogPage, DocumentVersion, SavedDraft
    from packages.backend.src.responses.governance import ChangeImpact, OwnProfileContact

    # 新旧画面の省略可能な型はNoneのみを除き、0・False・空の集合を勝手に欠測へ変えない。
    identity = {"subject": "reader", "auditor": False, "admin": False}
    assert Identity.model_validate(identity).model_dump(exclude_none=True) == identity
    enabled = identity | {"catalog_paging": True, "catalog_views": True, "native_spreadsheets": False}
    assert Identity.model_validate(enabled).model_dump(exclude_none=True) == enabled
    with expected_error(ValidationError):
        Identity.model_validate(identity | {"catalog_paging": False})
    listing = {"number": 1, "total": 0, "rows": [], "spaces": [], "work": False, "metrics": False, "permitted": []}
    assert CatalogPage.model_validate(listing).model_dump() == listing
    assert CatalogPage.model_validate(listing | {"pending_total": 0}).model_dump() == listing | {
        "pending_total": 0
    }
    with expected_error(ValidationError):
        CatalogPage.model_validate(listing | {"pending_total": "0"})
    change = {"receipt": "confirm", "generation": 1, "groups": [], "documents": [], "references": 0}
    assert ChangeImpact.model_validate(change).model_dump() == change
    extended = change | {
        "sole": [],
        "tickets": [],
        "pending": [],
        "reviews": [],
        "grants": [],
        "admin_possible": [],
        "admin_retained": "owner",
        "basis": "current",
        "profile_generation": 0,
    }
    assert ChangeImpact.model_validate(extended).model_dump() == extended
    profile = {"id": "reader", "name": "利用者", "display_name": "本人", "generation": 1}
    assert OwnProfileContact.model_validate(profile).model_dump() == profile
    assert (
        OwnProfileContact.model_validate(profile | {"contact_status": None, "verified_contact": None}).model_dump()
        == profile
    )
    assert OwnProfileContact.model_validate(profile | {"contact_status": "未確認"}).model_dump() == profile | {
        "contact_status": "未確認"
    }
    confirmed = profile | {"contact_status": "確認済み", "verified_contact": "reader@example.invalid"}
    assert OwnProfileContact.model_validate(confirmed).model_dump() == confirmed
    for invalid in (
        {"contact_status": "推測"},
        {"contact_status": "確認済み"},
        {"contact_status": "確認済み", "verified_contact": None},
        {"contact_status": "未確認", "verified_contact": "reader@example.invalid"},
        {"verified_contact": "reader@example.invalid"},
        {"contact_status": None, "verified_contact": "reader@example.invalid"},
        {"contact_status": "確認済み", "verified_contact": "not-an-address"},
        {"contact_status": "確認済み", "verified_contact": "a" * 254 + "@x.jp"},
        {"contact_status": "確認済み", "verified_contact": True},
        {"unregistered_private": "not-visible"},
    ):
        with expected_error(ValidationError):
            OwnProfileContact.model_validate(profile | invalid)
    max_address = "a" * 64 + "@" + "b" * 63 + "." + "c" * 63 + "." + "d" * 53 + ".invalid"
    bounded = profile | {"contact_status": "確認済み", "verified_contact": max_address}
    assert len(max_address) == 254 and OwnProfileContact.model_validate(bounded).model_dump() == bounded
    assert OwnProfileContact.model_validate(
        profile | {"contact_status": "未確認", "verified_contact": None}
    ).model_dump() == profile | {"contact_status": "未確認"}

    workbook = {"format_version": 1, "document": "a" * 32, "tables": [], "placements": []}
    revision = {
        "id": "v1",
        "document": "a" * 32,
        "title": "手順",
        "author": "owner",
        "created": "2026-12-25",
        "number": 1,
        "sections": [],
    }
    ordinary = revision | {"status": "公開済み", "attachments": [], "attachment_details": [], "metadata": {}}
    comparison = {
        "base": None,
        "base_number": None,
        "proposed": "v1",
        "reason": None,
        "changes": [],
        "spreadsheet_changes": [],
    }
    draft = {"title": "手順", "text": "初版", "reason": None, "expected": 0, "generation": 1}
    for model, data in ((DocumentVersion, ordinary), (ArchivedVersion, revision), (SavedDraft, draft)):
        assert "spreadsheet" not in model.model_validate(data).model_dump()
        version = model.model_validate(data | {"spreadsheet": workbook}).model_dump()
        assert (
            version["spreadsheet"]["document"] == revision["document"] and version["spreadsheet"]["tables"] == []
        )
        with expected_error(ValidationError):
            model.model_validate(data | {"spreadsheet": workbook | {"format_version": "1"}})
    assert "publication_comparison" not in DocumentVersion.model_validate(ordinary).model_dump()
    assert (
        DocumentVersion.model_validate(ordinary | {"publication_comparison": comparison}).model_dump()[
            "publication_comparison"
        ]
        == comparison
    )
    with expected_error(ValueError, match="公開操作"):
        validate_registry(catalog(), public_operations([*app.routes, *fixture.routes]))


def test_openapi_permission_inventory(expected_error):
    """全公開操作に権限を必須とし、順序を変えても同じ一覧を生成し、定義の欠落を検出する。"""
    from copy import deepcopy

    from packages.backend.src.responses.permissions import annotate
    from packages.tools.testing.permission_inventory import inventory

    spec = deepcopy(app.openapi())
    lines = inventory(spec)
    assert len(lines) == 4 + sum(len(methods) for methods in spec["paths"].values())
    assert inventory({**spec, "paths": dict(reversed(spec["paths"].items()))}) == lines
    spec["paths"]["/api/me"]["get"].pop("x-fumitsugi-permission")
    with expected_error(ValueError, match="権限定義"):
        inventory(spec)
    with expected_error(ValueError, match="差分"):
        annotate(spec, app.routes[:-1])
