# 所属・役職による自動承認と部署への委任を設定し、上位の必須承認と所属変更を反映できる。

検査項目 `tests/test_governance.py::test_conditional_approval`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L208 req["steps"] == ["admin"] → ['admin'] == ['admin']
L210 wiki.request_access(d["id"])["steps"] == ["admin", dept["id"]] → ['admin', '9f...a863e0f62d6b'] == ['admin', '9f...a863e0f62d6b']
L212 wiki.request_access(d["id"])["steps"] == ["admin", "project_leader"] → ['admin', 'project_leader'] == ['admin', 'project_leader']
L217 wiki.listing()[0]["requires_request"] → True
L218 wiki.access_requests()[0]["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
```
