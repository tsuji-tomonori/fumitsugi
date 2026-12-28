# ブラウザー試験は分割しても全工程を一度ずつ行い、画像の親工程を待ち、欠落・重複・別の実行を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_browser_run_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1323 script.count("-m packages.tools.ci.browser_runs") == 1 → 1 == 1
L1324 not any(command[0] in script for command in COMMANDS.values()) → not False
L1339 "lifecycle" in seen → 'lifecycle' in {'lifecycle'}
L1341 seen == {"lifecycle", "intake", "portal"} → {'intake', 'l...le', 'portal'} == {'intake', 'l...le', 'portal'}
L1343 seen == {"lifecycle", "intake", "portal", "demo"} → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1349 receipt["workers"] == workers → 1 == 1
L1337 portal_started.wait(timeout=3) → True
L1339 "lifecycle" in seen → 'lifecycle' in {'lifecycle', 'portal'}
L1341 seen == {"lifecycle", "intake", "portal"} → {'intake', 'l...le', 'portal'} == {'intake', 'l...le', 'portal'}
L1343 seen == {"lifecycle", "intake", "portal", "demo"} → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1349 receipt["workers"] == workers → 2 == 2
L1352 inventories[0] == inventories[1] → [{'id': 'life...apsed_ms': 0}] == [{'id': 'life...apsed_ms': 0}]
L1353 tuple(row["id"] for row in inventories[0]) == tuple(COMMANDS) → ('lifecycle',...mo', 'guides') == ('lifecycle',...mo', 'guides')
L1356 (
            logs.count(f"Browser stage {stage} start") == logs.count(f"Browser stage {stage} complete (0 ms)") == 2
        ) → 2 == 2
L1356 (
            logs.count(f"Browser stage {stage} start") == logs.count(f"Browser stage {stage} complete (0 ms)") == 2
        ) → 2 == 2
L1356 (
            logs.count(f"Browser stage {stage} start") == logs.count(f"Browser stage {stage} complete (0 ms)") == 2
        ) → 2 == 2
L1356 (
            logs.count(f"Browser stage {stage} start") == logs.count(f"Browser stage {stage} complete (0 ms)") == 2
        ) → 2 == 2
L1356 (
            logs.count(f"Browser stage {stage} start") == logs.count(f"Browser stage {stage} complete (0 ms)") == 2
        ) → 2 == 2
期待した例外 ValueError → 生成物の差分: ['browser-run.json']
期待した例外 ValueError → ブラウザー試験の工程に欠落または重複があります。
期待した例外 ValueError → ブラウザー試験の工程に欠落または重複があります。
期待した例外 ValueError → 完了していないブラウザー試験があります。
期待した例外 ValueError → ブラウザー試験の実行元か分割数が不一致です。
L1386 name != "demo" → 'lifecycle' != 'demo'
L1386 name != "demo" → 'portal' != 'demo'
期待した例外 RuntimeError → 撮影失敗
L1391 not report.exists() → not False
L1393 f"Browser stage {failed_stage} start" in log → 'Browser stage intake start' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (0 ms)\nBrowser stage intake start\nBrowser stage portal start\nBrowser stage portal complete (0 ms)\n'
L1394 f"Browser stage {failed_stage} complete" not in log and "Browser stage demo start" not in log → ('Browser sta...ake complete' not in 'Browser sta...ete (0 ms)\n'
L1386 name != "demo" → 'lifecycle' != 'demo'
L1386 name != "demo" → 'intake' != 'demo'
期待した例外 RuntimeError → 撮影失敗
L1391 not report.exists() → not False
L1393 f"Browser stage {failed_stage} start" in log → 'Browser stage portal start' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (0 ms)\nBrowser stage intake start\nBrowser stage intake complete (0 ms)\nBrowser stage portal start\n'
L1394 f"Browser stage {failed_stage} complete" not in log and "Browser stage demo start" not in log → ('Browser sta...tal complete' not in 'Browser sta...rtal start\n'
L1402 name != "demo" → 'lifecycle' != 'demo'
L1402 name != "demo" → 'intake' != 'demo'
期待した例外 TimeoutExpired → Command '['node', 'portal.cjs']' timed out after 1920 seconds
L1407 not report.exists() → not False
L1409 "Browser stage portal start" in log and "Browser stage portal complete" not in log → ('Browser stage portal start' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (0 ms)\nBrowser stage intake start\nBrowser stage intake complete (0 ms)\nBrowser stage portal start\n' and 'Browser sta...tal complete' not in 'Browser sta...rtal start\n'
L1410 "Browser stage demo start" not in log → 'Browser stage demo start' not in 'Browser sta...rtal start\n'
```
