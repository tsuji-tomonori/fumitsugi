# 4工程の計測を独立に記録し、生成物や空の計測を合格に混ぜない。

検査項目 `tests/architecture/test_browser_python_trace.py::test_browser_python_trace_keeps_source_and_runtime_separate`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L85 namespace["start"]() == 1 and (dist / "app.py").read_bytes() == original → (1 == 1 and b'def start()...   return 1\n' == b'def start()...   return 1\n'
期待した例外 ValueError → ブラウザーPythonの入口と正本のハッシュが異なります。
L94 spec["stage"] == stage and spec["source"] == source and spec["port"] == PORTS[stage] → ('lifecycle' == 'lifecycle'
L95 env["NODE_OPTIONS"].startswith("--no-warnings --require=") → True
L96 "editor_contract.py" not in spec["inventory"] → 'editor_contract.py' not in {'app.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}, 'workspace.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}}
L94 spec["stage"] == stage and spec["source"] == source and spec["port"] == PORTS[stage] → ('intake' == 'intake'
L95 env["NODE_OPTIONS"].startswith("--no-warnings --require=") → True
L96 "editor_contract.py" not in spec["inventory"] → 'editor_contract.py' not in {'app.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}, 'workspace.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}}
L94 spec["stage"] == stage and spec["source"] == source and spec["port"] == PORTS[stage] → ('portal' == 'portal'
L95 env["NODE_OPTIONS"].startswith("--no-warnings --require=") → True
L96 "editor_contract.py" not in spec["inventory"] → 'editor_contract.py' not in {'app.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}, 'workspace.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}}
L94 spec["stage"] == stage and spec["source"] == source and spec["port"] == PORTS[stage] → ('demo' == 'demo'
L95 env["NODE_OPTIONS"].startswith("--no-warnings --require=") → True
L96 "editor_contract.py" not in spec["inventory"] → 'editor_contract.py' not in {'app.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}, 'workspace.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}}
L94 spec["stage"] == stage and spec["source"] == source and spec["port"] == PORTS[stage] → ('guides' == 'guides'
L95 env["NODE_OPTIONS"].startswith("--no-warnings --require=") → True
L96 "editor_contract.py" not in spec["inventory"] → 'editor_contract.py' not in {'app.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}, 'workspace.py': {'sha256': '0de7db9f9e7deb8260405669cdf84467d30d728319cf18b6fe2dbbecfbb5f373', 'lines': 2}}
L100 json.loads(target.read_text()) == report → {'format': 'c...', ...}, ...}} == {'format': 'c...2, ...}, ...}}
L101 "| portal | 3.12.7 | 2/2 | 4 |" in summary(report) → '| portal | 3.12.7 | 2/2 | 4 |' in '### Chromium内のPython実行観測\n\n行間遷移の観測数です。通常のPythonのC0/C1や全行の網羅率とは別です。\n\n| 工程 | PyodideのPython | 観測ファイル | 重複を除いた遷移 |\n|...s | 3.12.7 | 2/2 | 4 |\n| intake | 3.12.7 | 2/2 | 4 |\n| lifecycle | 3.12.7 | 2/2 | 4 |\n| portal | 3.12.7 | 2/2 | 4 |'
L102 "C0/C1" in summary(report) → 'C0/C1' in '### Chromium内のPython実行観測\n\n行間遷移の観測数です。通常のPythonのC0/C1や全行の網羅率とは別です。\n\n| 工程 | PyodideのPython | 観測ファイル | 重複を除いた遷移 |\n|...s | 3.12.7 | 2/2 | 4 |\n| intake | 3.12.7 | 2/2 | 4 |\n| lifecycle | 3.12.7 | 2/2 | 4 |\n| portal | 3.12.7 | 2/2 | 4 |'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_browser_python_trace_keep0/raw/demo.json'
期待した例外 ValueError → ブラウザーPythonのテスト配布物が正本と一致しません。
```
