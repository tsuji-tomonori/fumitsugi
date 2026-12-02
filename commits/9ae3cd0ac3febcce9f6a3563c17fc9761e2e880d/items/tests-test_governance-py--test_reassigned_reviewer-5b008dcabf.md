# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '181cfa1299fe5ff7e8686e21e5151f00c071af196401cd1f0884043c3c5913ef', 'document': '1ba0e8947e44435fbe23c3105528f148', 'author': 'reader', 'steps': ['c5fc87be9daa4a8ca772eb0f0f60e86b'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
