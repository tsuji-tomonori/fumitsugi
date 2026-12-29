# 案内の対象とする全操作に正しい画面・役割・操作名・検査区間を結び、別操作へのすり替えを拒む。

検査項目 `tests/architecture/test_manual_actions.py::test_operation_guide_source`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L20 len(entries) == 38 and not any(row["status"] == "pending" for row in inventory.values()) → (38 == 38 and not False)
L21 set(manual_actions.BINDINGS) == {key for key, row in inventory.items() if row["status"] == "segment"} → {'app.contact...{trace}', ...} == {'app.contact...{trace}', ...}
L23 len(checked) == 31 and sum(map(len, checked.values())) == 38 → (31 == 31 and 38 == 38)
L24 checked["100-bulletin-limit"][0][0] == "対象と内容を確認" → '\u5bfe\u8c61...2\u78ba\u8a8d' == '\u5bfe\u8c61...2\u78ba\u8a8d'
L25 checked["100-bulletin-limit"][1][0] == "この対象へ送信" → '\u3053\u306e...8\u9001\u4fe1' == '\u3053\u306e...8\u9001\u4fe1'
L27 trials[manual_actions.BINDINGS[key][1]][:2] == ["管理者", "メタデータ・承認設定"] → ['管理者', 'メタデータ・承認設定'] == ['管理者', 'メタデータ・承認設定']
期待した例外 ValueError → 手動操作の案内・操作名・結果が一致しません。bulletin-preview
期待した例外 ValueError → 手動操作の案内・操作名・結果が一致しません。bulletin-preview
期待した例外 ValueError → 手動操作の案内・操作名・結果が一致しません。bulletin-preview
期待した例外 ValueError → 手動操作の案内・操作名・結果が一致しません。bulletin-preview
期待した例外 ValueError → 手動操作の案内・操作名・結果が一致しません。bulletin-preview
期待した例外 ValueError → 手動の通信区間に対応する案内が欠落・重複しています。
期待した例外 ValueError → 手動の通信区間に対応する案内が欠落・重複しています。
期待した例外 ValueError → 手動操作の案内・操作名・結果が一致しません。notice-refresh334
期待した例外 ValueError → 通信起点・案内・実操作区間の不一致です。pages.governance_ui.save_field PUT /api/metadata/{key}
期待した例外 ValueError → 通信起点・案内・実操作区間の不一致です。app.open_messages GET /api/messages
期待した例外 ValueError → 通信起点・案内・実操作区間の不一致です。app.open_messages GET /api/messages
期待した例外 ValueError → 通信起点・案内・実操作区間の不一致です。app.open_messages GET /api/messages
期待した例外 ValueError → 承認条件の保存前確認と試行が区別されていません。
期待した例外 ValueError → 出力前の再認可は隔離した表計算の追試が必要です。
```
