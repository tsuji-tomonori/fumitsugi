# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '23b4c054ee57339f6c3bc0a0df7619c8665a50a2f7379991482cb4ba7d83e22e', 'document': '4157715fd61b479396a63bdc8fda40fe', 'author': 'reader', 'time': '2026-12-13T00:11:30.688078+00:00', ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
