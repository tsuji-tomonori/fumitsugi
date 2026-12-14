# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L177 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'f469bafe08d53076ba4d08d2736478d4fd4ebfa64368719bb98aaa5a475b715a', 'document': '6802c71c14d64f01b1c5a0b09979d8f6', 'author': 'reader', 'time': '2026-12-14T21:00:51.073297+00:00', ...}] and True)
L181 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
