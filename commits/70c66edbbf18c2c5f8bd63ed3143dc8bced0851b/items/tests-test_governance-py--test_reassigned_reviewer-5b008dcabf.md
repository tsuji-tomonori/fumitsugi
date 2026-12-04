# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '25730340d66281e0e1586b0c93f3702c195909e80c1f0e664ff08c65e629c499', 'document': '3a919f71ac254bb6ab18a54bdb6565e7', 'author': 'reader', 'steps': ['9092e62e5da042acb0c9154a1ac34d31'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
