# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '6ba268a9b9b3315a0b762ad6fe5dc391c22c7f50f48c72ffe39f9a741f090c89', 'document': '5ba984c566374b659fcf2d7a905469b7', 'author': 'reader', 'steps': ['e44d23f6e40d4fff8f062b346c8c31a2'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
