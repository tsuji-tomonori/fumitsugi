# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'b1bfb1843816137577e43a7956330ec47a62b6ffde6d656347a61408388f5e2b', 'document': 'd12acb19666d42f481637412a39dd666', 'author': 'reader', 'time': '2026-12-14T10:12:21.180716+00:00', ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
