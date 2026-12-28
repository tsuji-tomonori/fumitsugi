# 出力不能の文字を事前に形式別に知らせ、他形式と修正後の正規値・原本を保つ。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_preflight_independent_formats`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L397 exp.export_failures(p, "cp932", ",") == {} → {} == {}
L401 set(failures) == {"csv"} and "UTF-8" in failures["csv"] → ({'csv'} == {'csv'}
期待した例外 ValueError → 選択した文字コードで表せない文字があります。UTF-8を選択してください。
L404 "確認😀" in exp.csv_bytes(emoji, "utf-8-sig", ",").decode("utf-8-sig") → '確認😀' in '確認😀,\r\n,\r\n'
L406 "確認😀".encode() in archive.read("xl/worksheets/sheet1.xml") → b'\xe7\xa2\xba\xe8\xaa\x8d\xf0\x9f\x98\x80' in b'<?xml version=\'1.0\' encoding=\'utf-8\'?>\n<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/m... xml:space="preserve">\xe7\xa2\xba\xe8\xaa\x8d\xf0\x9f\x98\x80</t></is></c></row><row r="2" /></sheetData></worksheet>'
L407 exp.export_failures(emoji, "utf-8-sig", ",") == {} → {} == {}
L408 emoji == before → {'table': '出力... 'sheet', ...} == {'table': '出力... 'sheet', ...}
L412 set(failures) == {"xlsx"} and "Excel XML" in failures["xlsx"] → ({'xlsx'} == {'xlsx'}
期待した例外 ValueError → Excel XMLで表現できない制御文字があります。範囲を変更してください。
L415 b"A\x01B" in exp.csv_bytes(control, "utf-8-sig", ",") → b'A\x01B' in b'\xef\xbb\xbfA\x01B,\r\n,\r\n'
L416 control == before → {'table': '出力... 'sheet', ...} == {'table': '出力... 'sheet', ...}
L419 set(exp.export_failures(formula, "utf-8-sig", ",")) == {"xlsx"} → {'xlsx'} == {'xlsx'}
期待した例外 ValueError → Excel XMLで表現できない制御文字があります。範囲を変更してください。
L423 set(exp.export_failures(both, "utf-8-sig", ",")) == {"xlsx", "csv"} → {'csv', 'xlsx'} == {'csv', 'xlsx'}
L431 exp.export_failures(fixed, "cp932", ",") == {} → {} == {}
L433 "確認" in csv_value and "-12.5" in csv_value and "'=1+2" in csv_value → ('確認' in "確認,\r\n-12.5,'=1+2\r\n" and '-12.5' in "確認,\r\n-12.5,'=1+2\r\n" and "'=1+2" in "確認,\r\n-12.5,'=1+2\r\n")
L436 b"<v>-12.5</v>" in xml and b"=1+2" in xml and b"<f>" not in xml → (b'<v>-12.5</v>' in b'<?xml version=\'1.0\' encoding=\'utf-8\'?>\n<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/m...2"><v>-12.5</v></c><c r="B2" t="inlineStr"><is><t xml:space="preserve">=1+2</t></is></c></row></sheetData></worksheet>' and b'=1+2' in b'<?xml version=\'1.0\' encoding=\'utf-8\'?>\n<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/m...2">
L437 book == source → {'format_vers...6d5a047d42'}]} == {'format_vers...6d5a047d42'}]}
```
