# ブラウザー試験は分割しても全工程を一度ずつ行い、画像の親工程を待ち、欠落・重複・別の実行を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_browser_run_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1183 script.count("-m packages.tools.ci.browser_runs") == 1 → 1 == 1
L1184 not any(command[0] in script for command in COMMANDS.values()) → not False
L1199 "lifecycle" in seen → 'lifecycle' in {'lifecycle'}
L1201 seen == {"lifecycle", "intake", "portal"} → {'intake', 'l...le', 'portal'} == {'intake', 'l...le', 'portal'}
L1203 seen == {"lifecycle", "intake", "portal", "demo"} → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1209 receipt["workers"] == workers → 1 == 1
L1197 portal_started.wait(timeout=3) → True
L1199 "lifecycle" in seen → 'lifecycle' in {'lifecycle', 'portal'}
L1201 seen == {"lifecycle", "intake", "portal"} → {'intake', 'l...le', 'portal'} == {'intake', 'l...le', 'portal'}
L1203 seen == {"lifecycle", "intake", "portal", "demo"} → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1209 receipt["workers"] == workers → 2 == 2
L1212 inventories[0] == inventories[1] → [{'id': 'life...apsed_ms': 0}] == [{'id': 'life...apsed_ms': 0}]
L1213 tuple(row["id"] for row in inventories[0]) == tuple(COMMANDS) → ('lifecycle',...mo', 'guides') == ('lifecycle',...mo', 'guides')
期待した例外 ValueError → 生成物の差分: ['browser-run.json']
期待した例外 ValueError → ブラウザー試験の工程に欠落または重複があります。
期待した例外 ValueError → ブラウザー試験の工程に欠落または重複があります。
期待した例外 ValueError → 完了していないブラウザー試験があります。
期待した例外 ValueError → ブラウザー試験の実行元か分割数が不一致です。
L1241 name != "demo" → 'lifecycle' != 'demo'
L1241 name != "demo" → 'portal' != 'demo'
期待した例外 RuntimeError → 撮影失敗
L1246 not report.exists() → not False
L1241 name != "demo" → 'lifecycle' != 'demo'
L1241 name != "demo" → 'intake' != 'demo'
期待した例外 RuntimeError → 撮影失敗
L1246 not report.exists() → not False
```
