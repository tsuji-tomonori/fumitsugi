# 純fixtureの変換・例外・復元・実行在庫と記録器の境界を照合し、実Wasm合格とは分離する。

検査項目 `tests/architecture/test_pyodide_runner_unit.py::test_pyodide_runner_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 想定外のpytest別名
期待した例外 ValueError → 未対応のpytest fixture
期待した例外 ValueError → 純処理にバックエンド依存
L34 ast.unparse(tree).splitlines() == [
        "import json",
        "import native_grid as grid",
        "from spreadsheet_limits import capacity",
        "from typing import Literal",
        "expected_error(ValueError)",
    ] → ['import json...(ValueError)'] == ['import json...(ValueError)']
期待した例外 ValueError → 分岐なし正本の構文が変わりました。
L48 module.POINTS == 7 → 7 == 7
L51 module.POINTS == 0 → 0 == 0
L52 module.POINTS == 7 → 7 == 7
L54 module.POINTS == 100 → 100 == 100
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
L93 skipped == excluded and adapted.test_pure() is None → ({'test_native..._format', ...} == {'test_native..._format', ...}
L94 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 混合fixtureのバックエンドimportが不一致
L93 skipped == excluded and adapted.test_pure() is None → ({'test_native...licit_unlock'} == {'test_native...licit_unlock'}
L94 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 混合fixtureの入力規則・複数シート結合importが不一致
L93 skipped == excluded and adapted.test_pure() is None → ({'test_native..._and_refusal'} == {'test_native..._and_refusal'}
L94 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 混合fixtureの入力規則・複数シート結合importが不一致
L93 skipped == excluded and adapted.test_pure() is None → ({'test_native..._consistency'} == {'test_native..._consistency'}
L94 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 性能・容量の混合fixtureの結合importが不一致
L93 skipped == excluded and adapted.test_pure() is None → ({'test_native...eipt_mutants'} == {'test_native...eipt_mutants'}
L94 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 旅費の混合fixtureの結合importが不一致
期待した例外 ValueError → 旅費の独立期待fixtureのimportが不一致
L131 [row["id"] for row in observations] == [
        "example_case.test_modify",
        "example_case.test_restored",
        "example_case.test_negative",
    ] → ['example_cas...est_negative'] == ['example_cas...est_negative']
L136 [row["rejections"] for row in observations] == [[], [], ["ValueError"]] → [[], [], ['ValueError']] == [[], [], ['ValueError']]
期待した例外 ValueError → 未対応の独立fixture: test_missing
期待した例外 AssertionError → 期待した例外が発生しない: ValueError
期待した例外 AssertionError → 例外文言不一致: else
期待した例外 ValueError → 純処理の対象外fixtureが不一致
L195 kwargs == {"branch": True, "include": measured_paths, "data_file": None, "config_file": False} → {'branch': Tr..._file': False} == {'branch': Tr..._file': False}
L190 values == measured_paths → ['/tmp/pytest...et_limits.py'] == ['/tmp/pytest...et_limits.py']
L213 outfile == "/unit-coverage.json" → '/unit-coverage.json' == '/unit-coverage.json'
L207 path in measured_paths → '/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/example.py' in ['/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/example.py', '/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/spreadsheet_limits.py']
L207 path in measured_paths → '/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/spreadsheet_limits.py' in ['/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/example.py', '/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/spreadsheet_limits.py']
L229 report["platform"] == sys.platform and report["trace_core"] == "pytrace" → ('linux' == 'linux'
L230 set(report["source_hashes"]) == set(source_names) → {'example.py'...et_limits.py'} == {'example.py'...et_limits.py'}
L231 report["source_hashes"]["example.py"] == hashlib.sha256(code.read_bytes()).hexdigest() → 'a1655d873984...76f8df6fa7026' == 'a1655d873984...76f8df6fa7026'
L232 report["measured_before_touch"] == sorted(source_names) and report["pure_sources"] == sorted(
        source_names
    ) → (['example.py'...et_limits.py'] == ['example.py'...et_limits.py']
L235 report["observations"] == observations → [{'id': 'exam...': 'success'}] == [{'id': 'exam...': 'success'}]
L236 report["coverage"]["files"]["example.py"]["executed_lines"] == [1] → [1] == [1]
L237 calls == ["start", "stop", "touch"] → ['start', 'stop', 'touch'] == ['start', 'stop', 'touch']
L195 kwargs == {"branch": True, "include": measured_paths, "data_file": None, "config_file": False} → {'branch': Tr..._file': False} == {'branch': Tr..._file': False}
期待した例外 ValueError → 純処理の実行在庫が不一致: {'example.py'}
L195 kwargs == {"branch": True, "include": measured_paths, "data_file": None, "config_file": False} → {'branch': Tr..._file': False} == {'branch': Tr..._file': False}
期待した例外 ValueError → 純処理の実行在庫が不一致: {'spreadsheet_limits.py', 'example.py'}
期待した例外 ValueError → 純処理の配布在庫が不足
```
