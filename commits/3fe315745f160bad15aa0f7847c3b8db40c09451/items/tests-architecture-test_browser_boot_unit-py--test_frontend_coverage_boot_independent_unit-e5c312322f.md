# 正常の配布一覧と実位置正規化、別位置・欠測・再開finallyをCPython host境界で確認する。

検査項目 `tests/architecture/test_browser_boot_unit.py::test_frontend_coverage_boot_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 RuntimeError → the source inventory was not delivered to the browser
L61 kwargs == {"branch": True, "include": [str(source)], "data_file": None, "config_file": False} → {'branch': Tr..._file': False} == {'branch': Tr..._file': False}
L92 (root / "executed").read_text() == "fixture" → 'fixture' == 'fixture'
L93 calls == ["start"] → ['start'] == ['start']
L56 values == [str(source)] → ['/tmp/pytest...t_in0/app.py'] == ['/tmp/pytest...t_in0/app.py']
L82 outfile == "_poc_browser_coverage.json" → '_poc_browser_coverage.json' == '_poc_browser_coverage.json'
L73 filename == str(source) → '/tmp/pytest-...ot_in0/app.py' == '/tmp/pytest-...ot_in0/app.py'
L95 actual["source_hashes"] == {"app.py": hashlib.sha256(source.read_bytes()).hexdigest()} → {'app.py': '0...84136f465c1e'} == {'app.py': '0...84136f465c1e'}
L96 actual["measured_before_touch"] == ["app.py"] → ['app.py'] == ['app.py']
L97 actual["platform"] == sys.platform and actual["trace_core"] == "pytrace" → ('linux' == 'linux'
L99 file["executed_lines"] == [1] and file["executed_branches"] == [[1, 2]] → ([1] == [1]
L100 file["missing_lines"] == [2] and file["missing_branches"] == [[1, -1]] → ([2] == [2]
L101 calls == ["start", "stop", "touch", "start"] → ['start', 'st...uch', 'start'] == ['start', 'st...uch', 'start']
期待した例外 RuntimeError → missing browser measurement or arcs
L106 calls == ["stop", "start"] → ['stop', 'start'] == ['stop', 'start']
期待した例外 RuntimeError → missing browser measurement or arcs
L106 calls == ["stop", "start"] → ['stop', 'start'] == ['stop', 'start']
期待した例外 RuntimeError → trace escaped source inventory
L106 calls == ["stop", "start"] → ['stop', 'start'] == ['stop', 'start']
L56 values == [str(source)] → ['/tmp/pytest...t_in0/app.py'] == ['/tmp/pytest...t_in0/app.py']
L82 outfile == "_poc_browser_coverage.json" → '_poc_browser_coverage.json' == '_poc_browser_coverage.json'
L73 filename == str(source) → '/tmp/pytest-...ot_in0/app.py' == '/tmp/pytest-...ot_in0/app.py'
期待した例外 RuntimeError → coverage positions did not match summary: app.py
L112 calls[-1] == "start" → 'start' == 'start'
L56 values == [str(source)] → ['/tmp/pytest...t_in0/app.py'] == ['/tmp/pytest...t_in0/app.py']
L82 outfile == "_poc_browser_coverage.json" → '_poc_browser_coverage.json' == '_poc_browser_coverage.json'
L73 filename == str(source) → '/tmp/pytest-...ot_in0/app.py' == '/tmp/pytest-...ot_in0/app.py'
期待した例外 RuntimeError → coverage positions did not match summary: app.py
L112 calls[-1] == "start" → 'start' == 'start'
L56 values == [str(source)] → ['/tmp/pytest...t_in0/app.py'] == ['/tmp/pytest...t_in0/app.py']
L82 outfile == "_poc_browser_coverage.json" → '_poc_browser_coverage.json' == '_poc_browser_coverage.json'
L73 filename == str(source) → '/tmp/pytest-...ot_in0/app.py' == '/tmp/pytest-...ot_in0/app.py'
期待した例外 RuntimeError → coverage positions did not match summary: app.py
L112 calls[-1] == "start" → 'start' == 'start'
L56 values == [str(source)] → ['/tmp/pytest...t_in0/app.py'] == ['/tmp/pytest...t_in0/app.py']
L82 outfile == "_poc_browser_coverage.json" → '_poc_browser_coverage.json' == '_poc_browser_coverage.json'
L73 filename == str(source) → '/tmp/pytest-...ot_in0/app.py' == '/tmp/pytest-...ot_in0/app.py'
期待した例外 RuntimeError → coverage positions did not match summary: app.py
L112 calls[-1] == "start" → 'start' == 'start'
L56 values == [str(source)] → ['/tmp/pytest...t_in0/app.py'] == ['/tmp/pytest...t_in0/app.py']
L82 outfile == "_poc_browser_coverage.json" → '_poc_browser_coverage.json' == '_poc_browser_coverage.json'
L73 filename == str(source) → '/tmp/pytest-...ot_in0/app.py' == '/tmp/pytest-...ot_in0/app.py'
期待した例外 RuntimeError → coverage positions did not match summary: app.py
L56 values == [str(source)] → ['/tmp/pytest...t_in0/app.py'] == ['/tmp/pytest...t_in0/app.py']
L82 outfile == "_poc_browser_coverage.json" → '_poc_browser_coverage.json' == '_poc_browser_coverage.json'
L73 filename == str(source) → '/tmp/pytest-...ot_in0/app.py' == '/tmp/pytest-...ot_in0/app.py'
期待した例外 RuntimeError → coverage positions did not match summary: app.py
L120 callable(module["normalize_points"]) and callable(module["measure"]) → (True and True)
L56 values == [str(source)] → ['/tmp/pytest...t_in0/app.py'] == ['/tmp/pytest...t_in0/app.py']
L82 outfile == "_poc_browser_coverage.json" → '_poc_browser_coverage.json' == '_poc_browser_coverage.json'
L73 filename == str(source) → '/tmp/pytest-...ot_in0/app.py' == '/tmp/pytest-...ot_in0/app.py'
L121 json.loads(js.window.fumiCoverageReport())["coverage"] == actual["coverage"] → {'files': {'a..., -1]], ...}}} == {'files': {'a..., -1]], ...}}}
```
