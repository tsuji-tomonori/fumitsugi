# 登録したすべてのHTTP操作は本人確認を通り、OpenAPIに一意に掲載される。

検査項目 `tests/architecture/test_api.py::test_api_routes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L15 routes → [APIRoute(path='/api/me', name='me', methods=['GET']), APIRoute(path='/api/profile', name='my_profile', methods=['GET'...igure_metadata', methods=['PUT']), APIRoute(path='/api/approval-policy', name='approval_policy', methods=['GET']), ...]
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L19 isinstance(route, APIRoute) → True
L20 route.path.startswith("/api/") → True
L21 route.endpoint.__module__.startswith("packages.backend.") → True
L22 requires_principal(route.dependant) → True
L25 len(set(operations)) == len(operations) → 59 == 59
```
