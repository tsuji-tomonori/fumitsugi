# UTF-8 BOMとCP932で同じ引用符・改行・先頭ゼロ・日付を保ち、式に見える文字を評価しない。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_csv_encodings_typed_literals`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L60 not preview["blocked"] → not False
L61 len(preview["issues"]) == 3 → 3 == 3
L65 lookup(sheet, 2, 1)["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L66 lookup(sheet, 2, 2)["input"]["value"] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L67 lookup(sheet, 2, 3)["input"] == {"kind": "date", "value": "2024-02-29"} → {'kind': 'dat... '2024-02-29'} == {'kind': 'dat... '2024-02-29'}
L68 lookup(sheet, 2, 4)["input"] == {"kind": "number", "value": 30} → {'kind': 'num..., 'value': 30} == {'kind': 'num..., 'value': 30}
L69 lookup(sheet, 3, 2)["input"]["value"] == "=1+2" → '=1+2' == '=1+2'
L70 lookup(sheet, 3, 4)["input"]["kind"] == "text" → 'text' == 'text'
L71 not any(c.get("formula") for c in sheet["cells"]) → not False
L72 sha256(raw).hexdigest() == digest → '6382b91c19d1...228f11e61c79d' == '6382b91c19d1...228f11e61c79d'
L60 not preview["blocked"] → not False
L61 len(preview["issues"]) == 3 → 3 == 3
L65 lookup(sheet, 2, 1)["input"] == {"kind": "text", "value": "001"} → {'kind': 'tex...value': '001'} == {'kind': 'tex...value': '001'}
L66 lookup(sheet, 2, 2)["input"]["value"] == "改行\nカンマ,あり" → '\u6539\u884c...,\u3042\u308a' == '\u6539\u884c...,\u3042\u308a'
L67 lookup(sheet, 2, 3)["input"] == {"kind": "date", "value": "2024-02-29"} → {'kind': 'dat... '2024-02-29'} == {'kind': 'dat... '2024-02-29'}
L68 lookup(sheet, 2, 4)["input"] == {"kind": "number", "value": 30} → {'kind': 'num..., 'value': 30} == {'kind': 'num..., 'value': 30}
L69 lookup(sheet, 3, 2)["input"]["value"] == "=1+2" → '=1+2' == '=1+2'
L70 lookup(sheet, 3, 4)["input"]["kind"] == "text" → 'text' == 'text'
L71 not any(c.get("formula") for c in sheet["cells"]) → not False
L72 sha256(raw).hexdigest() == digest → 'd17f581e1a54...4a7653ed8727e' == 'd17f581e1a54...4a7653ed8727e'
L74 values[0] == values[1] → {'id': 'sheet...: 'c4'}], ...} == {'id': 'sheet...: 'c4'}], ...}
L75 imp.csv_rows(b"a\tb\n1\t2", "utf-8-sig", "\t") == [["a", "b"], ["1", "2"]] → [['a', 'b'], ['1', '2']] == [['a', 'b'], ['1', '2']]
```
