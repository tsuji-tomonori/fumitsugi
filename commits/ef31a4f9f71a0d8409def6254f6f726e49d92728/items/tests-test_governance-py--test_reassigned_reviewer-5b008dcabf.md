# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '1f3167c59038550cf728d2c4bd820eb8115686378b5cc1edd514b3fff033a3f9', 'document': '0e819b660edd49adacff5ad9da05a7ab', 'author': 'reader', 'steps': ['ee8fbcc8038349a3a3075dba609602ff'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
