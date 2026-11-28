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
