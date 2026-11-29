# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L162 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'ad3b463a1a1a1b24c30f19dd83944ffbb78e9bb36521079f9aaf9779d98cee66', 'document': 'ebfab76895b840968f2f354e11ea21b9', 'author': 'reader', 'steps': ['59c2fff254b54647b0783c145e417e8a'], ...}] and True)
L166 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
