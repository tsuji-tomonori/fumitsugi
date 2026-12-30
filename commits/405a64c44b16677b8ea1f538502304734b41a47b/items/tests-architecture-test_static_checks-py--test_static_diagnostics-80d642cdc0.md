# 検査器の実出力と診断位置を照合し、正常例の誤検出・対照の見逃し・対象欠落を拒否する。

検査項目 `tests/architecture/test_static_checks.py::test_static_diagnostics`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L153 result["files"] == [src.name] → ['src.py'] == ['src.py']
L154 result["probes"] == {
        "lint_backend": [[1, "UP035"], [6, "B006"], [9, "UP006"], [13, "S307"], [16, "PT009"]]
    } → {'lint_backen...16, 'PT009']]} == {'lint_backen...16, 'PT009']]}
L157 result["diagnostics"][0][0:3] == ["src.py", 1, "UP035"] → ['src.py', 1, 'UP035'] == ['src.py', 1, 'UP035']
期待した例外 ValueError → 型・Lint対照の検出漏れです。ruff [{1: 'UP035', 6: 'B006', 9: 'UP006', 16: 'PT009'}]
期待した例外 ValueError → 正常例または想定外の位置への診断です。ruff lint_backend.py 4 S307
L167 list(checks.diagnostics(tmp_path, "mypy", (mypy, logs), [src.name])) == [
        ("src.py", 1, "arg-type", "wrong")
    ] → [('src.py', 1...pe', 'wrong')] == [('src.py', 1...pe', 'wrong')]
期待した例外 ValueError → mypyの対象が一致しません。2 / 1
L176 list(checks.diagnostics(tmp_path, "pyright", (pyright, ""), [src.name])) == [
        ("src.py", 1, "reportCallIssue", "wrong")
    ] → [('src.py', 1...ue', 'wrong')] == [('src.py', 1...ue', 'wrong')]
期待した例外 ValueError → Pyrightの計測対象・設定に不足があります。config
期待した例外 ValueError → Pyrightの計測対象・設定に不足があります。
期待した例外 ValueError → 検査器が失敗しました。mypy status=2 bad configuration
L193 intercepted[0]["timeout"] == 600 → 600 == 600
L194 "MYPYPATH" not in intercepted[0]["env"] → 'MYPYPATH' not in {'ACCEPT_EULA': 'Y', 'ACTIONS_ORCHESTRATION_ID': 'bf0f1948-12df-8498-a08d-d4de2eacc827.acceptance.__default', 'ACTIONS_RUNNER_ACTION_ARCHIVE_CACHE': '/opt/actionarchivecache', 'ACTIONS_RUNNER_RETURN_JOB_RESULT_FOR_HOSTED': '1', ...}
期待した例外 ValueError → Ruffの対象が一致しません。
期待した例外 ValueError → 診断位置の不一致です。pyright other.py 1
L203 checks.measure(tmp_path, paths) == {"ruff": files, "mypy": sorted(area), "pyright": sorted(area)} → {'mypy': ['pa...ity.py', ...]} == {'ruff': ['co...api.py', ...]}
L204 not list(tmp_path.glob("static_probe_*")) → not []
```
