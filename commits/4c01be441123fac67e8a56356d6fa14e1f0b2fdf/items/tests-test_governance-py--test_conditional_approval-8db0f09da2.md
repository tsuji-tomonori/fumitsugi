# 所属・役職による自動承認と部署への委任を設定し、上位の必須承認と所属変更を反映できる。

検査項目 `tests/test_governance.py::test_conditional_approval`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L209 req["steps"] == ["admin"] → ['admin'] == ['admin']
L211 wiki.request_access(d["id"])["steps"] == ["admin", dept["id"]] → ['admin', 'eb...8897355ebd9b'] == ['admin', 'eb...8897355ebd9b']
L213 wiki.request_access(d["id"])["steps"] == ["admin", "project_leader"] → ['admin', 'project_leader'] == ['admin', 'project_leader']
L218 wiki.listing()[0]["requires_request"] → True
L219 wiki.access_requests()[0]["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
```
