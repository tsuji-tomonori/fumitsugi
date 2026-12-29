# 同じ全導線を1・2並列で一度ずつ実行し、時間・独立ポート・依存の記録の欠落や改変を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_parallel_receipts`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L584 "--download-wheels --workers 2" in script → '--download-wheels --workers 2' in '.venv/bin/python -m packages.tools.ci.browser_coverage \\\n  "$RUNNER_TEMP/pyodide-coverage-wheels" build/evidence/br...ls --workers 2 >> "$GITHUB_STEP_SUMMARY"\n.venv/bin/python -m packages.tools.ci.provenance stamp distribution-core .\n'
L598 values == {
            mode: {"mode": mode, "port": port} for mode, port in scenario_plan(8044, workers).items()
        } → {'reader': {'...': 8050}, ...} == {'reader': {'...': 8050}, ...}
L601 set(values) == WORKFLOWS.keys() → {'approval-gr...-intake', ...} == dict_keys(['r...nt-recovery'])
L603 check_timing(timing, source) == workers → 1 == 1
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測のポートまたは実行区間が不正です。
期待した例外 ValueError → 固定依存の取得・キャッシュ記録が不正です。
L598 values == {
            mode: {"mode": mode, "port": port} for mode, port in scenario_plan(8044, workers).items()
        } → {'reader': {'...': 8050}, ...} == {'reader': {'...': 8050}, ...}
L601 set(values) == WORKFLOWS.keys() → {'approval-gr...-intake', ...} == dict_keys(['r...nt-recovery'])
L603 check_timing(timing, source) == workers → 2 == 2
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測の版・実行時間・導線・依存が不一致です。
期待した例外 ValueError → 並列計測のポートまたは実行区間が不正です。
期待した例外 ValueError → 固定依存の取得・キャッシュ記録が不正です。
L623 results[0] == results[1] → {'reader': {'...': 8050}, ...} == {'reader': {'...': 8050}, ...}
期待した例外 ValueError → ブラウザー専用計測の並列数は1または2です。
期待した例外 ValueError → 各導線と利用集計の予備ポートを確保できません。
```
