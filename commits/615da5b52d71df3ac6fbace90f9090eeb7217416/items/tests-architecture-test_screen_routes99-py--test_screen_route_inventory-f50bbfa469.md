# OpenAPIの経路を画面起点または明示された非画面用途に分類し、実通信未観測を区別する。

検査項目 `tests/architecture/test_screen_routes99.py::test_screen_route_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L20 {(row[4], row[5]) for row in rows} | set(NON_SCREEN) == routes → {('GET', '/ap...atalog'), ...} == {('GET', '/ap...atalog'), ...}
L21 {(row[4], row[5]) for row in rows}.isdisjoint(NON_SCREEN) → True
L22 all(row[7] == spec["paths"][row[5]][row[4].lower()]["x-fumitsugi-permission"] for row in rows) → True
L23 any(row[4:6] == ("GET", "/api/catalog") and row[1] == "画面遷移時の自動読込" for row in rows) → True
L24 any(row[4:6] == ("GET", "/api/audit-records") and "手動検索" in row[1] for row in rows) → True
L25 any(
        row[0] == "編集・承認" and row[4:6] == ("PUT", "/api/documents/{key}/personal-draft") for row in rows
    ) → True
L28 any(
        row[1] == "画面遷移時の自動読込" and row[4:6] == ("GET", "/api/documents/{key}/personal-draft")
        for row in rows
    ) → True
L33 "workspace:200" in output and "未実行・画面通信記録なし" in output → ('workspace:200' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同...- 判定範囲：全通信呼出しの静的対応に対し、画面操作ごとの完全な通信区間照合は別節 QA-046・QA-111・QA-112 の執筆6区間・閲覧承認前後2区間・管理17区間に限る。他の操作は実通信の記録があっても完全な区間照合ではない。' and '未実行・画面通信記録なし' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と
L34 "従来の運営問い合わせ受信API" in output → '従来の運営問い合わせ受信API' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同...- 判定範囲：全通信呼出しの静的対応に対し、画面操作ごとの完全な通信区間照合は別節 QA-046・QA-111・QA-112 の執筆6区間・閲覧承認前後2区間・管理17区間に限る。他の操作は実通信の記録があっても完全な区間照合ではない。'
期待した例外 ValueError → 画面経路・非画面用途の登録が不一致です。{('GET', '/api/inquiries'), ('GET', '/api/unmapped')} / set()
期待した例外 ValueError → 非画面を含む認可の正本が不足しています。
期待した例外 ValueError → 動的なAPIパスの構築が変化しました。/tmp/pytest-of-runner/pytest-0/test_screen_route_inventory0/web_app/attachment_download.py:8
期待した例外 ValueError → 画面APIを一意に特定できません。reader_ai.ask_reader 'POST' 'unregistered'
```
