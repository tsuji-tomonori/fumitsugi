# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L198 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'df60a2ad00e5cfb0be81e7ade6104798e30946acbb388f50acd964db2a1581f4', 'document': '3e992792739747f2a16bc2f77abbda73', 'author': 'reader', 'time': '2026-12-15T05:45:28.736231+00:00', ...}] and True)
L202 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
