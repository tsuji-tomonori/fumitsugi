# 配備と証跡生成は展開後の配布版を照合し、専用計測の未達や版・実行・内容の不一致を拒否する。

検査項目 `tests/architecture/test_distribution.py::test_encoder_unit_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L150 check_report(ROOT, report, probe, source) == {"line": (90, 100, 90), "branch": (85, 100, 85)} → {'line': (90,...(85, 100, 85)} == {'line': (90,...(85, 100, 85)}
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
L191 script.index("build_encoder") < script.index("encoder_probe.py") < script.index("encoder_unit") → 240 < 306
L193 {REPORT.as_posix(), PROBE.as_posix()} <= set(paths) → {'build/evidence/encoder-unit-coverage.json', 'build/evidence/encoder.json'} <= {'build/evidence/browser.jsonl', 'build/evidence/demo-intake', 'build/evidence/demo-review', 'build/evidence/encoder-unit-coverage.json', 'build/evidence/encoder.json', 'build/evidence/recovery.json', ...}
L194 "distribution" in workflow["jobs"]["G4"]["needs"] → 'distribution' in ['quality', 'acceptance', 'distribution', 'scale']
L305 not (run / "verified-distribution").exists() → not False
L303 not (destination / SOURCE).exists() and not (destination / "pyproject.toml").exists() → (not False and not False)
L319 result.returncode == 0 → 0 == 0
L321 result.returncode != 0 and message in result.stderr → (1 != 0 and '固定ロックがありません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...n check_report\n    raise ValueError("検証するチェックアウトにエンコーダーの固定ロックがありません。")\nValueError: 検証するチェックアウトにエンコーダーの固定ロックがありません。\n')
L321 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L319 result.returncode == 0 → 0 == 0
L321 result.returncode != 0 and message in result.stderr → (1 != 0 and 'チェックアウトが配布元SHAと一致しません' in 'Traceback (most recent call last):\n  File "<stdin>", line 5, in <module>\n  File "/home/runner/work/fumitsugi/fumits...", line 181, in manifest\n    raise ValueError("照合するチェックアウトが配布元SHAと一致しません。")\nValueError: 照合するチェックアウトが配布元SHAと一致しません。\n')
L341 report_steps[prepare + 1]["with"] == download → {'artifact-id...tch': 'error'} == {'artifact-id...tch': 'error'}
L342 download["path"] == "${{ runner.temp }}/verified-distribution" → '${{ runner.t...-distribution' == '${{ runner.t...-distribution'
L343 download["digest-mismatch"] == "error" → 'error' == 'error'
L355 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L355 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L355 result.returncode != 0 and message in result.stderr → (1 != 0 and '固定ロックがありません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("検証するチェックアウトにエンコーダーの固定ロックがありません。")\nValueError: 検証するチェックアウトにエンコーダーの固定ロックがありません。\n')
L355 result.returncode != 0 and message in result.stderr → (1 != 0 and '版・実行元・内容の不一致' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...e.py", line 192, in manifest\n    raise ValueError(f"版・実行元・内容の不一致: {group}")\nValueError: 版・実行元・内容の不一致: distribution\n')
L370 not (reports / "build").exists() and not (reports / "cdk.out").exists() → (not False and not False)
L357 result.returncode == 0 → 0 == 0
L380 {f.relative_to(reports).as_posix() for f in (reports / directory).rglob("*") if f.is_file()} == {
            p for p in expected if p.startswith(directory + "/")
        } → {'build/evide...one.png', ...} == {'build/evide...one.png', ...}
L380 {f.relative_to(reports).as_posix() for f in (reports / directory).rglob("*") if f.is_file()} == {
            p for p in expected if p.startswith(directory + "/")
        } → {'cdk.out/Fum...emplate.json'} == {'cdk.out/Fum...emplate.json'}
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"hashes": ...", "0.23.3"]}' == b'{"hashes": ...", "0.23.3"]}'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"base": "8...ed71c14f2"}]}' == b'{"base": "8...ed71c14f2"}]}'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{}' == b'{}'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ... "PUB-046"}]}' == b'{"source": ... "PUB-046"}]}'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'{"source": ...00, 101]]}}}}' == b'{"source": ...00, 101]]}}}}'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L384 (reports / path).read_bytes() == (extracted / path).read_bytes() → b'[]' == b'[]'
L385 {name: (reports / name).read_bytes() for name in source_files} == source_files → {'packages/mo...80\x82"\n}\n'} == {'packages/mo...80\x82"\n}\n'}
L386 not (reports / "distribution.json").exists() → not False
L355 result.returncode != 0 and message in result.stderr → (1 != 0 and '上書きしません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>..._inputs\n    raise ValueError(f"既存の証跡入力を上書きしません: {path}")\nValueError: 既存の証跡入力を上書きしません: build/evidence/recovery.json\n')
L303 not (destination / SOURCE).exists() and not (destination / "pyproject.toml").exists() → (not False and not False)
L355 result.returncode != 0 and message in result.stderr → (1 != 0 and '配布元・ロック・実行版が一致しません' in 'Traceback (most recent call last):\n  File "<frozen runpy>", line 198, in _run_module_as_main\n  File "<frozen runpy>...n check_report\n    raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")\nValueError: 単体とモデル順位の検査で配布元・ロック・実行版が一致しません。\n')
L357 result.returncode == 0 → 0 == 0
L406 json.loads((reports / REPORT).read_text())["source"]["pr"] == "9" → '9' == '9'
```
