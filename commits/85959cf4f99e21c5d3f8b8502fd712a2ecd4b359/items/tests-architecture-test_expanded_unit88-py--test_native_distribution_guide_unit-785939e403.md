# 通常版と隔離版の製品資材・同一試行・案内画像・撮影登録を欠測や異版・複製・機密境界の誤表示から守る。

検査項目 `tests/architecture/test_expanded_unit88.py::test_native_distribution_guide_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 隔離操作案内の画像が不足しているか、余分な画像があります。
L6427 set(generated["guide_images"]) == names and len(names) == 4 * len(captures) → ({'emphasis-co...nal.png', ...} == {'emphasis-co...nal.png', ...}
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
期待した例外 ValueError → 隔離操作案内のテーマや赤枠が重複しています。
期待した例外 ValueError → 隔離操作案内の原画と赤枠の画像寸法が一致しません。
L6493 guide.hashes(target) == generated["guide_images"] → {'emphasis-co...224d7c1', ...} == {'emphasis-co...224d7c1', ...}
期待した例外 ValueError → 隔離操作案内の条件・画像の重複や不足があります。
期待した例外 ValueError → 隔離操作案内の条件・属性が重複しています。
期待した例外 ValueError → 隔離操作案内の条件・画像の重複や不足があります。
期待した例外 ValueError → 隔離操作案内に対応する実際の撮影箇所がありません。
期待した例外 ValueError → 旅費の実操作索引・撮影箇所が不足しています。
L6532 "設計登録のみ" in output and "画像未確認" in output → ('設計登録のみ' in '# ネイティブ表・共同OFFの専用操作索引\n\n本番ではネイティブ表・並列承認とも既定OFFです。以下は明示的に有効化した隔離合成データの画面と、共同OFFの受入試験です。通常公開画面の案内や実機・本番の検証済み表示ではありません。...-immediate-published（画像未確認）\n残存事項：実HTTPの保存版・旧版・差戻し中・承認済み新版と閲覧描画の値を独立期待式で照合。 検索・AI引用・即時公開・失効は実HTTPの版と対象セル、403/404で確認。\n' and '画像未確認' in '# ネイティブ表・共同OFFの専用操作索引\n\n本番ではネイティブ表・並列承認とも既定OFFです。以下は明示的に有効化した隔離合成データの画面と、共同OFFの受入試験です。通常公開画面の案内や実機・本番の検証済み表示ではありません。...-immediate
L6536 "隔離工程の記録と画像のバイトを照合" in output and "original.png" in output and "marked.png" in output → ('隔離工程の記録と画像のバイトを照合' in '# ネイティブ表・共同OFFの専用操作索引\n\n本番ではネイティブ表・並列承認とも既定OFFです。以下は明示的に有効化した隔離合成データの画面と、共同OFFの受入試験です。通常公開画面の案内や実機・本番の検証済み表示ではありません。...-published-dark-marked.png)\n残存事項：実HTTPの保存版・旧版・差戻し中・承認済み新版と閲覧描画の値を独立期待式で照合。 検索・AI引用・即時公開・失効は実HTTPの版と対象セル、403/404で確認。\n' and 'original.png' in '# ネイティブ表・共同OFFの専用操作索引\n\n本番ではネイティブ表・並列承認とも既定OFFです。以下は明示的に有効化した隔離合成データの画面と、共同OFFの受入試験です。通常公開画面の案内や実機・本番の検証済み表示ではあ
期待した例外 ValueError → 通常の画面索引と隔離操作案内の条件が一致しません。
L6550 data == {"source": source, "attempt": 1, "files": files} → {'source': {'...ca70d8efe99'}} == {'source': {'...ca70d8efe99'}}
L6551 distribution.input_inventory(native, source) == data → {'source': {'...ca70d8efe99'}} == {'source': {'...ca70d8efe99'}}
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 ValueError → 隔離配布の版・製品資材一覧が不一致です。
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_native_distribution_guide0/native/build/evidence/native-browser-inputs.json'
期待した例外 ValueError → 隔離配布に通常側の派生資材が混入しています。
L6574 distribution.product_files(full) == files → {'app.py': 'd...4ca70d8efe99'} == {'app.py': 'd...4ca70d8efe99'}
期待した例外 ValueError → 通常配布の派生画像または版標識が不足・余剰です。
期待した例外 ValueError → 通常配布の製品資材が空です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 配布の実行試行が不正です。
L6592 (actual, origin, product, repo) == (receipt, source, files, checkout) → ({'guide_map'...i/fumitsugi')) == ({'guide_map'...i/fumitsugi'))
L6593 set(kwargs) == {"guide_directory", "print_directory"} → {'guide_direc...nt_directory'} == {'guide_direc...nt_directory'}
L6597 distribution.native_assets(native, source, checkout) == data and received == [source] → ({'source': {'...ca70d8efe99'}} == {'source': {'...ca70d8efe99'}}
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
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6631 not check and (root / distribution.PRODUCERS).is_file() → (not False and True)
L6650 (
        "distribution" in checked
        and (combined / "build/frontend.json").read_bytes() == (core / "build/frontend.json").read_bytes()
    ) → ('distribution' in ['distribution-core', 'native-browser', 'distribution-core', 'native-browser', 'distribution'] and b'{"files": {...bbbbbbbbbb"}}' == b'{"files": {...bbbbbbbbbb"}}'
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6654 (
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
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6634 check and all((root / path).is_file() for path in paths[group]) → (True and True)
L6629 origin == source and checkout is not None → ({'sha': 'aaaa...', 'run': '1'} == {'sha': 'aaaa...', 'run': '1'}
L6631 not check and (root / distribution.PRODUCERS).is_file() → (not False and True)
L6682 (tmp_path / "cli" / distribution.PRODUCERS).is_file() → True
```
