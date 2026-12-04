# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'aecefae50dea94006879a2310c7aa442b98a9fc23848b03d4b1d2cb1733ee3d9', 'document': '8035a580d1fe4428922507d66a3dfb4c', 'author': 'reader', 'steps': ['60042014b7394968bd9fa376ed0840e2'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
