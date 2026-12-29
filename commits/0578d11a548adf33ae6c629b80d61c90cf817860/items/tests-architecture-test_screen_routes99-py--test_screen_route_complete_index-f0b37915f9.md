# 全画面APIを応答項目・区間実通信・別保存先契約に結び付け、未実測を合格へ流用しない。

検査項目 `tests/architecture/test_screen_routes99.py::test_screen_route_complete_index`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1570 covered == wanted → {('GET', '/ap...atalog'), ...} == {('GET', '/ap...atalog'), ...}
L1575 f"{len(wanted)}/{len(wanted)}" in output and "残り0経路" in output → ('57/57' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区間、契約要求19件。\n- 添付..._connect_auth_token|\n同じ関数・クラスの変数を使用する呼出しを記録した静的在庫。全経路からサービスへ到達する条件・実AWS成功・クライアントを引き渡す動的経路は別検証であり、合成SQLiteの画面区間を代用しない。' and '残り0経路' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区間、契約要求19件。\n- 添付..._connect_au
L1576 "非画面" in next(row for row in lines if row.startswith("|[GET /api/inquiries]")) → '非画面' in '|[GET /api/inquiries](apis/operator_inbox_api_inquiries_get.md)|200 application/json: [].id、[].reporter、[].status、[].time、[].trace、[].【Inquiry】|未観測|非画面|区間内SQL未観測／SQLなし|inquiry-list(200・確定差分0行)|'
L1577 "画面非経由 WORKER consume" in output and "画面非経由 WORKER cleanup" in output → ('画面非経由 WORKER consume' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区間、契約要求19件。\n- 添付..._connect_auth_token|\n同じ関数・クラスの変数を使用する呼出しを記録した静的在庫。全経路からサービスへ到達する条件・実AWS成功・クライアントを引き渡す動的経路は別検証であり、合成SQLiteの画面区間を代用しない。' and '画面非経由 WORKER cleanup' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区
L1578 "[入出力スキーマ](schemas.md)" in output → '[入出力スキーマ](schemas.md)' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区間、契約要求19件。\n- 添付..._connect_auth_token|\n同じ関数・クラスの変数を使用する呼出しを記録した静的在庫。全経路からサービスへ到達する条件・実AWS成功・クライアントを引き渡す動的経路は別検証であり、合成SQLiteの画面区間を代用しない。'
L1580 {"dsql", "s3", "lambda", "cognito-idp", "sqs", "stepfunctions"} <= {row[3] for row in aws} → {'cognito-idp', 'dsql', 'lambda', 's3', 'sqs', 'stepfunctions'} <= {'cognito-idp', 'dsql', 'lambda', 's3', 'sqs', 'stepfunctions'}
L1581 any(row[3] == "s3" and "put_object" in row[4] and "get_object" in row[4] for row in aws) → True
L1582 "製品コード内のAWS呼出し箇所" in output → '製品コード内のAWS呼出し箇所' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区間、契約要求19件。\n- 添付..._connect_auth_token|\n同じ関数・クラスの変数を使用する呼出しを記録した静的在庫。全経路からサービスへ到達する条件・実AWS成功・クライアントを引き渡す動的経路は別検証であり、合成SQLiteの画面区間を代用しない。'
期待した例外 ValueError → AWSクライアント種別が動的で未分類です。/tmp/pytest-of-runner/pytest-0/test_screen_route_complete_ind0/sdk/unknown.py:2
期待した例外 ValueError → AWS呼出し先が未分類です。/tmp/pytest-of-runner/pytest-0/test_screen_route_complete_ind0/sdk/unknown.py:2
L1592 (checks, events) == before → ([{'action': ...', ...], ...]) == ([{'action': ...', ...], ...])
期待した例外 ValueError → 画面区間索引と全通信が不一致です。
期待した例外 ValueError → 画面区間索引と全通信が不一致です。
期待した例外 ValueError → 画面区間索引の受入証跡が欠落または重複しています。
期待した例外 ValueError → 画面区間索引の受入証跡が欠落または重複しています。
期待した例外 ValueError → 画面区間契約のIDが重複しています。
期待した例外 ValueError → 画面区間索引と全通信が不一致です。
期待した例外 ValueError → API呼出しの画面と起点が未登録です。nested.extra.extra
期待した例外 ValueError → 画面APIの別名・間接呼出しが未登録です。/tmp/pytest-of-runner/pytest-0/test_screen_route_complete_ind0/nested-sources/nested/extra.py
期待した例外 ValueError → APIの保存先契約が欠落しています。
期待した例外 ValueError → 保存先の契約がAPIまたは非同期用途に結び付きません。
L1638 response_items({"type": "array", "items": {"$ref": "#/components/schemas/Item"}}, schemas) == {
        "[].【Item】",
        "[].name",
        "[].nested",
        "[].nested.【Item】",
    } → {'[].name', '..., '[].【Item】'} == {'[].name', '..., '[].【Item】'}
期待した例外 ValueError → 応答スキーマの参照が未登録です。
```
