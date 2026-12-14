# レビュー担当者はHTTP検査と関連画面を往復でき、結果・画像・対応の欠落を検出できる。

検査項目 `tests/architecture/test_item_evidence.py::test_item_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
期待した例外 ValueError → コマンドまたは観測結果がありません。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 画面と結び付けたケースのHTTP実測がありません。tests/test_demo.py::test_screen_link
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_item_evidence0/screenshots/document.png'
期待した例外 ValueError → 収集したケースと実行結果が一致しません。['tests/test_api.py::test_portal_journey[別の入力]']
L81 f"[公開文書]({shot})" in body and "別の合成データ" in body → ('[公開文書](browser-document-62d4ea540f.md)' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [...onse.status_code == 401 → 401 == 401\n```\n\n#### 関連する実ブラウザーの画面（別の合成データ）\n\n- [公開文書](browser-document-62d4ea540f.md)\n' and '別の合成データ' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧]
L82 f"]({page.name})" in shot_body → '](tests-test_api-py--test_portal_journey-3a81329485.md)' in '# 公開文書\n\n![公開文書](../screenshots/document.png)\n\n#### 関連するHTTP検査（別の合成データ）\n\n- [API呼出：`test_portal_journey`](tests-test_api-py--test_portal_journey-3a81329485.md)\n'
L83 "GET /api/me → HTTP 401" in body and "件数：期待 5 ／ 実測 5" in body → ('GET /api/me → HTTP 401' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [...onse.status_code == 401 → 401 == 401\n```\n\n#### 関連する実ブラウザーの画面（別の合成データ）\n\n- [公開文書](browser-document-62d4ea540f.md)\n' and '件数：期待 5 ／ 実測 5' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧](../assur
期待した例外 ValueError → 項目の本文と実行証跡が一致しません。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/items/tests-test_api-py--test_portal_journey-3a81329485.md
期待した例外 ValueError → 項目の本文と実行証跡が一致しません。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/items/tests-test_api-py--test_portal_journey-3a81329485.md
期待した例外 ValueError → 項目の本文と実行証跡が一致しません。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/items/browser-document-62d4ea540f.md
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 操作と画面の対応に受入テストの重複があります。
期待した例外 ValueError → 操作後のPNG画像が不正です。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/screenshots/document.png
````
