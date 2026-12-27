# 所属・役職による自動承認と部署への委任を設定し、上位の必須承認と所属変更を反映できる。

検査項目 `tests/test_governance.py::test_conditional_approval`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 閲覧承認を委任する部署を選択してください。
期待した例外 Problem → 承認先に部署かプロジェクトを指定してください。
L242 req["steps"] == ["admin"] → ['admin'] == ['admin']
L245 delegated["steps"] == ["admin", dept["id"]] → ['admin', '61...f81077f55b44'] == ['admin', '61...f81077f55b44']
L247 wiki.request_access(d["id"])["steps"] == ["admin", "project_leader"] → ['admin', 'project_leader'] == ['admin', 'project_leader']
L252 wiki.listing()[0]["requires_request"] → True
L253 wiki.access_requests()[0]["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
L259 wiki.reviews_route(d, delegated, "access_steps") → True
L264 ticket["groups"] == [dept["id"]] → ['61ca6894e67...f81077f55b44'] == ['61ca6894e67...f81077f55b44']
L266 audit["command"]["target"] == "manager" → 'manager' == 'manager'
L268 not wiki.reviews_route(d, delegated, "access_steps") → not False
L270 wiki.reviews_route(d, delegated, "access_steps") → True
L271 wiki.row("access", delegated["id"]) == delegated → {'id': 'bf666...2+00:00', ...} == {'id': 'bf666...2+00:00', ...}
```
