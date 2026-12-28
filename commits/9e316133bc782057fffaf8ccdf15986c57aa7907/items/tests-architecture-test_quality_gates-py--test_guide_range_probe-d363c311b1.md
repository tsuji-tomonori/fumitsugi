# 本物のNodeで案内の観測点を計測し、未実行分岐・重複の一部・未読込・別ソースを成功範囲から区別する。

検査項目 `tests/architecture/test_quality_gates.py::test_guide_range_probe`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1445 result["files"] == {
        program.name: digest(program.read_bytes()),
        unreachable.name: digest(unreachable.read_bytes()),
    } → {'probe.cjs':...4fae0fe9d1c0'} == {'probe.cjs':...4fae0fe9d1c0'}
L1449 [(row["condition"], row["status"], row["occurrences"]) for row in result["rows"]] == [
        ("LIVE", "全実行範囲あり", [True]),
        ("BRANCH", "全実行範囲あり", [True]),
        ("DEAD-BRANCH", "未実行範囲", [False]),
        ("UNUSED", "未実行範囲", [False]),
        ("DUPLICATED", "一部実行範囲あり", [True, False]),
        ("MISSING", "未計測", [None]),
    ] → [('LIVE', '全実...未計測', [None])] == [('LIVE', '全実...未計測', [None])]
L1457 "assert式の評価結果" in result["scope"] → 'assert式の評価結果' in 'Nodeの実行範囲。assert式の評価結果・ブラウザーDOMの内部処理・物理端末を証明しない。'
L1458 spans("😀a日b", "日") == [(3, 4)] → [(3, 4)] == [(3, 4)]
L1459 range_status((2, 7), [(0, 10, 1, True), (4, 6, 0, True)]) is False → False is False
L1460 range_status((2, 7), [(0, 10, 1, False)]) is None → None is None
L1461 range_status((2, 7), []) is None → None is None
期待した例外 ValueError → Nodeの実行範囲記録が不正です。
期待した例外 ValueError → Nodeの実行範囲記録が不正です。
期待した例外 ValueError → 計測対象の欠落または重複があります。
期待した例外 ValueError → 計測対象の欠落または重複があります。
期待した例外 ValueError → 実装に存在しない観測点です。
期待した例外 ValueError → 計測対象のソースがありません。
期待した例外 CalledProcessError → Command '['node', '-e', 'process.exit(1)']' returned non-zero exit status 1.
期待した例外 ValueError → 実行の前後で計測対象のソースが異なります。
期待した例外 ValueError → 通常案内の観測点がありません。UI-001
期待した例外 ValueError → 工程に対応するソースがありません。UI-001: tests/e2e/missing.cjs
期待した例外 ValueError → 通常案内の観測点が欠落または重複しています。
期待した例外 ValueError → 通常案内の観測点が欠落または重複しています。
L1571 len(expected["conditions"]) == 6 and len(expected["observations"]) == 9 → (6 == 6 and 9 == 9)
L1572 sample_status((1, 8), [(0, 10, 1, True), (4, 6, 0, True)]) == SOME → '\u4e00\u90e8...2\u3042\u308a' == '\u4e00\u90e8...2\u3042\u308a'
期待した例外 ValueError → Nodeの実行範囲が保存されませんでした。
期待した例外 ValueError → Nodeの計測試行が不正です。
期待した例外 ValueError → Nodeの計測試行が不正です。
期待した例外 ValueError → 局所診断に正式ブラウザー実行記録を混ぜられません。
期待した例外 ValueError → Nodeの全工程に対応するブラウザー実行記録がありません。
期待した例外 ValueError → Nodeの工程を二重に計測しています。portal
L1593 diagnostic["mode"] == "局所診断" → '\u5c40\u6240\u8a3a\u65ad' == '\u5c40\u6240\u8a3a\u65ad'
L1594 diagnostic["summary"]["conditions"] == {
            "UI-001": ALL,
            "UI-002": ALL,
            "UI-003": ALL,
            "UI-004": UNKNOWN,
            "UI-005": UNKNOWN,
            "UI-006": SOME,
        } → {'UI-001': '全...': '未計測', ...} == {'UI-001': '全...': '未計測', ...}
L1603 [row["status"] for row in rows if row["condition"] == "UI-006"] == [SOME, NONE, NONE, UNKNOWN] → ['一部実行範囲あり', ...未実行範囲', '未計測'] == ['一部実行範囲あり', ...未実行範囲', '未計測']
L1604 [row["measurement"] for row in rows if row["condition"] == "UI-006"][-1] == "ソース未観測" → '\u30bd\u30fc...a\u89b3\u6e2c' == '\u30bd\u30fc...a\u89b3\u6e2c'
L1605 next(row for row in rows if row["stage"] == "demo")["measurement"] == "工程未計測" → '\u5de5\u7a0b...a\u8a08\u6e2c' == '\u5de5\u7a0b...a\u8a08\u6e2c'
期待した例外 ValueError → Nodeの計測工程に過不足があります。
L1608 not (work / "report.json").exists() → not False
期待した例外 ValueError → Nodeの計測工程に過不足があります。
期待した例外 ValueError → 案内の計測前後でソースが一致しません。
L1621 check_report(full, source, root, 1, receipt_bytes)["conditions"]["UI-006"] == SOME → '\u4e00\u90e8...2\u3042\u308a' == '\u4e00\u90e8...2\u3042\u308a'
L1623 full["summary"]["conditions"]["UI-004"] == ALL → '\u5168\u5b9f...2\u3042\u308a' == '\u5168\u5b9f...2\u3042\u308a'
期待した例外 ValueError → 案内のNode実行範囲と実行元・集計が不一致です。
期待した例外 ValueError → ブラウザー試験の実行元か分割数が不一致です。
期待した例外 ValueError → 案内のNode実行範囲と実行元・集計が不一致です。
期待した例外 ValueError → 案内のNode実行範囲と実行元・集計が不一致です。
期待した例外 ValueError → 完了していないブラウザー試験があります。
期待した例外 ValueError → 案内の計測ソースと実行元SHAが一致しません。
期待した例外 ValueError → 案内のNode実行範囲と実行元・集計が不一致です。
期待した例外 ValueError → 案内のNode実行範囲と実行元・集計が不一致です。
期待した例外 ValueError → 案内のNode実行範囲と実行元・集計が不一致です。
期待した例外 ValueError → Nodeの計測工程に過不足があります。
期待した例外 ValueError → Nodeの工程・記録元またはソースが不一致です。portal
期待した例外 ValueError → Nodeの工程入口を実測できませんでした。portal
期待した例外 ValueError → Nodeの実行範囲記録が不正です。tests/e2e/portal.cjs
期待した例外 ValueError → Nodeの実行範囲記録が不正です。tests/e2e/portal.cjs
期待した例外 ValueError → Nodeの実行範囲記録が不正です。tests/e2e/portal.cjs
期待した例外 ValueError → Nodeの実行範囲記録が不正です。tests/e2e/shared.cjs
期待した例外 ValueError → 案内の計測ソースと実行元SHAが一致しません。
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/portal.cjs']' returned non-zero exit status 1.
L1673 another.stages == {} and not (failed / "report.json").exists() → ({} == {}
```
