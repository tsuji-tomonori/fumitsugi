# 保存形式v1が同じでも、新型を読める実配布資材とG6の共同契約が一致しなければ床登録・活性化・切戻しを拒否する。

検査項目 `tests/test_native_spreadsheet_floor.py::test_reader_contract_floor_rejects_legacy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L230 reader_contract(tmp_path) == CONTRACT → '13415fbec7f6...78cb01c65c57b' == '13415fbec7f6...78cb01c65c57b'
L235 reader_contract(tmp_path) != CONTRACT → '68b82afc849a25204258b6047b7d041a1d488149e9b4a821da67adbd34c0b36d' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
L235 reader_contract(tmp_path) != CONTRACT → 'c9d544e4f7c3954bb16a4a6d918fd56d10ac4307105194fe1386b53b07809fc9' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
L235 reader_contract(tmp_path) != CONTRACT → 'f0cca854e20f68122c2976e442076f6d6a895912ebab4b5dc7f83e2dbb9cdea8' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
L235 reader_contract(tmp_path) != CONTRACT → '1671785dbea1cc3a64a89fe26262dec56154ffb290df27783f5febec2d1f1309' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
L235 reader_contract(tmp_path) != CONTRACT → '5fec99cf86af165a98c2b176882a0ed183feb12fbf383cfed2ae9874fc8db450' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
L235 reader_contract(tmp_path) != CONTRACT → '0af6e0806eb304662811f058f46485d8b6d3080bd5f0b1c64cccb9d5d1ac1fee' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
L235 reader_contract(tmp_path) != CONTRACT → '8b5a4c93119ab237f9ddce30b5df3b6da67adf05b141aec6d76f3b21e318dec2' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
L239 reader_contract(tmp_path) != CONTRACT → '39b156cab735bcee4115ca6e75202a1847a60559b069b48a74ccbdaa147c60f1' != '13415fbec7f65693d386970b30e93c407119cd1eb34ee5dda0378cb01c65c57b'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_floor_rej0/packages/model/src/spreadsheet_functions.py'
L248 api_marker(current)["reader_contract"] == CONTRACT → '13415fbec7f6...78cb01c65c57b' == '13415fbec7f6...78cb01c65c57b'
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
L299 gate(config(FLOOR), {}, current, registration=proof(11, current))["floor"] == FLOOR → {'version': 2...8cb01c65c57b'} == {'version': 2...8cb01c65c57b'}
L302 gate(activation, {}, registered, activation={"approval_graph": proof(12, registered)})["enabled"][
        "approval_graph"
    ] → True
期待した例外 ValueError → 有効化の前に、APIとサイトが同一SHAのOFF配備G6で確認済みである必要があります。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
```
