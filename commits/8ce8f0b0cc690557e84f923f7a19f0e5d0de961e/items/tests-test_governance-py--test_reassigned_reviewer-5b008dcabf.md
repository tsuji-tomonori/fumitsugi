# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L198 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'f5db5d2f5da03eb153a13b32a51e67363681453b9b15526fd66d45ff917c4ae6', 'document': 'd95de8c307324f96806b5dce4a1ef3ce', 'author': 'reader', 'time': '2026-12-28T03:51:45.218313+00:00', ...}] and True)
L202 wiki.listing(True) == wiki.access_requests() == [] → [] == []
期待した例外 Problem → この操作を行う権限がありません。
```
