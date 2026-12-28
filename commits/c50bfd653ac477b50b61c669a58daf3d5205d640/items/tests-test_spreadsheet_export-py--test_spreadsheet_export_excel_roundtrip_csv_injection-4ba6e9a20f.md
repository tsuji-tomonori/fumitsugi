# xlsxの値・対応式・型・色・罫線・結合・寸法を実再読込しCSVの文字注入だけを防ぐ。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_excel_roundtrip_csv_injection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L119 set(archive.namelist()) == {
            "[Content_Types].xml",
            "_rels/.rels",
            "xl/workbook.xml",
            "xl/_rels/workbook.xml.rels",
            "xl/worksheets/sheet1.xml",
            "xl/styles.xml",
        } → {'[Content_Ty...s/sheet1.xml'} == {'[Content_Ty...s/sheet1.xml'}
L130 a2.get("t") == "inlineStr" and a2.find(ns + "f") is None → ('inlineStr' == 'inlineStr'
L132 not parsed["blocked"] → not False
L135 index[("r2", "c1")]["input"]["value"] == "=1+2" → '=1+2' == '=1+2'
L136 index[("r4", "c2")]["formula"] == "=SUM(B2,B3)" → '=SUM(B2,B3)' == '=SUM(B2,B3)'
L137 index[("r4", "c2")]["result"]["value"] == 9 → 9 == 9
L138 index[("r6", "c1")]["input"] == {"kind": "date", "value": "2024-02-29"} → {'kind': 'dat... '2024-02-29'} == {'kind': 'dat... '2024-02-29'}
L140 style["font"] == "serif" and style["bold"] and style["number_format"] == "currency:JPY:2" → ('serif' == 'serif'
L141 style["borders"]["bottom"] == {"line": "double", "width": 3, "color": "#123456"} → {'line': 'dou...r': '#123456'} == {'line': 'dou...r': '#123456'}
L142 style["foreground"] == "#334455" and style["background"] == "#ddeeff" → ('#334455' == '#334455'
L143 data["merges"] == [{"first_row": "r5", "last_row": "r5", "first_column": "c1", "last_column": "c2"}] → [{'first_row'...olumn': 'c2'}] == [{'first_row'...olumn': 'c2'}]
L144 data["columns"][0]["size"] == 117 and data["rows"][0]["size"] == 24 → (117 == 117 and 24 == 24)
L149 records[1][0] == "'=1+2" → "'=1+2" == "'=1+2"
L150 records[2][0] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L151 records[3][1] == "9" → '9' == '9'
L152 "秘密" not in text → '秘密' not in "見出し,金額,参照\r...-02-29,,\r\n"
L149 records[1][0] == "'=1+2" → "'=1+2" == "'=1+2"
L150 records[2][0] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L151 records[3][1] == "9" → '9' == '9'
L152 "秘密" not in text → '秘密' not in "見出し;金額;参照\r...-02-29;;\r\n"
L149 records[1][0] == "'=1+2" → "'=1+2" == "'=1+2"
L150 records[2][0] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L151 records[3][1] == "9" → '9' == '9'
L152 "秘密" not in text → '秘密' not in "見出し\t金額\t参照...2-29\t\t\r\n"
L149 records[1][0] == "'=1+2" → "'=1+2" == "'=1+2"
L150 records[2][0] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L151 records[3][1] == "9" → '9' == '9'
L152 "秘密" not in text → '秘密' not in "見出し,金額,参照\r...-02-29,,\r\n"
L149 records[1][0] == "'=1+2" → "'=1+2" == "'=1+2"
L150 records[2][0] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L151 records[3][1] == "9" → '9' == '9'
L152 "秘密" not in text → '秘密' not in "見出し;金額;参照\r...-02-29;;\r\n"
L149 records[1][0] == "'=1+2" → "'=1+2" == "'=1+2"
L150 records[2][0] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L151 records[3][1] == "9" → '9' == '9'
L152 "秘密" not in text → '秘密' not in "見出し\t金額\t参照...2-29\t\t\r\n"
L154 exp.csv_safe({"kind": "text", "value": value}) == "'" + value → "'+1+2" == "'+1+2"
L154 exp.csv_safe({"kind": "text", "value": value}) == "'" + value → "'-1+2" == "'-1+2"
L154 exp.csv_safe({"kind": "text", "value": value}) == "'" + value → "'@SUM(A1)" == "'@SUM(A1)"
L154 exp.csv_safe({"kind": "text", "value": value}) == "'" + value → "'\t=1" == "'\t=1"
L154 exp.csv_safe({"kind": "text", "value": value}) == "'" + value → "'\ufeff=1" == "'\ufeff=1"
L154 exp.csv_safe({"kind": "text", "value": value}) == "'" + value → "'\uff1dSUM(A1)" == "'\uff1dSUM(A1)"
L155 exp.csv_safe({"kind": "number", "value": -12}) == "-12" → '-12' == '-12'
L156 exp.csv_safe({"kind": "boolean", "value": False}) == "FALSE" → 'FALSE' == 'FALSE'
期待した例外 ValueError → NULを含む値はCSVに安全に出力できません。範囲を変更してください。
期待した例外 ValueError → 選択した文字コードで表せない文字があります。UTF-8を選択してください。
期待した例外 ValueError → Excel XMLで表現できない制御文字があります。範囲を変更してください。
```
