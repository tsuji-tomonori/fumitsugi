# 全84条件の実装・画面・操作と合否をたどり、対象版の実機検査が足りないときは未検証として完了を止める。

検査項目 `tests/test_office_evidence.py::test_office_459_3_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 実機検査の種類を確認してください。
L377 office_trials.identifiers(MEASURED, ["excel.json"]) == {
        "excel.json": oracle.fingerprint((MEASURED / "excel.json").read_bytes())
    } → {'excel.json'...a66558c26a59'} == {'excel.json'...a66558c26a59'}
L387 (tmp_path / "office.json").is_file() and "未検証" in (tmp_path / "office.md").read_text() → (True and '未検証' in '# Officeの操作と検証範囲\n\n対象は Windows 日本語版 Microsoft 365 の xlsx・docx です。実機欄は下記の検体で観測した範囲に限ります。対象版の記録がない条件は未検証です。\n\n互換性の完了判...先頭だけを残す、重複があれば中止） ／ 用紙・配置（案内状（A4）、封筒（長形3号、横置き）、ラベル（90 × 55 mm・1枚ずつ）） ／ 出力形式（DOCX、PDF） ／ 出力単位（全件を一括、1件ごとに分けてZIPに格納） |\n')
L388 len(data["rows"]) == 84 and not data["complete"] → (84 == 84 and not False)
L389 data["totals"]["ci"]["未測定"] == data["totals"]["target"]["分母"] == 84 → 84 == 84
L390 all(row["guide"] or row["outside"] for row in data["rows"]) → True
L391 all(row["commands"] for row in data["rows"] if row["issue"] >= 461) → True
L392 data["totals"]["target"]["未測定"] == 84 → 84 == 84
L395 row["desktop"] == ("不合格" if any(r["usable"] for r in row["observations"]) else "未測定") → '\u4e0d\u5408\u683c' == '\u4e0d\u5408\u683c'
L397 observed["expressions"] == list(CASES) and observed["operators"] == len(OPERATORS) → (['2^3^2', '-2...12%*200', ...] == ['2^3^2', '-2...12%*200', ...]
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L404 dict(index=i, formula=expr, app=actual, excel=value) in observed["different"] → {'index': 66, 'formula': 'XLOOKUP("営業",C1:C3,B1:B3,0,0,-1)', 'app': 30.0, 'excel': '#NAME?'} in [{'app': 30.0, 'excel': '#NAME?', 'formula': 'XLOOKUP("営業",C1:C3,B1:B3,0,0,-1)', 'index': 66}, {'app': 99.0, 'excel': ...BEFORE("出張:東京",":")', 'index': 91}, {'app': '東京', 'excel': '#NAME?', 'formula': 'TEXTAFTER("出張:東京",":")', 'index': 92}]
L404 dict(index=i, formula=expr, app=actual, excel=value) in observed["different"] → {'index': 67, 'formula': 'XLOOKUP("無",C1:C3,B1:B3,99)', 'app': 99.0, 'excel': '#NAME?'} in [{'app': 30.0, 'excel': '#NAME?', 'formula': 'XLOOKUP("営業",C1:C3,B1:B3,0,0,-1)', 'index': 66}, {'app': 99.0, 'excel': ...BEFORE("出張:東京",":")', 'index': 91}, {'app': '東京', 'excel': '#NAME?', 'formula': 'TEXTAFTER("出張:東京",":")', 'index': 92}]
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L404 dict(index=i, formula=expr, app=actual, excel=value) in observed["different"] → {'index': 87, 'formula': 'XMATCH("営業",C1:C3,0,-1)', 'app': 3.0, 'excel': '#NAME?'} in [{'app': 30.0, 'excel': '#NAME?', 'formula': 'XLOOKUP("営業",C1:C3,B1:B3,0,0,-1)', 'index': 66}, {'app': 99.0, 'excel': ...BEFORE("出張:東京",":")', 'index': 91}, {'app': '東京', 'excel': '#NAME?', 'formula': 'TEXTAFTER("出張:東京",":")', 'index': 92}]
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L404 dict(index=i, formula=expr, app=actual, excel=value) in observed["different"] → {'index': 90, 'formula': 'TEXTSPLIT("営業,開発",",")', 'app': '営業', 'excel': '#NAME?'} in [{'app': 30.0, 'excel': '#NAME?', 'formula': 'XLOOKUP("営業",C1:C3,B1:B3,0,0,-1)', 'index': 66}, {'app': 99.0, 'excel': ...BEFORE("出張:東京",":")', 'index': 91}, {'app': '東京', 'excel': '#NAME?', 'formula': 'TEXTAFTER("出張:東京",":")', 'index': 92}]
L404 dict(index=i, formula=expr, app=actual, excel=value) in observed["different"] → {'index': 91, 'formula': 'TEXTBEFORE("出張:東京",":")', 'app': '出張', 'excel': '#NAME?'} in [{'app': 30.0, 'excel': '#NAME?', 'formula': 'XLOOKUP("営業",C1:C3,B1:B3,0,0,-1)', 'index': 66}, {'app': 99.0, 'excel': ...BEFORE("出張:東京",":")', 'index': 91}, {'app': '東京', 'excel': '#NAME?', 'formula': 'TEXTAFTER("出張:東京",":")', 'index': 92}]
L404 dict(index=i, formula=expr, app=actual, excel=value) in observed["different"] → {'index': 92, 'formula': 'TEXTAFTER("出張:東京",":")', 'app': '東京', 'excel': '#NAME?'} in [{'app': 30.0, 'excel': '#NAME?', 'formula': 'XLOOKUP("営業",C1:C3,B1:B3,0,0,-1)', 'index': 66}, {'app': 99.0, 'excel': ...BEFORE("出張:東京",":")', 'index': 91}, {'app': '東京', 'excel': '#NAME?', 'formula': 'TEXTAFTER("出張:東京",":")', 'index': 92}]
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L402 equivalent(value, actual) → True
L405 len(observed["matched"]) == 96 and len(observed["different"]) == 6 → (96 == 96 and 6 == 6)
L406 {entry["excel"] for entry in observed["different"]} == {"#NAME?"} → {'#NAME?'} == {'#NAME?'}
L407 {entry["formula"].split("(")[0] for entry in observed["different"]} == {
        "XLOOKUP",
        "XMATCH",
        "TEXTSPLIT",
        "TEXTBEFORE",
        "TEXTAFTER",
    } → {'TEXTAFTER',...UP', 'XMATCH'} == {'TEXTAFTER',...UP', 'XMATCH'}
L417 empty["totals"]["desktop"]["未測定"] == 84 and not empty["complete"] → (84 == 84 and not False)
L433 report.junit(path) == {test: "不合格", "a": "未測定", "b": "不合格", "c": "合格"} → {'tests/test_...格', 'c': '合格'} == {'tests/test_...格', 'c': '合格'}
L464 records[0]["target"] is valid and samples[1]["grade"] == "未検証" → (True is True and '\u672a\u691c\u8a3c' == '\u672a\u691c\u8a3c'
L465 (samples[0]["grade"] == "編集可能") is valid → ('\u7de8\u96c6\u53ef\u80fd' == '\u7de8\u96c6\u53ef\u80fd'
L466 report.outcome(records, True) == "未測定" → '\u672a\u6e2c\u5b9a' == '\u672a\u6e2c\u5b9a'
L464 records[0]["target"] is valid and samples[1]["grade"] == "未検証" → (False is False and '\u672a\u691c\u8a3c' == '\u672a\u691c\u8a3c'
L465 (samples[0]["grade"] == "編集可能") is valid → ('未検証' == '編集可能'
L466 report.outcome(records, True) == "未測定" → '\u672a\u6e2c\u5b9a' == '\u672a\u6e2c\u5b9a'
L464 records[0]["target"] is valid and samples[1]["grade"] == "未検証" → (False is False and '\u672a\u691c\u8a3c' == '\u672a\u691c\u8a3c'
L465 (samples[0]["grade"] == "編集可能") is valid → ('未検証' == '編集可能'
L466 report.outcome(records, True) == "未測定" → '\u672a\u6e2c\u5b9a' == '\u672a\u6e2c\u5b9a'
L475 report.measurements(absent)[0][0]["target"] is valid → True is True
L475 report.measurements(absent)[0][0]["target"] is valid → False is False
L475 report.measurements(absent)[0][0]["target"] is valid → False is False
L475 report.measurements(absent)[0][0]["target"] is valid → False is False
L480 len(native) == 1 and native[0]["evidence"] == "microsoft365/sample.json" and not native[0]["complete"] → (1 == 1 and 'microsoft365/sample.json' == 'microsoft365/sample.json'
L482 not report.recorded(desktop["utc"], {"fixture": "識別子"}) → not False
L483 report.outcome(report.measurements(absent)[0], True) == "未測定" → '\u672a\u6e2c\u5b9a' == '\u672a\u6e2c\u5b9a'
L490 stale["totals"]["ci"]["不合格"] == 1 and stale["totals"]["desktop"]["未測定"] == 84 → (1 == 1 and 84 == 84)
L492 "検体［旧記録］" in summary and "検体［未測定］" in summary → ('検体［旧記録］' in '# Officeの操作と検証範囲\n\n対象は Windows 日本語版 Microsoft 365 の xlsx・docx です。実機欄は下記の検体で観測した範囲に限ります。対象版の記録がない条件は未検証です。\n\n互換性の完了判...先頭だけを残す、重複があれば中止） ／ 用紙・配置（案内状（A4）、封筒（長形3号、横置き）、ラベル（90 × 55 mm・1枚ずつ）） ／ 出力形式（DOCX、PDF） ／ 出力単位（全件を一括、1件ごとに分けてZIPに格納） |\n' and '検体［未測定］' in '# Officeの操作と検証範囲\n\n対象は Windows 日本語版 Microsoft 365 の xlsx・docx です。実機欄は下記の検体で観測した範囲に限ります。対象版の記録がない条件は未検証です。\n\n互換性の完了判...先頭だけを残す
期待した例外 ValueError → 日本語版 Microsoft 365 の実測だけを対象版に追加できます。
期待した例外 ValueError → 日本語版 Microsoft 365 の実測だけを対象版に追加できます。
期待した例外 ValueError → 日本語版 Microsoft 365 の実測だけを対象版に追加できます。
期待した例外 ValueError → 日本語版 Microsoft 365 の実測だけを対象版に追加できます。
期待した例外 ValueError → 日本語版 Microsoft 365 の実測だけを対象版に追加できます。
期待した例外 ValueError → 日本語版 Microsoft 365 の実測だけを対象版に追加できます。
期待した例外 ValueError → 日本語版 Microsoft 365 の実測だけを対象版に追加できます。
期待した例外 ValueError → 日本語版 Microsoft 365 の実測だけを対象版に追加できます。
期待した例外 ValueError → 対象版の検査に不足があります。
期待した例外 ValueError → Windowsの実機で取得した記録を指定してください。
L320 len(records) == sum(report.TRIALS.values()) == 113 → 113 == 113
L321 all(row["usable"] and not row["target"] for row in records) → True
L322 report.inputs("browser") != report.inputs() → '8ec33cdb2a896fc20a5e86c1700910de35771048af40fe7ed45ce765ba2cd6cb' != '113585424bdb2ef38a6620feee3dd43eee3cd1b96f46252b4cdc2e08b7d38e6d'
L342 trial(dummy)["complete"] → True
L344 [r["parts"] for r in figures] == [["drawing"], ["image"]] → [['drawing'], ['image']] == [['drawing'], ['image']]
L347 not repeated["complete"] and repeated["totals"]["target"]["未測定"] == 1 → (not False and 1 == 1)
L347 not repeated["complete"] and repeated["totals"]["target"]["未測定"] == 1 → (not False and 1 == 1)
L350 not partial["complete"] and partial["totals"]["target"]["未測定"] == 1 → (not False and 1 == 1)
L350 not partial["complete"] and partial["totals"]["target"]["未測定"] == 1 → (not False and 1 == 1)
L359 not split["complete"] and split["totals"]["target"]["未測定"] == 1 → (not False and 1 == 1)
L359 not split["complete"] and split["totals"]["target"]["未測定"] == 1 → (not False and 1 == 1)
L359 not split["complete"] and split["totals"]["target"]["未測定"] == 1 → (not False and 1 == 1)
L359 not split["complete"] and split["totals"]["target"]["未測定"] == 1 → (not False and 1 == 1)
L361 not failed["complete"] and failed["totals"]["target"]["不合格"] == 1 → (not False and 1 == 1)
L362 not trial([before, *dummy])["complete"] → not False
L363 not trial([row | {"appBuild": "別のビルド"} if row["id"] == before["id"] else row for row in dummy])[
        "complete"
    ] → not False
期待した例外 ValueError → #455 の実装がありません。
```
