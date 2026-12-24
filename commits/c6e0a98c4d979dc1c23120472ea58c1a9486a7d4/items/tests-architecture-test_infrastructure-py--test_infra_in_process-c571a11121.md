# 合成した実テンプレートから固定版・配備元を確かめ、不正な指定では合成を拒否する。

検査項目 `tests/architecture/test_infrastructure.py::test_infra_in_process`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L71 len(default.find_resources("AWS::Lambda::Version")) == 3 → 3 == 3
L77 api_default["FUMITSUGI_APPROVAL_GRAPH_FORMAT"] == "1" → '1' == '1'
L78 api_default["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] == "0" → '0' == '0'
L79 default.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"] == "null" → 'null' == 'null'
L80 default.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"] == "null" → 'null' == 'null'
L81 api_default["FUMITSUGI_NATIVE_SPREADSHEET_FORMAT"] == "1" → '1' == '1'
L82 api_default["FUMITSUGI_NATIVE_SPREADSHEETS"] == "0" → '0' == '0'
L94 api_active["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] == "1" → '1' == '1'
L95 json.loads(active.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"]) == floor → {'production_... 'version': 9} == {'version': 9...tion_run': 17}
L96 json.loads(active.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"]) == floor → {'production_... 'version': 9} == {'version': 9...tion_run': 17}
L97 api_active["FUMITSUGI_NATIVE_SPREADSHEETS"] == "0" → '0' == '0'
期待した例外 ValueError → ネイティブ表計算の本番編集はまだ有効化できません。
L108 json.loads(fallback.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"]) == floor → {'production_... 'version': 9} == {'version': 9...tion_run': 17}
L109 json.loads(fallback.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"]) == floor → {'production_... 'version': 9} == {'version': 9...tion_run': 17}
L115 pinned_api["FunctionVersion"] == "9" → '9' == '9'
期待した例外 ValueError → HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。
L124 len(pinned) == 1 and pinned[0]["Properties"]["FunctionVersion"] == "3" → (1 == 1 and '3' == '3'
L130 sources.count(source) == 3 → 3 == 3
期待した例外 ValueError → 関数の配備元SHAが不正です。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
```
