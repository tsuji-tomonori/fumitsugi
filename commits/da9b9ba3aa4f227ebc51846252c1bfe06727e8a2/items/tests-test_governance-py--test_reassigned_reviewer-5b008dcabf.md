# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'd9fa568faa2b5644a3b7026d8b88a91879516afbfe5f4e33b1de22c7102096fb', 'document': '6fb13632a4fa4b0ea432af4651546a9e', 'author': 'reader', 'steps': ['6d5c41a31d8942cd9cc617554b44d2be'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
