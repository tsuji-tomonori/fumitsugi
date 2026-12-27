# CSVの全型・文字数・区切り・空欄と、Excelの構成・共有文字・XML・未対応書式の境界を照合する。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_typed_and_package_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L165 lookup(sheet, 2, 1)["input"] == {"kind": "time", "value": "12:30:00"} → {'kind': 'tim...': '12:30:00'} == {'kind': 'tim...': '12:30:00'}
L166 lookup(sheet, 2, 2)["input"] == {"kind": "datetime", "value": "2026-01-01T12:30:00"} → {'kind': 'dat...-01T12:30:00'} == {'kind': 'dat...-01T12:30:00'}
L167 lookup(sheet, 2, 3)["input"] == {"kind": "boolean", "value": True} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L168 lookup(sheet, 3, 3)["input"] == {"kind": "boolean", "value": False} → {'kind': 'boo...value': False} == {'kind': 'boo...value': False}
L169 lookup(sheet, 3, 4)["input"] == {"kind": "number", "value": 1000} → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L170 len(preview["issues"]) == 2 → 2 == 2
L171 imp.csv_preview(b"a,a\n1,2", "utf-8-sig", ",", True, ["text", "text"])["issues"] → ['1行目: 空欄・重複見出しのため明細テーブル化せずセル値を保持']
L209 blank.suggested("明細 1") == "A1" → 'A1' == 'A1'
L215 derived.suggested("明細 1") == "B3:B3" → 'B3:B3' == 'B3:B3'
L223 lookup(imp.accepted(rich, True), 1, 1)["input"]["value"] == "本文" → '\u672c\u6587' == '\u672c\u6587'
L224 "リッチ文字" in str(rich["issues"]) → 'リッチ文字' in "['明細 1!A1: リッチ文字・ふりがなの書式は未対応、本文文字のみ保持']"
L226 bare.style(0) == ({}, []) → ({}, []) == ({}, [])
```
