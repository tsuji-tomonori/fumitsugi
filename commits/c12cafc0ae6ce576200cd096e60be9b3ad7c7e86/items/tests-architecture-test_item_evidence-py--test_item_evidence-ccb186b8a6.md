# レビュー担当者は結果・画像が欠けた項目や別ケースの結果を検出できる。

検査項目 `tests/architecture/test_item_evidence.py::test_item_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
期待した例外 ValueError → コマンドまたは観測結果がありません。tests/test_api.py::test_portal_journey
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_item_evidence0/screenshots/document.png'
期待した例外 ValueError → 収集したケースと実行結果が一致しません。['tests/test_api.py::test_portal_journey[別の入力]']
L48 "GET /api/me → HTTP 401" in body → 'GET /api/me → HTTP 401' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [....md)\n\n#### 実行コマンド\n\n```sh\npython -m pytest\n```\n\n#### 実行した検査式・期待値と観測結果\n\n```text\nGET /api/me → HTTP 401\n```\n'
期待した例外 ValueError → 項目の本文と実行証跡が一致しません。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/items/tests-test_api-py--test_portal_journey-3a81329485.md
期待した例外 ValueError → 項目の本文と実行証跡が一致しません。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/items/tests-test_api-py--test_portal_journey-3a81329485.md
期待した例外 ValueError → 操作後のPNG画像が不正です。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/screenshots/document.png
````
