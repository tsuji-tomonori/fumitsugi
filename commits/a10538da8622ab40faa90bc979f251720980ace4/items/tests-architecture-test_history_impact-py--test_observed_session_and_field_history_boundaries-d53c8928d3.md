# 実公開OpenAPIの認証契約と入力訂正の実関数を独立観測し、要件影響の明示候補を保つ。

検査項目 `tests/architecture/test_history_impact.py::test_observed_session_and_field_history_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1355 "security" not in raw → 'security' not in {'openapi': '3.1.0', 'info': {'title': '文継', 'version': '0.1.0'}, 'servers': [{'url': '/'}], 'paths': {'/api/me': {'ge...: True, 'schema': {...}}], 'requestBody': {'required': True, 'content': {'application/json': {...}}}, ...}}, ...}, ...}
L1357 wrapped == app.openapi() → {'openapi': '...}}, ...}, ...} == {'openapi': '...}}, ...}, ...}
L1358 wrapped["security"] == [{"accessToken": [], "browserSession": []}] → [{'accessToke...Session': []}] == [{'accessToke...Session': []}]
L1359 wrapped["components"]["securitySchemes"]["browserSession"]["in"] == "cookie" → 'cookie' == 'cookie'
L1360 all(
        row["x-fumitsugi-permission"] and {"403", "404", "500", "503"} <= row["responses"].keys()
        for operations in wrapped["paths"].values()
        for row in operations.values()
    ) → True
期待した例外 ValueError → 権限定義とAPIの差分: ['replay']
L1404 events == [("inline", "title")] and len(buttons) == 2 and not summary.hidden and state["dirty"] → ([('inline', 'title')] == [('inline', 'title')]
L1405 edit_attributes == {"data-dirty": "true"} → {'data-dirty': 'true'} == {'data-dirty': 'true'}
L1409 events == [("inline", "title"), ("description", "title", False)] → [('inline', '...itle', False)] == [('inline', '...itle', False)]
L1410 [button.dataset.field for button in buttons] == ["other"] and not summary.hidden → (['other'] == ['other']
L1414 events == [("inline", "other"), ("description", "other", False)] and not buttons and summary.hidden → ([('inline', '...ther', False)] == [('inline', '...ther', False)]
L1420 not events and not state["dirty"] and not edit_attributes and summary.hidden → (not [] and not False and not {} and True)
```
