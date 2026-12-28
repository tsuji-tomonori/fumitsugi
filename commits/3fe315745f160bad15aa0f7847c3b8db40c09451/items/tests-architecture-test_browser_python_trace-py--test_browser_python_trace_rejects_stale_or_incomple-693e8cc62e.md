# 画面の計測は同じ版・全工程の実行明細だけを受け入れ、空や別版を拒否する。

検査項目 `tests/architecture/test_browser_python_trace.py::test_browser_python_trace_rejects_stale_or_incomplete_measurements`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → ブラウザーPythonの工程に欠落または余剰があります。
L63 candidate != report → {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run': 'fixture'}, 'stage': 'guides', 'port': '8042', 'injections': 2, ...}}} != {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
期待した例外 ValueError → ブラウザーPythonの正本に対する実行観測が不足しています。
L63 candidate != report → {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run': 'fixture'}, 'stage': 'demo', 'port': '8043', 'injections': 2, ...}, ...}} != {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
期待した例外 ValueError → ブラウザーPythonの実行元、バンドル、工程または計測に不一致があります。
L63 candidate != report → {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run': 'fixture'}, 'stage': 'demo', 'port': '8043', 'injections': 2, ...}, ...}} != {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
期待した例外 ValueError → ブラウザーPythonの実行元、バンドル、工程または計測に不一致があります。
L63 candidate != report → {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run': 'fixture'}, 'stage': 'demo', 'port': '8043', 'injections': 2, ...}, ...}} != {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
期待した例外 ValueError → ブラウザーPythonの工程間で実行版が一致しません。
L63 candidate != report → {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run': 'fixture'}, 'stage': 'demo', 'port': '8043', 'injections': 2, ...}, ...}} != {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
期待した例外 ValueError → ブラウザーPythonの遷移が不正または重複しています: app.py
L63 candidate != report → {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run': 'fixture'}, 'stage': 'demo', 'port': '8043', 'injections': 2, ...}, ...}} != {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
期待した例外 ValueError → ブラウザーPythonの遷移が不正または重複しています: app.py
L63 candidate != report → {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run': 'fixture'}, 'stage': 'demo', 'port': '8043', 'injections': 2, ...}, ...}} != {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
期待した例外 ValueError → ブラウザーPythonの遷移が不正または重複しています: app.py
L63 candidate != report → {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run': 'fixture'}, 'stage': 'demo', 'port': '8043', 'injections': 2, ...}, ...}} != {'format': 'chromium-pyodide-line-transitions-v1', 'source': {'sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'run'...aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
期待した例外 ValueError → ブラウザーPythonの計測対象が配布元の正本と一致しません。
```
