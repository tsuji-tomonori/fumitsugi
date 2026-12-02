# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'c498df5a21e9e39187f74055710b78fada4ec517959fa0b5e303b690c0cb10fa', 'document': 'f3eacfe24d65418a9e3b2d0c83b7c901', 'author': 'reader', 'steps': ['6845ccc77e5743fab187e9c099eef98a'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
