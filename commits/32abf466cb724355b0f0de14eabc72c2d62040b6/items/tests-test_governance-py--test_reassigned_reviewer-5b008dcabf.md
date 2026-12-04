# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '813a90344fc05c42dcd38c2e7afec9852df893a55432b180906577dceba69242', 'document': '8b1b3b213f0646e7aec4a76d0c4232b0', 'author': 'reader', 'steps': ['c28a19a5f4304596907b0c567f330bc0'], ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
