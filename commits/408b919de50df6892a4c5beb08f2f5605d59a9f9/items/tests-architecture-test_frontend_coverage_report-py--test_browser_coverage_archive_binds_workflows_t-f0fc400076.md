# 閉じた証跡に既存と追加導線の実行局面をそろえ、配布元と異なる記録や加算した集計を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L387 check_report(bundle, sha, files, root) == report → {'sha': 'aaaa...ccccc'}}, ...} == {'sha': 'aaaa...ccccc'}}, ...}
L388 verified == [(sha, root), (sha, root)] → [('aaaaaaaaaa...ut-fixture'))] == [('aaaaaaaaaa...ut-fixture'))]
L389 len(report["stages"]) == 18 + sum(len(phases) for phases in EXTENDED_PHASES.values()) → 41 == (18 + 23)
L391 {phase for scope, phase in report["stages"] if scope == mode} == phases → {'access-s1',...y-graph', ...} == {'access-s1',...y-graph', ...}
L391 {phase for scope, phase in report["stages"] if scope == mode} == phases → {'document-re...ection-limit'} == {'document-re...ection-limit'}
L391 {phase for scope, phase in report["stages"] if scope == mode} == phases → {'auditor-rol...'writer-role'} == {'auditor-rol...'writer-role'}
L391 {phase for scope, phase in report["stages"] if scope == mode} == phases → {'audit-snaps...oposal-retry'} == {'audit-snaps...oposal-retry'}
L392 {phase for scope, phase in report["stages"] if scope == "usage"} == {
        "owner-metrics",
        "auditor-detail",
        "after-membership-move",
    } → {'after-membe...wner-metrics'} == {'after-membe...wner-metrics'}
期待した例外 ValueError → ブラウザー網羅率の導線が不足または重複しています。
期待した例外 ValueError → 規程レビューの提案・承認・判定・再現の計測に不足があります。
期待した例外 ValueError → 利用集計・閲覧明細の役割別計測または通常版との比較が不足しています。
期待した例外 ValueError → 利用集計・閲覧明細の役割別計測または通常版との比較が不足しています。
期待した例外 ValueError → 利用集計・閲覧明細の役割別計測または通常版との比較が不足しています。
期待した例外 ValueError → 利用集計・閲覧明細の役割別計測または通常版との比較が不足しています。
期待した例外 ValueError → 所属異動後の利用集計・監査履歴の実観測が不足しています。
期待した例外 ValueError → 所属異動後の利用集計・監査履歴の実観測が不足しています。
期待した例外 ValueError → 所属異動後の利用集計・監査履歴の実観測が不足しています。
期待した例外 ValueError → 所属異動後の利用集計・監査履歴の実観測が不足しています。
期待した例外 ValueError → 所属異動後の利用集計・監査履歴の実観測が不足しています。
期待した例外 ValueError → 所属異動後の利用集計・監査履歴の実観測が不足しています。
期待した例外 ValueError → 所属異動後の利用集計・監査履歴の実観測が不足しています。
期待した例外 ValueError → 所属異動後の利用集計・監査履歴の実観測が不足しています。
期待した例外 ValueError → 追加導線の局面または通常版との比較が不足しています。
期待した例外 ValueError → 追加導線の局面または通常版との比較が不足しています。
期待した例外 ValueError → 追加導線の局面または通常版との比較が不足しています。
期待した例外 ValueError → 追加導線の局面または通常版との比較が不足しています。
期待した例外 ValueError → 追加導線の局面または通常版との比較が不足しています。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 追加導線の局面または通常版との比較が不足しています。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 追加導線の局面または通常版との比較が不足しています。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 追加導線の局面または通常版との比較が不足しています。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → ブラウザー網羅率の導線・局面・用途が不正です: reader
期待した例外 ValueError → ブラウザー網羅率の記録が対象の配布物と一致しません。
期待した例外 ValueError → 異なる版・配布物・ブラウザー・計測対象を混ぜられません。
期待した例外 ValueError → ブラウザー網羅率の集計が実行位置と一致しません。
```
