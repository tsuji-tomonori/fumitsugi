# OpenAPIの経路を画面起点または明示された非画面用途に分類し、実通信未観測を区別する。

検査項目 `tests/architecture/test_screen_routes99.py::test_screen_route_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L31 {(row[4], row[5]) for row in rows} | set(NON_SCREEN) == routes → {('GET', '/ap...atalog'), ...} == {('GET', '/ap...atalog'), ...}
L32 {(row[4], row[5]) for row in rows}.isdisjoint(NON_SCREEN) → True
L33 all(row[7] == spec["paths"][row[5]][row[4].lower()]["x-fumitsugi-permission"] for row in rows) → True
L34 any(row[4:6] == ("GET", "/api/catalog") and row[1] == "画面遷移時の自動読込" for row in rows) → True
L35 {
        row[5]
        for row in rows
        if row[0] == "文書"
        and "会話の引用版を再認可" in row[1]
        and row[3] == "recheck_reader_citations"
        and row[4] == "GET"
    } == {"/api/catalog", "/api/documents"} → {'/api/catalo...pi/documents'} == {'/api/catalo...pi/documents'}
L43 any(row[4:6] == ("GET", "/api/audit-records") and "手動検索" in row[1] for row in rows) → True
L44 any(
        row[0] == "編集・承認"
        and "固定版" in row[1]
        and row[3] == "show_archived_version"
        and row[4:6] == ("GET", "/api/documents/{key}/versions/{revision}")
        for row in rows
    ) → True
L51 any(
        row[0] == "組織"
        and row[1] == "本人の確認済み連絡先を手動読込"
        and row[3] == "load_profile_contact"
        and row[4:6] == ("GET", "/api/profile")
        for row in rows
    ) → True
L58 any(
        row[0] == "編集・承認" and row[4:6] == ("PUT", "/api/documents/{key}/personal-draft") for row in rows
    ) → True
L61 any(
        row[0] == "文書"
        and "固定版を再認可" in row[1]
        and row[3] == "fresh"
        and row[4:6] == ("GET", "/api/documents/{key}")
        for row in rows
    ) → True
L69 len(detail) == 2 → 2 == 2
L70 {row[5] for row in detail} == DETAIL → {'/api/docume...rsonal-draft'} == {'/api/docume...rsonal-draft'}
L71 all(row[0:2] == ("編集・承認", DETAIL_TRIGGER) and row[4] == "GET" for row in detail) → True
L72 any(row[5] == "/api/documents/{key}/personal-draft" and "personal" in row[8] for row in detail) → True
L73 any(row[5] == "/api/documents/{key}" and "view" in row[8] for row in detail) → True
L74 "画面遷移時の自動読込" in DETAIL_TRIGGER and "同じ文書" in DETAIL_TRIGGER → ('画面遷移時の自動読込' in '画面遷移時の自動読込・作成確定後に同じ文書を開く復帰' and '同じ文書' in '画面遷移時の自動読込・作成確定後に同じ文書を開く復帰')
L75 any(
        row[0] == "編集・承認"
        and "確定後は再送しない" in row[1]
        and row[3] == "created_document"
        and row[4:6] == ("POST", "/api/documents")
        for row in rows
    ) → True
L83 "workspace:200" in output and "未実行・画面通信記録なし" in output → ('workspace:200' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and '未実行・画面通信記録なし' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と
L84 "従来の運営問い合わせ受信API" in output → '従来の運営問い合わせ受信API' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|'
L90 "画面起点が明示された成功通信：0/" in unclassified → '画面起点が明示された成功通信：0/' in '\n## 画面ソースからAPI・認可への逆引き\n\n画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。\n実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|'
L91 "initial:200" not in unclassified and "fixture:200" not in unclassified → ('initial:200' not in '\n## 画面ソースか...案内と通信区間を参照。|'
期待した例外 ValueError → 画面経路・非画面用途の登録が不一致です。{('GET', '/api/inquiries'), ('GET', '/api/unmapped')} / set()
期待した例外 ValueError → 非画面を含む認可の正本が不足しています。
期待した例外 ValueError → 動的なAPIパスの構築が変化しました。/tmp/pytest-of-runner/pytest-0/test_screen_route_inventory0/web_app/actions/attachment_download.py:9
期待した例外 ValueError → 画面APIを一意に特定できません。actions.reader_ai.ask_reader 'POST' 'unregistered'
期待した例外 ValueError → 文書詳細の読込経路が未登録です。GET /api/groups
期待した例外 ValueError → API呼出しの画面と起点が未登録です。components.ui.visit.unregistered_detail
L159 control_context(parents, request) == expected_guard → [['Try', 'body']] == [['Try', 'body']]
L160 local_request_bindings(parents, request) == expected_bindings → ["body = {'ki...'] = 'after'"] == ["body = {'ki...'] = 'after'"]
L165 collector.contracts == [[expected_args, expected_guard, expected_bindings]] → [[["'profile?... = 'after'"]]] == [[["'profile?... = 'after'"]]]
L166 len(collector.raw_requests) == 1 → 1 == 1
L159 control_context(parents, request) == expected_guard → [['Try', 'han...', 'failure']] == [['Try', 'han...', 'failure']]
L160 local_request_bindings(parents, request) == expected_bindings → [] == []
L165 collector.contracts == [[expected_args, expected_guard, expected_bindings]] → [[["'profile?...ilure']], []]] == [[["'profile?...ilure']], []]]
L166 len(collector.raw_requests) == 1 → 1 == 1
L180 [row[:10] for row in rows] == legacy_rows → [('メタデータ・承認設定...e', ...), ...] == [('メタデータ・承認設定...e', ...), ...]
L183 checked == declared → {'app.ask POS..., ...]]}, ...} == {'app.ask POS..., ...]]}, ...}
L184 len(rows) == 82 and len(declared) == 72 → (82 == 82 and 72 == 72)
L185 Counter(entry["status"] for entry in declared.values()) == {
        "dedicated": 9,
        "shared": 3,
        "support": 3,
        "segment": 38,
        "precheck": 1,
        "isolated": 1,
        "automatic": 17,
    } → Counter({'seg...precheck': 1}) == {'dedicated':...ent': 38, ...}
L194 sum(len(row["calls"]) for row in declared.values()) == len(rows) → 82 == 82
L195 len(screen.MANUAL_BASELINE) == 55 → 55 == 55
L197 "手動操作に伴う通信起点：55種類" in report → '手動操作に伴う通信起点：55種類' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|'
L198 "454-office-import" in report and "[office-inspection]" in report → ('454-office-import' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and '[office-inspection]' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確
L199 "未確認 0" in report and "無通信操作" in report → ('未確認 0' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and '無通信操作' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/
L200 "区間別案内 38" in report and "隔離版の案内" in report and "保存前の確認" in report → ('区間別案内 38' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and '隔離版の案内' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{k
L201 "独立手順対象外（補助通信）" in report and "独立手順対象外（自動読込）" in report → ('独立手順対象外（補助通信）' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and '独立手順対象外（自動読込）' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込
L202 "100-inquiry-reader-complete" in report and "（共通元：app.audit_download" in report → ('100-inquiry-reader-complete' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and '（共通元：app.audit_download' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔
L203 "[manual-citation-version-read]" in report and "（共通元：components.ui.public_document" in report → ('[manual-citation-version-read]' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and '（共通元：components.ui.public_document' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内
L204 "[manual-question-fallback-shown]" in report and "[structured-quote-attachment]" in report → ('[manual-question-fallback-shown]' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and '[structured-quote-attachment]' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38
L205 "全役割・全分岐・実行合格を意味しない" in report → '全役割・全分岐・実行合格を意味しない' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|'
L206 "全データフロー" in report and "PRベース" in report → ('全データフロー' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|' and 'PRベース' in '\n### 通信を伴う操作の案内在庫（静的照合）\n\n実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 1...ents/{key
L212 screen.manual_operations(inventory(spec, root, source_contract=True)) == screen.manual_operations(rows) → {'actions.att...', ...]], ...} == {'actions.att...', ...]], ...}
期待した例外 ValueError → 通信起点・分岐・案内区分が一致しません。app.ask POST /api/answers
期待した例外 ValueError → 通信起点の案内台帳の欠落・余剰: ['app.ask GET /api/groups']
L233 (
        screen.validate_manual_operations(augmented, augmented_map)["app.ask GET /api/groups"]["status"]
        == "pending"
    ) → 'pending' == 'pending'
L241 old in old_workspace → 'state["change_preview"] = (command, await request("organization-changes/preview", "POST", command))' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nimport pages.office_ui as office_ui\nfrom actions.attachment...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L244 len(replaced) == len(rows) → 82 == 82
L245 len(register(replaced)) == len(declared) → 72 == 72
期待した例外 ValueError → 既存の手動通信起点または分岐が失われました。pages.workspace.commit_admin_change POST /api/organization-changes/preview
L265 contact in old_workspace → 'request("profile?contact=true")' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nimport pages.office_ui as office_ui\nfrom actions.attachment...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L258 without_line(inventory(spec, root)) == without_line(legacy_rows)  # 旧API在庫では同じ意味に見える → [('メタデータ・承認設定...e', ...), ...] == [('メタデータ・承認設定...e', ...), ...]
期待した例外 ValueError → 既存の通信引数・操作起点・制御文脈が変化しました。pages.workspace.load_profile_contact GET /api/profile
L258 without_line(inventory(spec, root)) == without_line(legacy_rows)  # 旧API在庫では同じ意味に見える → [('メタデータ・承認設定...e', ...), ...] == [('メタデータ・承認設定...e', ...), ...]
期待した例外 ValueError → 既存の通信引数・操作起点・制御文脈が変化しました。pages.workspace.load_profile_contact GET /api/profile
L258 without_line(inventory(spec, root)) == without_line(legacy_rows)  # 旧API在庫では同じ意味に見える → [('メタデータ・承認設定...e', ...), ...] == [('メタデータ・承認設定...e', ...), ...]
期待した例外 ValueError → 既存の通信引数・操作起点・制御文脈が変化しました。pages.workspace.load_profile_contact GET /api/profile
L274 screen.validate_manual_operations(inventory(spec, root, source_contract=True), declared) == declared → {'app.ask POS..., ...]]}, ...} == {'app.ask POS..., ...]]}, ...}
L277 button in old_workspace → 'button("確認済みの連絡先を確認", load_profile_contact, element_id="profile-contact")' in 'import asyncio\nimport base64\nfrom uuid import uuid4\n\nimport pages.office_ui as office_ui\nfrom actions.attachment...    "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True\n        )\n'
L281 screen.validate_manual_operations(inventory(spec, root, source_contract=True), declared) == declared → {'app.ask POS..., ...]]}, ...} == {'app.ask POS..., ...]]}, ...}
L258 without_line(inventory(spec, root)) == without_line(legacy_rows)  # 旧API在庫では同じ意味に見える → [('メタデータ・承認設定...e', ...), ...] == [('メタデータ・承認設定...e', ...), ...]
期待した例外 ValueError → 既存の通信引数・操作起点・制御文脈が変化しました。pages.workspace.load_profile_contact GET /api/profile
L258 without_line(inventory(spec, root)) == without_line(legacy_rows)  # 旧API在庫では同じ意味に見える → [('メタデータ・承認設定...e', ...), ...] == [('メタデータ・承認設定...e', ...), ...]
期待した例外 ValueError → 既存の通信引数・操作起点・制御文脈が変化しました。app.ask POST /api/answers
L298 original.count(old) >= 2 → 2 >= 2
L307 (
        screen.manual_operations(inventory(spec, root, source_contract=True))[
            "app.update_ticket GET /api/inquiry-threads"
        ][0][:6]
        == declared["app.update_ticket GET /api/inquiry-threads"]["calls"][0][:6]
    ) → ['操作履歴', '手動送...iries']", '—'] == ['操作履歴', '手動送...iries']", '—']
L314 len(altered) == len(rows) → 82 == 82
L315 [
        call[:6] for call in screen.manual_operations(altered)["app.update_ticket GET /api/inquiry-threads"]
    ] == [call[:6] for call in declared["app.update_ticket GET /api/inquiry-threads"]["calls"]] → [['操作履歴', '手動...ries']", '—']] == [['操作履歴', '手動...ries']", '—']]
期待した例外 ValueError → 既存の通信引数・操作起点・制御文脈が変化しました。app.update_ticket GET /api/inquiry-threads
L325 screen.manual_operations(rows)  # 旧在庫と別の検査 → {'actions.attachment_download.fetch_attachment GET /api/documents/{key}/attachments/{name}': [['文書・編集・承認', '手動取得・提出時再取...', '質問後に表示する会話の引用版を再認可して読込', 'documents_api_documents_get', '本人が閲覧できる公開版または作業版', 'rows', 'not (supported)', ...]], ...}
L326 len(inventory(spec, root)) == len(legacy_rows) → 82 == 82
期待した例外 ValueError → request の別名・非呼出し参照が未登録です。app:77
L258 without_line(inventory(spec, root)) == without_line(legacy_rows)  # 旧API在庫では同じ意味に見える → [('メタデータ・承認設定...e', ...), ...] == [('メタデータ・承認設定...e', ...), ...]
期待した例外 ValueError → 既存の通信引数・操作起点・制御文脈が変化しました。app.update_ticket POST /api/inquiry-threads/{key}
L343 inventory(spec, root) == legacy_rows → [('メタデータ・承認設定...e', ...), ...] == [('メタデータ・承認設定...e', ...), ...]
期待した例外 ValueError → request の実シグネチャが不一致です。
期待した例外 ValueError → request の可変引数は未登録です。
期待した例外 ValueError → request の引数が未登録または重複しています。
期待した例外 ValueError → request の引数が未登録または重複しています。
期待した例外 ValueError → request のパスがありません。
期待した例外 ValueError → session モジュール経由の動的requestは未登録です。
期待した例外 ValueError → request の別名・不明なimportは未登録です。
期待した例外 ValueError → request の引数による再束縛は未登録です。
期待した例外 ValueError → request の再定義は未登録です。
期待した例外 ValueError → request の再定義は未登録です。
期待した例外 ValueError → request の別名・非呼出し参照が未登録です。app:916
期待した例外 ValueError → request の再束縛は未登録です。
期待した例外 ValueError → request の別名・不明なimportは未登録です。
期待した例外 ValueError → request の別名・不明なimportは未登録です。
期待した例外 ValueError → request の別名・不明なimportは未登録です。
期待した例外 ValueError → request のimportが重複しています。
期待した例外 ValueError → request の別名・不明なimportは未登録です。
期待した例外 ValueError → session モジュール経由の動的requestは未登録です。
期待した例外 ValueError → request の再束縛は未登録です。
期待した例外 ValueError → request の再束縛は未登録です。
期待した例外 ValueError → request の再束縛は未登録です。
期待した例外 ValueError → request の再束縛は未登録です。
L384 original.count(old) >= 2 → 2 >= 2
期待した例外 ValueError → 既存の手動通信起点または分岐が失われました。app.update_ticket GET /api/inquiry-threads
期待した例外 ValueError → 通信起点の案内台帳の欠落・余剰: ['app.ask POST /api/answers', 'unused.fake GET /api/groups']
期待した例外 ValueError → 通信起点・分岐・案内区分が一致しません。app.open_messages GET /api/messages
期待した例外 ValueError → 通信起点・分岐・案内区分が一致しません。app.open_messages GET /api/messages
期待した例外 ValueError → 通信起点・分岐・案内区分が一致しません。app.open_messages GET /api/messages
期待した例外 ValueError → 通信起点・分岐・案内区分が一致しません。app.open_messages GET /api/messages
期待した例外 ValueError → 通信起点・分岐・案内区分が一致しません。app.ask POST /api/answers
期待した例外 ValueError → 案内の登録が重複しています。same
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
期待した例外 ValueError → 操作・役割・案内・実追試の関連が一致しません。pages.workspace.load_profile_contact GET /api/profile
L472 screen.js_anchor('read( "value" );', "read('value')") → True
L473 not screen.js_anchor('/* read("value") */', 'read("value")') → not False
L474 not screen.js_anchor("const text = 'read(\"value\")';", 'read("value")') → not False
L475 not screen.js_assertion_marker('const marker = "[proof]";', "[proof]") → not False
L476 not screen.js_guide_capture('// guideCapture(page,"id", button);', "id") → not False
L477 screen.js_guide_capture('await guideCapture(page,"id", button);', "id") → True
期待した例外 ValueError → 案内の実API操作が不一致です。app.audit_search GET /api/audit-records
期待した例外 ValueError → 案内の実API操作が不一致です。app.read_notice PUT /api/messages/{key}/read
期待した例外 ValueError → 案内の実API操作が不一致です。components.ui.public_document GET /api/documents/{key}
期待した例外 ValueError → 案内の実API操作が不一致です。actions.attachment_download.fetch_attachment GET /api/documents/{key}/attachments/{name}
期待した例外 ValueError → 共通案内の元操作が一致しません。app.audit_search GET /api/audit-records
期待した例外 ValueError → 共通案内の元操作が一致しません。app.audit_search GET /api/audit-records
期待した例外 ValueError → 共通案内の元操作が一致しません。app.audit_search GET /api/audit-records
期待した例外 ValueError → 個別案内または補助通信の既存起点が失われました。
期待した例外 ValueError → 共通案内の通信区間が一致しません。app.update_ticket GET /api/inquiry-threads
期待した例外 ValueError → 共通案内の通信区間が一致しません。app.update_ticket GET /api/inquiry-threads
```
