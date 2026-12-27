# 関数別の保持版と配備元を結び、未知の旧版を区別し、誤った切戻し先・別SHAと機密値を拒否する。

検査項目 `tests/test_operations.py::test_alias_source_history`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L441 old["functions"]["Api"]["source_sha"] is None → None is None
L445 "private-value" not in json.dumps(saved) and saved["rollback"]["release_sha"] == "b" * 40 → ('private-value' not in '{"rollback"..._run": "12"}'
L453 formats["approval_graph_format"] == formats["native_spreadsheet_format"] == 1 → 1 == 1
L454 formats["approval_graph_enabled"] is formats["native_spreadsheet_enabled"] is False → False is False
L455 "private-value" not in json.dumps(formats) → 'private-value' not in '{"version":...led": false}'
L465 latest["approval_graph_format"] == 1 and latest["native_spreadsheet_format"] == 2 → (1 == 1 and 2 == 2)
L466 latest["reader_contract"] == contract and "private-value" not in json.dumps(latest) → ('13415fbec7f6...78cb01c65c57b' == '13415fbec7f6...78cb01c65c57b'
期待した例外 ValueError → 公開中APIの共同読取り契約を確認できません。
期待した例外 ValueError → 公開中のapproval_graphの有効化証跡を確認できません。
L475 collect(cfn, functions, sha)["functions"]["Api"]["approval_graph_activation_run"] == 7 → 7 == 7
期待した例外 ValueError → 指定した切戻し版が使われていません。
期待した例外 ValueError → 本番で検証した版が一致しません。
期待した例外 ValueError → 切戻し先の関数版を一意に特定できません。
```
