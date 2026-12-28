# 並列承認の対応版と本番証跡を先に固定し、床登録前の活性化・旧版への切戻し・証跡の流用を拒む。

検査項目 `tests/test_operations.py::test_approval_graph_rollout_floor`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L538 coordinated_configuration(shared, {}) == floor → {'version': 9...640deae85d17'} == {'version': 9...640deae85d17'}
L539 coordinated_configuration(shared, {"Api": 9}) == floor → {'version': 9...640deae85d17'} == {'version': 9...640deae85d17'}
L540 coordinated_configuration(dormant, {"Api": 2}) is None → None is None
L541 coordinated_configuration(shared | {"native_spreadsheet": active}, {}) == floor → {'version': 9...640deae85d17'} == {'version': 9...640deae85d17'}
期待した例外 ValueError → 共同床の機能が欠落しています。
期待した例外 ValueError → 並列承認と表計算は同一のAPI互換性床を共同登録します。
期待した例外 ValueError → 並列承認と表計算は同一のAPI互換性床を共同登録します。
期待した例外 ValueError → 並列承認と表計算は同一のAPI互換性床を共同登録します。
期待した例外 ValueError → 並列承認と表計算は同一のAPI互換性床を共同登録します。
期待した例外 ValueError → HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。
期待した例外 ValueError → HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。
期待した例外 ValueError → HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。
期待した例外 ValueError → 切戻し対象の関数と版が不正です。
期待した例外 ValueError → 切戻し対象の関数と版が不正です。
期待した例外 ValueError → 切戻し対象の関数と版が不正です。
L557 graph_configuration(default, {"Api": 2}) == default → {'enabled': F...on_run': None} == {'enabled': F...on_run': None}
L558 gate(default, {}, {"release_sha": None, "functions": {}})["result"] == "未活性" → '\u672a\u6d3b\u6027' == '\u672a\u6d3b\u6027'
L559 gate(registered, {}, first, proof=proof)["floor"] == floor → {'version': 9...640deae85d17'} == {'version': 9...640deae85d17'}
L566 gate(active, {}, prior_registration, activation_proof=activation)["enabled"] → True
L574 gate(active, {}, deployed)["enabled"] → True
L575 gate(registered, {"Api": 9}, deployed)["enabled"] is False → False is False
L578 gate(registered, {}, rolled_back)["floor"] == floor → {'version': 9...640deae85d17'} == {'version': 9...640deae85d17'}
期待した例外 ValueError → 並列承認の有効化設定を確認してください。
期待した例外 ValueError → 並列承認の有効化設定を確認してください。
期待した例外 ValueError → 並列承認の互換性床を確認してください。
期待した例外 ValueError → 互換性床の関数版・本番実行番号を確認してください。
期待した例外 ValueError → 互換性床の配備元SHAを確認してください。
期待した例外 ValueError → 本番確認済みの互換性床なしでは並列承認を有効化できません。
期待した例外 ValueError → 互換性床の登録を本番検証した実行番号が必要です。
期待した例外 ValueError → 無効化中は有効化用の実行番号を指定しません。
期待した例外 ValueError → HTTP APIの切戻しは確認済みの互換性床の版だけを指定してください。
期待した例外 ValueError → HTTP APIの切戻しは確認済みの互換性床の版だけを指定してください。
期待した例外 ValueError → HTTP APIを固定する間は新しい並列承認設定を無効にしてください。
期待した例外 ValueError → 互換性床の登録を無効状態で先に配備・本番検証してください。
期待した例外 ValueError → 同じ公開関数版・コードの本番確認済み証跡がありません。
期待した例外 ValueError → 互換性床を初めて登録する配備では切戻しを混在させないでください。
期待した例外 ValueError → 有効化前のHTTP API・サイト・切戻し床が一致しません。
期待した例外 ValueError → 同じ公開関数版・コードの本番確認済み証跡がありません。
期待した例外 ValueError → 公開中のHTTP APIが並列承認の保存形式に対応していません。
期待した例外 ValueError → 互換性床の登録済み・無効状態の本番G6確認が必要です。
期待した例外 ValueError → 互換性床の登録済み・無効状態の本番G6確認が必要です。
期待した例外 ValueError → 保存済みの互換性床を解除・置換できません。
期待した例外 ValueError → 保存済みの互換性床を解除・置換できません。
期待した例外 ValueError → 現在のHTTP API版が互換性床を下回っています。
期待した例外 ValueError → 互換性床の版と配備元が一致しません。
期待した例外 ValueError → 配備した互換性床が一致しません。
期待した例外 ValueError → 配備した並列承認の有効化状態が一致しません。
期待した例外 ValueError → 配備したHTTP API版が互換性床を下回っています。
L633 name == "live-versions-" + floor["source_sha"] + "-2" → 'live-version...aaaaaaaaaaa-2' == 'live-version...aaaaaaaaaaa-2'
期待した例外 ValueError → 互換性床の同一SHAの本番配備・G6成功を確認できません。
期待した例外 ValueError → 互換性床の同一SHAの本番配備・G6成功を確認できません。
期待した例外 ValueError → 互換性床の同一SHAの本番配備・G6成功を確認できません。
期待した例外 ValueError → 互換性床の同一SHAの本番配備・G6成功を確認できません。
期待した例外 ValueError → 互換性床の同一SHAの本番配備・G6成功を確認できません。
期待した例外 ValueError → 互換性床の同一SHAの本番配備・G6成功を確認できません。
期待した例外 ValueError → 同じ本番実行・試行のG6ジョブが成功していません。
期待した例外 ValueError → 同じ本番実行・試行のG6ジョブが成功していません。
期待した例外 ValueError → 同じ本番実行・試行のG6ジョブが成功していません。
期待した例外 ValueError → 同じ本番実行・試行のG6ジョブが成功していません。
L660 verify_archive(raw, metadata, name) == proof → {'verified': ...on_run': '70'} == {'verified': ...on_run': '70'}
期待した例外 ValueError → 本番関数版証跡の名前・有効期限・ダイジェストが一致しません。
期待した例外 ValueError → 本番関数版証跡の名前・有効期限・ダイジェストが一致しません。
期待した例外 ValueError → 本番関数版証跡の名前・有効期限・ダイジェストが一致しません。
L675 path.endswith("/artifacts/5/zip") → True
L679 get_proof(repository, floor) == proof → {'verified': ...on_run': '70'} == {'verified': ...on_run': '70'}
L680 len(commands) == 4 → 4 == 4
L675 path.endswith("/artifacts/5/zip") → True
L681 get_proof(repository, floor, joint=True) == proof → {'verified': ...on_run': '70'} == {'verified': ...on_run': '70'}
L682 len(commands) == 8 → 8 == 8
L684 deploy.index("-m packages.tools.ci.approval_graph_rollout") < deploy.index("deploy --parameters") → 7360 < 9475
L685 "approval-graph-gate-" in deploy → 'approval-graph-gate-' in 'name: Deploy to AWS\n\non:\n  push:\n    branches: [main]\n  workflow_dispatch:\n\npermissions: {}\n\njobs:\n  verify...・終了済み障害を照合\n        env:\n          GH_TOKEN: ${{ github.token }}\n        run: python -m packages.tools.ci.incident\n'
L686 (
        deploy.index("-m packages.tools.build_lambda")
        < deploy.index("-m packages.infra.approval_graph_floor")
        < deploy.index("deploy --parameters")
    ) → 9334 < 9475
