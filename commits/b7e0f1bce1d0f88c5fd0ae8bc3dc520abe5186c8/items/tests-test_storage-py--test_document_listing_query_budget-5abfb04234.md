# 800件を超える公開文書と閲覧申請を複数の一括照会で読み、文書数に比例する個別SQLを防ぐ。

検査項目 `tests/test_storage.py::test_document_listing_query_budget`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L320 len(rows) == 805 and all(row["requires_request"] for row in rows) → (805 == 805 and True)
L321 len(selects) <= 11 → 9 <= 11
L326 any("INDEX" in row[-1] and "kind=? AND id=?" in row[-1] for row in plan) → True
```
