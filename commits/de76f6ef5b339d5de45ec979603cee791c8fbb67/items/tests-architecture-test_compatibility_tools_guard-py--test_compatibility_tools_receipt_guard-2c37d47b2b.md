# 合成の既知位置・原本で同一実行の判定を独立確認する。実旧新版の試験は別。

検査項目 `tests/architecture/test_compatibility_tools_guard.py::test_compatibility_tools_receipt_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L136 all(row == {"line": (4, 4), "branch": (2, 2)} for row in check(report).values()) → True
期待した例外 ValueError → 互換検査器の実行元・試行・旧版・実測原本が一致しません。
期待した例外 ValueError → 互換検査器の実行元・試行・旧版・実測原本が一致しません。
期待した例外 ValueError → 互換検査器の実行元・試行・旧版・実測原本が一致しません。
期待した例外 ValueError → 互換検査器の実行元・試行・旧版・実測原本が一致しません。
期待した例外 ValueError → 互換検査器の実行元・試行・旧版・実測原本が一致しません。
期待した例外 ValueError → 互換検査器の実行元・試行・旧版・実測原本が一致しません。
期待した例外 ValueError → 互換検査器の分岐測定がありません。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/testing/native_spreadsheet_compatibility.py']
期待した例外 ValueError → 互換検査器の実ソース分母が不一致です: packages/tools/testing/native_spreadsheet_compatibility.py
期待した例外 ValueError → packages/tools/testing/native_spreadsheet_compatibility.py branch: 1/2 が 85％を下回っています。
期待した例外 ValueError → 表計算互換の旧版・OFF・原本保全の実測が一致しません。
期待した例外 ValueError → 表計算互換の旧版・OFF・原本保全の実測が一致しません。
期待した例外 ValueError → 表計算互換の旧版・OFF・原本保全の実測が一致しません。
期待した例外 ValueError → 表計算互換の旧版・OFF・原本保全の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
L200 check(build(native | {"joint": mismatch})) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 並列承認互換の旧版・OFF・拒否・合流実測が一致しません。
期待した例外 ValueError → 並列承認互換の旧版・OFF・拒否・合流実測が一致しません。
期待した例外 ValueError → 互換検査の監査原本と索引の確定行が一致しません。
期待した例外 ValueError → 互換検査器の実行元・試行・旧版・実測原本が一致しません。
期待した例外 ValueError → 互換検査器の正本または実行記録が不足しています。
```