L692 graph_configuration(source, json.loads(Path("deploy/rollback.json").read_text())) == source → {'enabled': T...: 52336272250} == {'enabled': T...: 52336272250}
L722 json.loads(output.read_text())["enabled"] == {"approval_graph": False, "native_spreadsheet": False} → {'approval_gr...sheet': False} == {'approval_gr...sheet': False}
L745 repo == repository and joint is True → ('tsuji-tomonori/fumitsugi' == 'tsuji-tomonori/fumitsugi'
L767 result["floor"] == floor and result["enabled"] == {"approval_graph": False, "native_spreadsheet": False} → ({'version': 9...640deae85d17'} == {'version': 9...640deae85d17'}
L768 fetched == [floor] → [{'version': ...40deae85d17'}] == [{'version': ...40deae85d17'}]
L745 repo == repository and joint is True → ('tsuji-tomonori/fumitsugi' == 'tsuji-tomonori/fumitsugi'
L772 json.loads(output.read_text())["enabled"] == {"approval_graph": True, "native_spreadsheet": False} → {'approval_gr...sheet': False} == {'approval_gr...sheet': False}
L773 fetched[-1] == {"source_sha": "b" * 40, "production_run": 71} → {'source_sha'...tion_run': 71} == {'source_sha'...tion_run': 71}
L745 repo == repository and joint is True → ('tsuji-tomonori/fumitsugi' == 'tsuji-tomonori/fumitsugi'
L780 record["features"] == native_config and record["proof"] == native_proof["proof_identity"] → ({'approval_gr...ion_run': 71}} == {'approval_gr...ion_run': 71}}
L781 record["previous_floor"] == floor and record["deployment"]["run"] == 72 → ({'version': 9...640deae85d17'} == {'version': 9...640deae85d17'}
L745 repo == repository and joint is True → ('tsuji-tomonori/fumitsugi' == 'tsuji-tomonori/fumitsugi'
期待した例外 ValueError → 同じ実行と試行のG6実測と片付けを確認できません。
L785 not output.exists() → not False
L786 fetched[-1] == {"source_sha": "b" * 40, "production_run": 71} → {'source_sha'...tion_run': 71} == {'source_sha'...tion_run': 71}
期待した例外 ValueError → 表計算の有効化には共同床を登録した後の本番検証が必要です。
期待した例外 ValueError → 並列承認と表計算は同一のAPI互換性床を共同登録します。
期待した例外 ValueError → 現在のHTTP APIの公開版を特定できません。
期待した例外 ValueError → 公開中のHTTP APIが並列承認の保存形式に対応していません。
期待した例外 ValueError → 現在のHTTP API版を確認してください。
期待した例外 ValueError → 公開中のHTTP APIの配備元・コード・機能状態を確認してください。
期待した例外 ValueError → 本番関数版証跡の構成が一致しません。
```
