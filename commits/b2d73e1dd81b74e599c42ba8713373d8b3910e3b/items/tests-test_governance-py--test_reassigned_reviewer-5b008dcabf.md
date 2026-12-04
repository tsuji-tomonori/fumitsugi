# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '68e07d88ca73cdcc291d32022d9ef7f9ca2098a5df19ea9edce7b7877302907a', 'document': 'c4955d95dac4494685d5c643b41c61d9', 'author': 'reader', 'steps': ['7a537cc7a37a409b8e5aeb4281c530bf'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
