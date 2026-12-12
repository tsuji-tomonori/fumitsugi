# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'a86d452528d42ed0c7b3fa81450415b8c7e80032c2c7f414f1d47be6f6112019', 'document': 'e5d5a435fe624092bd7766f16b0a35a2', 'author': 'reader', 'steps': ['344215bcf5e3413a804aab9ed6fc4b97'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
