# 独立Wasm純処理は全配布分母と実行fixtureを照合し、別環境・欠測・品質未達を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_native_pyodide_unit_rejects_missing_or_mixed_measurement`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 純処理にバックエンド依存
期待した例外 ValueError → 未対応のpytest fixture
L1510 excluded == skipped_rules and len(excluded) == 2 → ({'test_native...licit_unlock'} == {'test_native...licit_unlock'}
L1511 module.test_pure() is None → None is None
期待した例外 ValueError → 混合fixtureの入力規則・複数シート結合importが不一致
L1527 excluded == excluded_sheets and len(excluded) == 2 → ({'test_native..._and_refusal'} == {'test_native..._and_refusal'}
L1528 module.test_pure() is None → None is None
期待した例外 ValueError → 混合fixtureの入力規則・複数シート結合importが不一致
L1548 excluded == excluded_capacity and len(excluded) == 3 → ({'test_native...rsonal_retry'} == {'test_native...rsonal_retry'}
L1549 module.test_pure() is None → None is None
期待した例外 ValueError → 性能・容量の混合fixtureの結合importが不一致
L1569 excluded == travel_excluded and len(excluded) == 4 → ({'test_native...eipt_mutants'} == {'test_native...eipt_mutants'}
L1570 module.test_pure() is None and callable(module.expected) → (None is None and True)
期待した例外 ValueError → 旅費の混合fixtureの結合importが不一致
期待した例外 ValueError → 旅費の独立期待fixtureのimportが不一致
L1582 (
        isinstance(transformed.body[0], ast.Import) and transformed.body[0].names[0].name == "spreadsheet_formula"
    ) → (True and 'spreadsheet_formula' == 'spreadsheet_formula'
L1640 hashes.keys() == set(runner.MODULES) | set(runner.FIXTURE_ASSETS) → dict_keys(['t..._receipt.py']) == {'packages/to..._editor', ...}
L1642 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L1642 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L1642 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L1642 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L1642 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L1642 hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest() → '2508ec22e652...86c826c5cb0b8' == '2508ec22e652...86c826c5cb0b8'
L1643 ids == negatives == {module + ".test_bad" for module in runner.MODULES} → {'test_native...est_bad', ...} == {'test_native...est_bad', ...}
L1689 report["full"]["totals"]["line"]["total"] == len(paths) → 21 == 21
L1690 report["pure"]["totals"]["line"]["total"] == len(runner.PURE) → 20 == 20
L1691 set(report["unexecuted_in_pure"]) == {"native_ui.py"} → {'native_ui.py'} == {'native_ui.py'}
L1692 report["expected_errors"] == len(ids) → 13 == 13
L1695 report["pure"]["files"][branchless]["counts"]["branch"] == {"covered": 0, "total": 0} → {'covered': 0, 'total': 0} == {'covered': 0, 'total': 0}
期待した例外 ValueError → 分岐なし正本の構文が変わりました。
期待した例外 ValueError → Wasm純処理の分岐なし正本の実行位置が不一致。
L1724 unit.check(receipt, source, tmp_path, distribution_root, producer, 3) == report → {'scope': 'Py...分母に残す。'}, ...} == {'scope': 'Py...分母に残す。'}, ...}
期待した例外 ValueError → Wasm純処理の生成元・試行・元データが不一致。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → Wasm純処理の配布元の過去試行を採用できません。
期待した例外 SystemExit → 2
L1755 json.loads(sealed_path.read_text()) == receipt → {'attempt': 3...{}, ...}, ...} == {'source': {'...baabbe'}, ...}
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
期待した例外 ValueError → Wasm純処理の独立品質未達: line 16/20
```
