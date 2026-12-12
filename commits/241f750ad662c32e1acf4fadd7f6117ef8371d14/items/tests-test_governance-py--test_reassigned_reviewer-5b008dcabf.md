# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '3e4897baa9b103d428a9ff15d391b3cfa284326a1d529eff7b903dfdf28f106a', 'document': '49d8785ea1994ff4bd05ec70fcd6a0c2', 'author': 'reader', 'steps': ['08034d5f8bb641f8b291fa0e62a52e7f'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
