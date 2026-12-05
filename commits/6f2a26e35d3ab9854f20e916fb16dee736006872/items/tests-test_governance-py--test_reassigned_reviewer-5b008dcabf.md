# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '908e52b8425bd9532f76b48e467d569cd12592ffc8a8ebb3781fc6e416d5ccb6', 'document': 'f51fc16766624379896aabea9c442d05', 'author': 'reader', 'steps': ['974b9d5e5b874a30b5e5272967a83f4c'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
