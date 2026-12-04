# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '186317f45277bfb27c3483201048d77c455656af365b41f124fa6eba321aa71f', 'document': 'cbd8ba022d3b423a98eac62b4d5a5b5a', 'author': 'reader', 'steps': ['4db3f1d52fae4b23aee9b5202442fbf3'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
