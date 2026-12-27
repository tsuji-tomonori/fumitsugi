# 両形式対応OFF、同一APIの共同床登録OFF、G6後の個別活性化、床へのOFF切戻しの順だけを許す。

検査項目 `tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L92 gate(config(), {}, unregistered) == {"floor": None, "enabled": dict.fromkeys(FEATURES, False)} → {'floor': Non...heet': False}} == {'floor': Non...heet': False}}
L94 gate(config(FLOOR), {}, unregistered, registration=proof(11, unregistered))["floor"] == FLOOR → {'version': 2...4c2fd3e1e90f'} == {'version': 2...4c2fd3e1e90f'}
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
L115 gate(config(FLOOR), {"Api": 2}, both_live)["floor"] == FLOOR → {'version': 2...4c2fd3e1e90f'} == {'version': 2...4c2fd3e1e90f'}
```
