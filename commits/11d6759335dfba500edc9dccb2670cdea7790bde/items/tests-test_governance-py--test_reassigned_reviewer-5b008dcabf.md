# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '4dd9875c7985a1229f540b04fa358f33e32b9e010fa1e6d2595a77ee2f96cde7', 'document': 'd420e9f29ea94af2b84b7dc8cfe965a9', 'author': 'reader', 'steps': ['9a6b4f2eab224bd388abccfbba661aad'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
