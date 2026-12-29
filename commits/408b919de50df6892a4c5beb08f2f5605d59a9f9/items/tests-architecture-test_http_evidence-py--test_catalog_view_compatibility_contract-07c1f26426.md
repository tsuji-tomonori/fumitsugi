# 一覧の旧API利用者・新API利用者の契約を、生成OpenAPIから独立した期待値と照合する。

検査項目 `tests/architecture/test_http_evidence.py::test_catalog_view_compatibility_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1699 len(routes) == 58 and routes["GET", "/api/catalog"] is None → (58 == 58 and None is None)
L1700 routes["GET", "/api/me"] is None → None is None
L1701 len(CATALOG_VIEW_RECEIPTS) == 23 → 23 == 23
期待した例外 ValueError → 新旧一覧の互換・権限境界のHTTP検査が未登録です。
期待した例外 ValueError → 一覧viewの公開既定値・任意指定・選択肢の契約が変更されています。
期待した例外 ValueError → 一覧viewの公開既定値・任意指定・選択肢の契約が変更されています。
期待した例外 ValueError → 一覧viewの公開既定値・任意指定・選択肢の契約が変更されています。
期待した例外 ValueError → 一覧の承認待ち件数の任意・整数応答契約が変更されています。
期待した例外 ValueError → 一覧の承認待ち件数の任意・整数応答契約が変更されています。
期待した例外 ValueError → 一覧能力の任意・真値限定の応答契約が変更されています: catalog_paging
期待した例外 ValueError → 一覧能力の任意・真値限定の応答契約が変更されています: catalog_paging
期待した例外 ValueError → 一覧能力の任意・真値限定の応答契約が変更されています: catalog_views
期待した例外 ValueError → 一覧能力の任意・真値限定の応答契約が変更されています: catalog_views
```
