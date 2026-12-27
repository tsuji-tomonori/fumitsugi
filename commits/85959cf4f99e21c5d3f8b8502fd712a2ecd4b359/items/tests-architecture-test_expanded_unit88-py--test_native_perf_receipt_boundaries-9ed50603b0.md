# 性能の達成・未達と測定対象を分離し、欠測や偽p95、秘匿対象入りの実測票を受理しない。

検査項目 `tests/architecture/test_expanded_unit88.py::test_native_perf_receipt_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2873 contract["candidate"] == {
        "rows": 1000,
        "columns": 20,
        "admissible": False,
        "reason": "全候補セル数が保存上限を超えるため、合法な独立fixtureで測定。",
    } → {'rows': 1000...立fixtureで測定。'} == {'rows': 1000...立fixtureで測定。'}
L2879 (contract["samples"], contract["warmup"], contract["inputTarget"], contract["derivedTarget"]) == (
        30,
        3,
        100,
        1000,
    ) → (30, 3, 100, 1000) == (30, 3, 100, 1000)
L2885 (legal["rows"], legal["columns"], legal["storedCells"]) == (240, 20, 720) → (240, 20, 720) == (240, 20, 720)
L2886 90_000 <= legal["normalizedBytes"] <= 100_000 → 97718 <= 100000
L2925 perf.p95(input_good, 30) == 100 → 100 == 100
L2926 perf.p95(input_bad, 30) == 101 → 101 == 101
L2927 perf.p95(derived, 30) == 1000 → 1000 == 1000
L2928 perf.check(report) == report["perfMeasurements"] → [{'case': 'pe...0, ...], ...}] == [{'case': 'pe...0, ...], ...}]
L2929 perf.check(report)[1]["thresholdMetWithinLegalFixture"] is False → False is False
L2931 "| 1280 | 100.0 | 1000.0 | 達成 (100ms) | 達成 (1000ms) |" in markdown → '| 1280 | 100.0 | 1000.0 | 達成 (100ms) | 達成 (1000ms) |' in ['', '### 表計算の性能候補（隔離Chromium・計測器なし）', '初期候補1000×20は現保存容量を超えるため対象外（達成判定なし）。合法な240×20・保存セル720個・97,718バイトの合成表を使用。', '', '| 幅 | 入力p95(ms) | 派生p95(ms) | 入力目標 | 派生目標 |', '| --- | ---: | ---: | --- | --- |', ...]
L2932 "| 768 | 101.0 | 1000.0 | 未達 (100ms) | 達成 (1000ms) |" in markdown → '| 768 | 101.0 | 1000.0 | 未達 (100ms) | 達成 (1000ms) |' in ['', '### 表計算の性能候補（隔離Chromium・計測器なし）', '初期候補1000×20は現保存容量を超えるため対象外（達成判定なし）。合法な240×20・保存セル720個・97,718バイトの合成表を使用。', '', '| 幅 | 入力p95(ms) | 派生p95(ms) | 入力目標 | 派生目標 |', '| --- | ---: | ---: | --- | --- |', ...]
L2933 any("達成判定なし" in row for row in markdown) → True
L2940 perf.check_perf_measurements([one], ["perf-1280"], report["browser"], operation="input") == [one] → [{'case': 'pe...0, ...], ...}] == [{'case': 'pe...0, ...], ...}]
期待した例外 ValueError → 表計算性能試験の計測範囲が不一致です。
期待した例外 ValueError → 表計算性能試験の計測範囲が不一致です。
L2953 perf.check_perf_measurements([recovery], ["perf-1280"], report["browser"], operation="recovery") == [
        recovery
    ] → [{'case': 'pe...: False, ...}] == [{'case': 'pe...: False, ...}]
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
L2991 perf.check_perf_measurements([report["perfMeasurements"][1]], ["perf-768"], report["browser"]) == [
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
