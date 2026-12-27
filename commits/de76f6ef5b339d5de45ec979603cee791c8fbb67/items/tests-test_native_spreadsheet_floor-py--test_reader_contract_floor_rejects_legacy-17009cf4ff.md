# 保存形式v1が同じでも、新型を読める実配布資材とG6の共同契約が一致しなければ床登録・活性化・切戻しを拒否する。

検査項目 `tests/test_native_spreadsheet_floor.py::test_reader_contract_floor_rejects_legacy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L230 reader_contract(tmp_path) == CONTRACT → '5cf645003eb5...e7f685c5ca7c3' == '5cf645003eb5...e7f685c5ca7c3'
L235 reader_contract(tmp_path) != CONTRACT → '38bbffb0714d2ec92f4f2ae93c61ec7252da7cf38751858e7e57defeb9b37580' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
L235 reader_contract(tmp_path) != CONTRACT → '06b2755e07ba96827f2d62776433b9035952d2a8c09ef92cdfb6eeee77a5086f' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
L235 reader_contract(tmp_path) != CONTRACT → 'a08cff74eb15f7411d903e8c1f099da066a5abc93bb377ebdbaea48383e0000e' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
L235 reader_contract(tmp_path) != CONTRACT → '75f8be3cfd3e4ddc6dda5c2d7d73eab77ba1b85cc7359cd5aff8976bfb65bdac' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
L235 reader_contract(tmp_path) != CONTRACT → '9d51266bdee0442a95fc87138e75f82c0246ee9613b5bfaf59ae72f9bcf4cc25' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
L235 reader_contract(tmp_path) != CONTRACT → '78276cef7b4f3b6a4fa552a33843b905dc3c1a330faa39bb74442fd10d9a9813' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
L235 reader_contract(tmp_path) != CONTRACT → '13284bc907a0862bd03e9d645713182c9fd73359a03274b08c29d69eaa3dc955' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
L239 reader_contract(tmp_path) != CONTRACT → '432b22b9094948e028a5c56f830a258e0b5dd0e3f236c8ad92376d4c600c03be' != '5cf645003eb54487c2220030bb1a43c2df30d46c64a36c3aa1ee7f685c5ca7c3'
期待した例外 FileNotFoundError → 互換性床の内部読取り資材が特定できません。packages.model.src.spreadsheet_functions
L248 api_marker(current)["reader_contract"] == CONTRACT → '5cf645003eb5...e7f685c5ca7c3' == '5cf645003eb5...e7f685c5ca7c3'
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L265 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L265 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L265 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L265 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L265 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L286 (
        old_graph_gate(
            graph_only,
            {},
            old_graph_snapshot,
            proof={"production_run": str(old_floor["production_run"]), "verified": old_graph_snapshot},
        )["floor"]
        == old_floor
    ) → {'version': 2...tion_run': 11} == {'version': 2...tion_run': 11}
期待した例外 ValueError → 両保存形式の対応読取り契約がない互換性床は登録できません。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
L299 gate(config(FLOOR), {}, current, registration=proof(11, current))["floor"] == FLOOR → {'version': 2...7f685c5ca7c3'} == {'version': 2...7f685c5ca7c3'}
L302 gate(activation, {}, registered, activation={"approval_graph": proof(12, registered)})["enabled"][
        "approval_graph"
    ] → True
期待した例外 ValueError → 有効化の前に、APIとサイトが同一SHAのOFF配備G6で確認済みである必要があります。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
```
