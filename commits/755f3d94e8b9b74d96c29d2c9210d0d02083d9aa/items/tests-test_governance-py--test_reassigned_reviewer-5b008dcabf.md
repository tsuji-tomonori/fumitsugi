# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L198 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '51f5b9a1f5da702271cfa1d5d38d6fb8959293f6da6f7c3c800c471b38f577d0', 'document': '1116508c962b461bbaaffb24eef9d84a', 'author': 'reader', 'time': '2026-12-24T15:50:31.817886+00:00', ...}] and True)
L202 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
