# 専用ロックの配布版を展開後も照合し、行・分岐の未達や版、計測の不一致を拒否する。

検査項目 `tests/architecture/test_distribution.py::test_encoder_unit_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L79 check_report(ROOT, report, probe, source) == {"line": (90, 100, 90), "branch": (85, 100, 85)} → {'line': (90,...(85, 100, 85)} == {'line': (90,...(85, 100, 85)}
期待した例外 ValueError → encoder line: 89/100 が 90％を満たしません。
期待した例外 ValueError → encoder branch: 84/100 が 85％を満たしません。
期待した例外 ValueError → 不正な計測値: handler.py covered_branches
期待した例外 ValueError → 網羅率ファイル欠落: ['handler.py']
期待した例外 ValueError → エンコーダーの単体計測に配布元以外のコードがあります。
期待した例外 ValueError → エンコーダーの分岐測定がありません。
期待した例外 ValueError → エンコーダーの単体条件に未実行または未達があります。
期待した例外 ValueError → 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。
期待した例外 ValueError → 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。
期待した例外 ValueError → 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。
期待した例外 ValueError → 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。
期待した例外 ValueError → 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。
期待した例外 ValueError → encoder line: 計測値と実行箇所が一致しません。
L120 script.index("build_encoder") < script.index("encoder_probe.py") < script.index("encoder_unit") → 240 < 306
L122 {REPORT.as_posix(), PROBE.as_posix()} <= set(paths) → {'build/evidence/encoder-unit-coverage.json', 'build/evidence/encoder.json'} <= {'build/evidence/browser.jsonl', 'build/evidence/demo-intake', 'build/evidence/demo-review', 'build/evidence/encoder-unit-coverage.json', 'build/evidence/encoder.json', 'build/evidence/recovery.json', ...}
L123 "distribution" in workflow["jobs"]["G4"]["needs"] → 'distribution' in ['quality', 'acceptance', 'distribution', 'scale']
L233 not (extracted / SOURCE).exists() and not (extracted / "pyproject.toml").exists() → (not False and not False)
L245 result.returncode == 0 → 0 == 0
L247 result.returncode != 0 and message in result.stderr → (1 != 0 and '固定ロックがありません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...n check_report\n    raise ValueError("検証するチェックアウトにエンコーダーの固定ロックがありません。")\nValueError: 検証するチェックアウトにエンコーダーの固定ロックがありません。\n')
L247 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L245 result.returncode == 0 → 0 == 0
L247 result.returncode != 0 and message in result.stderr → (1 != 0 and 'チェックアウトが配布元SHAと一致しません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...", line 180, in manifest\n    raise ValueError("照合するチェックアウトが配布元SHAと一致しません。")\nValueError: 照合するチェックアウトが配布元SHAと一致しません。\n')
```
