# 保存形式v1が同じでも、新型を読める実配布資材とG6の共同契約が一致しなければ床登録・活性化・切戻しを拒否する。

検査項目 `tests/test_native_spreadsheet_floor.py::test_reader_contract_floor_rejects_legacy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L384 reader_contract(tmp_path) == CONTRACT → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
L389 reader_contract(tmp_path) != CONTRACT → 'd0180b942527e646d8c38425e9fd756a507ea042cb6e24432b21797c80e7b3f2' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
L389 reader_contract(tmp_path) != CONTRACT → '6baf3fcaf5226d4c08e02a6bb80b434fd4ce4afea86a8f007ba9cf2ae1df9d2f' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
L389 reader_contract(tmp_path) != CONTRACT → 'c72e3f426d940a82e49d3e050df1dc1f0ae4ba39c76852c7c43b857bfec8507e' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
L389 reader_contract(tmp_path) != CONTRACT → 'f1ae1d7b53140cdf7594ba0945aa40fde8af19af98a1c7f2cdbd1fbb1f538892' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
L389 reader_contract(tmp_path) != CONTRACT → '0e8df764b17e3e05a9597dfc0543734fe03a6526c8717a8e4e0e0a7af4303b2e' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
L389 reader_contract(tmp_path) != CONTRACT → 'cd7db480bc139129640d4578ae227f8d1ce8bc7ad4f273b8e73ca9ab749ad5ef' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
L389 reader_contract(tmp_path) != CONTRACT → '1f45969e7bbc3b0c3f92f2560e9f6c0789186a4615215f54ed781b09ad2fbec0' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
L393 reader_contract(tmp_path) != CONTRACT → '4d8ab86f60cad2c1d7924eaef86b21e99afcc6dac0514945baa47715fb3601fe' != '041f30abca9c5bda2b40f460a94743b600ba58d0d2203ed4d9a7640deae85d17'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_floor_rej0/packages/model/src/spreadsheet_functions.py'
L402 api_marker(current)["reader_contract"] == CONTRACT → '041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L419 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L419 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L419 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L419 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L419 gate(config(), {}, legacy)["floor"] is None → None is None
期待した例外 ValueError → 両保存形式に対応する公開中APIの版・コード・状態を確認できません。
L440 (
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
L453 gate(config(FLOOR), {}, current, registration=proof(11, current))["floor"] == FLOOR → {'version': 2...640deae85d17'} == {'version': 2...640deae85d17'}
L456 gate(activation, {}, registered, activation={"approval_graph": proof(12, registered)})["enabled"][
        "approval_graph"
    ] → True
期待した例外 ValueError → 有効化の前に、APIとサイトが同一SHAのOFF配備G6で確認済みである必要があります。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
```
