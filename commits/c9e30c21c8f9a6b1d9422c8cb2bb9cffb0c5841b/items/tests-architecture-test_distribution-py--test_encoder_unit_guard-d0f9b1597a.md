# 配備と証跡生成は展開後の配布版を照合し、専用計測の未達や版・実行・内容の不一致を拒否する。

検査項目 `tests/architecture/test_distribution.py::test_encoder_unit_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L227 check_report(ROOT, report, probe, source) == {"line": (90, 100, 90), "branch": (85, 100, 85)} → {'line': (90,...(85, 100, 85)} == {'line': (90,...(85, 100, 85)}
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
L268 script.index("build_encoder") < script.index("encoder_probe.py") < script.index("encoder_unit") → 240 < 306
L270 {REPORT.as_posix(), PROBE.as_posix()} <= set(paths) → {'build/evidence/encoder-unit-coverage.json', 'build/evidence/encoder.json'} <= {'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json', 'build/evidence/browser.jsonl', 'build/evidence/demo-intake', 'build/evidence/demo-review', 'build/evidence/encoder-unit-coverage.json', ...}
L271 "distribution" in workflow["jobs"]["G4"]["needs"] → 'distribution' in ['quality', 'acceptance', 'distribution', 'scale']
L423 not (run / "verified-distribution").exists() → not False
L421 not (destination / SOURCE).exists() and not (destination / "pyproject.toml").exists() → (not False and not False)
L437 result.returncode == 0 → 0 == 0
L439 result.returncode != 0 and message in result.stderr → (1 != 0 and '固定ロックがありません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...n check_report\n    raise ValueError("検証するチェックアウトにエンコーダーの固定ロックがありません。")\nValueError: 検証するチェックアウトにエンコーダーの固定ロックがありません。\n')
L439 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L437 result.returncode == 0 → 0 == 0
L439 result.returncode != 0 and message in result.stderr → (1 != 0 and 'チェックアウトが配布元SHAと一致しません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...", line 187, in manifest\n    raise ValueError("照合するチェックアウトが配布元SHAと一致しません。")\nValueError: 照合するチェックアウトが配布元SHAと一致しません。\n')
L459 report_steps[prepare + 1]["with"] == download → {'artifact-id...tch': 'error'} == {'artifact-id...tch': 'error'}
L460 download["path"] == "${{ runner.temp }}/verified-distribution" → '${{ runner.t...-distribution' == '${{ runner.t...-distribution'
L461 download["digest-mismatch"] == "error" → 'error' == 'error'
L473 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L473 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L473 result.returncode != 0 and message in result.stderr → (1 != 0 and '固定ロックがありません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("検証するチェックアウトにエンコーダーの固定ロックがありません。")\nValueError: 検証するチェックアウトにエンコーダーの固定ロックがありません。\n')
L473 result.returncode != 0 and message in result.stderr → (1 != 0 and '版・実行元・内容の不一致' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...e.py", line 200, in manifest\n    raise ValueError(f"版・実行元・内容の不一致: {group}")\nValueError: 版・実行元・内容の不一致: distribution\n')
L473 result.returncode != 0 and message in result.stderr → (1 != 0 and 'ブラウザー試験の工程に欠落または重複があります' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...", line 30, in check_receipt\n    raise ValueError("ブラウザー試験の工程に欠落または重複があります。")\nValueError: ブラウザー試験の工程に欠落または重複があります。\n')
L473 result.returncode != 0 and message in result.stderr → (1 != 0 and 'ブラウザーPythonの正本に対する実行観測が不足しています' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>... checked_stage\n    raise ValueError("ブラウザーPythonの正本に対する実行観測が不足しています。")\nValueError: ブラウザーPythonの正本に対する実行観測が不足しています。\n')
L502 not (reports / "build").exists() and not (reports / "cdk.out").exists() → (not False and not False)
L475 result.returncode == 0 → 0 == 0
L512 {f.relative_to(reports).as_posix() for f in (reports / directory).rglob("*") if f.is_file()} == {
            p for p in expected if p.startswith(directory + "/")
        } → {'build/evide...let.png', ...} == {'build/evide...let.png', ...}
L512 {f.relative_to(reports).as_posix() for f in (reports / directory).rglob("*") if f.is_file()} == {
            p for p in expected if p.startswith(directory + "/")
        } → {'cdk.out/Fum...emplate.json'} == {'cdk.out/Fum...emplate.json'}
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ... "PUB-046"}]}' == b'{"source": ... "PUB-046"}]}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ...sed_ms": 0}]}' == b'{"source": ...sed_ms": 0}]}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"base": "7...ed71c14f2"}]}' == b'{"base": "7...ed71c14f2"}]}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"hashes": ...", "0.23.3"]}' == b'{"hashes": ...", "0.23.3"]}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ...00, 101]]}}}}' == b'{"source": ...00, 101]]}}}}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"format": ... [1, -1]]}}}}' == b'{"format": ... [1, -1]]}}}}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L516 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L517 {name: (reports / name).read_bytes() for name in source_files} == source_files → {'packages/fr...},\n]\n', ...} == {'packages/fr...},\n]\n', ...}
L518 not (reports / "distribution.json").exists() → not False
L473 result.returncode != 0 and message in result.stderr → (1 != 0 and '上書きしません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>..._inputs\n    raise ValueError(f"既存の証跡入力を上書きしません: {path}")\nValueError: 既存の証跡入力を上書きしません: build/evidence/recovery.json\n')
L421 not (destination / SOURCE).exists() and not (destination / "pyproject.toml").exists() → (not False and not False)
L473 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L475 result.returncode == 0 → 0 == 0
L540 json.loads((reports / REPORT).read_text())["source"]["pr"] == "9" → '9' == '9'
```
