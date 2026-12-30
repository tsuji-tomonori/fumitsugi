# 案内と撮影を別工程で実行しても、全HTTP・全遷移・全5工程を同じ版・試行・撮影原本からだけ結合する。

検査項目 `tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L337 seen == list(CAPTURE_STAGES) → ['lifecycle',...rtal', 'demo'] == ['lifecycle',...rtal', 'demo']
L339 seen == list(COMMANDS) → ['lifecycle',...mo', 'guides'] == ['lifecycle',...mo', 'guides']
期待した例外 ValueError → ブラウザー試験の分割工程が不正です。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 案内と通常撮影の成果物が重複しています。
期待した例外 ValueError → 案内の成果物に欠落・余剰があります。
L376 bundle["data"] == guide_data → {'http': '["i...ers': 1}, ...} == {'imported': ...0,[]]\n', ...}
期待した例外 ValueError → ブラウザー試験の工程に欠落または重複があります。
L392 log.read_text() == original_http → '["initial","...og",200,[]]\n' == '["initial","...og",200,[]]\n'
期待した例外 ValueError → ブラウザー試験の工程に欠落または重複があります。
L392 log.read_text() == original_http → '["initial","...og",200,[]]\n' == '["initial","...og",200,[]]\n'
期待した例外 ValueError → ブラウザーPythonの実行元、バンドル、工程または計測に不一致があります。
L392 log.read_text() == original_http → '["initial","...og",200,[]]\n' == '["initial","...og",200,[]]\n'
期待した例外 ValueError → ブラウザーPythonの工程間で実行版が一致しません。
L392 log.read_text() == original_http → '["initial","...og",200,[]]\n' == '["initial","...og",200,[]]\n'
期待した例外 ValueError → 案内の実HTTP観測が不足または不正です。
L392 log.read_text() == original_http → '["initial","...og",200,[]]\n' == '["initial","...og",200,[]]\n'
期待した例外 ValueError → 通常撮影の案内観測点記録が原本と異なります。
L401 capture.combine_reports(root, root, source, record, bundle, check=False) == set(record["files"]) → {'build/evide...-ranges.json'} == {'build/evide...-ranges.json'}
L403 [row["elapsed_ms"] for row in json.loads(receipt.read_text())["stages"]] == [1, 1, 1, 1, 2] → [1, 1, 1, 1, 2] == [1, 1, 1, 1, 2]
L404 json.loads((root / TRACE_REPORT).read_text()) == complete → {'format': 'c...', ...}, ...}} == {'format': 'c...2, ...}, ...}}
L405 log.read_text() == original_http + guide_http → '["initial","...me",200,[]]\n' == '["initial","...me",200,[]]\n'
L406 capture.combine_reports(root, root, source, record, bundle, check=True) == set(record["files"]) → {'build/evide...-ranges.json'} == {'build/evide...-ranges.json'}
期待した例外 ValueError → 案内のHTTP観測が結合版と異なります。
L9958 record["source"] == source and record["attempt"] == current → ({'event': 'pu...un': '1', ...} == {'sha': 'aaaa...: 'push', ...}
L9959 set(record["files"]) == set(raw) → {'build/evide...ge.json', ...} == {'build/evide...ge.json', ...}
期待した例外 ValueError → 通常撮影の配布版が異なります。
期待した例外 ValueError → 通常撮影の復旧実測生成元が異なります。
期待した例外 ValueError → 通常撮影の配布再生成の試行が異なります。
期待した例外 ValueError → 通常撮影の原本をリンクから取得しません。
期待した例外 ValueError → 通常撮影の実原本がありません: missing.png
期待した例外 ValueError → 通常撮影の実原本がありません: linked.png
期待した例外 ValueError → 通常撮影の原本を上書きしません: distribution-capture.json
期待した例外 ValueError → 通常撮影の原本をリンクから取得しません。
期待した例外 ValueError → 通常撮影の中間成果物に欠落・余剰があります。
期待した例外 ValueError → 通常撮影の原本・SHA・試行が異なります。
期待した例外 ValueError → 通常撮影の展開元とcheckoutを分離してください。
L10015 inventory(native_checkout / DIST) == inventory(root / c.SITE) → {'app.py': 'a...ff98489b0807'} == {'app.py': 'a...ff98489b0807'}
期待した例外 ValueError → 撮影範囲の欠測
L10019 not (checkout / DIST).exists() → not False
L10022 inventory(checkout / DIST) == {"app.py": inventory(root / c.SITE)["app.py"]} → {'app.py': 'a...845012cedf2b'} == {'app.py': 'a...845012cedf2b'}
L10028 (guide_checkout / DIST / "guide-pages/example.html").read_bytes() == b"fixture example" → b'fixture example' == b'fixture example'
期待した例外 ValueError → 案内検査で配布原本が変化しました。
期待した例外 ValueError → 案内の成果物は実ファイルが必要です。
期待した例外 ValueError → 案内と通常撮影の版・生成元・原本が異なります。
期待した例外 ValueError → 案内と通常撮影の版・生成元・原本が異なります。
期待した例外 ValueError → 案内と通常撮影の版・生成元・原本が異なります。
L10073 json.loads(imported_bytes) == c.import_record(record, origin_normalized) → {'attempt': 1...n': '1', ...}} == {'source': {'...95f313adabde'}
期待した例外 ValueError → 通常撮影の取得時と検査時の生成元・原本が異なります。
期待した例外 ValueError → 通常撮影の取得時と検査時の生成元・原本が異なります。
期待した例外 ValueError → 通常撮影の取得時と検査時の生成元・原本が異なります。
期待した例外 ValueError → 通常撮影の取得時と検査時の生成元・原本が異なります。
期待した例外 ValueError → 通常撮影の取得時と検査時の生成元・原本が異なります。
期待した例外 ValueError → 通常撮影の原本を上書きしません: build/verified-site/guide-images/example.png
期待した例外 ValueError → 通常製品の合成後の資材が撮影元と異なります。
期待した例外 ValueError → OCR refused
L10101 not (checkout / c.PROOF).exists() → not False
L10105 [call.args for call in ocr.call_args_list] == [
        (checkout / folder, checkout / c.CONTROL) for folder in c.IMAGE_DIRS
    ] → [(PosixPath('...ontrol.png'))] == [(PosixPath('...ontrol.png'))]
L10108 inventory(checkout / DIST) == inventory(root / c.SITE) → {'app.py': 'a...ff98489b0807'} == {'app.py': 'a...ff98489b0807'}
L10112 proof["producer"] == origin_normalized and proof["capture"] == record → ({'artifact': ...bbbbbbbbbbbb'} == {'artifact': ... 'attempt': 1}
L10113 proof["imported"] == json.loads(imported_bytes) → {'attempt': 1...n': '1', ...}} == {'attempt': 1...n': '1', ...}}
L10114 set(proof["privacy"]["images"]) == {f"{folder}/example.png" for folder in c.IMAGE_DIRS} → {'build/evide.../example.png'} == {'build/evide.../example.png'}
期待した例外 ValueError → 通常撮影と全画像OCRの結合証跡が異なります。
期待した例外 ValueError → 案内の結合証跡が異なります。
期待した例外 ValueError → 案内の結合証跡が異なります。
期待した例外 ValueError → 案内の結合証跡が異なります。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 通常撮影と全画像OCRの結合証跡が異なります。
期待した例外 ValueError → 案内の結合証跡が異なります。
期待した例外 ValueError → 案内の結合証跡が異なります。
期待した例外 ValueError → 案内の結合証跡が異なります。
期待した例外 ValueError → 案内の結合証跡が異なります。
期待した例外 ValueError → 案内の結合証跡が異なります。
期待した例外 ValueError → 通常撮影と全画像OCRの結合証跡が異なります。
期待した例外 ValueError → 通常撮影の結合証跡をリンクから取得しません。
期待した例外 ValueError → 通常撮影の取得後の原本が異なります。
期待した例外 ValueError → 通常製品の合成入力を上書きしません。
期待した例外 ValueError → 通常製品の合成入力が撮影元と異なります。
期待した例外 ValueError → 通常撮影の原本manifestのバイトが異なります。
期待した例外 ValueError → 通常撮影のOCR後の原本が異なります。
L10181 not (consumer / c.PROOF).exists() → not False
期待した例外 ValueError → 独立ブラウザー計測の配布資材が撮影元と異なります。
L10181 not (consumer / c.PROOF).exists() → not False
```
