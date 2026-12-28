# 通常版と隔離版の製品資材・同一試行・案内画像・撮影登録を欠測や異版・複製・機密境界の誤表示から守る。

検査項目 `tests/architecture/test_expanded_unit88.py::test_native_distribution_guide_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 隔離操作案内の画像が不足しているか、余分な画像があります。
L7373 set(generated["guide_images"]) == names and len(names) == 4 * len(captures) → ({'emphasis-co...nal.png', ...} == {'emphasis-co...nal.png', ...}
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
期待した例外 ValueError → 隔離操作案内の版・実行・能力別証跡・画像が一致しません。
期待した例外 ValueError → 隔離操作案内の画像が不足しているか、余分な画像があります。
期待した例外 ValueError → 隔離操作案内の画像ではありません。
期待した例外 ValueError → 隔離操作案内の画像形式が不正です。
期待した例外 ValueError → 隔離操作案内の画像形式が不正です。
期待した例外 ValueError → 隔離操作案内の画像寸法が不正です。
期待した例外 ValueError → 隔離操作案内のテーマや赤枠が重複しています。native-data-duplicate-header-320-dark-marked.png と native-data-duplicate-header-320-dark-original.png
L7435 original.name in str(duplicate.value) and marked.name in str(duplicate.value) → ('native-data-duplicate-header-320-dark-original.png' in '隔離操作案内のテーマや赤枠が重複しています。native-data-duplicate-header-320-dark-marked.png と native-data-duplicate-header-320-dark-original.png' and 'native-data-duplicate-header-320-dark-marked.png' in '隔離操作案内のテーマや赤枠が重複しています。native-data-duplicate-header-320-dark-marked.png と native-data-duplicate-header-320-dark-original.png')
期待した例外 ValueError → 隔離操作案内の原画と赤枠の画像寸法が一致しません。
L7440 guide.hashes(target) == generated["guide_images"] → {'emphasis-co...224d7c1', ...} == {'emphasis-co...224d7c1', ...}
期待した例外 ValueError → 隔離操作案内の条件・画像の重複や不足があります。
期待した例外 ValueError → 隔離操作案内の条件・属性が重複しています。
期待した例外 ValueError → 隔離操作案内の条件・画像の重複や不足があります。
期待した例外 ValueError → 隔離操作案内に対応する実際の撮影箇所がありません。
期待した例外 ValueError → 旅費の実操作索引・撮影箇所が不足しています。
L7488 "設計登録のみ" in output and "画像未確認" in output → ('設計登録のみ' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-pages-editor-768（画像未確認）\n- 撮影登録：native-pages-reader-768（画像未確認）\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n' and '画像未確認' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画面と実測結果はCI実行時に照合します。\n隔離画...ative-page
期待した例外 ValueError → 表計算の実測結果がありません。
L7494 "隔離工程の記録と画像のバイトを照合" in output and "original.png" in output and "marked.png" in output → ('隔離工程の記録と画像のバイトを照合' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画像は合成データを使った隔離環境で撮影しました。タ...l.png)・[操作箇所](native-guides/native-pages-reader-768-dark-marked.png)\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n' and 'original.png' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画像は合成データを使った隔離環境で撮影し
期待した例外 ValueError → 通常の画面索引と隔離操作案内の条件が一致しません。
L7497 output.count("| AC-") == 76 → 76 == 76
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 3 == 3
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 3 == 3
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 3 == 3
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 3 == 3
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7499 output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4) → 4 == 4
L7500 "[UI-266 合格](items/UI-266.md)" in output → '[UI-266 合格](items/UI-266.md)' in '# 文書内の表計算（#186）\n\n子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。\n画像は合成データを使った隔離環境で撮影しました。タ...l.png)・[操作箇所](native-guides/native-pages-reader-768-dark-marked.png)\n残存事項：1,000行×20列の先頭と末尾、キー移動、保存後の読者表示を確認。実機は未測定。\n'
期待した例外 ValueError → 表計算の実測結果がありません。UI-266
期待した例外 ValueError → 表計算の実測結果がありません。QA-411
期待した例外 ValueError → 表計算の検査先が一致しません。UI-266
期待した例外 ValueError → 表計算の操作・画像が不足しています。UI-266
期待した例外 ValueError → 表計算の受入条件と画面索引に未対応の項目があります。
期待した例外 ValueError → 表計算の受入条件数が一致しません。#205
期待した例外 ValueError → 表計算の操作案内の対応が不正です。#205
期待した例外 ValueError → 表計算の操作案内の対応が不正です。#205
期待した例外 ValueError → 表計算の子Issueが不足しています。
L7530 data == {"source": source, "attempt": 1, "files": files} → {'source': {'...ca70d8efe99'}} == {'source': {'...ca70d8efe99'}}
L7531 distribution.input_inventory(native, source) == data → {'source': {'...ca70d8efe99'}} == {'source': {'...ca70d8efe99'}}
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_native_distribution_guide0/native/build/evidence/native-browser-inputs.json'
期待した例外 ValueError → 隔離配布に通常側の派生資材が混入しています。
L7554 distribution.product_files(full) == files → {'app.py': 'd...4ca70d8efe99'} == {'app.py': 'd...4ca70d8efe99'}
期待した例外 ValueError → 通常配布の派生画像または版標識が不足・余剰です。
期待した例外 ValueError → 通常配布の製品資材が空です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 配布の実行試行が不正です。
L7572 (actual, origin, product, repo) == (receipt, source, files, checkout) → ({'guide_map'...i/fumitsugi')) == ({'guide_map'...i/fumitsugi'))
L7573 set(kwargs) == {"guide_directory", "print_directory"} → {'guide_direc...nt_directory'} == {'guide_direc...nt_directory'}
L7577 distribution.native_assets(native, source, checkout) == data and received == [source] → ({'source': {'...ca70d8efe99'}} == {'source': {'...ca70d8efe99'}}
期待した例外 ValueError → 隔離配布の実資材全量が不一致です。
期待した例外 ValueError → 通常撮影・通常配布・隔離配布の成果物が重複しています。
期待した例外 ValueError → 通常撮影・通常配布・隔離配布の成果物が重複しています。
期待した例外 ValueError → 通常撮影・通常配布・隔離配布の成果物が重複しています。
期待した例外 ValueError → 通常撮影・通常配布・隔離配布の成果物が重複しています。
期待した例外 ValueError → 通常撮影・通常配布・隔離配布の成果物が重複しています。
期待した例外 ValueError → 通常撮影・通常配布・隔離配布の成果物が重複しています。
期待した例外 ValueError → 通常撮影・通常配布・隔離配布の成果物が重複しています。
期待した例外 ValueError → 配布生成元が重複しています。
期待した例外 ValueError → 配布結合の展開元・出力先を分離してください。
期待した例外 ValueError → 配布結合の展開元・出力先を分離してください。
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7611 not check and (root / distribution.PRODUCERS).is_file() → (not False and True)
L7630 (
        "distribution" in checked
        and (combined / "build/frontend.json").read_bytes() == (core / "build/frontend.json").read_bytes()
    ) → ('distribution' in ['distribution-core', 'native-browser', 'distribution-core', 'native-browser', 'distribution'] and b'{"files": {...bbbbbbbbbb"}}' == b'{"files": {...bbbbbbbbbb"}}'
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7634 (
        distribution.combined_record(
            combined, source, checkout, expected_attempt=1, expected_producers=(core_out, native_out)
        )["source"]
        == source
    ) → {'run': '1', ...aaaaaaaaaaaa'} == {'sha': 'aaaa...', 'run': '1'}
期待した例外 ValueError → 既存の配布結合先を上書きしません。
期待した例外 ValueError → 配布結合の版・実行・試行が不一致です。
期待した例外 ValueError → 配布結合の版・実行・試行が不一致です。
期待した例外 ValueError → 配布生成元が重複しています。
期待した例外 ValueError → 配布結合の正本manifestが不一致です。
期待した例外 ValueError → 配布生成元の成果物が不一致です。
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7614 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L7609 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L7611 not check and (root / distribution.PRODUCERS).is_file() → (not False and True)
L7662 (tmp_path / "cli" / distribution.PRODUCERS).is_file() → True
```
