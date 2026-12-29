# 表計算の有効化・継続配備で、直前の関数版、同一試行の本番操作と片付け、登録後の初回許可を照合し、証跡の取り違えを拒否する。

検査項目 `tests/test_native_spreadsheet_floor.py::test_native_release_and_continuation`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 無効な表計算に本番の書込証跡が含まれています。
L640 joint and include_identity and repository == REPOSITORY → (True and True and 'fixture/fumitsugi' == 'fixture/fumitsugi'
L641 target == {
            "source_sha": last["verified"]["release_sha"],
            "production_run": int(last["production_run"]),
        } → {'source_sha'...tion_run': 13} == {'source_sha'...tion_run': 13}
L661 grant["deployment"] == first and grant["proof"] == off["proof_identity"] → ({'repository'... 'attempt': 3} == {'repository'... 'attempt': 3}
L662 grant["previous_api"] == old["functions"]["Api"] → {'version': '...rmat': 1, ...} == {'version': '...rmat': 1, ...}
期待した例外 ValueError → 同じ実行と試行のG6実測と片付けを確認できません。
期待した例外 ValueError → 同じ実行と試行のG6実測と片付けを確認できません。
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
期待した例外 ValueError → 配備した表計算の二版、書込許可と実行・試行が一致しません。
期待した例外 ValueError → 同じ実行と試行のG6実測と片付けを確認できません。
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
期待した例外 ValueError → 配備した表計算の二版、書込許可と実行・試行が一致しません。
期待した例外 ValueError → 配備した表計算の二版、書込許可と実行・試行が一致しません。
期待した例外 ValueError → 配備した表計算の二版、書込許可と実行・試行が一致しません。
期待した例外 ValueError → 配備した表計算の二版、書込許可と実行・試行が一致しません。
L702 any(
        step.get("with", {}).get("artifact-ids") == "${{ needs.deploy.outputs.versions }}" for step in release
    ) → True
L718 g6(live) == 0 → 0 == 0
L725 g6(invalid) != 0 → 1 != 0
L725 g6(invalid) != 0 → 1 != 0
L725 g6(invalid) != 0 → 1 != 0
L725 g6(invalid) != 0 → 5 != 0
L640 joint and include_identity and repository == REPOSITORY → (True and True and 'fixture/fumitsugi' == 'fixture/fumitsugi'
L641 target == {
            "source_sha": last["verified"]["release_sha"],
            "production_run": int(last["production_run"]),
        } → {'source_sha'...tion_run': 14} == {'source_sha'...tion_run': 14}
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
L740 not output.exists() → not False
L640 joint and include_identity and repository == REPOSITORY → (True and True and 'fixture/fumitsugi' == 'fixture/fumitsugi'
L641 target == {
            "source_sha": last["verified"]["release_sha"],
            "production_run": int(last["production_run"]),
        } → {'source_sha'...tion_run': 14} == {'source_sha'...tion_run': 14}
期待した例外 ValueError → 有効化済みの設定と直前の本番検証が異なります。
L740 not output.exists() → not False
L640 joint and include_identity and repository == REPOSITORY → (True and True and 'fixture/fumitsugi' == 'fixture/fumitsugi'
L641 target == {
            "source_sha": last["verified"]["release_sha"],
            "production_run": int(last["production_run"]),
        } → {'source_sha'...tion_run': 14} == {'source_sha'...tion_run': 14}
期待した例外 ValueError → 公開版と直前のG6本番証跡が一致しません。
L740 not output.exists() → not False
期待した例外 ValueError → 表計算の配備元と切戻し指定を確認してください。
期待した例外 ValueError → 有効化したAPIの直前の実行が不明です。
L640 joint and include_identity and repository == REPOSITORY → (True and True and 'fixture/fumitsugi' == 'fixture/fumitsugi'
L641 target == {
            "source_sha": last["verified"]["release_sha"],
            "production_run": int(last["production_run"]),
        } → {'source_sha'...tion_run': 14} == {'source_sha'...tion_run': 14}
L749 json.loads(output.read_text()) == grant | {"deployment": deployment_identity()} → {'deployment'...e85d17'}, ...} == {'deployment'...e85d17'}, ...}
L752 enabled(continued, root=root) and not enabled(env, root=root) → (True and not False)
L759 g6(off) == 0 → 0 == 0
L760 g6(off | {"native_grant": grant}) != 0 → 1 != 0
```
