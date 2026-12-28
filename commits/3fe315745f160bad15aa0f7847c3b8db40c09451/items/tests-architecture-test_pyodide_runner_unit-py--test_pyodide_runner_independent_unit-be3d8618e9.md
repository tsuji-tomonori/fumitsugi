# 純fixtureの変換・例外・復元・実行在庫と記録器の境界を照合し、実Wasm合格とは分離する。

検査項目 `tests/architecture/test_pyodide_runner_unit.py::test_pyodide_runner_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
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
L97 formula.monotonic() == 100.0 → 100.0 == 100.0
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
期待した例外 ValueError → 期限検査用の登録済み時計が不正です。
期待した例外 ValueError → 期限検査用の登録済み時計が不正です。
期待した例外 ValueError → 期限検査用の登録済み時計が不正です。
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 期限検査用の登録済み時計が不正です。
期待した例外 ValueError → 期限観測の登録済み入口または時刻が不正です。
期待した例外 ValueError → 期限観測の登録済み入口または時刻が不正です。
期待した例外 ValueError → 期限観測の登録済み入口または時刻が不正です。
期待した例外 ValueError → 期限検査用の時刻が不正です。
期待した例外 ValueError → 期限観測の登録済み入口または時刻が不正です。
L137 calc.remember_simple("A1", 17) == 17 and calc.memo == {"A1": 17} and calc.calls == 1 → (17 == 17 and {'A1': 17} == {'A1': 17}
L138 formula.monotonic() == 105.0 → 105.0 == 105.0
L139 Calculator.remember_simple is original_remember → <function test_pyodide_runner_independent_unit.<locals>.Calculator.remember_simple at 0x7f8a43a1cbf0> is <function test_pyodide_runner_independent_unit.<locals>.Calculator.remember_simple at 0x7f8a43a1cbf0>
L144 calc.calculate() == {"result": 30} and calc.calls == 1 → ({'result': 30} == {'result': 30}
L145 formula.monotonic() == 105.0 → 105.0 == 105.0
L146 "calculate" not in vars(SheetCalculator) and SheetCalculator.calculate is original_calculate → ('calculate' not in mappingproxy({'__module__': 'tests.architecture.test_pyodide_runner_unit', '__firstlineno__': 81, '__static_attributes__': (), '__doc__': None}) and <function test_pyodide_runner_independent_unit.<locals>.Calculator.calculate at 0x7f8a43a1dd20> is <function test_pyodide_runner_independent_unit.<locals>.Calculator.calculate at 0x7f8a43a1dd20>)
期待した例外 AssertionError → 期限観測の元処理の実行回数が不正です。
L151 Calculator.remember_simple is original_remember → <function test_pyodide_runner_independent_unit.<locals>.Calculator.remember_simple at 0x7f8a43a1cbf0> is <function test_pyodide_runner_independent_unit.<locals>.Calculator.remember_simple at 0x7f8a43a1cbf0>
L153 formula.monotonic is original_clock and time.monotonic is original_clock → (<built-in function monotonic> is <built-in function monotonic> and <built-in function monotonic> is <built-in function monotonic>)
L177 calc.evaluate("nested") == 9 and calc.calls == 2 and formula.monotonic() == 105.0 → (9 == 9 and 2 == 2 and 105.0 == 105.0)
L178 "evaluate" not in vars(calc) → 'evaluate' not in {'calls': 2}
期待した例外 ZeroDivisionError → 元の規則評価
L184 calc.calls == 3 and formula.monotonic() == 105.0 → (3 == 3 and 105.0 == 105.0)
L185 "evaluate" not in vars(calc) → 'evaluate' not in {'calls': 3}
期待した例外 ValueError → 規則の期限観測の登録済み入口または時刻が不正です。
期待した例外 ValueError → 規則の期限観測の登録済み入口または時刻が不正です。
期待した例外 ValueError → 規則の期限観測の登録済み入口または時刻が不正です。
期待した例外 ValueError → 純処理の資源上限以外を書き換えない
L195 formula.monotonic is original_clock and time.monotonic is original_clock → (<built-in function monotonic> is <built-in function monotonic> and <built-in function monotonic> is <built-in function monotonic>)
L231 skipped == excluded and adapted.test_pure() is None → ({'test_native..._format', ...} == {'test_native..._format', ...}
L232 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 混合fixtureのバックエンドimportが不一致
L231 skipped == excluded and adapted.test_pure() is None → ({'test_native...licit_unlock'} == {'test_native...licit_unlock'}
L232 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 混合fixtureの入力規則・複数シート結合importが不一致
L231 skipped == excluded and adapted.test_pure() is None → ({'test_native..._and_refusal'} == {'test_native..._and_refusal'}
L232 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 混合fixtureの入力規則・複数シート結合importが不一致
L231 skipped == excluded and adapted.test_pure() is None → ({'test_native..._consistency'} == {'test_native..._consistency'}
L232 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 性能・容量の混合fixtureの結合importが不一致
L231 skipped == excluded and adapted.test_pure() is None → ({'test_native...eipt_mutants'} == {'test_native...eipt_mutants'}
L232 all(not hasattr(adapted, entry.rsplit(".", 1)[-1]) for entry in excluded) → True
期待した例外 ValueError → 旅費の混合fixtureの結合importが不一致
期待した例外 ValueError → 旅費の独立期待fixtureのimportが不一致
L269 [row["id"] for row in observations] == [
        "example_case.test_modify",
        "example_case.test_restored",
        "example_case.test_negative",
    ] → ['example_cas...est_negative'] == ['example_cas...est_negative']
L274 [row["rejections"] for row in observations] == [[], [], ["ValueError"]] → [[], [], ['ValueError']] == [[], [], ['ValueError']]
期待した例外 ValueError → 未対応の独立fixture: test_missing
期待した例外 AssertionError → 期待した例外が発生しない: ValueError
期待した例外 AssertionError → 例外文言不一致: else
期待した例外 ValueError → 純処理の対象外fixtureが不一致
L333 kwargs == {"branch": True, "include": measured_paths, "data_file": None, "config_file": False} → {'branch': Tr..._file': False} == {'branch': Tr..._file': False}
L328 values == measured_paths → ['/tmp/pytest...et_limits.py'] == ['/tmp/pytest...et_limits.py']
L351 outfile == "/unit-coverage.json" → '/unit-coverage.json' == '/unit-coverage.json'
L345 path in measured_paths → '/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/example.py' in ['/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/example.py', '/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/spreadsheet_limits.py']
L345 path in measured_paths → '/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/spreadsheet_limits.py' in ['/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/example.py', '/tmp/pytest-of-runner/pytest-0/test_pyodide_runner_independen0/product/spreadsheet_limits.py']
L367 report["platform"] == sys.platform and report["trace_core"] == "pytrace" → ('linux' == 'linux'
L368 set(report["source_hashes"]) == set(source_names) → {'example.py'...et_limits.py'} == {'example.py'...et_limits.py'}
L369 report["source_hashes"]["example.py"] == hashlib.sha256(code.read_bytes()).hexdigest() → 'a1655d873984...76f8df6fa7026' == 'a1655d873984...76f8df6fa7026'
L370 report["measured_before_touch"] == sorted(source_names) and report["pure_sources"] == sorted(
        source_names
    ) → (['example.py'...et_limits.py'] == ['example.py'...et_limits.py']
L373 report["observations"] == observations → [{'id': 'exam...': 'success'}] == [{'id': 'exam...': 'success'}]
L374 report["coverage"]["files"]["example.py"]["executed_lines"] == [1] → [1] == [1]
L375 calls == ["start", "stop", "touch"] → ['start', 'stop', 'touch'] == ['start', 'stop', 'touch']
L333 kwargs == {"branch": True, "include": measured_paths, "data_file": None, "config_file": False} → {'branch': Tr..._file': False} == {'branch': Tr..._file': False}
期待した例外 ValueError → 純処理の実行在庫が不一致: {'example.py'}
L333 kwargs == {"branch": True, "include": measured_paths, "data_file": None, "config_file": False} → {'branch': Tr..._file': False} == {'branch': Tr..._file': False}
期待した例外 ValueError → 純処理の実行在庫が不一致: {'example.py', 'spreadsheet_limits.py'}
期待した例外 ValueError → 純処理の配布在庫が不足
```
