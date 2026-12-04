# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'd5d970177b45e28cb6526c09b21f68770f84c0c6fc1a124047b86a0cf167f610', 'document': 'be6a2af8ee7c4ca2a6872b8221ffa338', 'author': 'reader', 'steps': ['d47f455621b148a69b54870e16a47410'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
