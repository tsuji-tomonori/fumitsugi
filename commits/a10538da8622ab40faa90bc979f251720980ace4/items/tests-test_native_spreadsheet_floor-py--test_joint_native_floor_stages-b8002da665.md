# 両形式対応OFF、同一APIの共同床登録OFF、G6後の個別活性化資材の実配置照合、床へのOFF切戻しの順だけを許す。

検査項目 `tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L92 gate(config(), {}, unregistered) == {"floor": None, "enabled": dict.fromkeys(FEATURES, False)} → {'floor': Non...heet': False}} == {'floor': Non...heet': False}}
L94 gate(config(FLOOR), {}, unregistered, registration=proof(11, unregistered))["floor"] == FLOOR → {'version': 2...640deae85d17'} == {'version': 2...640deae85d17'}
L98 gate(native, {}, registered, activation={"native_spreadsheet": proof(12, registered)})["enabled"] == {
        "approval_graph": False,
        "native_spreadsheet": True,
    } → {'approval_gr...dsheet': True} == {'approval_gr...dsheet': True}
L105 gate(both, {}, native_live, activation={"approval_graph": proof(13, native_live)})[
        "enabled"
    ] == dict.fromkeys(FEATURES, True) → {'approval_gr...dsheet': True} == {'approval_gr...dsheet': True}
L110 gate(both, {}, both_live)["enabled"] == dict.fromkeys(FEATURES, True) → {'approval_gr...dsheet': True} == {'approval_gr...dsheet': True}
期待した例外 ValueError → 有効化済みのG6実行番号を変更できません。
期待した例外 ValueError → 配備後の活性状態が一致しません。
L115 gate(config(FLOOR), {"Api": 2}, both_live)["floor"] == FLOOR → {'version': 2...640deae85d17'} == {'version': 2...640deae85d17'}
L149 json.loads(asset_file.read_text()) == asset → {'deployment'...rmat': 1, ...} == {'format': 1,...n': 13}}, ...}
期待した例外 ValueError → 既存の本番編集証跡を上書きできません。
L152 json.loads(asset_file.read_text()) == asset → {'deployment'...rmat': 1, ...} == {'format': 1,...n': 13}}, ...}
L153 runtime_enabled(environ, root=root) → True
L154 native_activation_payload(settings, {}, root) == asset → {'format': 1,...n': 13}}, ...} == {'format': 1,...n': 13}}, ...}
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L191 not runtime_enabled(environ, root=root) → not False
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
L200 not runtime_enabled(environ, root=root) → not False
期待した例外 ValueError → 本番編集の読取り資材に別配置への参照は許可しません。
L210 not runtime_enabled(environ, root=root) → not False
L213 not runtime_enabled(environ, root=root) → not False
期待した例外 ValueError → 既存の本番編集証跡を上書きできません。
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
期待した例外 ValueError → 本番編集の直前G6実行・試行・成果物を確認してください。
期待した例外 ValueError → 本番編集の直前G6実行・試行・成果物を確認してください。
期待した例外 ValueError → 本番編集の前に共同床登録済みOFFのAPIとサイトを確認してください。
期待した例外 ValueError → 本番編集の保護配備が生成した証跡だけを使用してください。
期待した例外 ValueError → 本番編集の配備実行・元SHAを確認してください。
L239 native_activation_payload(config(FLOOR), {}, root) is None → None is None
期待した例外 ValueError → 本番編集には共同床登録後のG6配備証跡が必要です。
L244 not asset_file.exists() → not False
L247 not asset_file.exists() → not False
L264 repository == REPOSITORY and joint and include_identity → ('fixture/fumitsugi' == 'fixture/fumitsugi'
L265 selected == {"source_sha": previous["release_sha"], "production_run": 13} → {'source_sha'...tion_run': 13} == {'source_sha'...tion_run': 13}
期待した例外 ValueError → 同じ実行と試行のG6実測と片付けを確認できません。
L273 not emitted.exists() → not False
L149 json.loads(asset_file.read_text()) == asset → {'deployment'...rmat': 1, ...} == {'format': 1,...n': 13}}, ...}
期待した例外 ValueError → 既存の本番編集証跡を上書きできません。
L152 json.loads(asset_file.read_text()) == asset → {'deployment'...rmat': 1, ...} == {'format': 1,...n': 13}}, ...}
L153 runtime_enabled(environ, root=root) → True
L154 native_activation_payload(settings, {}, root) == asset → {'format': 1,...n': 13}}, ...} == {'format': 1,...n': 13}}, ...}
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L171 not runtime_enabled(environ | {key: invalid}, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L174 not runtime_enabled(shortened, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L186 not runtime_enabled(environ, root=root) → not False
L191 not runtime_enabled(environ, root=root) → not False
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
L200 not runtime_enabled(environ, root=root) → not False
期待した例外 ValueError → 本番編集の読取り資材に別配置への参照は許可しません。
L210 not runtime_enabled(environ, root=root) → not False
L213 not runtime_enabled(environ, root=root) → not False
期待した例外 ValueError → 既存の本番編集証跡を上書きできません。
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
期待した例外 ValueError → 本番編集の同一版・共同床・実配布資材が一致しません。
期待した例外 ValueError → 本番編集の直前G6実行・試行・成果物を確認してください。
期待した例外 ValueError → 本番編集の直前G6実行・試行・成果物を確認してください。
期待した例外 ValueError → 本番編集の前に共同床登録済みOFFのAPIとサイトを確認してください。
期待した例外 ValueError → 本番編集の保護配備が生成した証跡だけを使用してください。
期待した例外 ValueError → 本番編集の配備実行・元SHAを確認してください。
L239 native_activation_payload(config(FLOOR), {}, root) is None → None is None
期待した例外 ValueError → 本番編集には共同床登録後のG6配備証跡が必要です。
L244 not asset_file.exists() → not False
L247 not asset_file.exists() → not False
L264 repository == REPOSITORY and joint and include_identity → ('fixture/fumitsugi' == 'fixture/fumitsugi'
L265 selected == {"source_sha": previous["release_sha"], "production_run": 13} → {'source_sha'...tion_run': 13} == {'source_sha'...tion_run': 13}
期待した例外 ValueError → 同じ実行と試行のG6実測と片付けを確認できません。
L273 not emitted.exists() → not False
```
