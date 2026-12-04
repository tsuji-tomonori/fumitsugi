# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'c9474bed0506d9c29a8aaf492465e70c97d0f14ea9b410f6fe8701050880d3d7', 'document': 'cb30304188e8477382714d9f4ee56c6c', 'author': 'reader', 'steps': ['f53e89b98abb4fa59af9ce39fd120c0c'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
