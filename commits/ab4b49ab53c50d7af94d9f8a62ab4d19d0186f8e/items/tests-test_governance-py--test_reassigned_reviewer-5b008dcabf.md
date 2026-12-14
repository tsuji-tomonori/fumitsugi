# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L177 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '585f5358f8d9a97ebee9205ad6e535bd9df0e535018d51b6de5db7f1dccba4dd', 'document': 'a5615af7b8974e4cb6e65252aef4f617', 'author': 'reader', 'time': '2026-12-14T20:36:59.500698+00:00', ...}] and True)
L181 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
