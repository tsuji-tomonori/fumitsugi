# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L198 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '6d092edcb23027361a045f136f4c02bcb753f45b8531bd32b3c2751320c0fdff', 'document': 'ec1e7569da5448beb11aa437fdc470e1', 'author': 'reader', 'time': '2026-12-30T09:54:58.312499+00:00', ...}] and True)
L202 wiki.listing(True) == wiki.access_requests() == [] → [] == []
期待した例外 Problem → この操作を行う権限がありません。
```
