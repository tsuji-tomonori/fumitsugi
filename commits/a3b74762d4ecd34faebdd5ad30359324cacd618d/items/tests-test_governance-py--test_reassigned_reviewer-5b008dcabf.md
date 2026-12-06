# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'b67843841fe4ac335c090f2f8dd2b0afad9d7725acebc0ffb412d0f404b59d89', 'document': '79e68a53fa3142f4956138690ac17cc7', 'author': 'reader', 'steps': ['a2fccb578fbb4e3d98fc0a023247f8a7'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
