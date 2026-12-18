# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L198 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '068ec9b763f194534b52f67bad231c139dae0fa11bb4b48691b3fa8c46a6e180', 'document': '123b2adea42e4de080a32f5d6a4adff4', 'author': 'reader', 'time': '2026-12-18T08:09:38.395232+00:00', ...}] and True)
L202 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
