# 保存形式v1が同じでも、新型を読める実配布資材とG6の共同契約が一致しなければ床登録・活性化・切戻しを拒否する。

検査項目 `tests/test_native_spreadsheet_floor.py::test_reader_contract_floor_rejects_legacy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L230 reader_contract(tmp_path) == CONTRACT → 'c7fdf1dd74d4...74c2fd3e1e90f' == 'c7fdf1dd74d4...74c2fd3e1e90f'
L235 reader_contract(tmp_path) != CONTRACT → 'bc85fe8114988fdc57d7ff9e39321c2576af143537ed0be7397eea9824fd0102' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
L235 reader_contract(tmp_path) != CONTRACT → 'ec4a7e2a414e904ce36e0cb3dbc8b1ff18159c2700829706751d6e9f7ce96c60' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
L235 reader_contract(tmp_path) != CONTRACT → 'bf3c936e17a6c7db05fe0c5368178ceb7d8a1906241e5ac9305bdad74f281e27' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
L235 reader_contract(tmp_path) != CONTRACT → 'e19a67eb8cf02501acc4577b93a51aac45180e60446082203d107f7aa105fa18' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
L235 reader_contract(tmp_path) != CONTRACT → '8d9b51c8f8a0c75ecd8e593085e56960eb978ac524fc6a00d57ed10c11f319e4' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
L235 reader_contract(tmp_path) != CONTRACT → '3fb1935a7c119704ff69d3975b96c5e6f2636cba392d0c731641d517bdc3ff15' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
L235 reader_contract(tmp_path) != CONTRACT → 'f13459acb5e55bc8c3fd1abb13b20f50ad9185dc92e15d047ca1015067ecc1b3' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
L239 reader_contract(tmp_path) != CONTRACT → 'f3a186925fe7bdab58a906b434165a7039837c71447822a3629754405930687b' != 'c7fdf1dd74d4cff3d1d20bcca3e6258fd95cec5ed8e104cf1f574c2fd3e1e90f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_floor_rej0/packages/model/src/spreadsheet_functions.py'
L248 api_marker(current)["reader_contract"] == CONTRACT → 'c7fdf1dd74d4...74c2fd3e1e90f' == 'c7fdf1dd74d4...74c2fd3e1e90f'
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
L299 gate(config(FLOOR), {}, current, registration=proof(11, current))["floor"] == FLOOR → {'version': 2...4c2fd3e1e90f'} == {'version': 2...4c2fd3e1e90f'}
L302 gate(activation, {}, registered, activation={"approval_graph": proof(12, registered)})["enabled"][
        "approval_graph"
    ] → True
期待した例外 ValueError → 有効化の前に、APIとサイトが同一SHAのOFF配備G6で確認済みである必要があります。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
```
