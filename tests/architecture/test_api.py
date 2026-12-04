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
