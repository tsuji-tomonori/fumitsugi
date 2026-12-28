# 破損・マクロ・悪意のあるZIP/XML、範囲超過・不明計算値を拒否して一切確定しない。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 破損・暗号化または未対応のExcelです。
期待した例外 ValueError → 破損・暗号化または未対応のExcelです。
期待した例外 ValueError → 破損・暗号化または未対応のExcelです。
期待した例外 ValueError → 暗号化または安全に展開できないExcelです。
期待した例外 ValueError → マクロまたはバイナリ付きExcelは取込対象外です。
期待した例外 ValueError → 外部定義・実体を含むXMLは取り込めません。
期待した例外 ValueError → Excelの文書参照が不正です。
期待した例外 ValueError → Excelの文書参照が不正です。
期待した例外 ValueError → マクロ付きExcelは取込対象外です。
期待した例外 ValueError → 暗号化または安全に展開できないExcelです。
期待した例外 ValueError → Excelの展開容量または構成が上限です。
期待した例外 ValueError → Excelの圧縮データが破損しています。
L213 blocked["blocked"] and "確定値不明" in str(blocked["issues"]) → (True and '確定値不明' in "['明細 1!A1: #NAME? 未対応・計算不能。確定値不明、取込不可']")
L214 lookup(blocked["sheet"], 1, 1)["input"] == {"kind": "blank", "value": None} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L215 lookup(blocked["sheet"], 1, 2)["input"] == {"kind": "number", "value": 7} → {'kind': 'number', 'value': 7} == {'kind': 'number', 'value': 7}
期待した例外 ValueError → 未確定の計算値または保存上限超過のため取込不可です。プレビューの理由を確認し範囲を変更するか中止してください。
期待した例外 ValueError → Excelセル範囲を超えています。
期待した例外 ValueError → 取込範囲は1,000行・100列・5,000セル以内です。
期待した例外 ValueError → 範囲の前後を確認してください。
期待した例外 ValueError → セルはA1形式で指定してください。
期待した例外 ValueError → 範囲はA1またはA1:B2で指定してください。
期待した例外 ValueError → ファイルに含まれるシートを選択してください。
L226 preview["blocked"] and "確定値不明" in str(preview["issues"]) → (True and '確定値不明' in "['明細 1!A1: #NAME? 未対応・計算不能。確定値不明、取込不可']")
期待した例外 ValueError → 未確定の計算値または保存上限超過のため取込不可です。プレビューの理由を確認し範囲を変更するか中止してください。
L230 not imp.csv_preview(block * 20, "utf-8-sig", ",", False, ["text"])["blocked"] → not False
L232 over["blocked"] → True
期待した例外 ValueError → 未確定の計算値または保存上限超過のため取込不可です。プレビューの理由を確認し範囲を変更するか中止してください。
```
