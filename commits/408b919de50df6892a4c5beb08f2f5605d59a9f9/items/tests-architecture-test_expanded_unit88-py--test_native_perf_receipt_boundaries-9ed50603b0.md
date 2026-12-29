# 性能の達成・未達と測定対象を分離し、欠測や偽p95、秘匿対象入りの実測票を受理しない。

検査項目 `tests/architecture/test_expanded_unit88.py::test_native_perf_receipt_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3486 contract["candidate"] == {
        "rows": 1000,
        "columns": 20,
        "admissible": True,
        "reason": "空欄を含む1,000行×20列。実セル3,000個、明細999行の式、部署別集計と棒グラフを保存。",
    } → {'rows': 1000...別集計と棒グラフを保存。'} == {'rows': 1000...別集計と棒グラフを保存。'}
L3492 (contract["samples"], contract["warmup"], contract["inputTarget"], contract["derivedTarget"]) == (
        30,
        3,
        100,
        1000,
    ) → (30, 3, 100, 1000) == (30, 3, 100, 1000)
L3498 (legal["rows"], legal["columns"], legal["storedCells"]) == (1000, 20, 3000) → (1000, 20, 3000) == (1000, 20, 3000)
L3499 legal["normalizedBytes"] == 402_986 → 402986 == 402986
L3538 perf.p95(input_good, 30) == 100 → 100 == 100
L3539 perf.p95(input_bad, 30) == 101 → 101 == 101
L3540 perf.p95(derived, 30) == 1000 → 1000 == 1000
L3541 perf.check(report) == report["perfMeasurements"] → [{'case': 'pe...0, ...], ...}] == [{'case': 'pe...0, ...], ...}]
L3542 perf.check(report)[1]["thresholdMetWithinLegalFixture"] is False → False is False
L3544 "| 1280 | 100.0 | 1000.0 | 達成 (100ms) | 達成 (1000ms) |" in markdown → '| 1280 | 100.0 | 1000.0 | 達成 (100ms) | 達成 (1000ms) |' in ['', '### 表計算の応答時間（隔離Chromium・計測器なし）', '空欄を含む1,000行×20列。実セル3,000個、明細999行の式、部署別集計と棒グラフを保存。正規化後402,986バイト。', '', '| 幅 | 入力p95(ms) | 派生p95(ms) | 入力目標 | 派生目標 |', '| --- | ---: | ---: | --- | --- |', ...]
L3545 "| 768 | 101.0 | 1000.0 | 未達 (100ms) | 達成 (1000ms) |" in markdown → '| 768 | 101.0 | 1000.0 | 未達 (100ms) | 達成 (1000ms) |' in ['', '### 表計算の応答時間（隔離Chromium・計測器なし）', '空欄を含む1,000行×20列。実セル3,000個、明細999行の式、部署別集計と棒グラフを保存。正規化後402,986バイト。', '', '| 幅 | 入力p95(ms) | 派生p95(ms) | 入力目標 | 派生目標 |', '| --- | ---: | ---: | --- | --- |', ...]
L3546 any("1,000行×20列" in row and "402,986" in row for row in markdown) → True
期待した例外 ValueError → 表計算の応答時間が基準を超過しました。幅768、入力101.0ms、集計とグラフ1000.0ms
L3558 perf.check_perf_measurements([one], ["perf-1280"], report["browser"], operation="input") == [one] → [{'case': 'pe...0, ...], ...}] == [{'case': 'pe...0, ...], ...}]
期待した例外 ValueError → 表計算性能試験の計測範囲が不一致です。
期待した例外 ValueError → 表計算性能試験の計測範囲が不一致です。
L3571 perf.check_perf_measurements([recovery], ["perf-1280"], report["browser"], operation="recovery") == [
        recovery
    ] → [{'case': 'pe...': True, ...}] == [{'case': 'pe...': True, ...}]
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算のHTTP 504復帰・確定世代の実観測が不一致です。
期待した例外 ValueError → 表計算性能試験の固定表が不一致です。
期待した例外 ValueError → 表計算性能試験のブラウザー契約と正本が不一致です。
L3609 perf.check_perf_measurements([report["perfMeasurements"][1]], ["perf-768"], report["browser"]) == [
        report["perfMeasurements"][1]
    ] → [{'case': 'pe...0, ...], ...}] == [{'case': 'pe...0, ...], ...}]
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の実ブラウザー幅が不足しています。
期待した例外 ValueError → 表計算性能試験の実ブラウザー幅が不足しています。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の実ブラウザー幅が不足しています。
期待した例外 ValueError → 表計算性能試験の実ブラウザー幅が不足しています。
期待した例外 ValueError → 表計算性能試験の実ブラウザー幅が不足しています。
期待した例外 ValueError → 表計算性能試験の実ブラウザー幅が不足しています。
期待した例外 ValueError → 表計算性能試験の実ブラウザー幅が不足しています。
期待した例外 ValueError → 表計算性能試験のブラウザー版が不正です。
期待した例外 ValueError → 表計算性能試験のブラウザー版が不正です。
期待した例外 ValueError → 表計算性能試験のブラウザー版が不正です。
期待した例外 ValueError → 表計算性能試験のブラウザー版が不正です。
期待した例外 ValueError → 表計算性能試験のブラウザー版が不正です。
期待した例外 ValueError → 表計算性能試験のブラウザー版が不正です。
期待した例外 ValueError → 表計算性能試験の母集団・閾値・時計が不一致です。
期待した例外 ValueError → 表計算性能試験の母集団・閾値・時計が不一致です。
期待した例外 ValueError → 表計算性能試験の母集団・閾値・時計が不一致です。
期待した例外 ValueError → 表計算性能試験の母集団・閾値・時計が不一致です。
期待した例外 ValueError → 表計算性能試験の母集団・閾値・時計が不一致です。
期待した例外 ValueError → 表計算性能試験の母集団・閾値・時計が不一致です。
期待した例外 ValueError → 表計算性能試験の母集団・閾値・時計が不一致です。
期待した例外 ValueError → 表計算性能試験の母集団・閾値・時計が不一致です。
```
