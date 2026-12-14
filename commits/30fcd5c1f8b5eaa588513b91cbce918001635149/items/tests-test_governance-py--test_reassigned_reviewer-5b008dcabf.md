# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L177 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'd2e3f21409787f1a2ad123ac5c41168185d2f04b6327b4661da72946d5d7fff7', 'document': '56a048ed90634c64ab6d2592041ed218', 'author': 'reader', 'time': '2026-12-14T19:32:03.347269+00:00', ...}] and True)
L181 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
