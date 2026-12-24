# 配備と証跡生成は展開後の配布版を照合し、専用計測の未達や版・実行・内容の不一致を拒否する。

検査項目 `tests/architecture/test_distribution.py::test_encoder_unit_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L237 check_report(ROOT, report, probe, source) == {"line": (90, 100, 90), "branch": (85, 100, 85)} → {'line': (90,...(85, 100, 85)} == {'line': (90,...(85, 100, 85)}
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
L278 script.index("build_encoder") < script.index("encoder_probe.py") < script.index("encoder_unit") → 362 < 428
L280 {REPORT.as_posix(), PROBE.as_posix()} <= set(paths) → {'build/evidence/encoder-unit-coverage.json', 'build/evidence/encoder.json'} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json', 'build/evidence/browser.jsonl', 'build/evidence/demo-intake', 'build/evidence/demo-review', ...}
L281 "distribution" in workflow["jobs"]["G4"]["needs"] → 'distribution' in ['quality', 'acceptance', 'distribution', 'scale']
L566 not (run / "verified-distribution").exists() → not False
L564 not (destination / SOURCE).exists() and not (destination / "pyproject.toml").exists() → (not False and not False)
L580 result.returncode == 0 → 0 == 0
L582 result.returncode != 0 and message in result.stderr → (1 != 0 and '固定ロックがありません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...n check_report\n    raise ValueError("検証するチェックアウトにエンコーダーの固定ロックがありません。")\nValueError: 検証するチェックアウトにエンコーダーの固定ロックがありません。\n')
L582 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L580 result.returncode == 0 → 0 == 0
L582 result.returncode != 0 and message in result.stderr → (1 != 0 and 'チェックアウトが配布元SHAと一致しません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...", line 285, in manifest\n    raise ValueError("照合するチェックアウトが配布元SHAと一致しません。")\nValueError: 照合するチェックアウトが配布元SHAと一致しません。\n')
L602 report_steps[prepare + 1]["with"] == download → {'artifact-id...tch': 'error'} == {'artifact-id...tch': 'error'}
L603 download["path"] == "${{ runner.temp }}/verified-distribution" → '${{ runner.t...-distribution' == '${{ runner.t...-distribution'
L604 download["digest-mismatch"] == "error" → 'error' == 'error'
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布物が別の版です' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>.../packages/tools/ci/provenance.py", line 281, in manifest\n    raise ValueError("配布物が別の版です。")\nValueError: 配布物が別の版です。\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布物と再生成結果が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...ools/ci/provenance.py", line 239, in files\n    raise ValueError("配布物と再生成結果が一致しません。")\nValueError: 配布物と再生成結果が一致しません。\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '固定ロックがありません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("検証するチェックアウトにエンコーダーの固定ロックがありません。")\nValueError: 検証するチェックアウトにエンコーダーの固定ロックがありません。\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '版・実行元・内容の不一致' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...e.py", line 302, in manifest\n    raise ValueError(f"版・実行元・内容の不一致: {group}")\nValueError: 版・実行元・内容の不一致: distribution\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '版・実行元・内容の不一致' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...e.py", line 302, in manifest\n    raise ValueError(f"版・実行元・内容の不一致: {group}")\nValueError: 版・実行元・内容の不一致: distribution\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '版・実行元・内容の不一致' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...e.py", line 302, in manifest\n    raise ValueError(f"版・実行元・内容の不一致: {group}")\nValueError: 版・実行元・内容の不一致: distribution\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and 'ブラウザー試験の工程に欠落または重複があります' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...", line 31, in check_receipt\n    raise ValueError("ブラウザー試験の工程に欠落または重複があります。")\nValueError: ブラウザー試験の工程に欠落または重複があります。\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '集計が実行位置と一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...", line 145, in check_report\n    raise ValueError("ブラウザー網羅率の集計が実行位置と一致しません。")\nValueError: ブラウザー網羅率の集計が実行位置と一致しません。\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and 'ブラウザーPythonの正本に対する実行観測が不足しています' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>... checked_stage\n    raise ValueError("ブラウザーPythonの正本に対する実行観測が不足しています。")\nValueError: ブラウザーPythonの正本に対する実行観測が不足しています。\n')
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布生成の測定が別のソース' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>..., line 94, in verify_receipt\n    raise ValueError("配布生成の測定が別のソースまたは依存ロックです。")\nValueError: 配布生成の測定が別のソースまたは依存ロックです。\n')
L678 not (reports / "build").exists() and not (reports / "cdk.out").exists() → (not False and not False)
L618 result.returncode == 0 → 0 == 0
L688 {f.relative_to(reports).as_posix() for f in (reports / directory).rglob("*") if f.is_file()} == {
            p for p in expected if p.startswith(directory + "/")
        } → {'build/evide...top.png', ...} == {'build/evide...top.png', ...}
L688 {f.relative_to(reports).as_posix() for f in (reports / directory).rglob("*") if f.is_file()} == {
            p for p in expected if p.startswith(directory + "/")
        } → {'cdk.out/Fum...emplate.json'} == {'cdk.out/Fum...emplate.json'}
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ...bf7f5a409"}]}' == b'{"source": ...bf7f5a409"}]}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"receipts"...total": 4}}}}' == b'{"receipts"...total": 4}}}}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ...sed_ms": 0}]}' == b'{"source": ...sed_ms": 0}]}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'<!doctype h...4\xe8\xbc\x83' == b'<!doctype h...4\xe8\xbc\x83'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"base": "6...ed71c14f2"}]}' == b'{"base": "6...ed71c14f2"}]}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"hashes": ...", "0.23.3"]}' == b'{"hashes": ...", "0.23.3"]}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"format": ... [1, -1]]}}}}' == b'{"format": ... [1, -1]]}}}}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ...00, 101]]}}}}' == b'{"source": ...00, 101]]}}}}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ...modules": 4}}' == b'{"source": ...modules": 4}}'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L692 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L693 {name: (reports / name).read_bytes() for name in source_files} == source_files → {'packages/ag... ()))\n', ...} == {'packages/ag... ()))\n', ...}
L694 not (reports / "distribution.json").exists() → not False
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '上書きしません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>..._inputs\n    raise ValueError(f"既存の証跡入力を上書きしません: {path}")\nValueError: 既存の証跡入力を上書きしません: build/evidence/recovery.json\n')
L564 not (destination / SOURCE).exists() and not (destination / "pyproject.toml").exists() → (not False and not False)
L616 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L618 result.returncode == 0 → 0 == 0
L716 json.loads((reports / REPORT).read_text())["source"]["pr"] == "9" → '9' == '9'
```
