# 合成の既知位置・原本で同一実行と共同床の登録・活性前の実Git互換を照合する。

検査項目 `tests/architecture/test_compatibility_tools_guard.py::test_compatibility_tools_receipt_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L165 all(row == {"line": (4, 4), "branch": (2, 2)} for row in check(report).values()) → True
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
L229 check(build(native | {"joint": mismatch})) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 並列承認互換の旧版・OFF・拒否・合流実測が一致しません。
期待した例外 ValueError → 並列承認互換の旧版・OFF・拒否・合流実測が一致しません。
期待した例外 ValueError → 互換検査の監査原本と索引の確定行が一致しません。
期待した例外 ValueError → 互換検査器の実行元・試行・旧版・実測原本が一致しません。
期待した例外 ValueError → 互換検査器の正本または実行記録が不足しています。
L284 check(transition(legacy, off, prior_reader="d" * 64)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
期待した例外 ValueError → 共同床の実イベントが不足しています。
L292 check(transition(off, next_off, prior_reader="d" * 64)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
L296 check(transition(next_off, registered)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
期待した例外 ValueError → 共同床の登録・有効化に使う読取り契約と候補Git原本が一致しません。
期待した例外 ValueError → 共同床の実イベントの前版・候補SHAが一致しません。
L308 check(transition(next_off, registered)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
L312 check(build()) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
期待した例外 ValueError → 共同床の実イベントの前版・候補SHAが一致しません。
期待した例外 ValueError → 共同床の登録・有効化には実前版との同一読取り契約・別Git互換検査が必要です。
期待した例外 ValueError → 共同床の実イベントの前版・候補SHAが一致しません。
期待した例外 ValueError → 共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。
期待した例外 ValueError → 共同床を有効化せず、実前版を床として先に登録してください。
期待した例外 ValueError → 共同床の登録・有効化に使う読取り契約と候補Git原本が一致しません。
期待した例外 ValueError → 共同床を有効化せず、実前版を床として先に登録してください。
L347 check(transition(registered, activated)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
期待した例外 ValueError → 共同床の登録・有効化には実前版との同一読取り契約・別Git互換検査が必要です。
期待した例外 ValueError → 共同床の実イベントの前版・候補SHAが一致しません。
期待した例外 ValueError → 共同床の登録・有効化には実前版との同一読取り契約・別Git互換検査が必要です。
期待した例外 ValueError → 共同床の登録済み前版を確認してください。
L366 check(transition(activated, activated_both)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
L369 check(transition(activated_both, ordinary)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
L372 check(transition(ordinary, disabled)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
期待した例外 ValueError → 共同床の設定原本と検査対象SHAが一致しません。
期待した例外 ValueError → 共同床の設定元SHAが不正です。
期待した例外 ValueError → 共同床の設定元Git版を取得できません。
期待した例外 ValueError → 共同床の設定原本が不足または不正です。
期待した例外 ValueError → 共同床の検査対象SHAが一致しません。
L389 check(transition(ordinary, disabled)) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
L392 check(build()) → {'packages/tools/testing/native_spreadsheet_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}, 'packages/tools/testing/approval_graph_compatibility.py': {'line': (4, 4), 'branch': (2, 2)}}
期待した例外 ValueError → 共同床の実イベント種別が未登録です。
L415 actual_reader_contract(tmp_path) == digest → 'c767149a63f3...9fcd5d2995de6' == 'c767149a63f3...9fcd5d2995de6'
L423 actual_archived_reader_contract(tmp_path, actual_base) == digest → 'c767149a63f3...9fcd5d2995de6' == 'c767149a63f3...9fcd5d2995de6'
L424 actual_archived_reader_contract(tmp_path, actual_registration) != digest → 'f3f10fae39ff842e85f55c716c1f1172f71bc8769288ff5c0209dcc85ecb2a7f' != 'c767149a63f376579aff5646af945e04303458fd00a373ab53a9fcd5d2995de6'
期待した例外 ValueError → 共同床の登録・有効化に使う読取り契約と候補Git原本が一致しません。
```
