# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '7b89ce86a402df7aaf36f9c2ee7a288c4f41e3ff19a69b59f11946a24e8bd53b', 'document': 'a11611d8a91e402baf40e1588569e2d6', 'author': 'reader', 'steps': ['92a1ebcec61643348880843cfaac36d3'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
