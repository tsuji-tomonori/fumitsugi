# UTF-8 BOMとCP932で同じ値を保ち、式に見える文字を評価せず、デコード不一致と構文不正を区別する。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_csv_encodings_typed_literals`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L93 not preview["blocked"] → not False
L94 len(preview["issues"]) == 3 → 3 == 3
期待した例外 ValueError → 未対応項目と値の変換を確認し、同意または中止してください。
L98 lookup(sheet, 2, 1)["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L99 lookup(sheet, 2, 2)["input"]["value"] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L100 lookup(sheet, 2, 3)["input"] == {"kind": "date", "value": "2024-02-29"} → {'kind': 'dat... '2024-02-29'} == {'kind': 'dat... '2024-02-29'}
L101 lookup(sheet, 2, 4)["input"] == {"kind": "number", "value": 30} → {'kind': 'num..., 'value': 30} == {'kind': 'num..., 'value': 30}
L102 lookup(sheet, 3, 2)["input"]["value"] == "=1+2" → '=1+2' == '=1+2'
L103 lookup(sheet, 3, 4)["input"]["kind"] == "text" → 'text' == 'text'
L104 not any(c.get("formula") for c in sheet["cells"]) → not False
L105 sha256(raw).hexdigest() == digest → '6382b91c19d1...228f11e61c79d' == '6382b91c19d1...228f11e61c79d'
L93 not preview["blocked"] → not False
L94 len(preview["issues"]) == 3 → 3 == 3
期待した例外 ValueError → 未対応項目と値の変換を確認し、同意または中止してください。
L98 lookup(sheet, 2, 1)["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L99 lookup(sheet, 2, 2)["input"]["value"] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L100 lookup(sheet, 2, 3)["input"] == {"kind": "date", "value": "2024-02-29"} → {'kind': 'dat... '2024-02-29'} == {'kind': 'dat... '2024-02-29'}
L101 lookup(sheet, 2, 4)["input"] == {"kind": "number", "value": 30} → {'kind': 'num..., 'value': 30} == {'kind': 'num..., 'value': 30}
L102 lookup(sheet, 3, 2)["input"]["value"] == "=1+2" → '=1+2' == '=1+2'
L103 lookup(sheet, 3, 4)["input"]["kind"] == "text" → 'text' == 'text'
L104 not any(c.get("formula") for c in sheet["cells"]) → not False
L105 sha256(raw).hexdigest() == digest → 'd17f581e1a54...4a7653ed8727e' == 'd17f581e1a54...4a7653ed8727e'
L107 values[0] == values[1] → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L108 imp.csv_rows(b"a\tb\n1\t2", "utf-8-sig", "\t") == [["a", "b"], ["1", "2"]] → [['a', 'b'], ['1', '2']] == [['a', 'b'], ['1', '2']]
期待した例外 CsvEncodingError → CSVの文字コードまたは引用符を確認してください。
L114 type(error) is ValueError → <class 'ValueError'> is ValueError
L115 str(error) == "CSVの文字コードまたは引用符を確認してください。" → 'CSV\u306e\u6...5\u3044\u3002' == 'CSV\u306e\u6...5\u3044\u3002'
期待した例外 ValueError → CSVの文字コードまたは引用符を確認してください。
期待した例外 ValueError → CSVの列数が揃っていません。
期待した例外 ValueError → CSVにNUL文字が含まれます。
期待した例外 CsvEncodingError → CSVの文字コードまたは引用符を確認してください。
期待した例外 ValueError → CSVの行列数が上限を超えています。
```
