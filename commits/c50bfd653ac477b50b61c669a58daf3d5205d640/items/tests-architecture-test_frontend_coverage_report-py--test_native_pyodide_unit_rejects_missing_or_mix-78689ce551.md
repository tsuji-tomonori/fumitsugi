# 独立Wasm純処理は全配布分母と実行fixtureを照合し、別環境・欠測・品質未達を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_native_pyodide_unit_rejects_missing_or_mixed_measurement`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 純処理にバックエンド依存
期待した例外 ValueError → 未対応のpytest fixture
L1868 excluded == skipped_rules and len(excluded) == 2 → ({'test_native...licit_unlock'} == {'test_native...licit_unlock'}
L1869 module.test_pure() is None → None is None
期待した例外 ValueError → 混合fixtureの入力規則・複数シート結合importが不一致
L1885 excluded == excluded_sheets and len(excluded) == 2 → ({'test_native..._and_refusal'} == {'test_native..._and_refusal'}
L1886 module.test_pure() is None → None is None
期待した例外 ValueError → 混合fixtureの入力規則・複数シート結合importが不一致
L1906 excluded == excluded_capacity and len(excluded) == 4 → ({'test_native..._consistency'} == {'test_native..._consistency'}
L1907 "test_native_capacity.test_personal_draft_response_consistency" in excluded → 'test_native_capacity.test_personal_draft_response_consistency' in {'test_native_capacity.test_native_capacity_backend_cells_unicode_limit', 'test_native_capacity.test_native_capacity_b...acity.test_native_capacity_idempotent_personal_retry', 'test_native_capacity.test_personal_draft_response_consistency'}
L1908 module.test_pure() is None → None is None
期待した例外 ValueError → 性能・容量の混合fixtureの結合importが不一致
L1928 excluded == travel_excluded and len(excluded) == 4 → ({'test_native...eipt_mutants'} == {'test_native...eipt_mutants'}
L1929 module.test_pure() is None and callable(module.expected) → (None is None and True)
期待した例外 ValueError → 旅費の混合fixtureの結合importが不一致
期待した例外 ValueError → 旅費の独立期待fixtureのimportが不一致
L1941 (
        isinstance(transformed.body[0], ast.Import) and transformed.body[0].names[0].name == "spreadsheet_formula"
    ) → (True and 'spreadsheet_formula' == 'spreadsheet_formula'
L1999 hashes.keys() == set(runner.MODULES) | set(runner.FIXTURE_ASSETS) → dict_keys(['t..._receipt.py']) == {'packages/to..._editor', ...}
L2001 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L2001 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L2001 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L2001 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L2001 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L2001 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L2002 ids == negatives == {module + ".test_bad" for module in runner.MODULES} → {'test_native...est_bad', ...} == {'test_native...est_bad', ...}
L2048 report["full"]["totals"]["line"]["total"] == len(paths) → 22 == 22
L2049 report["pure"]["totals"]["line"]["total"] == len(runner.PURE) → 21 == 21
L2050 set(report["unexecuted_in_pure"]) == {"native_ui.py"} → {'native_ui.py'} == {'native_ui.py'}
L2051 report["expected_errors"] == len(ids) → 13 == 13
L2054 report["pure"]["files"][branchless]["counts"]["branch"] == {"covered": 0, "total": 0} → {'covered': 0, 'total': 0} == {'covered': 0, 'total': 0}
期待した例外 ValueError → 分岐なし正本の構文が変わりました。
期待した例外 ValueError → Wasm純処理の分岐なし正本の実行位置が不一致。
L2083 unit.check(receipt, source, tmp_path, distribution_root, producer, 3) == report → {'scope': 'Py...分母に残す。'}, ...} == {'scope': 'Py...分母に残す。'}, ...}
期待した例外 ValueError → Wasm純処理の生成元・試行・元データが不一致。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → Wasm純処理の配布元の過去試行を採用できません。
期待した例外 SystemExit → 2
L2114 json.loads(sealed_path.read_text()) == receipt → {'attempt': 3...{}, ...}, ...} == {'source': {'...baabbe'}, ...}
期待した例外 ValueError → Wasm純処理の試行が不一致。
期待した例外 ValueError → 表計算計測の配布入力が改変されています: normal
期待した例外 ValueError → Wasm純処理の版・配布・実行環境が不一致。
期待した例外 ValueError → Wasm純処理の版・配布・実行環境が不一致。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理のfixtureに欠落・失敗または期待例外未観測。
期待した例外 ValueError → Wasm純処理の計測器・固定wheelが不一致。
期待した例外 ValueError → Wasm純処理の計測器・固定wheelが不一致。
期待した例外 ValueError → Wasm純処理の配布在庫、共有正本または実行分母が不一致。
期待した例外 ValueError → 網羅率ファイル欠落: ['native_ui.py']
期待した例外 ValueError → ブラウザー計測の合計と明細が一致しません。
期待した例外 ValueError → Wasm純処理の独立品質未達: line 17/21
```
