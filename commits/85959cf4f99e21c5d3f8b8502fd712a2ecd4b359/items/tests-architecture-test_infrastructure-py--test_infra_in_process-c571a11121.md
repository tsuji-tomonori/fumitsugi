# 合成した実テンプレートから固定版・配備元を確かめ、不正な指定では合成を拒否する。

検査項目 `tests/architecture/test_infrastructure.py::test_infra_in_process`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L79 len(default.find_resources("AWS::Lambda::Version")) == 3 → 3 == 3
L85 api_default["FUMITSUGI_APPROVAL_GRAPH_FORMAT"] == "1" → '1' == '1'
L86 api_default["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] == "0" → '0' == '0'
L87 default.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"] == "null" → 'null' == 'null'
L88 default.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"] == "null" → 'null' == 'null'
L89 api_default["FUMITSUGI_NATIVE_SPREADSHEET_FORMAT"] == "2" → '2' == '2'
L90 api_default["FUMITSUGI_SHARED_READER_SHA256"] == reader_contract(tmp_path / "build/lambda") → 'c7fdf1dd74d4...74c2fd3e1e90f' == 'c7fdf1dd74d4...74c2fd3e1e90f'
L91 api_default["FUMITSUGI_NATIVE_SPREADSHEETS"] == "0" → '0' == '0'
L92 (
        api_default["FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN"]
        == api_default["FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN"]
        == "0"
    ) → '0' == '0'
L113 api_active["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] == "1" → '1' == '1'
L114 api_active["FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN"] == "18" → '18' == '18'
L115 json.loads(active.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"]) == floor → {'production_... 'version': 9} == {'version': 9...4c2fd3e1e90f'}
L116 json.loads(active.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"]) == floor → {'production_... 'version': 9} == {'version': 9...4c2fd3e1e90f'}
L117 api_active["FUMITSUGI_NATIVE_SPREADSHEETS"] == "0" → '0' == '0'
期待した例外 ValueError → ネイティブ表計算の本番編集はまだ有効化できません。
L128 json.loads(fallback.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"]) == floor → {'production_... 'version': 9} == {'version': 9...4c2fd3e1e90f'}
L129 json.loads(fallback.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"]) == floor → {'production_... 'version': 9} == {'version': 9...4c2fd3e1e90f'}
L135 pinned_api["FunctionVersion"] == "9" → '9' == '9'
期待した例外 ValueError → HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。
L144 len(pinned) == 1 and pinned[0]["Properties"]["FunctionVersion"] == "3" → (1 == 1 and '3' == '3'
L150 sources.count(source) == 3 → 3 == 3
期待した例外 ValueError → 関数の配備元SHAが不正です。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
```
