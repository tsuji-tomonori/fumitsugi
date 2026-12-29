# 全画面APIの成功区間を正式集約で必須とし、契約と証跡の同時欠落・未タグの成功を拒否する。

検査項目 `tests/architecture/test_screen_routes99.py::test_screen_complete_gate`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1905 {(r[1], r[2]) for r in events if 200 <= r[3] < 300} == wanted → {('GET', '/ap...atalog'), ...} == {('GET', '/ap...atalog'), ...}
L1906 f"{len(wanted)}/{len(wanted)}" in "\n".join(route_coverage_rows(spec, events, checks, families)) → '57/57' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区間、契約要求19件。\n- 添付..._connect_auth_token|\n同じ関数・クラスの変数を使用する呼出しを記録した静的在庫。全経路からサービスへ到達する条件・実AWS成功・クライアントを引き渡す動的経路は別検証であり、合成SQLiteの画面区間を代用しない。'
L1911 any(removed in actions for _, actions in families) → True
期待した例外 ValueError → 画面APIの成功区間未確認：GET /api/usage
L1919 f"{len(wanted) - 1}/{len(wanted)}" in "\n".join(diagnostic) and "残り1経路" in "\n".join(diagnostic) → ('56/57' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区間、契約要求19件。\n- 添付..._connect_auth_token|\n同じ関数・クラスの変数を使用する呼出しを記録した静的在庫。全経路からサービスへ到達する条件・実AWS成功・クライアントを引き渡す動的経路は別検証であり、合成SQLiteの画面区間を代用しない。' and '残り1経路' in '\n## 画面操作区間・API応答項目・保存先の全経路索引\n\n画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。\n\n- 執筆：6区間、契約要求19件。\n- 添付..._connect_au
L1921 "activity:200" in missing_row and "未区間化・完全な成功区間なし" in missing_row → ('activity:200' in '|[GET /api/usage](apis/usage_summary_api_usage_get.md)|200 application/json: [].arrivals、[].audience、[].citations、[].....title、[].views、[].【Usage】|activity:200|未区間化・完全な成功区間なし|区間内SQL未観測／SQLなし|usage(200・確定差分0行)、usage-restricted(200・確定差分0行)|' and '未区間化・完全な成功区間なし' in '|[GET /api/usage](apis/usage_summary_api_usage_get.md)|200 application/json: [].arrivals、[].audience、[].citations、[
L1922 "確定差分" in missing_row → '確定差分' in '|[GET /api/usage](apis/usage_summary_api_usage_get.md)|200 application/json: [].arrivals、[].audience、[].citations、[].....title、[].views、[].【Usage】|activity:200|未区間化・完全な成功区間なし|区間内SQL未観測／SQLなし|usage(200・確定差分0行)、usage-restricted(200・確定差分0行)|'
期待した例外 ValueError → 画面APIの成功区間未確認：GET /api/usage
```
