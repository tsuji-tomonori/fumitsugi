# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'e8ff400b0a570d2ba020731d6effc98ef2a264101ea81cacaf00c92f4ae57e32', 'document': 'd9f14c7d790342d9a4288679fd0e59db', 'author': 'reader', 'steps': ['a2e07ee37ad244e79df648463b40182b'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
