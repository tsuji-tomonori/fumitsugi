# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'd8e447fc72c2b3e238a40e2e70980fafcb1c1c463dc3fe9d2c1c4bc8b27dcf71', 'document': '6bff69631c2c4394b0b142435adef679', 'author': 'reader', 'steps': ['917eb2e50f774ac6bea5f1b799726c5a'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
