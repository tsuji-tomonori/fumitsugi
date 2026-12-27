# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L196 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '557270f4532f2e39b3c836ef38fc2275c898655f17afcc9ee7b5fd50fb241ded', 'document': 'd1f995dfdaea492e837761a258968711', 'author': 'reader', 'time': '2026-12-27T09:36:09.581343+00:00', ...}] and True)
L200 wiki.listing(True) == wiki.access_requests() == [] → [] == []
期待した例外 Problem → この操作を行う権限がありません。
```
