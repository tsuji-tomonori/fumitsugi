# 所属・役職による自動承認と部署への委任を設定し、上位の必須承認と所属変更を反映できる。

検査項目 `tests/test_governance.py::test_conditional_approval`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 閲覧承認を委任する部署を選択してください。
期待した例外 Problem → 承認先に部署かプロジェクトを指定してください。
L244 req["steps"] == ["admin"] → ['admin'] == ['admin']
L247 delegated["steps"] == ["admin", dept["id"]] → ['admin', 'f8...eba2ec85f542'] == ['admin', 'f8...eba2ec85f542']
L249 wiki.request_access(d["id"])["steps"] == ["admin", "project_leader"] → ['admin', 'project_leader'] == ['admin', 'project_leader']
L254 wiki.listing()[0]["requires_request"] → True
L255 wiki.access_requests()[0]["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
L261 wiki.reviews_route(d, delegated, "access_steps") → True
L266 ticket["groups"] == [dept["id"]] → ['f879996aef4...eba2ec85f542'] == ['f879996aef4...eba2ec85f542']
L268 audit["command"]["target"] == "manager" → 'manager' == 'manager'
L270 not wiki.reviews_route(d, delegated, "access_steps") → not False
L272 wiki.reviews_route(d, delegated, "access_steps") → True
L273 wiki.row("access", delegated["id"]) == delegated → {'id': '339e9...0+00:00', ...} == {'id': '339e9...0+00:00', ...}
```
