# 閉じた証跡に6導線と実行局面をそろえ、配布元と異なる記録や加算した集計を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L289 check_report(bundle, sha, files, root) == report → {'sha': 'aaaa...ccccc'}}, ...} == {'sha': 'aaaa...ccccc'}}, ...}
L290 verified == [(sha, root), (sha, root)] → [('aaaaaaaaaa...ut-fixture'))] == [('aaaaaaaaaa...ut-fixture'))]
L291 len(report["stages"]) == 17 → 17 == 17
L292 {phase for scope, phase in report["stages"] if scope == "usage"} == {"owner-metrics", "auditor-detail"} → {'auditor-det...wner-metrics'} == {'auditor-det...wner-metrics'}
期待した例外 ValueError → ブラウザー網羅率の導線が不足または重複しています。
期待した例外 ValueError → 規程レビューの提案・承認・判定・再現の計測に不足があります。
期待した例外 ValueError → 利用集計・閲覧明細の役割別計測または通常版との比較が不足しています。
期待した例外 ValueError → 利用集計・閲覧明細の役割別計測または通常版との比較が不足しています。
期待した例外 ValueError → 利用集計・閲覧明細の役割別計測または通常版との比較が不足しています。
期待した例外 ValueError → ブラウザー網羅率の導線・局面・用途が不正です: reader
期待した例外 ValueError → ブラウザー網羅率の記録が対象の配布物と一致しません。
期待した例外 ValueError → 異なる版・配布物・ブラウザー・計測対象を混ぜられません。
期待した例外 ValueError → ブラウザー網羅率の集計が実行位置と一致しません。
```
