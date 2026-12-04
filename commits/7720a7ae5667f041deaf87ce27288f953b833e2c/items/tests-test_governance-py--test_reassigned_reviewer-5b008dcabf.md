# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'fe8e680be5b89c5b97e523788bca38b2bc3f0d3454cb57e948932e07a5c5b383', 'document': 'e0dd7ab1e1514da6990e22c95ad318b3', 'author': 'reader', 'steps': ['8c43108cf2904df886eec4f3ab31c4b7'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
