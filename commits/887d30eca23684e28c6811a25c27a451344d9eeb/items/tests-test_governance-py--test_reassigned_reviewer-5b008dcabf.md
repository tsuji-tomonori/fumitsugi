# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '10e1c88f92338ac5344bc38931c6ae61e98fe675cc1b3cc2dbbd724eb6a68e7c', 'document': '59deb9238b1f48c5ae50c5cc9ec192dd', 'author': 'reader', 'steps': ['95731a019f094356bea098722e9cda1f'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
