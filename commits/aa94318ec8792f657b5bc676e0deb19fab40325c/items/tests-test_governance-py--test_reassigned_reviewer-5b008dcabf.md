# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '2909e9ff3f96f431baa9ac5ae1c15653f1c76391b508407e1a78285d63861bac', 'document': '35f0de8b4aff40c6ac55f3ee0a16d40c', 'author': 'reader', 'steps': ['b9fdd9adb08c44afb5723999f02744c5'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
