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
L24 {
        row[5]
        for row in rows
        if row[0] == "文書"
        and "会話の引用版を再認可" in row[1]
        and row[3] == "recheck_reader_citations"
        and row[4] == "GET"
    } == {"/api/catalog", "/api/documents"} → {'/api/catalo...pi/documents'} == {'/api/catalo...pi/documents'}
L32 any(row[4:6] == ("GET", "/api/audit-records") and "手動検索" in row[1] for row in rows) → True
L33 any(
        row[0] == "編集・承認"
        and "固定版" in row[1]
        and row[3] == "show_archived_version"
        and row[4:6] == ("GET", "/api/documents/{key}/versions/{revision}")
        for row in rows
    ) → True
L40 any(
        row[0] == "組織"
        and row[1] == "本人の確認済み連絡先を手動読込"
        and row[3] == "load_profile_contact"
        and row[4:6] == ("GET", "/api/profile")
        for row in rows
    ) → True
L47 any(
        row[0] == "編集・承認" and row[4:6] == ("PUT", "/api/documents/{key}/personal-draft") for row in rows
    ) → True
L50 any(
        row[0] == "文書"
        and "固定版を再認可" in row[1]
        and row[3] == "fresh"
        and row[4:6] == ("GET", "/api/documents/{key}")
        for row in rows
    ) → True
L58 len(detail) == 2 → 2 == 2
L59 {row[5] for row in detail} == DETAIL → {'/api/docume...rsonal-draft'} == {'/api/docume...rsonal-draft'}
L60 all(row[0:2] == ("編集・承認", DETAIL_TRIGGER) and row[4] == "GET" for row in detail) → True
L61 any(row[5] == "/api/documents/{key}/personal-draft" and "personal" in row[8] for row in detail) → True
L62 any(row[5] == "/api/documents/{key}" and "view" in row[8] for row in detail) → True
L63 "画面遷移時の自動読込" in DETAIL_TRIGGER and "同じ文書" in DETAIL_TRIGGER → ('画面遷移時の自動読込' in '画面遷移時の自動読込・作成確定後に同じ文書を開く復帰' and '同じ文書' in '画面遷移時の自動読込・作成確定後に同じ文書を開く復帰')
L64 any(
        row[0] == "編集・承認"
        and "確定後は再送しない" in row[1]
        and row[3] == "created_document"
        and row[4:6] == ("POST", "/api/documents")
        for row in rows
    ) → True
L72 "workspace:200" in output and "未実行・画面通信記録なし" in output → ('workspace:200' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同...作ごとの完全な通信区間照合は QA-046・QA-111・QA-112・QA-124・QA-125・QA-129・QA-131・QA-318・QA-332・QA-334 の個別契約に限る。実際の同版分母・未区間化の経路は次節で区別する。' and '未実行・画面通信記録なし' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と
L73 "従来の運営問い合わせ受信API" in output → '従来の運営問い合わせ受信API' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同...作ごとの完全な通信区間照合は QA-046・QA-111・QA-112・QA-124・QA-125・QA-129・QA-131・QA-318・QA-332・QA-334 の個別契約に限る。実際の同版分母・未区間化の経路は次節で区別する。'
L79 "画面起点が明示された成功通信：0/" in unclassified → '画面起点が明示された成功通信：0/' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同...作ごとの完全な通信区間照合は QA-046・QA-111・QA-112・QA-124・QA-125・QA-129・QA-131・QA-318・QA-332・QA-334 の個別契約に限る。実際の同版分母・未区間化の経路は次節で区別する。'
L80 "initial:200" not in unclassified and "fixture:200" not in unclassified → ('initial:200' not in '\n## 画面ソースか...の経路は次節で区別する。'
期待した例外 ValueError → 画面経路・非画面用途の登録が不一致です。{('GET', '/api/unmapped'), ('GET', '/api/inquiries')} / set()
期待した例外 ValueError → 非画面を含む認可の正本が不足しています。
期待した例外 ValueError → 動的なAPIパスの構築が変化しました。/tmp/pytest-of-runner/pytest-0/test_screen_route_inventory0/web_app/attachment_download.py:8
期待した例外 ValueError → 画面APIを一意に特定できません。reader_ai.ask_reader 'POST' 'unregistered'
期待した例外 ValueError → 文書詳細の読込経路が未登録です。GET /api/groups
期待した例外 ValueError → API呼出しの画面と起点が未登録です。ui.visit.unregistered_detail
```
