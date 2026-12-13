# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '6184aa3d5530fb5f942eaede962437d710327dd71d0f1647c8baab0fa4e87d0f', 'document': '27181787b8c441fdb3c8f368bde28510', 'author': 'reader', 'time': '2026-12-13T13:11:43.654817+00:00', ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
