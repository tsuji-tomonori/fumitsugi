# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '62993015d012ab02c0832a936340d228b8719ac9ec5e5467d8967bc24e3bb85d', 'document': 'da33a8f907654ac7ad322c43a0cc8101', 'author': 'reader', 'steps': ['05c935d3e9134ba8b5183d2ddf61737d'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
