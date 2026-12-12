# 承認担当を変更すると、以前の担当者は作業版と閲覧申請の一覧を参照できなくなる。

検査項目 `tests/test_governance.py::test_reassigned_reviewer`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L163 wiki.access_requests() and wiki.read(d["id"], True)["progress"]["can_vote"] → ([{'id': 'b0375ede843d7d95f90ded88f1d7d0c8cf2995af86206c9d0e38f435f73d96ad', 'document': '13f8940bb32c4935b9cfddc5f02820b4', 'author': 'reader', 'time': '2026-12-12T05:38:17.739579+00:00', ...}] and True)
L167 wiki.listing(True) == wiki.access_requests() == [] → [] == []
```
