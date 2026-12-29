# Gitの実CLI正常・拒否・局面別測定の受領と画面配布の再生成、異なるソースの誤採用を独立単体で検査する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_cli_build_receipt_orchestration_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L8232 observed == {
        key: {"status": status, "diagnostics": sorted(reasons)}
        for key, (status, reasons) in cli.TEXT_CASES.items()
    } → {'text-checko...cs': []}, ...} == {'text-checko...cs': []}, ...}
L8238 cli.aggregate(actual, {"line": 90, "branch": 85}, targets)[cli.TEXT]["line"]["covered"] > 0 → 48 > 0
期待した例外 ValueError → 実CLIの計測ファイルがありません: missing
期待した例外 ValueError → 実CLIが別ソースを計測しました: text-checkout packages/tools/ci/check_text.py
期待した例外 ValueError → 実CLIの計測ファイルがありません: text-checkout
L8279 (
            "packages.tools.testing.version_compatibility" in args and kwargs["check"] and kwargs["timeout"] == 360
        ) → ('packages.tools.testing.version_compatibility' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--branch', '--rcfile=/tmp/tmpe2bm0_l2/coverage.ini', ...] and True and 360 == 360)
L8290 (
        record["source"] == source
        and record["version"] == version
        and record["text"] == texts
        and record["stages"] == stages
    ) → ({'sha': 'a105...n': 'fixture'} == {'sha': 'a105...n': 'fixture'}
L8297 "90 / 100" in "\n".join(cli.summary(verdict)) → '90 / 100' in '## Git検査・版互換CLIの専用計測\n\n[同じ版のCLI・子プロセス実測明細](tools-cli-coverage.json)\n\nGitの正本と隔離Git、旧版・新版の同じ隔離DBを用いた実CLIを測定します。\n旧版の... | 90 / 100 | 90.00％ | 90％ |\n| `packages/tools/testing/version_compatibility.py` | C1（分岐） | 85 / 100 | 85.00％ | 85％ |'
期待した例外 ValueError → 実CLIの比較元が不正です。
期待した例外 ValueError → 実CLIの検査元または試行が異なります。
期待した例外 ValueError → 実CLIの入力ハッシュが一致しません。
L8279 (
            "packages.tools.testing.version_compatibility" in args and kwargs["check"] and kwargs["timeout"] == 360
        ) → ('packages.tools.testing.version_compatibility' in ['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'coverage', 'run', '--branch', '--rcfile=/tmp/tmpm_uyfct1/coverage.ini', ...] and True and 360 == 360)
L8312 json.loads((tmp_path / "report.json").read_text()) == record → {'attempt': 1...aaaaaa'}, ...} == {'source': {'...aaaaaa'}, ...}
期待した例外 ValueError → 実CLIの試行が不正です。
期待した例外 ValueError → 実CLIの試行が不正です。
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8350 (run_root / "build/vendor/pyscript.tgz").read_bytes() == "破損".encode() → b'\xe7\xa0\xb4\xe6\x90\x8d' == b'\xe7\xa0\xb4\xe6\x90\x8d'
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8352 not (run_root / "packages/frontend/public/ui.css").exists() → not False
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8354 not (run_root / SOURCE / "helper.py").exists() → not False
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8356 (run_root / SOURCE / "editor_contract.py").exists() → True
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8358 (run_root / SOURCE / "link.py").is_symlink() → True
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8360 (run_root / DIST / "old.txt").is_file() → True
L8361 (run_root / "build/guide-scenes/sample.json").read_text() == "{}" → '{}' == '{}'
L8380 set(invocations) == set(frontend.TARGETS) → {'frontend-bu...nd-link', ...} == {'frontend-bu...nd-link', ...}
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
期待した例外 ValueError → frontend-build: 配布生成CLIの判定が異なります。2 
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
期待した例外 ValueError → 画面配布CLIの計測がありません: frontend-build
L8391 frontend.verify_receipt(receipt, fixture, source, manifest)["branch"]["covered"] == 85 → 85 == 85
期待した例外 ValueError → 画面配布CLIの生成物のハッシュがありません。
期待した例外 ValueError → 画面配布CLIの検査元・入力・試行が異なります。
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8350 (run_root / "build/vendor/pyscript.tgz").read_bytes() == "破損".encode() → b'\xe7\xa0\xb4\xe6\x90\x8d' == b'\xe7\xa0\xb4\xe6\x90\x8d'
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8352 not (run_root / "packages/frontend/public/ui.css").exists() → not False
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8354 not (run_root / SOURCE / "helper.py").exists() → not False
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8356 (run_root / SOURCE / "editor_contract.py").exists() → True
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8358 (run_root / SOURCE / "link.py").is_symlink() → True
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8360 (run_root / DIST / "old.txt").is_file() → True
L8361 (run_root / "build/guide-scenes/sample.json").read_text() == "{}" → '{}' == '{}'
L8401 json.loads(frontend.REPORT.read_text())["coverage"] == receipt["coverage"] → {'packages/to...total': 100}}} == {'packages/to...inimum': 85}}}
L8346 kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"] → (90 == 90 and True and True)
L8406 (tmp_path / "another-build" / "frontend-build.receipt.json").is_file() → True
```
