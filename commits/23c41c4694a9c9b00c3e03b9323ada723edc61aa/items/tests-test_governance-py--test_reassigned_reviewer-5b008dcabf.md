# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': '15b00e73645f58df7476ed69c648077cfe33de5eb7a5681677749ede7790e849', 'document': 'cfdf3803433445dd9410ce65ac88ab9a', 'author': 'reader', 'time': '2026-12-13T03:11:54.939115+00:00', ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
