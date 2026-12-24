# 画面とAPIの実通信

物理表 `entries`　主キー `kind, id`。SQLは同じ要求内で実行した操作で、拒否時に巻き戻した更新も含む。

|画面|操作|権限|応答|SQLと種別|
|---|---|---|---|---|
|[メタデータ・承認設定](screenshots/metadata.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[メタデータ・承認設定](screenshots/metadata.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[メタデータ・承認設定](screenshots/metadata.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[メタデータ・承認設定](screenshots/metadata.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[メタデータ・承認設定](screenshots/metadata.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[メタデータ・承認設定](screenshots/metadata.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[メタデータ・承認設定](screenshots/metadata.png)|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|[メタデータ・承認設定](screenshots/metadata.png)|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|INSERT field、SELECT field、SELECT governance|
|[メタデータ・承認設定](screenshots/metadata.png)|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|SELECT field、SELECT governance、UPDATE field|
|レビュー|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|レビュー|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|レビュー|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|レビュー|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|200|SELECT doc、SELECT governance、SELECT group、SELECT review、SELECT rule|
|レビュー|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|レビュー|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT rule|
|レビュー|[`POST /api/rules`](apis/new_rule_api_rules_post.md)|プロジェクト所属者|201|INSERT rule、SELECT governance、SELECT group、UPDATE group|
|レビュー|[`POST /api/rules/{key}/approve`](apis/approve_rule_api_rules__key__approve_post.md)|規程作成者以外のプロジェクトリーダー|200|SELECT governance、SELECT group、SELECT rule、UPDATE group、UPDATE rule|
|レビュー|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|201|INSERT review、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule、UPDATE doc、UPDATE group、UPDATE policy|
|レビュー|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[公開通知](screenshots/notices.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[公開通知](screenshots/notices.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[公開通知](screenshots/notices.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[公開通知](screenshots/notices.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[公開通知](screenshots/notices.png)|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|[公開通知](screenshots/notices.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[公開通知](screenshots/notices.png)|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|403|SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT doc、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|403|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/metrics`](apis/metrics_api_documents__key__metrics_get.md)|所属内の監査担当・管理者または文書の所有者|200|SELECT audit、SELECT doc、SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/versions`](apis/public_history_api_documents__key__versions_get.md)|編集担当、確定した公開版のみ|200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/versions`](apis/public_history_api_documents__key__versions_get.md)|編集担当、確定した公開版のみ|403|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/inquiry-threads`](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|200|SELECT governance、SELECT inquiry|
|初期表示・再読込・未分類|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|初期表示・再読込・未分類|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/profile`](apis/my_profile_api_profile_get.md)|本人の氏名と表示名|200|SELECT governance、SELECT profile|
|初期表示・再読込・未分類|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|初期表示・再読込・未分類|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT access、SELECT doc、SELECT favorite、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile|
|初期表示・再読込・未分類|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|409|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT decision、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|403|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/withdrawal`](apis/withdraw_access_api_access_requests__key__withdrawal_post.md)|現在も閲覧対象である申請者本人、承認待ちの世代のみ|409|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT governance、SELECT inquiry|
|初期表示・再読込・未分類|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT decision、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|INSERT bulletin、SELECT bulletin、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access-history、INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|409|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|422|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/publication`](apis/publication_control_api_documents__key__publication_post.md)|文書の管理担当|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT decision、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT decision、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|403|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|409|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance|
|初期表示・再読込・未分類|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance、SELECT group、UPDATE group|
|初期表示・再読込・未分類|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|403|SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|422|SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、INSERT inquiry-notice、SELECT governance、SELECT inquiry、UPDATE inquiry|
|初期表示・再読込・未分類|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、SELECT governance、SELECT inquiry、UPDATE inquiry|
|初期表示・再読込・未分類|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|403|SELECT governance、SELECT inquiry|
|初期表示・再読込・未分類|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|404|SELECT governance、SELECT inquiry|
|初期表示・再読込・未分類|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|409|SELECT governance、SELECT inquiry|
|初期表示・再読込・未分類|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT group、SELECT policy、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE personal-draft、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|200|SELECT field、SELECT governance、SELECT group、UPDATE group|
|初期表示・再読込・未分類|[`PUT /api/messages/{key}/read`](apis/read_message_api_messages__key__read_put.md)|本人に現在表示できる通知だけ|200|INSERT read-receipt、SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込・未分類|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|INSERT field、SELECT field、SELECT governance|
|初期表示・再読込・未分類|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|200|INSERT profile、SELECT governance、SELECT profile|
|初期表示・再読込・未分類|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|DELETE favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|INSERT favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance|
|合成準備（画面なし）|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|操作ガイド|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|操作ガイド|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|操作ガイド|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|操作ガイド|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|操作ガイド|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|操作ガイド|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|操作ガイド|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|操作ガイド|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|操作ガイド|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|操作ガイド|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT rev|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/activity/{trace}`](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|200|SELECT audit、SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/inquiry-threads`](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|200|SELECT governance、SELECT inquiry|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT audit、SELECT governance、SELECT inquiry|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、INSERT inquiry-notice、SELECT governance、SELECT inquiry、UPDATE inquiry|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、SELECT governance、SELECT inquiry、UPDATE inquiry|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[文書](screenshots/search.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[文書](screenshots/search.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group|
|[文書](screenshots/search.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|[文書](screenshots/search.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[文書](screenshots/search.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[文書](screenshots/search.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[文書](screenshots/search.png)|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT access、SELECT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT hidden-view、SELECT rev|
|[文書](screenshots/search.png)|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT access、SELECT doc、SELECT favorite、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/search.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|[文書](screenshots/search.png)|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[文書](screenshots/search.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[文書](screenshots/search.png)|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance|
|[文書](screenshots/search.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[文書](screenshots/search.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[文書](screenshots/search.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT doc、SELECT governance|
|[文書](screenshots/search.png)|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|[文書](screenshots/search.png)|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|DELETE favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[文書](screenshots/search.png)|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|INSERT favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[文書](screenshots/search.png)|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|INSERT hidden-view、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT hidden-view、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|画面での成功未観測|[`GET /api/inquiries`](apis/operator_inbox_api_inquiries_get.md)|運営管理者、本文を含まない受付一覧|未観測|HTTP受入を参照|
|画面での成功未観測|[`POST /api/invitations`](apis/invite_member_api_invitations_post.md)|管理者|未観測|HTTP受入を参照|
|[組織](screenshots/group.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[組織](screenshots/group.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[組織](screenshots/group.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[組織](screenshots/group.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[組織](screenshots/group.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[組織](screenshots/group.png)|[`GET /api/groups/{key}/members`](apis/group_members_api_groups__key__members_get.md)|管理者、所属者または所属先の管理担当|200|SELECT governance、SELECT group、SELECT profile|
|[組織](screenshots/group.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[組織](screenshots/group.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[組織](screenshots/group.png)|[`GET /api/profile`](apis/my_profile_api_profile_get.md)|本人の氏名と表示名|200|SELECT governance、SELECT profile|
|[組織](screenshots/group.png)|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance|
|[組織](screenshots/group.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT governance、INSERT org-audit、SELECT governance、SELECT org-audit、SELECT profile、UPDATE governance|
|[組織](screenshots/group.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT doc、SELECT governance、SELECT group、SELECT org-audit、SELECT policy、SELECT rule、UPDATE governance、UPDATE group|
|[組織](screenshots/group.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT governance、SELECT org-audit、SELECT profile、UPDATE governance|
|[組織](screenshots/group.png)|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT inquiry、SELECT profile|
|[組織](screenshots/group.png)|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule|
|[組織](screenshots/group.png)|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT governance、SELECT profile|
|[組織](screenshots/group.png)|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|200|INSERT profile、SELECT governance、SELECT profile|
|[組織](screenshots/group.png)|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|200|SELECT governance、SELECT profile、UPDATE profile|
|[組織](screenshots/group.png)|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|409|SELECT governance、SELECT profile|
|[編集・承認](screenshots/title.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/title.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/title.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/title.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/title.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/title.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/title.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/title.png)|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|
|[編集・承認](screenshots/title.png)|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file|
|[編集・承認](screenshots/title.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/title.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[編集・承認](screenshots/title.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|[編集・承認](screenshots/title.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT rule|
|[編集・承認](screenshots/title.png)|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、INSERT policy、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group|
|[編集・承認](screenshots/title.png)|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/title.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/title.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/title.png)|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|[編集・承認](screenshots/title.png)|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT doc、SELECT governance、SELECT group|
|[編集・承認](screenshots/title.png)|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|[編集・承認](screenshots/title.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/title.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[質問](screenshots/question.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/question.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[質問](screenshots/question.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[質問](screenshots/question.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/question.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/question.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[質問](screenshots/question.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[質問](screenshots/question.png)|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT governance、SELECT inquiry|
|[質問](screenshots/question.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[質問](screenshots/question.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[質問](screenshots/question.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|閲覧状況|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|閲覧状況|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|閲覧状況|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|閲覧状況|[`GET /api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|閲覧状況|[`GET /api/documents/{key}/metrics`](apis/metrics_api_documents__key__metrics_get.md)|所属内の監査担当・管理者または文書の所有者|200|SELECT audit、SELECT doc、SELECT field、SELECT governance、SELECT group|
|閲覧状況|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|閲覧状況|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|閲覧状況|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|閲覧状況|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile|
|閲覧状況|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|
|閲覧状況|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT profile、SELECT rev|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT read-receipt、SELECT rev|
|[閲覧申請](screenshots/access-pending.png)|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT rev|
|[閲覧申請](screenshots/access-pending.png)|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|[閲覧申請](screenshots/access-pending.png)|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|[閲覧申請](screenshots/access-pending.png)|[`POST /api/access-requests/{key}/withdrawal`](apis/withdraw_access_api_access_requests__key__withdrawal_post.md)|現在も閲覧対象である申請者本人、承認待ちの世代のみ|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|[閲覧申請](screenshots/access-pending.png)|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access-history、INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|

## APIから画面を探す

- `GET /api/access-requests`　初期表示・再読込・未分類、操作ガイド、操作履歴、文書、編集・承認、質問、閲覧申請
- `GET /api/activity`　初期表示・再読込・未分類、操作ガイド、操作履歴、閲覧申請
- `GET /api/activity/{trace}`　操作履歴
- `GET /api/approval-policy`　メタデータ・承認設定、初期表示・再読込・未分類、操作ガイド、文書、組織、閲覧状況
- `GET /api/documents`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/documents/{key}`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `GET /api/documents/{key}/attachments/{name}`　初期表示・再読込・未分類、文書、編集・承認
- `GET /api/documents/{key}/audit`　初期表示・再読込・未分類、閲覧状況
- `GET /api/documents/{key}/metrics`　初期表示・再読込・未分類、閲覧状況
- `GET /api/documents/{key}/personal-draft`　初期表示・再読込・未分類、編集・承認
- `GET /api/documents/{key}/versions`　初期表示・再読込・未分類
- `GET /api/groups`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/groups/{key}/members`　組織
- `GET /api/inquiries`　画面での成功未観測
- `GET /api/inquiry-threads`　初期表示・再読込・未分類、操作履歴
- `GET /api/me`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/messages`　公開通知、初期表示・再読込・未分類、操作ガイド、閲覧申請
- `GET /api/metadata`　メタデータ・承認設定、公開通知、初期表示・再読込・未分類、操作ガイド、操作履歴、文書、組織、質問、閲覧状況
- `GET /api/notices`　公開通知、初期表示・再読込・未分類、操作ガイド、閲覧申請
- `GET /api/profile`　初期表示・再読込・未分類、組織
- `GET /api/reviews/{key}`　レビュー
- `GET /api/rules`　レビュー、初期表示・再読込・未分類、編集・承認
- `GET /api/shelf`　初期表示・再読込・未分類、文書
- `GET /api/usage`　初期表示・再読込・未分類、閲覧状況
- `POST /api/access-requests/{key}/revocation`　初期表示・再読込・未分類、閲覧申請
- `POST /api/access-requests/{key}/votes`　初期表示・再読込・未分類、閲覧申請
- `POST /api/access-requests/{key}/withdrawal`　初期表示・再読込・未分類、閲覧申請
- `POST /api/activity/{trace}/inquiries`　初期表示・再読込・未分類、操作履歴、質問
- `POST /api/answers`　初期表示・再読込・未分類、文書、質問
- `POST /api/audit-export`　初期表示・再読込・未分類
- `POST /api/bulletins`　初期表示・再読込・未分類
- `POST /api/documents`　初期表示・再読込・未分類、文書、編集・承認
- `POST /api/documents/{key}/access-requests`　初期表示・再読込・未分類、文書、閲覧申請
- `POST /api/documents/{key}/approval-preview`　初期表示・再読込・未分類
- `POST /api/documents/{key}/publication`　初期表示・再読込・未分類
- `POST /api/documents/{key}/revisions`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `POST /api/documents/{key}/votes`　初期表示・再読込・未分類、編集・承認
- `POST /api/documents/{key}/withdrawal`　初期表示・再読込・未分類、編集・承認
- `POST /api/groups`　初期表示・再読込・未分類、合成準備（画面なし）、文書、組織
- `POST /api/inquiry-threads/{key}`　初期表示・再読込・未分類、操作履歴
- `POST /api/invitations`　画面での成功未観測
- `POST /api/organization-changes`　組織
- `POST /api/organization-changes/preview`　組織
- `POST /api/rules`　レビュー
- `POST /api/rules/{key}/approve`　レビュー
- `POST /api/rules/{key}/reviews`　レビュー
- `POST /api/search`　レビュー、初期表示・再読込・未分類、操作履歴、文書
- `PUT /api/approval-policy`　メタデータ・承認設定、初期表示・再読込・未分類、文書
- `PUT /api/documents/{key}/personal-draft`　初期表示・再読込・未分類、編集・承認
- `PUT /api/documents/{key}/settings`　初期表示・再読込・未分類、合成準備（画面なし）
- `PUT /api/groups/{key}`　初期表示・再読込・未分類
- `PUT /api/messages/{key}/read`　初期表示・再読込・未分類
- `PUT /api/metadata/{key}`　メタデータ・承認設定、初期表示・再読込・未分類
- `PUT /api/profile`　初期表示・再読込・未分類、組織
- `PUT /api/shelf/{key}`　初期表示・再読込・未分類、文書

## 権限条件から画面を探す

- プロジェクトリーダー、承認済みの規程　レビュー
- プロジェクト所属者　レビュー、初期表示・再読込・未分類、文書、編集・承認
- プロジェクト所属者、根拠の閲覧権限　レビュー
- 公開対象に含まれる閲覧申請者　初期表示・再読込・未分類、文書、閲覧申請
- 公開対象内の承認管理者　初期表示・再読込・未分類、閲覧申請
- 利用中の本人、読込時と同じ世代のみ　初期表示・再読込・未分類、組織
- 当該組織に現在所属する管理者・監査担当のみ　初期表示・再読込・未分類
- 所属内の監査担当・管理者　初期表示・再読込・未分類、閲覧状況
- 所属内の監査担当・管理者または文書の所有者　初期表示・再読込・未分類、閲覧状況
- 文書の管理担当　初期表示・再読込・未分類、合成準備（画面なし）
- 文書の管理担当本人、他の申請者は管理者だけが試行可能　初期表示・再読込・未分類
- 文書の編集担当　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- 本人、現在の公開版を閲覧可能な場合のみ　初期表示・再読込・未分類、文書
- 本人が閲覧できる公開版　公開通知、初期表示・再読込・未分類、操作ガイド、閲覧申請
- 本人が閲覧できる公開版の節　レビュー、初期表示・再読込・未分類、操作履歴、文書
- 本人が閲覧できる公開版の節からの引用　初期表示・再読込・未分類、文書、質問
- 本人が閲覧できる公開版または作業版　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 本人が閲覧できる公開版または作業版、節を含む　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- 本人に現在表示できる通知だけ　初期表示・再読込・未分類
- 本人に表示可能な所属先　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 本人の完了確認と、運営管理者の引受・引継・担当中の回答　初期表示・再読込・未分類、操作履歴
- 本人の履歴・お気に入りのうち現在も閲覧可能な文書　初期表示・再読込・未分類、文書
- 本人の氏名と表示名　初期表示・再読込・未分類、組織
- 本人または所属内の監査担当・管理者　初期表示・再読込・未分類、操作ガイド、操作履歴、閲覧申請
- 本人・運営担当者。回答と経緯は本人または現在の担当者のみ　初期表示・再読込・未分類、操作履歴
- 添付を含む版の閲覧権限　初期表示・再読込・未分類、文書、編集・承認
- 現在の所属と要対応状況に応じた本人の通知　公開通知、初期表示・再読込・未分類、操作ガイド、閲覧申請
- 現在も参照できる本人または組織の履歴　操作履歴
- 現在も参照できる要求IDの問い合わせ　初期表示・再読込・未分類、操作履歴、質問
- 現在も編集権を持つ提出者本人、承認待ちの版のみ　初期表示・再読込・未分類、編集・承認
- 現在も閲覧対象である申請者本人、承認待ちの世代のみ　初期表示・再読込・未分類、閲覧申請
- 現在段の担当者、自己承認不可　初期表示・再読込・未分類、編集・承認、閲覧申請
- 現在編集できる本人、同一世代のみ　初期表示・再読込・未分類、編集・承認
- 現在編集できる本人のみ　初期表示・再読込・未分類、編集・承認
- 申請者または対象の承認担当　初期表示・再読込・未分類、操作ガイド、操作履歴、文書、編集・承認、質問、閲覧申請
- 管理者　メタデータ・承認設定、初期表示・再読込・未分類、操作ガイド、文書、画面での成功未観測、組織、閲覧状況
- 管理者、影響確認の受領票が必要　組織
- 管理者、所属者または所属先の管理担当　組織
- 管理者、送信時に宛先の再照合が必要　初期表示・再読込・未分類
- 管理者または所属先のリーダー　初期表示・再読込・未分類
- 編集担当、確定した公開版のみ　初期表示・再読込・未分類
- 規程のプロジェクト所属者　レビュー、初期表示・再読込・未分類、編集・承認
- 規程作成者以外のプロジェクトリーダー　レビュー
- 設定種別・親所属の作成条件を満たす利用者　初期表示・再読込・未分類、合成準備（画面なし）、文書、組織
- 認証した本人　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 認証済み利用者　メタデータ・承認設定、公開通知、初期表示・再読込・未分類、操作ガイド、操作履歴、文書、組織、質問、閲覧状況
- 運営管理者、本文を含まない受付一覧　画面での成功未観測
- 閲覧できる公開文書の所有者または所属の監査担当　初期表示・再読込・未分類、閲覧状況

## 役割ごとの入口

- 一般　文書、質問、操作ガイド、閲覧申請、公開通知、操作履歴、組織
- 執筆者　文書、質問、操作ガイド、編集・承認、レビュー、閲覧申請、公開通知、操作履歴、組織
- 監査　文書、質問、操作ガイド、閲覧申請、公開通知、操作履歴、組織、閲覧状況
- 管理者　文書、質問、操作ガイド、閲覧申請、公開通知、操作履歴、組織、メタデータ・承認設定

## 執筆操作の受入条件 QA-046

合成ブラウザーの操作区間ごとに通信の件数を照合し、SQLiteの確定状態と本文オブジェクトも検査する。
プレビューと公開確認の取消はそれ以前の文書作成を取り消す操作ではない。

| 操作 | 実装 | 送信／読込・HTTP応答 | 権限 | 更新先・結果 |
| --- | --- | --- | --- | --- |
|執筆を始める|create_doc|自動読込 [GET /api/documents](apis/documents_api_documents_get.md) 200 × 1、自動読込 [GET /api/documents?workspace=true](apis/documents_api_documents_get.md) 200 × 1、自動読込 [GET /api/documents/{key}/personal-draft](apis/draft_read_api_documents__key__personal_draft_get.md) 200 × 1、自動読込 [GET /api/groups](apis/groups_api_groups_get.md) 200 × 1、自動読込 [GET /api/me](apis/me_api_me_get.md) 200 × 1、手動送信 [POST /api/documents](apis/doc_new_api_documents_post.md) 201 × 1|本人が閲覧できる公開版または作業版、現在編集できる本人のみ、本人に表示可能な所属先、認証した本人、プロジェクト所属者|初期文書・設定|
|編集画面を開く|open_doc / visit|自動読込 [GET /api/documents](apis/documents_api_documents_get.md) 200 × 1、自動読込 [GET /api/documents?workspace=true](apis/documents_api_documents_get.md) 200 × 1、自動読込 [GET /api/documents/{key}?workspace=true](apis/doc_read_api_documents__key__get.md) 200 × 1、自動読込 [GET /api/documents/{key}/personal-draft](apis/draft_read_api_documents__key__personal_draft_get.md) 200 × 1、自動読込 [GET /api/groups](apis/groups_api_groups_get.md) 200 × 1、自動読込 [GET /api/me](apis/me_api_me_get.md) 200 × 2|本人が閲覧できる公開版または作業版、本人が閲覧できる公開版または作業版、節を含む、現在編集できる本人のみ、本人に表示可能な所属先、認証した本人|作業版と個人下書きの読込|
|プレビュー|preview|通信なし|画面内|ブラウザー内表示のみ|
|公開確認の取消|open_submission / close_submission|通信なし|画面内|未送信|
|下書きを保存|keep_personal|手動送信 [PUT /api/documents/{key}/personal-draft](apis/draft_store_api_documents__key__personal_draft_put.md) 200 × 1|現在編集できる本人、同一世代のみ|個人下書き・ファイルと競合防止用レコード|
|公開申請を確定|save|自動読込 [GET /api/documents](apis/documents_api_documents_get.md) 200 × 1、自動読込 [GET /api/documents?workspace=true](apis/documents_api_documents_get.md) 200 × 1、自動読込 [GET /api/groups](apis/groups_api_groups_get.md) 200 × 1、自動読込 [GET /api/me](apis/me_api_me_get.md) 200 × 1、手動送信 [POST /api/documents/{key}/revisions](apis/revision_api_documents__key__revisions_post.md) 201 × 1|本人が閲覧できる公開版または作業版、本人に表示可能な所属先、認証した本人、文書の編集担当|文書・承認待ちの版・改訂本文オブジェクト|

| 操作 | 文書更新番号 | 個人世代 | 保存済みの版数 | 公開版 | 申請版 |
| --- | ---: | ---: | ---: | --- | --- |
|執筆を始める|1|0|0|なし|なし|
|編集画面を開く|3|0|1|あり|なし|
|プレビュー|3|0|1|あり|なし|
|公開確認の取消|3|0|1|あり|なし|
|下書きを保存|3|1|1|あり|なし|
|公開申請を確定|4|1|2|あり|あり|

SQLiteのレコード種別は単一の entries 表上の論理区分。S3利用時の本文保存先は revisions/{revision} で、この試験は同じ Objects.save のローカル保存分岐を検査する。実AWSへの書込実績ではない。

未照合：他の画面の操作区間、通信失敗時の分岐はこの区間検査に含まない。上の実通信表を参照。

## コード上の出典（静的な在庫）

画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。
下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全分岐の実行確認ではない。動的な式を固定値と扱わない。
長い式は先頭200文字を表示し、完全な式は記載したファイル・行を参照する。

| 画面 | URLの登録名 | 表示条件 |
| --- | --- | --- |
|文書|documents|共通入口|
|質問|questions|共通入口|
|操作ガイド|guide|共通入口|
|編集・承認|workspace|bool(projects or work)|
|レビュー|reviews|bool(projects)|
|閲覧申請|requests|共通入口|
|公開通知|notices|共通入口|
|操作履歴|activity-history|共通入口|
|組織|organization|共通入口|
|閲覧状況|activity|me['auditor'] or any((row.get('can_view_metrics') for row in documents))|
|メタデータ・承認設定|settings|me['admin']|

### 部品・入力・イベント

| ソース | 関数 | 部品 | 入力・表示 | 引数・イベント | 分岐 |
| --- | --- | --- | --- | --- | --- |
|app.py:70|guides|t.a|—|—|—|
|app.py:79|guides|link|page + 'を開く'|arguments=address(page)|—|
|app.py:202|task_board|link|f'{label}（{count}）'|arguments=address('操作履歴', board=label, pending=pending)|—|
|app.py:222|task_board|link|row['title']|arguments=address('閲覧申請' if kind == '閲覧承認' else '編集・承認', row['id'])|kind != '問い合わせ'|
|app.py:234|task_board|field|'reply-' + row['id']|arguments='回答'|action == '回答'|
|app.py:249|task_board|button|label|arguments=update_ticket, row|—|
|app.py:261|task_board|link|str(n)|arguments=address('操作履歴', board=selection, p=n, pending=pending)|last > 1 and 1 <= n <= last|
|app.py:265|activity_page|button|'自分のタスクを開く'|arguments=show_inquiries|—|
|app.py:267|activity_page|link|'自分の履歴'|arguments=address('操作履歴')、id='activity-history-link'|—|
|app.py:269|activity_page|link|'所属組織の監査'|arguments=address('操作履歴', scope='organization')|state['me']['auditor'] or state['me']['admin']|
|app.py:274|activity_page|button|'この要求IDで運営に問い合わせる'|arguments=contact_operations, rows[0]['trace']|rows|
|app.py:280|activity_page|button|'操作の詳細'|arguments=show_event, event['trace']|event['trace'] and rows is None|
|app.py:284|activity_page|button|'問い合わせ受付一覧'|arguments=show_inquiries|state['me']['admin']|
|app.py:361|dashboard|t.button|f'直近{days}日'|on_click=lambda _, d=days: period_preset(d)、type='button'|—|
|app.py:367|dashboard|t.input|'period-' + key|id='period-' + key、type='date'、value=state.get('period', {}).get(key, '')|—|
|app.py:368|dashboard|button|'文書横断で集計'|arguments=summarize|—|
|app.py:374|dashboard|field|'audit-' + key|arguments=label, (state.get('audit_filters') or {}).get(key, '')|state['me']['auditor'] or state['me']['admin']|
|app.py:375|dashboard|button|'監査記録を出力'|arguments=summarize, True|state['me']['auditor'] or state['me']['admin']|
|app.py:446|dashboard|button|'集計'|arguments=stats, row|—|
|app.py:448|dashboard|button|'閲覧明細'|arguments=stats, row|state['me']['auditor']|
|app.py:473|list_page|link|label|arguments=address('文書', tag=state['metadata_filter'], q=state['query'], p=target, shelf=state.get('shelf'), space=state.get('space'))|last > 1 and 1 <= target <= last|
|app.py:516|notifications|button|'未読と要対応を確認'|arguments=open_messages|—|
|app.py:525|notifications|link|'対応する'|arguments=address('操作履歴', board='すべて')|(feed := state.get('feed')) and row['action']|
|app.py:527|notifications|link|'公開版へ'|arguments=address('文書', row['target'])|(feed := state.get('feed')) and not (row['action']) and row['kind'] == '公開'|
|app.py:529|notifications|button|'既読にする'|arguments=read_notice, row['id']|(feed := state.get('feed')) and not row['read']|
|app.py:539|notifications|button|'この対象へ送信'|arguments=publish_message, body|(proposal := state.get('bulletin'))|
|app.py:540|notifications|button|'送信せず戻る'|arguments=visit, address('公開通知')|(proposal := state.get('bulletin'))|
|app.py:544|notifications|choices|'audience-id'|arguments='対象', [(g['id'], g['kind'] + ' ・ ' + g['name']) for g in state['groups'] if g['kind'] in ('部署', 'プロジェクト')]|not ((proposal := state.get('bulletin')))|
|app.py:553|notifications|field|'bulletin-title'|arguments='周知内容'|not ((proposal := state.get('bulletin')))|
|app.py:554|notifications|button|'対象と内容を確認'|arguments=preview_message|not ((proposal := state.get('bulletin')))|
|app.py:560|documents|link|'一覧に戻る'|arguments=state.get('list_url') or address(page)|(view := state['view'])|
|app.py:561|documents|button|'お気に入りに追加'|arguments=shelf_change, view['document']|(view := state['view'])|
|app.py:562|documents|button|'文書名とリンクをコピー'|arguments=copy_link, view['title']|(view := state['view'])|
|app.py:571|documents|link|label|arguments=address('文書', shelf=select, space=state.get('space'))|page == '文書'|
|app.py:575|documents|field|'search'|arguments='文書名・本文を検索', state['query']|page == '文書'|
|app.py:577|documents|choices|'metadata-filter'|arguments='メタデータ', tags|page == '文書' and tags|
|app.py:578|documents|button|'検索'|arguments=filter_documents|page == '文書'|
|app.py:585|documents|link|'検索条件を解除'|arguments=address('文書', shelf=state.get('shelf'), space=state.get('space'))|page == '文書' and not rows and has_filters or state.get('space') and has_filters|
|app.py:588|documents|link|'操作ガイドを読む'|arguments=address('操作ガイド', role='閲覧する人')|page == '文書' and not rows and not (has_filters or state.get('space'))|
|app.py:592|documents|link|'文書を開く'|arguments=address('文書', hit['document'], source='検索')|page == '文書' and state['result'] is not None|
|app.py:598|documents|link|'最新の一覧を開く'|arguments=address('公開通知')|not (page == '文書') and state['cursor']|
|app.py:600|documents|link|'次の通知へ'|arguments=address('公開通知', after=rows[-1]['id'])|not (page == '文書') and len(state['docs']) > 10|
|app.py:603|documents|link|'文書一覧を開く'|arguments=address('文書')|not (page == '文書') and not rows|
|app.py:608|documents|button|'閲覧を申請'|arguments=apply_access, row['id']|row.get('requires_request')|
|app.py:610|documents|link|row['title']|arguments=address('文書', row['id'])|not (row.get('requires_request'))|
|app.py:613|documents|button|action|arguments=shelf_change, row['id']|not (row.get('requires_request')) and page == '文書' and state.get('shelf')|
|app.py:638|populate|button|'社内アカウントでログイン'|arguments=authenticate|not signed and state['config']|
|app.py:651|populate|link|'タスク一覧へ戻る'|arguments=state['board_return']|state.get('board_return')|
|app.py:655|populate|link|'文書一覧を開く'|arguments=address('文書')|state.get('denied')|
|app.py:676|populate|field|'question'|arguments='公開文書への質問', state['query']、required=True|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:684|populate|button|'質問例を入力'|arguments=example_question|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:685|populate|button|'根拠を調べる'|arguments=ask|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:691|populate|link|'引用した版と節を開く'|arguments=address('文書', hit['document'], revision=hit['revision'], section=hit['section'])|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result'])|
|app.py:698|populate|button|'この回答について運営に問い合わせる'|arguments=contact_operations, result['request_id']|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result'])|
|approval_ui.py:169|editor|t.textarea|'\n'.join(entries)|disabled=True、id=key|not enabled|
|approval_ui.py:274|editor|t.select|key + '-mode'|id=key + '-mode'、on_input=switch|—|
|approval_ui.py:282|editor|t.button|'担当・条件に指定できるID'|on_click=reveal_ids、type='button'|—|
|approval_ui.py:295|editor|t.input|—|disabled=True|—|
|approval_ui.py:296|editor|t.button|'この段階を削除'|disabled=True、type='button'|—|
|approval_ui.py:303|editor|t.input|k|id=k、value=stage[name] if name in ('id', 'assignee') else ' '.join(stage[name])|—|
|approval_ui.py:308|editor|t.button|'この段階を削除'|type='button'|—|
|approval_ui.py:309|editor|t.button|'承認段階を追加'|id=key + '-add-stage'、on_click=add、type='button'|—|
|approval_ui.py:320|editor|t.button|stage['id'] + '\u3000' + roles.get(stage['assignee'], stage['assignee']) + ('\n先行：' + '、'.join(stage['after']) if stage['after'] else '\n開始') + ('\n条件：' + '、'.join((groups.get(g, g) for g in stage['wh…|type='button'|—|
|approval_ui.py:357|stage_selection|t.select|key|id=key、required=True|any(('id' in stage for stage in item['stages']))|
|governance_ui.py:117|access_card|link|'この閲覧承認を開く'|arguments=address('閲覧申請', row['id'])|access_detail_available(row['status'])|
|governance_ui.py:118|access_card|button|'閲覧承認の件名とリンクをコピー'|arguments=copy_link, row['title']|access_detail_available(row['status'])|
|governance_ui.py:125|access_card|button|'取消を確定'|arguments=revoke, row|row.get('can_revoke')|
|governance_ui.py:133|access_card|button|'閲覧申請を取り下げる'|arguments=withdraw_access, row|row['status'] == '承認待ち' and row['author'] == state['me']['subject'] and (not row.get('actions_stale'))|
|governance_ui.py:137|access_card|field|reason_key|arguments='差戻し理由'|row['can_vote']|
|governance_ui.py:146|access_card|button|'閲覧を承認'|arguments=vote_access, row|row['can_vote']|
|governance_ui.py:147|access_card|button|'閲覧を差し戻す'|arguments=vote_access, row|row['can_vote']|
|governance_ui.py:152|access_card|button|'再申請'|arguments=apply_access, row['document']|not (row['can_vote']) and row['status'] in ('再申請が必要', '差戻し', '取消済み', '取下げ') and row['author'] == state['me']['subject']|
|governance_ui.py:189|configuration|field|'field-key'|arguments='項目キー（英小文字で始め、英小文字・数字・ハイフンを使用）'|item is not None and 'id' not in item|
|governance_ui.py:194|configuration|field|'field-label'|arguments='項目名', item.get('label', '')、required=True|item is not None|
|governance_ui.py:196|configuration|choices|'field-scope'|arguments='値を表示する相手', [(s, s) for s in scopes]|item is not None|
|governance_ui.py:202|configuration|button|'項目を保存'|arguments=save_field, item|item is not None|
|governance_ui.py:204|configuration|button|'メタデータ項目を追加'|arguments=choose_field, {}|—|
|governance_ui.py:208|configuration|button|item['label'] + 'を設定'|arguments=choose_field, item|—|
|governance_ui.py:211|configuration|route_input|'publish-order'|arguments='公開承認順', state['policy']['steps']|—|
|governance_ui.py:212|configuration|route_input|'read-order'|arguments='閲覧承認順', state['policy']['access_steps']|—|
|governance_ui.py:214|configuration|button|'全体の経路を保存'|arguments=save_policy|—|
|intake_ui.py:207|import_form|t.input|'import-files'|id='import-files'、on_change=choose、type='file'|—|
|intake_ui.py:210|import_form|button|'取り込んで編集'|arguments=apply|—|
|intake_ui.py:230|draw_imported_files|t.input|f'import-file-{index}'|checked=True、id=f'import-file-{index}'、type='checkbox'|—|
|reader.py:179|drawer_controls|t.button|label|id='reader-open-' + kind、on_click=lambda _, name=kind: open_drawer(state, doc, name)、type='button'|—|
|reader.py:200|reader|t.button|section['heading']|on_click=lambda _, n=index: choose_heading(state, n)、type='button'|—|
|reader.py:216|reader|t.button|'プレビュー'|id='view-preview'、on_click=lambda _: switch_mode(False)、type='button'|—|
|reader.py:224|reader|t.button|'原文'|id='view-source'、on_click=lambda _: switch_mode(True)、type='button'|—|
|reader.py:244|reader|t.button|'本文に戻る'|id='reader-drawer-close'、on_click=lambda _: close_drawer(state)、type='button'|—|
|reader_ai.py:112|reader_panel|button|'引用した版と節を開く'|arguments=select_citation, result|—|
|reader_ai.py:114|reader_panel|t.select|'reader-scope'|id='reader-scope'、on_change=select_scope|—|
|reader_ai.py:119|reader_panel|field|'reader-question'|arguments='質問を入力', state.get('reader_question', '')、required=True|—|
|reader_ai.py:136|reader_panel|button|'質問する'|arguments=ask_reader, doc|—|
|review_ui.py:117|reviews|choices|f'source-{i}'|arguments='参照する節', [(str(j), f"{h['title']} · 第{h['number']}版 §{h['section']}") for j, h in enumerate(hits)]|(rule := state['view'])|
|review_ui.py:130|reviews|field|f'quote-{i}'|arguments='判断に使う原文の引用'|(rule := state['view'])|
|review_ui.py:131|reviews|choices|f'truth-{i}'|arguments='レビュー担当者の確認', [('?', '根拠不足'), ('yes', '適合'), ('no', '不適合')]|(rule := state['view'])|
|review_ui.py:137|reviews|button|'判定を確定'|arguments=evaluate, rule|(rule := state['view'])|
|review_ui.py:141|reviews|field|'rule-title'|arguments='規程名'、required=True|—|
|review_ui.py:142|reviews|choices|'rule-project'|arguments='担当プロジェクト', [(g['id'], g['name']) for g in state['projects']]、required=True|—|
|review_ui.py:145|reviews|field|'checks'|arguments='満たすべき観点（1行に1件）'、required=True|—|
|review_ui.py:146|reviews|button|'承認を依頼'|arguments=propose|—|
|review_ui.py:149|reviews|field|'review-id'|arguments='レビューID'、required=True|—|
|review_ui.py:150|reviews|button|'再現する'|arguments=replay|—|
|review_ui.py:158|reviews|button|'観点を確認'|arguments=prepare, rule|rule['approved_by']|
|review_ui.py:160|reviews|button|'規程を承認'|arguments=approve, rule['id']|not (rule['approved_by']) and rule['author'] != state['me']['subject']|
|rich_editor.py:463|rich_controls|t.button|'整形編集'|on_click=editor.toggle、type='button'|—|
|rich_editor.py:475|rich_controls|t.button|label|on_click=editor.format(action)、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:476|rich_controls|t.button|'元に戻す'|on_click=editor.history_action(-1)、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:479|rich_controls|t.button|'やり直す'|on_click=editor.history_action(1)、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:490|rich_controls|t.button|'太字'|on_click=editor.format('bold')、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:491|rich_controls|t.button|'マーカー'|on_click=editor.format('hiliteColor')、on_pointerdown=editor.keep_selection、type='button'|—|
|shell.py:187|header|t.input|'screen-search'|id='screen-search'、on_compositionend=lambda e: finish_search_composition(e, guides)、on_compositionstart=start_search_composition、on_input=lambda e: search_input(e, guides)、on_keydown=search_keys、type='search'|—|
|shell.py:215|header|t.select|—|on_change=change_theme|—|
|shell.py:218|header|link|'🔔︎'|arguments=address('公開通知')|—|
|shell.py:226|header|button|'ログアウト'|arguments=signout|—|
|shell.py:230|sidebar|t.button|'メニュー'|id='nav-toggle'、on_click=toggle、on_keydown=dismiss_menu、type='button'|—|
|shell.py:257|sidebar|link|label|arguments=address(target, **options)|—|
|shell.py:264|sidebar|link|label|arguments=address('文書', space=key)|(spaces := state.get('spaces'))|
|shell.py:269|sidebar|link|group|arguments=address(pages[0])|—|
|shell.py:278|location|link|group|arguments=address(state['sections'][group][0])|group|
|shell.py:280|location|link|page|arguments=address(page)|group|
|shell.py:284|location|link|'操作ガイド'|arguments=address('操作ガイド')|group|
|shell.py:287|location|link|entry|arguments=address(entry)|group|
|shell.py:299|banner|t.button|'閉じる'|on_click=dismiss、type='button'|—|
|ui.py:363|button|t.button|label|on_click=click、type='button'|—|
|ui.py:365|button|link|'入力を中止'|arguments=state.get('board_return') or address(state['page'])|cancel|
|ui.py:403|link|t.a|label|on_click=follow|—|
|ui.py:449|field|t.textarea|initial|disabled=disabled、id=key、required=required|multiline|
|ui.py:456|field|t.input|key|disabled=disabled、id=key、required=required、value=initial|not (multiline)|
|ui.py:467|choices|t.select|key|disabled=disabled、id=key、required=required|—|
|ui.py:513|sequential_input|choices|key + '-choice'|arguments=title + 'の担当', options|—|
|ui.py:521|sequential_input|t.button|'担当を末尾に追加'|on_click=append、type='button'|—|
|ui.py:533|sequential_input|field|key|arguments=title + '（上から順に1行1段。個人は person/利用者ID）', '\n'.join(steps)|—|
|ui.py:608|auto_values|choices|'auto-values'|arguments='この階層の閲覧承認を省略する所属・役職', group_options()|—|
|workspace.py:215|cover_picker|t.select|'cover-attachment'|id='cover-attachment'、on_focus=refresh_cover|—|
|workspace.py:400|submission_controls|t.button|'公開申請へ' if plan else '公開へ'|on_click=open_submission、type='button'|—|
|workspace.py:419|submission_controls|t.button|'キャンセル'|id='submission-cancel'、on_click=close_submission、type='button'|—|
|workspace.py:420|submission_controls|button|'申請する' if plan else '即時公開する'|arguments=confirm_submission|—|
|workspace.py:534|draw_attachment_inline|button|label|arguments=download, doc['document']|not (not name) and work|
|workspace.py:621|reader_attachment_button|t.button|inline_label or '添付 · ' + name|on_click=click、type='button'|—|
|workspace.py:645|attachment_list|button|'添付 · ' + name|arguments=download, doc['document']|work|
|workspace.py:759|approval_preview_controls|field|'approval-preview-applicant'|arguments='試行する申請者ID', state['me']['subject']、disabled=not state['me']['admin']|—|
|workspace.py:767|approval_preview_controls|t.button|'保存せず承認経路を試行'|on_click=try_route、type='button'|—|
|workspace.py:775|restrictions|choices|'viewers'|arguments='閲覧できる部署・プロジェクト（未選択は上位設定を継承）', options|—|
|workspace.py:782|restrictions|route_input|'step-order'|arguments='公開承認順', doc.get('steps', [])|—|
|workspace.py:783|restrictions|route_input|'access-order'|arguments='閲覧承認順', doc.get('access_steps', [])|—|
|workspace.py:786|restrictions|choices|'read-mode'|arguments='閲覧方法（上位の承認経路は常に適用）', [('直接閲覧', '直接閲覧'), ('申請制', '申請制')]|document_settings|
|workspace.py:810|edit_page|button|'公開承認の件名とリンクをコピー'|arguments=copy_link, doc['title']|doc and doc.get('id') and (progress := doc.get('progress'))|
|workspace.py:826|edit_page|button|'公開申請を取り下げる'|arguments=withdraw_submission, doc|doc and doc.get('id') and doc['author'] == state['me']['subject'] and doc['status'] == '承認待ち' and doc.get('editable') and (not doc.get('actions_stale'))|
|workspace.py:831|edit_page|field|'vote-reason'|arguments='差戻し理由'|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|workspace.py:842|edit_page|button|'この版を承認'|arguments=vote, True|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|workspace.py:843|edit_page|button|'差し戻す'|arguments=vote, False|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|workspace.py:847|edit_page|button|'公開履歴を確認'|arguments=show_versions, settings_doc['id']|doc and settings_doc['published']|
|workspace.py:866|edit_page|button|action|arguments=change_publication, settings_doc|doc and settings_doc['published'] and doc.get('can_configure')|
|workspace.py:875|edit_page|button|'自分の作業を読み込む'|arguments=load_personal|doc and state.get('personal')|
|workspace.py:880|edit_page|field|'title'|arguments='文書名', saved.get('title') or intake.get('title', doc['title'])、required=TITLE_REQUIRED|doc|
|workspace.py:888|edit_page|field|'body'|arguments='本文（各節を「## 見出し」で開始）', saved.get('text') or intake.get('body') or '\n'.join(('## ' + s['heading'] + '\n' + s['text'] for s in doc['sections'])) or '## 概要\n'、required=BODY_REQUIRED|doc|
|workspace.py:903|edit_page|choices|'doc-metadata'|arguments='文書のメタデータ', tags|doc|
|workspace.py:905|edit_page|t.button|'本文から分類候補を選択'|on_click=suggest_metadata、type='button'|doc and tags|
|workspace.py:923|edit_page|choices|'keep-files'|arguments='引き継ぐ添付', [(name, name) for name in names]|doc|
|workspace.py:926|edit_page|t.input|'files'|id='files'、type='file'|doc|
|workspace.py:928|edit_page|field|'revision-reason'|arguments='改訂理由', saved.get('reason') or ''|doc|
|workspace.py:930|edit_page|button|'下書きを保存'|arguments=keep_personal|doc|
|workspace.py:937|edit_page|button|'条件を更新'|arguments=settings|doc|
|workspace.py:943|edit_page|choices|'project'|arguments='プロジェクト', [(g['id'], g['name']) for g in state['projects']]、required=True|state['projects']|
|workspace.py:947|edit_page|button|'執筆を始める'|arguments=create_doc|state['projects']|
|workspace.py:956|edit_page|link|row['title']|arguments=address('編集・承認', row['id'])|—|
|workspace.py:960|edit_page|link|'執筆の手順を確認'|arguments=address('操作ガイド', role='執筆する人')|not state['docs']|
|workspace.py:1095|change_controls|button|'変更を確定'|arguments=commit_admin_change|(item := state.get('change_preview'))|
|workspace.py:1096|change_controls|button|'変更を取り消す'|arguments=navigate, '組織'|(item := state.get('change_preview'))|
|workspace.py:1100|change_controls|choices|'change-action'|arguments='変更内容', [(v, v) for v in ('移管', '削除', '付与', '剥奪', '利用停止')]|—|
|workspace.py:1103|change_controls|field|'change-target'|arguments='対象の組織IDまたは利用者ID', ''、required=True|—|
|workspace.py:1106|change_controls|choices|'change-parent'|arguments='移管先部署', [('', '移管先を選択'), *destinations]、required=True|—|
|workspace.py:1107|change_controls|button|'影響範囲を確認'|arguments=preview_admin_change|—|
|workspace.py:1140|organizations|button|'自分のプロフィールを確認'|arguments=load_profile|group is None|
|workspace.py:1143|organizations|field|'my-name'|arguments='自分の氏名', profile['name']|group is None and (profile := state.get('profile'))|
|workspace.py:1144|organizations|field|'my-display'|arguments='自分の表示名', profile['display_name']|group is None and (profile := state.get('profile'))|
|workspace.py:1145|organizations|button|'プロフィールを保存'|arguments=save_profile, profile|group is None and (profile := state.get('profile'))|
|workspace.py:1149|organizations|button|create_label|arguments=choose_group, {}|group is None|
|workspace.py:1154|organizations|field|'invite-email'|arguments='メールアドレス', ''、required=True|group is None and state['me']['admin']|
|workspace.py:1155|organizations|field|'invite-name'|arguments='氏名', ''、required=True|group is None and state['me']['admin']|
|workspace.py:1156|organizations|field|'invite-display_name'|arguments='表示名', ''、required=True|group is None and state['me']['admin']|
|workspace.py:1157|organizations|button|'招待を送る'|arguments=invite_person|group is None and state['me']['admin']|
|workspace.py:1165|organizations|button|'所属一覧'|arguments=show_roster, g['id']|group is None and g.get('can_list_members')|
|workspace.py:1170|organizations|button|'名簿の前へ'|arguments=show_roster, g['id']|group is None and g.get('can_list_members') and state.get('roster') and state['roster'][0] == g['id'] and offset|
|workspace.py:1172|organizations|button|'名簿の次へ'|arguments=show_roster, g['id']|group is None and g.get('can_list_members') and state.get('roster') and state['roster'][0] == g['id'] and len(people) > 20|
|workspace.py:1175|organizations|button|'設定'|arguments=choose_group, g|group is None and state['me']['admin'] or (leads and g['kind'] in ('部署', 'プロジェクト'))|
|workspace.py:1191|organizations|choices|'kind'|arguments='組織の種別', kinds、disabled=existing、required=True|—|
|workspace.py:1192|organizations|field|'name'|arguments='名称', group.get('name', '')、required=True|—|
|workspace.py:1198|organizations|field|key|arguments=label + '（1行に1語）', '\n'.join(group.get(key, []))、disabled=not allowed|state['me']['admin']|
|workspace.py:1210|organizations|choices|'parent'|arguments='上位の部署・属性値', parents、disabled=existing|—|
|workspace.py:1218|organizations|field|'leaders'|arguments='リーダーの利用者ID（1行に1人）', '\n'.join(group.get('leaders', [state['me']['subject']]))、required=True|—|
|workspace.py:1226|organizations|field|'members'|arguments='メンバーの利用者ID（1行に1人）', '\n'.join(group.get('members', []))|—|
|workspace.py:1236|organizations|button|'保存'|arguments=save_group, group|—|

### API呼出し式と応答の使用先

APIの入出力型は [入出力スキーマ](schemas.md)、権限と実測保存先は上の表で確認する。
| ソース | 関数 | メソッド | パス式 | 入力式 | 応答の代入・返却 | 分岐 |
| --- | --- | --- | --- | --- | --- | --- |
|app.py:104|ask|'POST'|'answers'|{'query': query}|state['result']|—|
|app.py:113|show_event|'GET'|'activity/' + trace + '?scope=' + state['history_scope']|—|state['history_detail']|—|
|app.py:117|contact_operations|'POST'|'activity/' + trace + '/inquiries?scope=' + (scope or state['history_scope'])|—|式／戻り値不使用|—|
|app.py:145|update_ticket|'POST'|'inquiry-threads/' + key|command|accepted|—|
|app.py:148|update_ticket|'GET'|'inquiry-threads'|—|state['inquiries']|—|
|app.py:175|update_ticket|'GET'|'inquiry-threads'|—|state['inquiries']|—|
|app.py:303|stats|'GET'|path + ('/audit' if detail else '/metrics') + '?' + urlencode(query)|—|data|—|
|app.py:339|summarize|'POST'|'audit-export?' + urlencode(params)|—|rows|download|
|app.py:351|summarize|'GET'|'usage?' + urlencode(params)|—|state['usage']|not (download)|
|app.py:452|shelf_change|'PUT'|'shelf/' + key|{'revision': revision, 'action': action}|式／戻り値不使用|—|
|app.py:495|open_messages|'GET'|'messages'|—|feed|—|
|app.py:499|read_notice|'PUT'|'messages/' + key + '/read'|—|state['feed']|—|
|app.py:504|preview_message|'POST'|'bulletins'|body|preview|—|
|app.py:509|publish_message|'POST'|'bulletins'|{**body, 'receipt': preview['receipt']}|式／戻り値不使用|—|
|app.py:712|start|'GET'|'me'|—|state['me']|bind_session()|
|attachment_download.py:12|fetch_attachment|'GET'|path|—|return|—|
|governance_ui.py:24|apply_access|'POST'|'documents/' + key + '/access-requests'|{}|式／戻り値不使用|—|
|governance_ui.py:41|withdraw_access|'POST'|'access-requests/' + row['id'] + '/withdrawal'|{'expected': row['generation']}|式／戻り値不使用|—|
|governance_ui.py:51|vote_access|'POST'|'access-requests/' + row['id'] + '/votes'|{'expected': row['generation'], 'accept': accept, 'reason': None if accept else value('reason-' + row['id']).strip() or None, **selected_stage(row, 'access-stage-' + row['id'])}|式／戻り値不使用|—|
|governance_ui.py:79|revoke|'POST'|'access-requests/' + row['id'] + '/revocation'|{'expected': row['generation']}|式／戻り値不使用|—|
|governance_ui.py:161|save_field|'PUT'|'metadata/' + key|{'label': value('field-label'), 'visibility': value('field-scope'), 'expected': item.get('generation', 0)}|式／戻り値不使用|—|
|governance_ui.py:170|save_policy|'PUT'|'approval-policy'|{'steps': route_value('publish-order'), 'access_steps': route_value('read-order'), 'auto_values': selected('auto-values'), 'expected': state['policy']['generation']}|式／戻り値不使用|—|
|reader.py:23|fill_cover|'GET'|f'documents/{key}/attachments/{name}?revision={revision}&purpose=cover'|—|raw|—|
|reader_ai.py:40|ask_reader|'POST'|'answers'|data|result|—|
|review_ui.py:9|propose|'POST'|'rules'|{'title': value('rule-title'), 'project': value('rule-project'), 'checks': words('checks')}|式／戻り値不使用|—|
|review_ui.py:18|approve|'POST'|'rules/' + key + '/approve'|{}|式／戻り値不使用|—|
|review_ui.py:25|prepare|'POST'|'search'|{'query': check}|candidates[check]|—|
|review_ui.py:49|evaluate|'POST'|'rules/' + rule['id'] + '/reviews'|{'facts': facts}|state['result']|—|
|review_ui.py:55|replay|'GET'|'reviews/' + value('review-id')|—|state['result']|—|
|ui.py:641|document_hits|'POST'|'search'|{'query': query}|hits|—|
|ui.py:653|public_document|'GET'|'documents/' + key + suffix|—|view|—|
|ui.py:686|visit|'GET'|'me'|—|(me, groups, documents, work)|—|
|ui.py:686|visit|'GET'|'groups'|—|(me, groups, documents, work)|—|
|ui.py:686|visit|'GET'|'documents'|—|(me, groups, documents, work)|—|
|ui.py:686|visit|'GET'|'documents?workspace=true'|—|(me, groups, documents, work)|—|
|ui.py:748|visit|'GET'|'shelf?kind=' + shelf|—|documents|not (page not in [p for pages in sections.values() for p in pages]) and page == '文書' and (not key) and shelf in ('お気に入り', '最近')|
|ui.py:780|visit|'GET'|'notices?' + urlencode(dict(after=next_page['cursor'], limit=11))|—|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|ui.py:782|visit|'GET'|'messages'|—|next_page['feed']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|ui.py:786|visit|'GET'|'rules'|—|next_page['rules']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and page == 'レビュー'|
|ui.py:793|visit|'GET'|'activity?scope=' + scope|—|history_rows|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == 'レビュー') and page == '操作履歴' and not (scope not in ('self', 'organization') or (scope == 'organization' and (not (me['admin'] or me['auditor']))))|
|ui.py:802|visit|'GET'|'inquiry-threads'|—|inquiries|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|ui.py:803|visit|'GET'|'access-requests'|—|access_work|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|ui.py:823|visit|'GET'|'access-requests'|—|next_page['requests']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == 'レビュー') and not (page == '操作履歴') and page == '閲覧申請'|
|ui.py:825|visit|'GET'|'metadata'|—|next_page['fields']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定')|
|ui.py:827|visit|'GET'|'approval-policy'|—|next_page['policy']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定') and page == 'メタデータ・承認設定'|
|ui.py:891|visit|'GET'|'documents/' + key + '?workspace=true'|—|state['view']|key and (not state['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and not (not row['revision'])|
|ui.py:893|visit|'GET'|'documents/' + key + '/personal-draft'|—|state['personal']|key and (not state['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and state['view'].get('editable', True)|
|workspace.py:59|create_doc|'POST'|'documents'|{'project': value('project'), **conditions()}|obj|—|
|workspace.py:69|prepare_import|'POST'|'documents'|{'project': project, **conditions()}|pending[project]|project not in pending|
|workspace.py:86|settings|'POST'|'documents/' + doc['id'] + '/approval-preview'|{'applicant': state['me']['subject'], 'settings': settings_body}|式／戻り値不使用|any((isinstance(stage, dict) for name in ('steps', 'access_steps') for stage in proposed[name]))|
|workspace.py:93|settings|'PUT'|'documents/' + doc['id'] + '/settings'|settings_body|式／戻り値不使用|—|
|workspace.py:317|save|'POST'|'documents/' + doc['id'] + '/revisions'|{'expected': doc['sequence'], 'title': validate_title(value('title'), TITLE_MAX), 'reason': value('revision-reason') or None, 'sections': draft, 'expected_route': view.get('publication_route'), 'attac…|式／戻り値不使用|—|
|workspace.py:358|keep_personal|'PUT'|'documents/' + settings['id'] + '/personal-draft'|body|state['personal']|—|
|workspace.py:431|show_versions|'GET'|'documents/' + key + '/versions'|—|state['versions']|—|
|workspace.py:447|change_publication|'POST'|'documents/' + settings['id'] + '/publication'|dict(action=action, expected=settings['sequence'])|式／戻り値不使用|—|
|workspace.py:456|withdraw_submission|'POST'|'documents/' + doc['document'] + '/withdrawal'|{'expected': doc['settings']['sequence']}|式／戻り値不使用|—|
|workspace.py:479|vote|'POST'|'documents/' + doc['document'] + '/votes'|{'revision': doc['id'], 'accept': accept, 'expected': doc['settings']['sequence'], 'reason': reason, **selected_stage(doc['progress'], 'publication-stage')}|式／戻り値不使用|—|
|workspace.py:680|try_approval_route|'POST'|'documents/' + doc['id'] + '/approval-preview'|{'applicant': applicant, 'settings': {'project': doc['project'], 'expected': doc['sequence'], **proposed}}|result|—|
|workspace.py:1029|save_group|'PUT' if key else 'POST'|'groups' + ('/' + key if key else '')|payload|式／戻り値不使用|—|
|workspace.py:1039|show_roster|'GET'|'groups/' + key + f'/members?offset={offset}&limit=21'|—|state['roster']|—|
|workspace.py:1044|invite_person|'POST'|'invitations'|body|式／戻り値不使用|—|
|workspace.py:1054|preview_admin_change|'POST'|'organization-changes/preview'|command|impact|—|
|workspace.py:1060|commit_admin_change|'POST'|'organization-changes'|{'change': command, 'receipt': impact['receipt']}|式／戻り値不使用|—|
|workspace.py:1124|load_profile|'GET'|'profile'|—|state['profile']|—|
|workspace.py:1128|save_profile|'PUT'|'profile'|dict(expected=profile['generation'], name=value('my-name'), display_name=value('my-display'))|式／戻り値不使用|—|
