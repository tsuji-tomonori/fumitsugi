# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L198 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'b12b05eada4744decbfb83200c6bfa8985ce6f1771dce1028b241d6f531cfddd', 'document': '8a1e92f5d2bf4d91ade718cb593e323e', 'author': 'reader', 'time': '2026-12-28T02:31:54.439568+00:00', ...}] and True)
L202 wiki.listing(True) == wiki.access_requests() == [] → [] == []
期待した例外 Problem → この操作を行う権限がありません。
```
