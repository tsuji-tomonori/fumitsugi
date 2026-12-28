# CSVの全型・文字数・区切り・空欄と、Excelの構成・共有文字・XML・未対応書式の境界を照合する。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_typed_and_package_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L247 lookup(sheet, 2, 1)["input"] == {"kind": "time", "value": "12:30:00"} → {'kind': 'tim...': '12:30:00'} == {'kind': 'tim...': '12:30:00'}
L248 lookup(sheet, 2, 2)["input"] == {"kind": "datetime", "value": "2026-01-01T12:30:00"} → {'kind': 'dat...-01T12:30:00'} == {'kind': 'dat...-01T12:30:00'}
L249 lookup(sheet, 2, 3)["input"] == {"kind": "boolean", "value": True} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L250 lookup(sheet, 3, 3)["input"] == {"kind": "boolean", "value": False} → {'kind': 'boo...value': False} == {'kind': 'boo...value': False}
L251 lookup(sheet, 3, 4)["input"] == {"kind": "number", "value": 1000} → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L252 len(preview["issues"]) == 2 → 2 == 2
L253 imp.csv_preview(b"a,a\n1,2", "utf-8-sig", ",", True, ["text", "text"])["issues"] → ['1行目: 空欄・重複見出しのため明細テーブル化せずセル値を保持']
期待した例外 ValueError → ファイルは1〜5,000,000バイト以内にしてください。
期待した例外 ValueError → CSVの文字コードと区切りを選択してください。
期待した例外 ValueError → CSVの文字コードと区切りを選択してください。
期待した例外 ValueError → CSVの行列数が上限を超えています。
期待した例外 ValueError → CSVは5,000セル以内です。
期待した例外 ValueError → 全列の型を選択してください。
期待した例外 ValueError → セルは8,000文字以内にしてください。
期待した例外 ValueError → 数値を変換できません。
期待した例外 ValueError → 数値は絶対値10^15以内にしてください。
期待した例外 ValueError → 数値は絶対値10^15以内にしてください。
期待した例外 ValueError → マクロ付きExcelは取込対象外です。
期待した例外 ValueError → Excelのパッケージ形式が不正です。
期待した例外 ValueError → Excelのブック形式が不正です。
期待した例外 ValueError → Excel XMLが破損しています。
期待した例外 ValueError → 対象Excelシートを確認してください。
期待した例外 ValueError → Excelのシート参照が不正です。
期待した例外 ValueError → Excelのシート参照が不正です。
期待した例外 ValueError → 未対応のXML文字コードです。
期待した例外 ValueError → Excelの展開容量または構成が上限です。
L291 blank.suggested("明細 1") == "A1" → 'A1' == 'A1'
L297 derived.suggested("明細 1") == "B3:B3" → 'B3:B3' == 'B3:B3'
期待した例外 ValueError → Excelのワークシート形式が不正です。
L305 lookup(imp.accepted(rich, True), 1, 1)["input"]["value"] == "本文" → '\u672c\u6587' == '\u672c\u6587'
L306 "リッチ文字" in str(rich["issues"]) → 'リッチ文字' in "['明細 1!A1: リッチ文字・ふりがなの書式は未対応、本文文字のみ保持']"
L308 bare.style(0) == ({}, []) → ({}, []) == ({}, [])
期待した例外 ValueError → Excelの書式が不足しています。
期待した例外 ValueError → Excel書式の参照が不正です。
L330 lookup(restored, 2, 1)["input"] == {"kind": "text", "value": "008"} → {'kind': 'tex...value': '008'} == {'kind': 'tex...value': '008'}
L331 lookup(restored, 2, 2)["style"]["borders"]["bottom"]["color"] == "#998877" → '#998877' == '#998877'
期待した例外 ValueError → Excelの部品参照が不正です。
期待した例外 ValueError → Excelの部品参照が不正です。
期待した例外 ValueError → Excelの部品参照が不正です。
期待した例外 ValueError → Excelの部品参照が重複しています。
期待した例外 ValueError → Excelの部品形式が不正です。
```
