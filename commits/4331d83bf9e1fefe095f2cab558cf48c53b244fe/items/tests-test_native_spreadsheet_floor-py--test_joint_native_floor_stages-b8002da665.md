# 両形式対応OFF、同一APIの共同床登録OFF、G6後の個別活性化、床へのOFF切戻しの順だけを許す。

検査項目 `tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L79 gate(config(), {}, unregistered) == {"floor": None, "enabled": dict.fromkeys(FEATURES, False)} → {'floor': Non...heet': False}} == {'floor': Non...heet': False}}
L81 gate(config(FLOOR), {}, unregistered, registration=proof(11, unregistered))["floor"] == FLOOR → {'version': 2...tion_run': 11} == {'version': 2...tion_run': 11}
L85 gate(native, {}, registered, activation={"native_spreadsheet": proof(12, registered)})["enabled"] == {
        "approval_graph": False,
        "native_spreadsheet": True,
    } → {'approval_gr...dsheet': True} == {'approval_gr...dsheet': True}
L92 gate(both, {}, native_live, activation={"approval_graph": proof(13, native_live)})[
        "enabled"
    ] == dict.fromkeys(FEATURES, True) → {'approval_gr...dsheet': True} == {'approval_gr...dsheet': True}
L97 gate(config(FLOOR), {"Api": 2}, both_live)["floor"] == FLOOR → {'version': 2...tion_run': 11} == {'version': 2...tion_run': 11}
```
