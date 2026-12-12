# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '74c12c86a3209567049af13dbc3d49100fac45295c5fcfd2c3e862282f771d56', 'document': '825f052a454c40daa3a163d0f5632920', 'author': 'reader', 'steps': ['8054aeec130940499d84c25c2df80bb2'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
