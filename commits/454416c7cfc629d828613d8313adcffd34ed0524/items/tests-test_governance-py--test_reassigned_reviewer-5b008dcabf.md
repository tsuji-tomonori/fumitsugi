# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'be986ede710913489c459cc131eebf95765ca4decf6b90484e92d0f05436b3bb', 'document': 'a33bd813965a491eac7f05f1f032f76a', 'author': 'reader', 'steps': ['f8214c24f4d440a3b42592e07a175139'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
