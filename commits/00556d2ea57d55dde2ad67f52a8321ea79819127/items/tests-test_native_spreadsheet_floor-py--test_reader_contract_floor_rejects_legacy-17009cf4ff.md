# 保存形式v1が同じでも、新型を読める実配布資材とG6の共同契約が一致しなければ床登録・活性化・切戻しを拒否する。

検査項目 `tests/test_native_spreadsheet_floor.py::test_reader_contract_floor_rejects_legacy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L230 reader_contract(tmp_path) == CONTRACT → '78366179a98f...fd443a7ae117f' == '78366179a98f...fd443a7ae117f'
L235 reader_contract(tmp_path) != CONTRACT → 'ed4eb46f5657a5509c75ade4e131a1e8c4462f3a8b729ab159a190d55b924fa0' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
L235 reader_contract(tmp_path) != CONTRACT → 'cc4ff5dc04c8e1b35499054ae5440bbde7810cb9b66656401b417c4b27be7d9c' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
L235 reader_contract(tmp_path) != CONTRACT → 'caa23c7ddec052ce0eae8dec9d3e53a69210856d392bfbaed08effc2395b69e4' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
L235 reader_contract(tmp_path) != CONTRACT → '173bb171b1568a2d991358d3deba8b9b1dff35b4f995838cd7bd4d92ebbfe1bb' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
L235 reader_contract(tmp_path) != CONTRACT → '5d3b78084828101af2c7c2af4eb55614936b6739f49dab5f69eea824d090db3d' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
L235 reader_contract(tmp_path) != CONTRACT → '3210a064edd21f6920ea4a9cf4e4afc493f259deb96bd70359c852d2a9a86222' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
L235 reader_contract(tmp_path) != CONTRACT → '20ff0b4204860ae2763442024df904189fd8a524c4d9d814bae58c90066a7dfc' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
L239 reader_contract(tmp_path) != CONTRACT → '756eb6a776307f247ae8bc865ffb1f900ffec5aaf21d216e02a31a8a77051e22' != '78366179a98f01171041631c9e2158e2de77f9e9bc35498c01cfd443a7ae117f'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_reader_contract_floor_rej0/packages/model/src/spreadsheet_functions.py'
L248 api_marker(current)["reader_contract"] == CONTRACT → '78366179a98f...fd443a7ae117f' == '78366179a98f...fd443a7ae117f'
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
L299 gate(config(FLOOR), {}, current, registration=proof(11, current))["floor"] == FLOOR → {'version': 2...d443a7ae117f'} == {'version': 2...d443a7ae117f'}
L302 gate(activation, {}, registered, activation={"approval_graph": proof(12, registered)})["enabled"][
        "approval_graph"
    ] → True
期待した例外 ValueError → 有効化の前に、APIとサイトが同一SHAのOFF配備G6で確認済みである必要があります。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
期待した例外 ValueError → 共同床の読取り契約と現在の読取り契約が一致しません。
```
