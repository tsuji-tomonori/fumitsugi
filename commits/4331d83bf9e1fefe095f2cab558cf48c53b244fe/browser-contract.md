# 画面とAPIの実通信

物理表 `entries`　主キー `kind, id`。SQLは同じ要求内で実行した操作で、拒否時に巻き戻した更新も含む。

|画面|操作|権限|応答|SQLと種別|
|---|---|---|---|---|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|INSERT field、SELECT field、SELECT governance|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|SELECT field、SELECT governance、UPDATE field|
|[メタデータ・承認設定](screenshots/115-metadata-retry.png)|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|409|SELECT field、SELECT governance|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|200|SELECT doc、SELECT governance、SELECT group、SELECT review、SELECT rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|404|SELECT governance、SELECT review|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules`](apis/new_rule_api_rules_post.md)|プロジェクト所属者|201|INSERT rule、SELECT governance、SELECT group、UPDATE group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/approve`](apis/approve_rule_api_rules__key__approve_post.md)|規程作成者以外のプロジェクトリーダー|200|SELECT governance、SELECT group、SELECT rule、UPDATE group、UPDATE rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|201|INSERT review、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule、UPDATE doc、UPDATE group、UPDATE policy|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|201|INSERT review、SELECT governance、SELECT group、SELECT rule、UPDATE group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|422|SELECT doc、SELECT governance、SELECT group、SELECT rule、UPDATE group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[公開通知](screenshots/109-notice-tab-read.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[公開通知](screenshots/109-notice-tab-read.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[公開通知](screenshots/109-notice-tab-read.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[公開通知](screenshots/109-notice-tab-read.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[公開通知](screenshots/109-notice-tab-read.png)|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|[公開通知](screenshots/109-notice-tab-read.png)|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|[公開通知](screenshots/109-notice-tab-read.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[公開通知](screenshots/109-notice-tab-read.png)|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT policy、SELECT rev|
|[公開通知](screenshots/109-notice-tab-read.png)|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|INSERT bulletin、SELECT bulletin、SELECT governance、SELECT group|
|[公開通知](screenshots/109-notice-tab-read.png)|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|SELECT governance、SELECT group|
|[公開通知](screenshots/109-notice-tab-read.png)|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|409|SELECT governance、SELECT group|
|[公開通知](screenshots/109-notice-tab-read.png)|[`PUT /api/messages/{key}/read`](apis/read_message_api_messages__key__read_put.md)|本人に現在表示できる通知だけ|200|INSERT read-receipt、SELECT access、SELECT bulletin、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/activity/{trace}`](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|200|SELECT audit、SELECT audit-trace、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/activity/{trace}`](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|200|SELECT audit、SELECT audit-trace、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/activity/{trace}`](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|403|SELECT governance|
|初期表示・再読込・未分類|[`GET /api/activity/{trace}`](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|404|SELECT audit、SELECT audit-trace、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/activity/{trace}`](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|404|SELECT audit、SELECT audit-trace、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT audit-trace、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT decision、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|403|SELECT governance|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|401|SQLなし|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|403|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|403|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|403|SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT rev|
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
|初期表示・再読込・未分類|[`GET /api/groups/{key}/members`](apis/group_members_api_groups__key__members_get.md)|管理者、所属者または所属先の管理担当|200|SELECT governance、SELECT group、SELECT profile|
|初期表示・再読込・未分類|[`GET /api/inquiry-threads`](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|200|SELECT governance、SELECT inquiry|
|初期表示・再読込・未分類|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|初期表示・再読込・未分類|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|403|SELECT governance|
|初期表示・再読込・未分類|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT read-receipt|
|初期表示・再読込・未分類|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|初期表示・再読込・未分類|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice|
|初期表示・再読込・未分類|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/profile`](apis/my_profile_api_profile_get.md)|利用中の本人の氏名と表示名、明示取得時の確認済み連絡先|200|SELECT governance、SELECT profile|
|初期表示・再読込・未分類|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT review、SELECT rule|
|初期表示・再読込・未分類|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|404|SELECT doc、SELECT governance、SELECT group、SELECT review|
|初期表示・再読込・未分類|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|初期表示・再読込・未分類|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT rule|
|初期表示・再読込・未分類|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT access、SELECT doc、SELECT favorite、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile|
|初期表示・再読込・未分類|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|409|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT decision、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|403|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`POST /api/access-requests/{key}/withdrawal`](apis/withdraw_access_api_access_requests__key__withdrawal_post.md)|現在も閲覧対象である申請者本人、承認待ちの世代のみ|409|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT governance、SELECT inquiry|
|初期表示・再読込・未分類|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT audit-trace、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT decision、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|INSERT bulletin、SELECT bulletin、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|403|SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access-history、INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|409|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|422|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/publication`](apis/publication_control_api_documents__key__publication_post.md)|文書の管理担当|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT decision、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT decision、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|403|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE rev|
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
|初期表示・再読込・未分類|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT governance、SELECT org-audit、SELECT policy、SELECT profile、UPDATE governance、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|SELECT governance、SELECT org-audit|
|初期表示・再読込・未分類|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT governance、SELECT profile|
|初期表示・再読込・未分類|[`POST /api/rules`](apis/new_rule_api_rules_post.md)|プロジェクト所属者|201|INSERT rule、SELECT governance、SELECT group、UPDATE group|
|初期表示・再読込・未分類|[`POST /api/rules/{key}/approve`](apis/approve_rule_api_rules__key__approve_post.md)|規程作成者以外のプロジェクトリーダー|200|SELECT governance、SELECT group、SELECT rule、UPDATE group、UPDATE rule|
|初期表示・再読込・未分類|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|201|INSERT review、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|404|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule、UPDATE group|
|初期表示・再読込・未分類|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|404|SELECT doc、SELECT governance、SELECT group、SELECT rule、UPDATE group|
|初期表示・再読込・未分類|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT group、SELECT policy、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|422|SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE personal-draft、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|422|SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|200|SELECT field、SELECT governance、SELECT group、UPDATE group|
|初期表示・再読込・未分類|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|422|SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`PUT /api/messages/{key}/read`](apis/read_message_api_messages__key__read_put.md)|本人に現在表示できる通知だけ|200|INSERT read-receipt、SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込・未分類|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|INSERT field、SELECT field、SELECT governance|
|初期表示・再読込・未分類|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|SELECT field、SELECT governance、UPDATE field|
|初期表示・再読込・未分類|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|409|SELECT field、SELECT governance|
|初期表示・再読込・未分類|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|200|INSERT profile、SELECT governance、SELECT profile|
|初期表示・再読込・未分類|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|DELETE favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|INSERT favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|合成準備（画面なし）|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance|
|合成準備（画面なし）|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|
|合成準備（画面なし）|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|合成準備（画面なし）|[`GET /api/groups/{key}/members`](apis/group_members_api_groups__key__members_get.md)|管理者、所属者または所属先の管理担当|404|SELECT governance、SELECT group|
|合成準備（画面なし）|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|合成準備（画面なし）|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|合成準備（画面なし）|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|合成準備（画面なし）|[`GET /api/profile`](apis/my_profile_api_profile_get.md)|利用中の本人の氏名と表示名、明示取得時の確認済み連絡先|200|SELECT governance、SELECT profile|
|合成準備（画面なし）|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/publication`](apis/publication_control_api_documents__key__publication_post.md)|文書の管理担当|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|合成準備（画面なし）|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|403|SELECT doc、SELECT governance、SELECT group|
|合成準備（画面なし）|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance|
|合成準備（画面なし）|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance、SELECT group、UPDATE group|
|合成準備（画面なし）|[`POST /api/invitations`](apis/invite_member_api_invitations_post.md)|管理者|403|SELECT governance|
|合成準備（画面なし）|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|合成準備（画面なし）|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|200|SELECT field、SELECT governance、SELECT group、UPDATE group|
|合成準備（画面なし）|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|403|SELECT field、SELECT governance、SELECT group|
|合成準備（画面なし）|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|INSERT field、SELECT field、SELECT governance|
|合成準備（画面なし）|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|SELECT field、SELECT governance、UPDATE field|
|[操作ガイド](screenshots/100-guide-index.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[操作ガイド](screenshots/100-guide-index.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[操作ガイド](screenshots/100-guide-index.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/activity/{trace}`](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|200|SELECT audit、SELECT audit-trace、SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT audit-trace、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT decision、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/inquiry-threads`](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|200|SELECT governance、SELECT inquiry|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT audit、SELECT audit-trace、SELECT governance、SELECT inquiry|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT decision、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|409|SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、INSERT inquiry-notice、SELECT governance、SELECT inquiry、UPDATE inquiry|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、SELECT governance、SELECT inquiry、UPDATE inquiry|
|[操作履歴](screenshots/inquiry.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT access、SELECT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT hidden-view、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT access、SELECT doc、SELECT favorite、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT access、SELECT doc、SELECT favorite、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance|
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT doc、SELECT governance、SELECT group|
|[文書](screenshots/100-catalog-page-bounded.png)|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|DELETE favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|INSERT favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|INSERT hidden-view、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT hidden-view、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|画面での成功未観測|[`GET /api/inquiries`](apis/operator_inbox_api_inquiries_get.md)|運営管理者、本文を含まない受付一覧|未観測|HTTP受入を参照|
|[組織](screenshots/100-stopped-session.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[組織](screenshots/100-stopped-session.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[組織](screenshots/100-stopped-session.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[組織](screenshots/100-stopped-session.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[組織](screenshots/100-stopped-session.png)|[`GET /api/groups/{key}/members`](apis/group_members_api_groups__key__members_get.md)|管理者、所属者または所属先の管理担当|200|SELECT governance、SELECT group、SELECT profile|
|[組織](screenshots/100-stopped-session.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[組織](screenshots/100-stopped-session.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[組織](screenshots/100-stopped-session.png)|[`GET /api/profile`](apis/my_profile_api_profile_get.md)|利用中の本人の氏名と表示名、明示取得時の確認済み連絡先|200|SELECT governance、SELECT profile|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/invitations`](apis/invite_member_api_invitations_post.md)|管理者|201|INSERT profile、SELECT governance、SELECT profile|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/invitations`](apis/invite_member_api_invitations_post.md)|管理者|409|SELECT governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|DELETE group、INSERT org-audit、SELECT doc、SELECT governance、SELECT group、SELECT org-audit、SELECT policy、SELECT rule、UPDATE governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT governance、INSERT org-audit、INSERT policy、SELECT governance、SELECT org-audit、SELECT policy、SELECT profile、UPDATE governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT inquiry、SELECT org-audit、SELECT policy、SELECT profile、SELECT rev、UPDATE governance、UPDATE policy、UPDATE profile|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT doc、SELECT governance、SELECT group、SELECT org-audit、SELECT policy、SELECT rule、UPDATE governance、UPDATE group|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT governance、SELECT org-audit、SELECT policy、SELECT profile、UPDATE governance、UPDATE policy|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|409|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT inquiry、SELECT org-audit、SELECT profile、SELECT rev、UPDATE governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT inquiry、SELECT profile|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT inquiry、SELECT profile、SELECT rev|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT governance、SELECT profile|
|[組織](screenshots/100-stopped-session.png)|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|200|SELECT field、SELECT governance、SELECT group、UPDATE group|
|[組織](screenshots/100-stopped-session.png)|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|409|SELECT field、SELECT governance、SELECT group|
|[組織](screenshots/100-stopped-session.png)|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|200|INSERT profile、SELECT governance、SELECT profile|
|[組織](screenshots/100-stopped-session.png)|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|200|SELECT governance、SELECT profile、UPDATE profile|
|[組織](screenshots/100-stopped-session.png)|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|403|SELECT governance|
|[組織](screenshots/100-stopped-session.png)|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|409|SELECT governance、SELECT profile|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/documents/{key}/versions`](apis/public_history_api_documents__key__versions_get.md)|編集担当、確定した公開版のみ|200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT rule|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/publication`](apis/publication_control_api_documents__key__publication_post.md)|文書の管理担当|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|422|SELECT doc、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT decision、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT doc、SELECT governance、SELECT group|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|409|SELECT doc、SELECT governance、SELECT group|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/100-workspace-page-bounded.png)|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|409|SELECT doc、SELECT governance、SELECT group|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT governance、SELECT inquiry|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/documents/{key}/metrics`](apis/metrics_api_documents__key__metrics_get.md)|所属内の監査担当・管理者または文書の所有者|200|SELECT audit、SELECT doc、SELECT field、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT profile、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT read-receipt、SELECT rev|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT decision、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`POST /api/access-requests/{key}/withdrawal`](apis/withdraw_access_api_access_requests__key__withdrawal_post.md)|現在も閲覧対象である申請者本人、承認待ちの世代のみ|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|[閲覧申請](screenshots/100-inherited-approval.png)|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access-history、INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|

## APIから画面を探す

- `GET /api/access-requests`　初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、編集・承認、質問、閲覧申請
- `GET /api/activity`　初期表示・再読込・未分類、操作履歴、閲覧申請
- `GET /api/activity/{trace}`　初期表示・再読込・未分類、操作履歴
- `GET /api/approval-policy`　メタデータ・承認設定、初期表示・再読込・未分類、合成準備（画面なし）、文書、組織、閲覧状況
- `GET /api/audit-records`　初期表示・再読込・未分類、操作履歴、閲覧状況
- `GET /api/catalog`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/documents`　初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、編集・承認
- `GET /api/documents/{key}`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `GET /api/documents/{key}/attachments/{name}`　初期表示・再読込・未分類、文書、編集・承認
- `GET /api/documents/{key}/audit`　初期表示・再読込・未分類、閲覧状況
- `GET /api/documents/{key}/metrics`　初期表示・再読込・未分類、閲覧状況
- `GET /api/documents/{key}/personal-draft`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `GET /api/documents/{key}/versions`　初期表示・再読込・未分類、編集・承認
- `GET /api/groups`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/groups/{key}/members`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `GET /api/inquiries`　画面での成功未観測
- `GET /api/inquiry-threads`　初期表示・再読込・未分類、操作履歴
- `GET /api/me`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/messages`　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、閲覧申請
- `GET /api/metadata`　メタデータ・承認設定、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、組織、質問、閲覧状況
- `GET /api/notices`　公開通知、初期表示・再読込・未分類、閲覧申請
- `GET /api/profile`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `GET /api/reviews/{key}`　レビュー、初期表示・再読込・未分類
- `GET /api/rules`　レビュー、初期表示・再読込・未分類、編集・承認
- `GET /api/shelf`　初期表示・再読込・未分類、文書
- `GET /api/usage`　初期表示・再読込・未分類、閲覧状況
- `POST /api/access-requests/{key}/revocation`　初期表示・再読込・未分類、合成準備（画面なし）、閲覧申請
- `POST /api/access-requests/{key}/votes`　初期表示・再読込・未分類、合成準備（画面なし）、閲覧申請
- `POST /api/access-requests/{key}/withdrawal`　初期表示・再読込・未分類、閲覧申請
- `POST /api/activity/{trace}/inquiries`　初期表示・再読込・未分類、操作履歴、質問
- `POST /api/answers`　初期表示・再読込・未分類、文書、質問
- `POST /api/audit-export`　初期表示・再読込・未分類、操作履歴、閲覧状況
- `POST /api/bulletins`　公開通知、初期表示・再読込・未分類
- `POST /api/documents`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `POST /api/documents/{key}/access-requests`　初期表示・再読込・未分類、合成準備（画面なし）、文書、閲覧申請
- `POST /api/documents/{key}/approval-preview`　初期表示・再読込・未分類、編集・承認
- `POST /api/documents/{key}/publication`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `POST /api/documents/{key}/revisions`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `POST /api/documents/{key}/votes`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `POST /api/documents/{key}/withdrawal`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `POST /api/groups`　初期表示・再読込・未分類、合成準備（画面なし）、文書、組織
- `POST /api/inquiry-threads/{key}`　初期表示・再読込・未分類、操作履歴
- `POST /api/invitations`　合成準備（画面なし）、組織
- `POST /api/organization-changes`　初期表示・再読込・未分類、組織
- `POST /api/organization-changes/preview`　初期表示・再読込・未分類、組織
- `POST /api/rules`　レビュー、初期表示・再読込・未分類
- `POST /api/rules/{key}/approve`　レビュー、初期表示・再読込・未分類
- `POST /api/rules/{key}/reviews`　レビュー、初期表示・再読込・未分類
- `POST /api/search`　レビュー、初期表示・再読込・未分類、操作履歴、文書
- `PUT /api/approval-policy`　メタデータ・承認設定、初期表示・再読込・未分類、合成準備（画面なし）、文書
- `PUT /api/documents/{key}/personal-draft`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `PUT /api/documents/{key}/settings`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `PUT /api/groups/{key}`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `PUT /api/messages/{key}/read`　公開通知、初期表示・再読込・未分類
- `PUT /api/metadata/{key}`　メタデータ・承認設定、初期表示・再読込・未分類、合成準備（画面なし）
- `PUT /api/profile`　初期表示・再読込・未分類、組織
- `PUT /api/shelf/{key}`　初期表示・再読込・未分類、文書

## 権限条件から画面を探す

- プロジェクトリーダー、承認済みの規程　レビュー、初期表示・再読込・未分類
- プロジェクト所属者　レビュー、初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- プロジェクト所属者、根拠の閲覧権限　レビュー、初期表示・再読込・未分類
- 公開対象に含まれる閲覧申請者　初期表示・再読込・未分類、合成準備（画面なし）、文書、閲覧申請
- 公開対象内の承認管理者　初期表示・再読込・未分類、合成準備（画面なし）、閲覧申請
- 利用中の本人、読込時と同じ世代のみ　初期表示・再読込・未分類、組織
- 利用中の本人の氏名と表示名、明示取得時の確認済み連絡先　初期表示・再読込・未分類、合成準備（画面なし）、組織
- 当該組織に現在所属する管理者・監査担当のみ　初期表示・再読込・未分類、操作履歴、閲覧状況
- 当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合　初期表示・再読込・未分類、操作履歴、閲覧状況
- 所属内の監査担当・管理者　初期表示・再読込・未分類、閲覧状況
- 所属内の監査担当・管理者または文書の所有者　初期表示・再読込・未分類、閲覧状況
- 文書の管理担当　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- 文書の管理担当本人、他の申請者は管理者だけが試行可能　初期表示・再読込・未分類、編集・承認
- 文書の編集担当　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- 本人、現在の公開版を閲覧可能な場合のみ　初期表示・再読込・未分類、文書
- 本人が閲覧できる公開版　公開通知、初期表示・再読込・未分類、閲覧申請
- 本人が閲覧できる公開版の節　レビュー、初期表示・再読込・未分類、操作履歴、文書
- 本人が閲覧できる公開版の節からの引用　初期表示・再読込・未分類、文書、質問
- 本人が閲覧できる公開版または作業版　初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、編集・承認
- 本人が閲覧できる公開版または作業版、節を含む　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- 本人に公開された文書の一覧・現在の引用資格の範囲のみ　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 本人に現在表示できる通知だけ　公開通知、初期表示・再読込・未分類
- 本人に表示可能な所属先　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 本人の完了確認と、運営管理者の引受・引継・担当中の回答　初期表示・再読込・未分類、操作履歴
- 本人の履歴・お気に入りのうち現在も閲覧可能な文書　初期表示・再読込・未分類、文書
- 本人または所属内の監査担当・管理者　初期表示・再読込・未分類、操作履歴、閲覧申請
- 本人・運営担当者。回答と経緯は本人または現在の担当者のみ　初期表示・再読込・未分類、操作履歴
- 添付を含む版の閲覧権限　初期表示・再読込・未分類、文書、編集・承認
- 現在の所属と要対応状況に応じた本人の通知　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、閲覧申請
- 現在も参照できる本人または組織の履歴　初期表示・再読込・未分類、操作履歴
- 現在も参照できる要求IDの問い合わせ　初期表示・再読込・未分類、操作履歴、質問
- 現在も編集権を持つ提出者本人、承認待ちの版のみ　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- 現在も閲覧対象である申請者本人、承認待ちの世代のみ　初期表示・再読込・未分類、閲覧申請
- 現在段の担当者、自己承認不可　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認、閲覧申請
- 現在編集できる本人、同一世代のみ　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- 現在編集できる本人のみ　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- 申請者または対象の承認担当　初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、編集・承認、質問、閲覧申請
- 管理者　メタデータ・承認設定、初期表示・再読込・未分類、合成準備（画面なし）、文書、組織、閲覧状況
- 管理者、影響確認の受領票が必要　初期表示・再読込・未分類、組織
- 管理者、所属者または所属先の管理担当　初期表示・再読込・未分類、合成準備（画面なし）、組織
- 管理者、送信時に宛先の再照合が必要　公開通知、初期表示・再読込・未分類
- 管理者または所属先のリーダー　初期表示・再読込・未分類、合成準備（画面なし）、組織
- 編集担当、確定した公開版のみ　初期表示・再読込・未分類、編集・承認
- 規程のプロジェクト所属者　レビュー、初期表示・再読込・未分類、編集・承認
- 規程作成者以外のプロジェクトリーダー　レビュー、初期表示・再読込・未分類
- 設定種別・親所属の作成条件を満たす利用者　初期表示・再読込・未分類、合成準備（画面なし）、文書、組織
- 認証した本人　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 認証済み利用者　メタデータ・承認設定、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、組織、質問、閲覧状況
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
|執筆を始める|create_doc|自動読込 [GET /api/catalog](apis/catalog_page_api_catalog_get.md) 200 × 1、自動読込 [GET /api/documents?workspace=true&document={key}](apis/documents_api_documents_get.md) 200 × 1、自動読込 [GET /api/documents/{key}/personal-draft](apis/draft_read_api_documents__key__personal_draft_get.md) 200 × 1、自動読込 [GET /api/groups](apis/groups_api_groups_get.md) 200 × 1、自動読込 [GET /api/me?catalog=true](apis/me_api_me_get.md) 200 × 1、手動送信 [POST /api/documents](apis/doc_new_api_documents_post.md) 201 × 1|本人に公開された文書の一覧・現在の引用資格の範囲のみ、本人が閲覧できる公開版または作業版、現在編集できる本人のみ、本人に表示可能な所属先、認証した本人、プロジェクト所属者|初期文書・設定|
|編集画面を開く|open_doc / visit|自動読込 [GET /api/catalog](apis/catalog_page_api_catalog_get.md) 200 × 1、自動読込 [GET /api/documents?workspace=true&document={key}](apis/documents_api_documents_get.md) 200 × 1、自動読込 [GET /api/documents/{key}?workspace=true](apis/doc_read_api_documents__key__get.md) 200 × 1、自動読込 [GET /api/documents/{key}/personal-draft](apis/draft_read_api_documents__key__personal_draft_get.md) 200 × 1、自動読込 [GET /api/groups](apis/groups_api_groups_get.md) 200 × 1、自動読込 [GET /api/me](apis/me_api_me_get.md) 200 × 1、自動読込 [GET /api/me?catalog=true](apis/me_api_me_get.md) 200 × 1|本人に公開された文書の一覧・現在の引用資格の範囲のみ、本人が閲覧できる公開版または作業版、本人が閲覧できる公開版または作業版、節を含む、現在編集できる本人のみ、本人に表示可能な所属先、認証した本人|作業版と個人下書きの読込|
|プレビュー|preview|通信なし|画面内|ブラウザー内表示のみ|
|公開確認の取消|open_submission / close_submission|通信なし|画面内|未送信|
|下書きを保存|keep_personal|手動送信 [PUT /api/documents/{key}/personal-draft](apis/draft_store_api_documents__key__personal_draft_put.md) 200 × 1|現在編集できる本人、同一世代のみ|個人下書き・ファイルと競合防止用レコード|
|公開申請を確定|save|自動読込 [GET /api/catalog](apis/catalog_page_api_catalog_get.md) 200 × 1、自動読込 [GET /api/catalog?view=workspace&number=1](apis/catalog_page_api_catalog_get.md) 200 × 1、自動読込 [GET /api/groups](apis/groups_api_groups_get.md) 200 × 1、自動読込 [GET /api/me?catalog=true](apis/me_api_me_get.md) 200 × 1、手動送信 [POST /api/documents/{key}/revisions](apis/revision_api_documents__key__revisions_post.md) 201 × 1|本人に公開された文書の一覧・現在の引用資格の範囲のみ、本人に表示可能な所属先、認証した本人、文書の編集担当|文書・承認待ちの版・改訂本文オブジェクト|

| 操作 | 文書更新番号 | 個人世代 | 保存済みの版数 | 公開版 | 申請版 |
| --- | ---: | ---: | ---: | --- | --- |
|執筆を始める|1|0|0|なし|なし|
|編集画面を開く|3|0|1|あり|なし|
|プレビュー|3|0|1|あり|なし|
|公開確認の取消|3|0|1|あり|なし|
|下書きを保存|3|1|1|あり|なし|
|公開申請を確定|4|1|2|あり|あり|

SQLiteのレコード種別は単一の entries 表上の論理区分。S3利用時の本文保存先は revisions/{revision} で、この試験は同じ Objects.save のローカル保存分岐を検査する。実AWSへの書込実績ではない。

未照合：他の編集操作や通信失敗時の分岐はこの区間検査に含まない。添付取得の閲覧権限境界は別節で検査する。

## 添付取得と閲覧承認取消後の画面・通信・確定状態（QA-111）

同じ画面・同じ文書版の添付取得を、閲覧承認の取消前後で比較する。合成ブラウザーと実HTTP、SQLite確定文書・版・本文の独立読出しを照合。

| 操作 | APIと照会条件 | 応答 | ダウンロード開始 | 文書・版・本文 |
|---|---|---|---|---|
|承認された閲覧者の添付取得| GET /api/documents/{key}/attachments/{name} revision=<revision>&workspace=false|200|1件・内容一致|不変|
|閲覧承認を取り消した後の同じ取得| GET /api/documents/{key}/attachments/{name} revision=<revision>&workspace=false|404|0件・本文漏えいなし|不変|
明示した操作区間に余分なHTTP要求がある場合や、対象版を取り違えた場合は失敗。実AWS・OSでの保存完了は検証範囲外。

## 管理・公開・通知の追加操作区間（QA-112）

| 操作区間 | 画面 | 全通信（件数） | 確定行の差分 | 本文オブジェクト |
|---|---|---|---|---|
|公開履歴の読込|workspace|GET /api/documents/{key}/versions 200  ×1|不変|不変|
|承認経路の試行|workspace|POST /api/documents/{key}/approval-preview 200  ×1|不変|不変|
|古い文書設定の保存拒否|workspace|PUT /api/documents/{key}/settings 409  ×1|不変|不変|
|文書設定の更新|workspace|GET /api/catalog 200  ×1、GET /api/catalog 200 view=workspace&number=1 ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、PUT /api/documents/{key}/settings 200  ×1|U doc、U group、U policy|不変|
|掲載停止の取消|workspace|通信なし|不変|不変|
|掲載停止の確定|workspace|GET /api/catalog 200  ×1、GET /api/catalog 200 view=workspace&number=1 ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/documents/{key}/publication 200  ×1|C audit、C audit-trace、U doc、U group、U policy|不変|
|監査要求ID不正・送信拒否|activity|通信なし|不変|不変|
|監査記録の検索・検索票取得|activity|GET /api/audit-records 200 document=<document>&page=1&limit=20 ×1|不変|不変|
|同じ監査検索票で記録出力|activity|POST /api/audit-export 200 document=<document>&as_of=<time>&snapshot=<snapshot> ×1|C audit-export|不変|
|周知先の確認|notices|POST /api/bulletins 200  ×1|不変|不変|
|確認後に宛先変更・送信拒否|notices|POST /api/bulletins 409  ×1|不変|不変|
|周知の確定|notices|GET /api/messages 200  ×1、POST /api/bulletins 200  ×1|C bulletin|不変|
|本人の通知を既読にする|notices|PUT /api/messages/{key}/read 200  ×1|C read-receipt|不変|
|古い組織設定の保存拒否|organization|PUT /api/groups/{key} 409  ×1|不変|不変|
|組織設定の更新|organization|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、PUT /api/groups/{key} 200  ×1|U group|不変|
|合成利用者の招待|organization|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、POST /api/invitations 201  ×1|C profile|不変|
|招待済み利用者との競合|organization|POST /api/invitations 409  ×1|不変|不変|

招待は合成Lambda応答境界だけを置換し、実HTTP、認可、登録済みとの競合、SQLiteのprofile行は実測する。実Cognito作成・メール送信は行わない。

## 読者の検索・本文・引用・個人棚（QA-125）

同じ合成文書を承認待ちから最終承認後まで操作し、HTTP全通信区間、同一版・節・本文、SQLiteの物理版・監査索引、棚の本人・対象IDと確定行を照合。原本オブジェクトは不変。実AWS・実モデルでの応答は未検証。

| 操作区間 | 全HTTP通信（手動・自動） | 確定行の差分 |
|---|---|---|
|文書検索（権限外・未承認版を除外）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・POST /api/search → 200×1|なし|
|検索結果から旧公開版を閲覧|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/documents/{key}?source=検索 → 200×1|C audit、C audit-trace|
|旧公開版を本人のお気に入りに追加|PUT /api/shelf/{key} → 200×1|C favorite、U doc、U group、U policy|
|改訂の承認待ちに旧公開版を質問|POST /api/answers → 200×1|C audit、C audit-trace|
|旧公開版の引用箇所を表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・GET /api/documents/{key}?revision=<revision> → 200×1|C audit、C audit-trace|
|最終承認後に旧引用を拒否・一覧のみ復帰|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・GET /api/documents/{key}?revision=<revision> → 404×1・GET /api/catalog?number=1 → 200×1|なし|
|一覧から対象スペースを選んで該当新版の行を表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?number=1&metadata=&space=<group> → 200×1|なし|
|対象スペースの一覧から新版の本文を表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/documents/{key} → 200×1|C audit、C audit-trace|
|最終承認後の新版を質問|POST /api/answers → 200×1|C audit、C audit-trace|
|新版の同一節を強調表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・GET /api/documents/{key}?revision=<revision> → 200×1|C audit、C audit-trace|
|本人の棚と現在の公開版を表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・GET /api/shelf?kind=お気に入り → 200×1|なし|
|本人の棚からお気に入りを解除|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・PUT /api/shelf/{key} → 200×1・GET /api/shelf?kind=お気に入り → 200×1|D favorite、U doc、U group、U policy|

## 閲覧申請の作成・承認・失効・再申請・取下げ（QA-124）

同一文書と申請者を用い、閲覧者・承認担当・提供者の実操作による通信全件とSQLを比較する。再申請の旧申請履歴、差戻し理由、監査索引、競合防止用行、本文不変を合成SQLiteで独立読出しする。

| 操作区間 | 担当 | 自動読込・手動送信（件数） | 確定世代 | 状態 | 本人の文書取得 | 確定行の種別 |
|---|---|---|---:|---|---:|---|
|access-apply|reader|GET /api/access-requests 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/documents/{key}/access-requests 201  ×1|1|承認待ち|404|C access、C audit、C audit-trace、U doc、U group、U group、U policy|
|access-approve|reviewer|GET /api/access-requests 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/access-requests/{key}/votes 200  ×1|2|承認済み|200|C audit、C audit-trace、U access、U doc、U group、U group、U policy|
|access-revoke|writer|GET /api/access-requests 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/access-requests/{key}/revocation 200  ×1|3|取消済み|404|C audit、C audit-trace、U access、U doc、U group、U group、U policy|
|access-reapply-revoked|reader|GET /api/access-requests 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/documents/{key}/access-requests 201  ×1|4|承認待ち|404|C access-history、C audit、C audit-trace、U access、U doc、U group、U group、U policy|
|access-reject|reviewer|GET /api/access-requests 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/access-requests/{key}/votes 200  ×1|5|差戻し|404|C audit、C audit-trace、C decision、U access、U doc、U group、U group、U policy|
|access-reapply-rejected|reader|GET /api/access-requests 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/documents/{key}/access-requests 201  ×1|6|承認待ち|404|C access-history、C audit、C audit-trace、U access、U doc、U group、U group、U policy|
|access-withdraw|reader|GET /api/access-requests 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/access-requests/{key}/withdrawal 200  ×1|7|取下げ|404|C audit、C audit-trace、U access、U doc、U group、U group、U policy|
|access-stale-vote|reviewer|GET /api/access-requests 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、POST /api/access-requests/{key}/votes 409  ×1|7|取下げ|404|不変|
古い画面の承認は409、再取得で取下げ済みを表示し確定行と原本を変更しない。実AWS接続・本番DBへの書込みは行わない。

## 執筆者・審査担当者の追加操作区間（QA-129）

合成ブラウザーで個人下書き復元・属性付き申請・差戻し・取下げ・受付と再公開・最終承認を実行。全通信、確定原本・対象版・監査索引・閲覧承認を独立照合する。旧公開版は最終承認まで不変。著者の自己承認ボタン・審査者の取下げボタンは表示せず、一般読者の直接取下げ拒否後も保存不変。旧版の公開履歴を選択復元するUI/APIは未実装であり、個人下書き復元との混同はしない。実AWSへのキュー配送は対象外。

| 操作区間 | 全HTTP通信（手動・自動） | 確定行の差分 | 新しい本文 |
|---|---|---|---:|
|自分の作業を読み込む（個人下書き・属性・改訂理由）|なし|なし|0|
|属性付き改訂の公開申請|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/revisions → 201×1|C audit、C audit-trace、C rev、U doc、U group、U group、U policy|1|
|審査担当者が理由付き差戻し|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/votes → 200×1|C audit、C audit-trace、C decision、U doc、U group、U group、U policy、U rev|0|
|差戻し後の古い取下げ操作を拒否|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/withdrawal → 409×1|なし|0|
|執筆者本人による公開申請の取下げ|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/withdrawal → 200×1|C audit、C audit-trace、U doc、U group、U group、U policy、U rev|0|
|受付停止（既存閲覧承認は維持）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/publication → 200×1|C audit、C audit-trace、U doc、U group、U group、U policy|0|
|掲載停止後の再公開（旧閲覧承認は復活しない）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/publication → 200×1|C audit、C audit-trace、U doc、U group、U group、U policy|0|
|受付再開（閲覧承認は復活しない）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/publication → 200×1|C audit、C audit-trace、U doc、U group、U group、U policy|0|
|最終承認と新版切替（outboxと承認・公開監査を確定）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/votes → 200×1|C audit、C audit、C audit-trace、C audit-trace、C outbox、U doc、U group、U group、U policy、U rev|0|

## 本人プロフィール・名簿・全体設定・組織削除の操作区間（QA-131）

合成利用者で本人プロフィールの保存・競合・連絡先確認、合成管理者で名簿の頁、メタデータの世代競合、全体の承認経路、削除影響の確認・取消・確定を操作する。ブラウザーの要求全件、実SQL、SQLite確定物理行、再取得と原本不変を照合する。

| 操作区間 | 画面 | 全通信 | 確定行差分 |
|---|---|---|---|
|profile-open-first|organization|GET /api/profile 200  ×1|不変|
|profile-open-second|organization|GET /api/profile 200  ×1|不変|
|profile-update|organization|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、PUT /api/profile 200  ×1|U profile|
|profile-stale|organization|PUT /api/profile 409  ×1|不変|
|profile-reopen|organization|GET /api/profile 200  ×1|不変|
|profile-contact-cancel|organization||不変|
|profile-contact|organization|GET /api/profile 200 contact=true ×1|不変|
|roster-first|organization|GET /api/groups/{key}/members 200 offset=0&limit=21 ×1|不変|
|roster-next|organization|GET /api/groups/{key}/members 200 offset=20&limit=21 ×1|不変|
|field-create|settings|GET /api/approval-policy 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、PUT /api/metadata/{key} 200  ×1|C field|
|field-stale|settings|PUT /api/metadata/{key} 409  ×1|不変|
|field-update|settings|GET /api/approval-policy 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、PUT /api/metadata/{key} 200  ×1|U field|
|policy-save|settings|GET /api/approval-policy 200  ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、PUT /api/approval-policy 200  ×1|U policy|
|org-preview|organization|POST /api/organization-changes/preview 200  ×1|不変|
|org-cancel|organization|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1|不変|
|org-confirm|organization|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、POST /api/organization-changes 200  ×1|C org-audit、D group、U governance|
連絡先は検証済み合成境界で取得しDBには保存しない。本番・実AWSには接続しない。削除は専用の参照なし合成組織のみ。全体承認経路は試験後に復元する。

## 画面ソースからAPI・認可への逆引き

画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。
実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同一とみなさない。
作成確定後の復帰では、同じ文書の詳細・個人下書きを取得してからURLを確定する。通常遷移の自動読込と区別し、復帰で作成要求を再送しない。

| 画面／入口 | 起点 | ソース | API | 権限 | 応答の使用先 | 分岐 |
|---|---|---|---|---|---|---|
|メタデータ・承認設定|手動送信|governance_ui.py:161 save_field|[PUT /api/metadata/{key}](apis/configure_metadata_api_metadata__key__put.md)|管理者|式／戻り値不使用|—|
|メタデータ・承認設定|手動送信|governance_ui.py:170 save_policy|[PUT /api/approval-policy](apis/set_policy_api_approval_policy_put.md)|管理者|式／戻り値不使用|—|
|メタデータ・承認設定|画面遷移時の自動読込|ui.py:918 visit|[GET /api/approval-policy](apis/approval_policy_api_approval_policy_get.md)|管理者|next_page['policy']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定') and page == 'メタデータ・承認設定'|
|レビュー|参照する版の候補再検索|review_ui.py:25 load_candidates|[POST /api/search](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|candidates[check]|—|
|レビュー|手動読込|review_ui.py:91 replay|[GET /api/reviews/{key}](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|state['result']|—|
|レビュー|手動送信|review_ui.py:18 approve|[POST /api/rules/{key}/approve](apis/approve_rule_api_rules__key__approve_post.md)|規程作成者以外のプロジェクトリーダー|式／戻り値不使用|—|
|レビュー|手動送信|review_ui.py:77 evaluate|[POST /api/rules/{key}/reviews](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|state['result']|—|
|レビュー|手動送信|review_ui.py:9 propose|[POST /api/rules](apis/new_rule_api_rules_post.md)|プロジェクト所属者|式／戻り値不使用|—|
|レビュー|画面遷移時の自動読込|ui.py:877 visit|[GET /api/rules](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|next_page['rules']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and page == 'レビュー'|
|全画面共通|初期認証・自動読込|app.py:851 start|[GET /api/me](apis/me_api_me_get.md)|認証した本人|state['me']|bind_session()|
|全画面共通|画面遷移時の自動読込|ui.py:735 visit|[GET /api/groups](apis/groups_api_groups_get.md)|本人に表示可能な所属先|(me, groups)|—|
|全画面共通|画面遷移時の自動読込|ui.py:735 visit|[GET /api/me](apis/me_api_me_get.md)|認証した本人|(me, groups)|—|
|全画面共通|画面遷移時の自動読込|ui.py:740 visit|[GET /api/catalog](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|catalog|supported|
|全画面共通|画面遷移時の自動読込|ui.py:743 visit|[GET /api/catalog](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|section_page|supported and paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))|
|全画面共通|画面遷移時の自動読込|ui.py:784 visit|[GET /api/catalog](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|catalog|citation and supported|
|公開通知|手動確認|app.py:641 preview_message|[POST /api/bulletins](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|preview|—|
|公開通知|手動読込・復帰時自動読込|app.py:632 open_messages|[GET /api/messages](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|feed|—|
|公開通知|手動送信|app.py:636 read_notice|[PUT /api/messages/{key}/read](apis/read_message_api_messages__key__read_put.md)|本人に現在表示できる通知だけ|state['feed']|—|
|公開通知|手動送信|app.py:646 publish_message|[POST /api/bulletins](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|式／戻り値不使用|—|
|公開通知|画面遷移時の自動読込|ui.py:869 visit|[GET /api/notices](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|公開通知|画面遷移時の自動読込|ui.py:871 visit|[GET /api/messages](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|next_page['feed']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|操作履歴|手動読込|app.py:117 show_event|[GET /api/activity/{trace}](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|state['history_detail']|—|
|操作履歴|手動送信後の再読込|app.py:149 update_ticket|[POST /api/inquiry-threads/{key}](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|accepted|—|
|操作履歴|手動送信後の再読込|app.py:152 update_ticket|[GET /api/inquiry-threads](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|state['inquiries']|—|
|操作履歴|手動送信後の再読込|app.py:179 update_ticket|[GET /api/inquiry-threads](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|state['inquiries']|—|
|操作履歴|画面遷移時の自動読込|ui.py:884 visit|[GET /api/activity](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|history_rows|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and not (scope not in ('self', 'organization') or (scope == 'organization' and (not (me['admin'] or me['auditor']))))|
|操作履歴|画面遷移時の自動読込|ui.py:893 visit|[GET /api/inquiry-threads](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|inquiries|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|文書|手動送信|app.py:584 shelf_change|[PUT /api/shelf/{key}](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|式／戻り値不使用|—|
|文書|手動送信|reader_ai.py:40 ask_reader|[POST /api/answers](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|result|—|
|文書|手動送信・別画面|governance_ui.py:24 apply_access|[POST /api/documents/{key}/access-requests](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|式／戻り値不使用|—|
|文書|画面遷移時の自動読込|ui.py:842 visit|[GET /api/shelf](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|candidates|not (page not in [p for pages in sections.values() for p in pages]) and page == '文書' and (not key) and not (plain) and shelf in ('お気に入り', '最近')|
|文書|表紙の自動読込|reader.py:23 fill_cover|[GET /api/documents/{key}/attachments/{name}](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|raw|—|
|文書|詳細・引用への遷移時読込|ui.py:686 public_document|[GET /api/documents/{key}](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|view|—|
|文書・全画面の検索欄|検索・画面遷移中読込|ui.py:674 document_hits|[POST /api/search](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|hits|—|
|文書・編集・承認|手動取得・提出時再取得|attachment_download.py:12 fetch_attachment|[GET /api/documents/{key}/attachments/{name}](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|return|—|
|組織|手動確認|workspace.py:1160 preview_admin_change|[POST /api/organization-changes/preview](apis/preview_change_api_organization_changes_preview_post.md)|管理者|impact|—|
|組織|手動読込|workspace.py:1145 show_roster|[GET /api/groups/{key}/members](apis/group_members_api_groups__key__members_get.md)|管理者、所属者または所属先の管理担当|state['roster']|—|
|組織|手動読込|workspace.py:1266 load_profile|[GET /api/profile](apis/my_profile_api_profile_get.md)|利用中の本人の氏名と表示名、明示取得時の確認済み連絡先|state['profile']|—|
|組織|手動送信|workspace.py:1135 save_group|[POST /api/groups](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|式／戻り値不使用|—|
|組織|手動送信|workspace.py:1135 save_group|[PUT /api/groups/{key}](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|式／戻り値不使用|—|
|組織|手動送信|workspace.py:1150 invite_person|[POST /api/invitations](apis/invite_member_api_invitations_post.md)|管理者|式／戻り値不使用|—|
|組織|手動送信|workspace.py:1167 commit_admin_change|[POST /api/organization-changes](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|式／戻り値不使用|—|
|組織|手動送信|workspace.py:1171 commit_admin_change|[POST /api/organization-changes/preview](apis/preview_change_api_organization_changes_preview_post.md)|管理者|state['change_preview']|—|
|組織|手動送信|workspace.py:1286 save_profile|[PUT /api/profile](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|式／戻り値不使用|—|
|組織|本人の確認済み連絡先を手動読込|workspace.py:1277 load_profile_contact|[GET /api/profile](apis/my_profile_api_profile_get.md)|利用中の本人の氏名と表示名、明示取得時の確認済み連絡先|state['profile']|—|
|組織・メタデータ・承認設定|画面遷移時の自動読込|ui.py:916 visit|[GET /api/metadata](apis/metadata_api_metadata_get.md)|認証済み利用者|next_page['fields']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定')|
|編集・承認|手動確認|workspace.py:769 try_approval_route|[POST /api/documents/{key}/approval-preview](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|result|—|
|編集・承認|手動確認・送信|workspace.py:128 settings|[POST /api/documents/{key}/approval-preview](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|式／戻り値不使用|any((isinstance(stage, dict) for name in ('steps', 'access_steps') for stage in proposed[name]))|
|編集・承認|手動確認・送信|workspace.py:135 settings|[PUT /api/documents/{key}/settings](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|式／戻り値不使用|—|
|編集・承認|手動読込|workspace.py:490 show_versions|[GET /api/documents/{key}/versions](apis/public_history_api_documents__key__versions_get.md)|編集担当、確定した公開版のみ|state['versions']|—|
|編集・承認|手動送信|workspace.py:361 save|[POST /api/documents/{key}/revisions](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|式／戻り値不使用|—|
|編集・承認|手動送信|workspace.py:405 keep_personal|[PUT /api/documents/{key}/personal-draft](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|state['personal']|—|
|編集・承認|手動送信|workspace.py:506 change_publication|[POST /api/documents/{key}/publication](apis/publication_control_api_documents__key__publication_post.md)|文書の管理担当|式／戻り値不使用|—|
|編集・承認|手動送信|workspace.py:515 withdraw_submission|[POST /api/documents/{key}/withdrawal](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|式／戻り値不使用|—|
|編集・承認|手動送信|workspace.py:538 vote|[POST /api/documents/{key}/votes](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|式／戻り値不使用|—|
|編集・承認|文書作成・Markdown取込の手動送信、確定後は再送しない|workspace.py:84 created_document|[POST /api/documents](apis/doc_new_api_documents_post.md)|プロジェクト所属者|obj|—|
|編集・承認|画面遷移時の自動読込・作成確定後に同じ文書を開く復帰|ui.py:978 visit.load_detail|[GET /api/documents/{key}](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|view|key and (not destination['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and not (not row['revision'])|
|編集・承認|画面遷移時の自動読込・作成確定後に同じ文書を開く復帰|ui.py:983 visit.load_detail|[GET /api/documents/{key}/personal-draft](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|destination['personal']|key and (not destination['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and destination['view'].get('editable', True)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|ui.py:750 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|work|supported and not (paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))) and page == '編集・承認'|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|ui.py:755 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|work|supported and not (paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))) and not (page == '編集・承認') and page == '操作履歴' and params.get('board')|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|ui.py:757 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|(public, work)|not (supported)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|ui.py:757 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|(public, work)|not (supported)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|ui.py:786 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|(public, work)|citation and not (supported)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|ui.py:786 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|(public, work)|citation and not (supported)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|ui.py:875 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and page == '閲覧状況'|
|質問|手動送信|app.py:107 ask|[POST /api/answers](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|state['result']|—|
|質問・文書・操作履歴|手動送信・別画面|app.py:121 contact_operations|[POST /api/activity/{trace}/inquiries](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|式／戻り値不使用|—|
|閲覧状況|手動読込|app.py:327 stats|[GET /api/documents/{key}/audit](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|data|—|
|閲覧状況|手動読込|app.py:327 stats|[GET /api/documents/{key}/metrics](apis/metrics_api_documents__key__metrics_get.md)|所属内の監査担当・管理者または文書の所有者|data|—|
|閲覧状況|手動読込|app.py:359 summarize|[GET /api/usage](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|state['usage']|—|
|閲覧状況・操作履歴|同じ検索票による手動出力|app.py:407 audit_download|[POST /api/audit-export](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|rows|—|
|閲覧状況・操作履歴|手動検索・同検索のページ読込|app.py:388 audit_search|[GET /api/audit-records](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|state['audit_view']|—|
|閲覧申請|手動送信|governance_ui.py:41 withdraw_access|[POST /api/access-requests/{key}/withdrawal](apis/withdraw_access_api_access_requests__key__withdrawal_post.md)|現在も閲覧対象である申請者本人、承認待ちの世代のみ|式／戻り値不使用|—|
|閲覧申請|手動送信|governance_ui.py:51 vote_access|[POST /api/access-requests/{key}/votes](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|式／戻り値不使用|—|
|閲覧申請|手動送信|governance_ui.py:79 revoke|[POST /api/access-requests/{key}/revocation](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|式／戻り値不使用|—|
|閲覧申請・操作履歴|画面遷移時の自動読込|ui.py:894 visit|[GET /api/access-requests](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|access_work|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|閲覧申請・操作履歴|画面遷移時の自動読込|ui.py:914 visit|[GET /api/access-requests](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|next_page['requests']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and page == '閲覧申請'|

### APIから画面起点を探す

| API | コード上の画面起点 | 実通信の成功・失敗 |
|---|---|---|
|GET /api/access-requests|閲覧申請・操作履歴|activity-history:200、documents:200、questions:200、requests:200、workspace:200|
|GET /api/activity|操作履歴|activity-history:200、requests:200|
|GET /api/activity/{trace}|操作履歴|activity-history:200|
|GET /api/approval-policy|メタデータ・承認設定|activity:200、documents:200、organization:200、settings:200|
|GET /api/audit-records|閲覧状況・操作履歴|activity-history:200、activity:200|
|GET /api/catalog|全画面共通|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|
|GET /api/documents|編集・承認・閲覧状況／旧APIの全画面互換|activity-history:200、documents:200、workspace:200|
|GET /api/documents/{key}|文書、編集・承認|documents:200、documents:404、workspace:200|
|GET /api/documents/{key}/attachments/{name}|文書、文書・編集・承認|documents:200、documents:404、workspace:200|
|GET /api/documents/{key}/audit|閲覧状況|activity:200|
|GET /api/documents/{key}/metrics|閲覧状況|activity:200|
|GET /api/documents/{key}/personal-draft|編集・承認|documents:200、workspace:200|
|GET /api/documents/{key}/versions|編集・承認|workspace:200|
|GET /api/groups|全画面共通|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|
|GET /api/groups/{key}/members|組織|organization:200|
|GET /api/inquiry-threads|操作履歴|activity-history:200|
|GET /api/me|全画面共通|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|
|GET /api/messages|公開通知|notices:200、requests:200|
|GET /api/metadata|組織・メタデータ・承認設定|activity-history:200、activity:200、documents:200、notices:200、organization:200、questions:200、settings:200|
|GET /api/notices|公開通知|notices:200、requests:200|
|GET /api/profile|組織|organization:200|
|GET /api/reviews/{key}|レビュー|reviews:200、reviews:404|
|GET /api/rules|レビュー|reviews:200、workspace:200|
|GET /api/shelf|文書|documents:200|
|GET /api/usage|閲覧状況|activity:200|
|POST /api/access-requests/{key}/revocation|閲覧申請|requests:200|
|POST /api/access-requests/{key}/votes|閲覧申請|requests:200、requests:409|
|POST /api/access-requests/{key}/withdrawal|閲覧申請|requests:200|
|POST /api/activity/{trace}/inquiries|質問・文書・操作履歴|activity-history:200、questions:200|
|POST /api/answers|文書、質問|documents:200、questions:200|
|POST /api/audit-export|閲覧状況・操作履歴|activity-history:200、activity-history:409、activity:200|
|POST /api/bulletins|公開通知|notices:200、notices:409|
|POST /api/documents|編集・承認|documents:201、workspace:201|
|POST /api/documents/{key}/access-requests|文書|documents:201、requests:201|
|POST /api/documents/{key}/approval-preview|編集・承認|workspace:200|
|POST /api/documents/{key}/publication|編集・承認|workspace:200|
|POST /api/documents/{key}/revisions|編集・承認|documents:201、workspace:201、workspace:422|
|POST /api/documents/{key}/votes|編集・承認|workspace:200、workspace:409|
|POST /api/documents/{key}/withdrawal|編集・承認|workspace:200、workspace:409|
|POST /api/groups|組織|documents:201、organization:201|
|POST /api/inquiry-threads/{key}|操作履歴|activity-history:200|
|POST /api/invitations|組織|organization:201、organization:409|
|POST /api/organization-changes|組織|organization:200、organization:409|
|POST /api/organization-changes/preview|組織|organization:200|
|POST /api/rules|レビュー|reviews:201|
|POST /api/rules/{key}/approve|レビュー|reviews:200|
|POST /api/rules/{key}/reviews|レビュー|reviews:201、reviews:422|
|POST /api/search|レビュー、文書・全画面の検索欄|activity-history:200、documents:200、reviews:200|
|PUT /api/approval-policy|メタデータ・承認設定|documents:200、settings:200|
|PUT /api/documents/{key}/personal-draft|編集・承認|workspace:200|
|PUT /api/documents/{key}/settings|編集・承認|workspace:200、workspace:409|
|PUT /api/groups/{key}|組織|organization:200、organization:409|
|PUT /api/messages/{key}/read|公開通知|notices:200|
|PUT /api/metadata/{key}|メタデータ・承認設定|settings:200、settings:409|
|PUT /api/profile|組織|organization:200、organization:403、organization:409|
|PUT /api/shelf/{key}|文書|documents:200|

画面起点が明示された成功通信：56/56 API経路。準備要求と画面ラベルのない通信は成功数に含めない。

### 権限条件から画面起点を探す

- プロジェクトリーダー、承認済みの規程：レビュー
- プロジェクト所属者：レビュー、編集・承認
- プロジェクト所属者、根拠の閲覧権限：レビュー
- 公開対象に含まれる閲覧申請者：文書
- 公開対象内の承認管理者：閲覧申請
- 利用中の本人、読込時と同じ世代のみ：組織
- 利用中の本人の氏名と表示名、明示取得時の確認済み連絡先：組織
- 当該組織に現在所属する管理者・監査担当のみ：閲覧状況・操作履歴
- 当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合：閲覧状況・操作履歴
- 所属内の監査担当・管理者：閲覧状況
- 所属内の監査担当・管理者または文書の所有者：閲覧状況
- 文書の管理担当：編集・承認
- 文書の管理担当本人、他の申請者は管理者だけが試行可能：編集・承認
- 文書の編集担当：編集・承認
- 本人、現在の公開版を閲覧可能な場合のみ：文書
- 本人が閲覧できる公開版：公開通知
- 本人が閲覧できる公開版の節：レビュー、文書・全画面の検索欄
- 本人が閲覧できる公開版の節からの引用：文書、質問
- 本人が閲覧できる公開版または作業版：編集・承認・閲覧状況／旧APIの全画面互換
- 本人が閲覧できる公開版または作業版、節を含む：文書、編集・承認
- 本人に公開された文書の一覧・現在の引用資格の範囲のみ：全画面共通
- 本人に現在表示できる通知だけ：公開通知
- 本人に表示可能な所属先：全画面共通
- 本人の完了確認と、運営管理者の引受・引継・担当中の回答：操作履歴
- 本人の履歴・お気に入りのうち現在も閲覧可能な文書：文書
- 本人または所属内の監査担当・管理者：操作履歴
- 本人・運営担当者。回答と経緯は本人または現在の担当者のみ：操作履歴
- 添付を含む版の閲覧権限：文書、文書・編集・承認
- 現在の所属と要対応状況に応じた本人の通知：公開通知
- 現在も参照できる本人または組織の履歴：操作履歴
- 現在も参照できる要求IDの問い合わせ：質問・文書・操作履歴
- 現在も編集権を持つ提出者本人、承認待ちの版のみ：編集・承認
- 現在も閲覧対象である申請者本人、承認待ちの世代のみ：閲覧申請
- 現在段の担当者、自己承認不可：編集・承認、閲覧申請
- 現在編集できる本人、同一世代のみ：編集・承認
- 現在編集できる本人のみ：編集・承認
- 申請者または対象の承認担当：閲覧申請・操作履歴
- 管理者：メタデータ・承認設定、組織
- 管理者、影響確認の受領票が必要：組織
- 管理者、所属者または所属先の管理担当：組織
- 管理者、送信時に宛先の再照合が必要：公開通知
- 管理者または所属先のリーダー：組織
- 編集担当、確定した公開版のみ：編集・承認
- 規程のプロジェクト所属者：レビュー
- 規程作成者以外のプロジェクトリーダー：レビュー
- 設定種別・親所属の作成条件を満たす利用者：組織
- 認証した本人：全画面共通
- 認証済み利用者：組織・メタデータ・承認設定
- 閲覧できる公開文書の所有者または所属の監査担当：閲覧状況

### 画面に直接結び付かない経路

- GET /api/inquiries：従来の運営問い合わせ受信API。画面は状態・回答を含む inquiry-threads を利用する。API直接の受入試験を維持。
- 認証画面：session.login・callback・logout は Cognito への遷移と /login/session の登録・削除。OpenAPI業務経路とは区別する。
- 非同期処理・DB移行： [CRUD](crud.md) と [デプロイ構成・AWS処理](infrastructure.md) を参照する。画面クリックを直接の呼出し元としない。
- API直接の全経路と確定物理行・SQLの照合は [受入証跡一覧](evidence.md) の QA-114 を参照する。これは画面操作の実測とは別であり、画面未観測を補完済みとはしない。
- 判定範囲：全通信呼出しの静的対応に対し、画面操作ごとの完全な通信区間照合は別節 QA-046・QA-111・QA-112・QA-124・QA-125・QA-129・QA-131 の執筆6区間・添付取得2区間・管理17区間・閲覧申請8区間・読者12区間・執筆審査追加9区間・構成管理9区間・本人プロフィール7区間に限る。他の操作は実通信の記録があっても完全な区間照合ではない。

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
|app.py:73|guides|t.a|—|—|—|
|app.py:82|guides|link|page + 'を開く'|arguments=address(page)|—|
|app.py:206|task_board|link|f'{label}（{count}）'|arguments=address('操作履歴', board=label, pending=pending)|—|
|app.py:226|task_board|link|row['title']|arguments=address('閲覧申請' if kind == '閲覧承認' else '編集・承認', row['id'])|kind != '問い合わせ'|
|app.py:238|task_board|field|'reply-' + row['id']|arguments='回答'|action == '回答'|
|app.py:253|task_board|button|label|arguments=update_ticket, row|—|
|app.py:265|task_board|link|str(n)|arguments=address('操作履歴', board=selection, p=n, pending=pending)|last > 1 and 1 <= n <= last|
|app.py:269|activity_page|button|'自分のタスクを開く'|arguments=show_inquiries|—|
|app.py:271|activity_page|link|'自分の履歴'|arguments=address('操作履歴')、id='activity-history-link'|—|
|app.py:273|activity_page|link|'所属組織の監査'|arguments=address('操作履歴', scope='organization')|state['me']['auditor'] or state['me']['admin']|
|app.py:283|activity_page|button|'この要求IDで運営に問い合わせる'|arguments=contact_operations, rows[0]['trace']|rows|
|app.py:289|activity_page|button|'操作の詳細'|arguments=show_event, event['trace']|event['trace'] and rows is None|
|app.py:293|activity_page|button|'問い合わせ受付一覧'|arguments=show_inquiries|state['me']['admin']|
|app.py:432|audit_panel|t.input|'audit-' + key|id='audit-' + key、type='date'、value=filters.get(key, '')|—|
|app.py:434|audit_panel|field|'audit-' + key|arguments=label, filters.get(key, '')|—|
|app.py:436|audit_panel|button|'監査記録を検索'|arguments=audit_search|—|
|app.py:437|audit_panel|button|'監査記録を出力'|arguments=audit_download|—|
|app.py:477|audit_panel|button|'前の監査ページ'|arguments=audit_search, current['page'] - 1|current['page'] > 1|
|app.py:484|audit_panel|button|'次の監査ページ'|arguments=audit_search, current['page'] + 1|current['page'] < current['pages']|
|app.py:496|dashboard|t.button|f'直近{days}日'|on_click=lambda _, d=days: period_preset(d)、type='button'|—|
|app.py:502|dashboard|t.input|'period-' + key|id='period-' + key、type='date'、value=state.get('period', {}).get(key, '')|—|
|app.py:503|dashboard|button|'文書横断で集計'|arguments=summarize|—|
|app.py:578|dashboard|button|'集計'|arguments=stats, row|—|
|app.py:580|dashboard|button|'閲覧明細'|arguments=stats, row|state['me']['auditor']|
|app.py:609|list_page|link|label|arguments=address('文書', tag=state['metadata_filter'], q=state['query'], p=target, shelf=state.get('shelf'), space=state.get('space'))|last > 1 and 1 <= target <= last|
|app.py:653|notifications|button|'未読と要対応を確認'|arguments=open_messages|—|
|app.py:662|notifications|link|'対応する'|arguments=address('操作履歴', board='すべて')|(feed := state.get('feed')) and row['action']|
|app.py:664|notifications|link|'公開版へ'|arguments=address('文書', row['target'])|(feed := state.get('feed')) and not (row['action']) and row['kind'] == '公開'|
|app.py:666|notifications|button|'既読にする'|arguments=read_notice, row['id']|(feed := state.get('feed')) and not row['read']|
|app.py:676|notifications|button|'この対象へ送信'|arguments=publish_message, body|(proposal := state.get('bulletin'))|
|app.py:677|notifications|button|'送信せず戻る'|arguments=visit, address('公開通知')|(proposal := state.get('bulletin'))|
|app.py:681|notifications|choices|'audience-id'|arguments='対象', [(g['id'], g['kind'] + ' ・ ' + g['name']) for g in state['groups'] if g['kind'] in ('部署', 'プロジェクト')]|not ((proposal := state.get('bulletin')))|
|app.py:690|notifications|field|'bulletin-title'|arguments='周知内容'|not ((proposal := state.get('bulletin')))|
|app.py:691|notifications|button|'対象と内容を確認'|arguments=preview_message|not ((proposal := state.get('bulletin')))|
|app.py:697|documents|link|'一覧に戻る'|arguments=state.get('list_url') or address(page)|(view := state['view'])|
|app.py:698|documents|button|'お気に入りに追加'|arguments=shelf_change, view['document']|(view := state['view'])|
|app.py:699|documents|button|'文書名とリンクをコピー'|arguments=copy_link, view['title']|(view := state['view'])|
|app.py:708|documents|link|label|arguments=address('文書', shelf=select, space=state.get('space'))|page == '文書'|
|app.py:712|documents|field|'search'|arguments='文書名・本文を検索', state['query']|page == '文書'|
|app.py:714|documents|choices|'metadata-filter'|arguments='メタデータ', tags|page == '文書' and tags|
|app.py:715|documents|button|'検索'|arguments=filter_documents|page == '文書'|
|app.py:722|documents|link|'検索条件を解除'|arguments=address('文書', shelf=state.get('shelf'), space=state.get('space'))|page == '文書' and not rows and has_filters or state.get('space') and has_filters|
|app.py:725|documents|link|'操作ガイドを読む'|arguments=address('操作ガイド', role='閲覧する人')|page == '文書' and not rows and not (has_filters or state.get('space'))|
|app.py:729|documents|link|'文書を開く'|arguments=address('文書', hit['document'], source='検索')|page == '文書' and state['result'] is not None|
|app.py:735|documents|link|'最新の一覧を開く'|arguments=address('公開通知')|not (page == '文書') and state['cursor']|
|app.py:737|documents|link|'次の通知へ'|arguments=address('公開通知', after=rows[-1]['id'])|not (page == '文書') and len(state['docs']) > 10|
|app.py:740|documents|link|'文書一覧を開く'|arguments=address('文書')|not (page == '文書') and not rows|
|app.py:745|documents|button|'閲覧を申請'|arguments=apply_access, row['id']|row.get('requires_request')|
|app.py:747|documents|link|row['title']|arguments=address('文書', row['id'])|not (row.get('requires_request'))|
|app.py:750|documents|button|action|arguments=shelf_change, row['id']|not (row.get('requires_request')) and page == '文書' and state.get('shelf')|
|app.py:775|populate|button|'社内アカウントでログイン'|arguments=authenticate|not signed and state['config']|
|app.py:788|populate|link|'タスク一覧へ戻る'|arguments=state['board_return']|state.get('board_return')|
|app.py:790|populate|link|'作業版一覧へ戻る'|arguments=state['work_return']|not (state.get('board_return')) and state.get('work_return')|
|app.py:794|populate|link|'文書一覧を開く'|arguments=address('文書')|state.get('denied')|
|app.py:815|populate|field|'question'|arguments='公開文書への質問', state['query']、required=True|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:823|populate|button|'質問例を入力'|arguments=example_question|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:824|populate|button|'根拠を調べる'|arguments=ask|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:830|populate|link|'引用した版と節を開く'|arguments=address('文書', hit['document'], revision=hit['revision'], section=hit['section'])|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result'])|
|app.py:837|populate|button|'この回答について運営に問い合わせる'|arguments=contact_operations, result['request_id']|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result'])|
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
|governance_ui.py:206|configuration|button|'メタデータ項目を追加'|arguments=choose_field, {}|—|
|governance_ui.py:210|configuration|button|item['label'] + 'を設定'|arguments=choose_field, item|—|
|governance_ui.py:213|configuration|route_input|'publish-order'|arguments='公開承認順', state['policy']['steps']|—|
|governance_ui.py:214|configuration|route_input|'read-order'|arguments='閲覧承認順', state['policy']['access_steps']|—|
|governance_ui.py:216|configuration|button|'全体の経路を保存'|arguments=save_policy|—|
|intake_ui.py:206|import_form|t.input|'import-files'|id='import-files'、on_change=choose、type='file'|—|
|intake_ui.py:209|import_form|button|'取り込んで編集'|arguments=apply|—|
|intake_ui.py:229|draw_imported_files|t.input|f'import-file-{index}'|checked=True、id=f'import-file-{index}'、type='checkbox'|—|
|native_grid_ui.py:138|render|add(table)|—|aria_colcount=len(sheet['columns']) + 1、aria_label='表計算セル'、aria_rowcount=len(sheet['rows']) + 1、role='grid'|—|
|native_grid_ui.py:154|render|add(th)|''|role='columnheader'|—|
|native_grid_ui.py:156|render|add(th)|column_label(c)|role='columnheader'、scope='col'|—|
|native_grid_ui.py:158|render|add(button)|'↔'|None={'class': 'grid-resize'}、aria_label=f'{column_label(c)}列の幅を調整'、data_resize_axis='column'、data_resize_index=c、type='button'|—|
|native_grid_ui.py:172|render|add(th)|str(r + 1)|role='rowheader'、scope='row'|—|
|native_grid_ui.py:174|render|add(button)|'↕'|None={'class': 'grid-resize'}、aria_label=f'{r + 1}行の高さを調整'、data_resize_axis='row'、data_resize_index=r、type='button'|—|
|native_grid_ui.py:187|render|add(td)|displayed(item)|aria_colindex=c + 2、aria_label=f"{cell_label(r, c)} {displayed(item) or '空欄'}"、aria_selected=str(selected).lower()、data_grid_column=c、data_grid_row=r、role='gridcell'、tabindex=0 if (r, c) == grid.active else -1|—|
|native_grid_ui.py:226|handles|add(button)|—|None={'class': 'grid-range-handle ' + end}、aria_label='範囲の始点ハンドル' if end == 'anchor' else '範囲の終点ハンドル'、data_range_handle=end、tabindex=-1、type='button'|cell|
|native_grid_ui.py:436|controls|t.button|'拡大・標準を切り替える'|on_click=lambda _: node('native-grid-dialog').classList.toggle('native-grid-expanded')、type='button'|—|
|native_grid_ui.py:441|controls|t.button|'本文へ反映して戻る'|on_click=self.safe(lambda _: self.finish(True))、type='button'|—|
|native_grid_ui.py:442|controls|t.button|'表の編集を取消'|on_click=self.safe(lambda _: self.finish(False))、type='button'|—|
|native_grid_ui.py:444|controls|t.select|'grid-sheet'|id='grid-sheet'、on_change=self.safe(self.select_sheet)|—|
|native_grid_ui.py:448|controls|t.button|'タッチ範囲の終点を選択'|on_click=lambda _: setattr(self, 'extend_touch', True)、type='button'|—|
|native_grid_ui.py:452|controls|t.button|'範囲を' + label + 'へ'|on_click=lambda _, r=dr, c=dc: (self.grid.move(r, c, True), self.render())、type='button'|—|
|native_grid_ui.py:457|controls|t.button|'セルを編集'|on_click=self.safe(self.edit)、type='button'|—|
|native_grid_ui.py:458|controls|t.button|'選択セルを消去'|on_click=self.safe(lambda _: (self.grid.clear(), self.render()))、type='button'|—|
|native_grid_ui.py:463|controls|t.button|'行列・セルの操作を元に戻す'|on_click=self.safe(self.undo)、type='button'|—|
|native_grid_ui.py:476|controls|t.textarea|'grid-value'|id='grid-value'、on_compositionend=lambda _: setattr(self, 'composing', False)、on_compositionstart=lambda _: setattr(self, 'composing', True)、on_keydown=self.safe(self.editor_key)|—|
|native_grid_ui.py:483|controls|t.select|'grid-value-kind'|id='grid-value-kind'|—|
|native_grid_ui.py:486|controls|t.button|'セル入力を確定'|on_click=self.safe(lambda _: self.finish_cell())、type='button'|—|
|native_grid_ui.py:487|controls|t.button|'セル入力を取消'|on_click=self.cancel_cell、type='button'|—|
|native_grid_ui.py:498|controls|t.button|label + 'を' + name|on_click=self.operation(axis, action)、type='button'|—|
|native_grid_ui.py:500|controls|t.input|'grid-size-' + axis|id='grid-size-' + axis、type='number'、value=SIZES[axis]|—|
|native_grid_ui.py:501|controls|t.button|label + 'の寸法を設定'|on_click=self.axis_action(axis, 'resize')、type='button'|—|
|native_grid_ui.py:502|controls|t.button|label + 'を自動調整'|on_click=self.axis_action(axis, 'auto_size')、type='button'|—|
|native_grid_ui.py:504|controls|t.input|'grid-frozen-' + axis|id='grid-frozen-' + axis、type='number'、value=0|—|
|native_grid_ui.py:505|controls|t.button|label + 'の固定を設定'|on_click=self.axis_action(axis, 'freeze')、type='button'|—|
|native_grid_ui.py:506|controls|t.button|label + 'を非表示'|on_click=self.axis_action(axis, 'hide')、type='button'|—|
|native_grid_ui.py:507|controls|t.button|label + 'を再表示'|on_click=self.axis_action(axis, 'unhide')、type='button'|—|
|native_inline_ui.py:24|render|append(button)|'表を拡大表示'|data_inline_action='expand'、type='button'|enabled|
|native_inline_ui.py:25|render|append(p)|cell_label(*position[1]) + ' 選択中'|data_inline_selection='true'、role='status'|enabled|
|native_inline_ui.py:29|render|append(table)|—|aria_colcount=len(sheet['columns']) + 1、aria_label=sheet['name']、aria_rowcount=len(sheet['rows']) + 1、role='grid'|—|
|native_inline_ui.py:38|render|append(th)|''|role='columnheader'|—|
|native_inline_ui.py:40|render|append(th)|column_label(c)|aria_colindex=c + 2、role='columnheader'、scope='col'|—|
|native_inline_ui.py:45|render|append(th)|str(r + 1)|role='rowheader'、scope='row'|—|
|native_inline_ui.py:48|render|append(td)|—|aria_colindex=c + 2、aria_selected=str(enabled and position == (index, (r, c))).lower()、data_inline_column=c、data_inline_row=r、data_inline_sheet=index、data_inline_table=table['id']、role='gridcell'|—|
|native_inline_ui.py:61|render|append(button)|text or '空欄'|None={'class': 'native-inline-cell'}、aria_label=f"{sheet['name']} {cell_label(r, c)} {text or '空欄'} を編集"、data_inline_action='edit'、tabindex=0 if position == (index, (r, c)) else -1、type='button'|enabled|
|native_inline_ui.py:114|start|append(textarea)|—|aria_label=f'{label} セル入力'、rows=2|—|
|native_inline_ui.py:116|start|append(select)|—|aria_label=f'{label} 入力の型'|—|
|native_inline_ui.py:120|start|append(button)|'確定'|aria_label=f'{label} セル入力を確定'、data_inline_action='commit'、type='button'|—|
|native_inline_ui.py:128|start|append(button)|'取消'|aria_label=f'{label} セル入力を取消'、data_inline_action='cancel'、type='button'|—|
|native_table_ui.py:230|controls|t.textarea|json.dumps(book, ensure_ascii=False)|id='native-book'|—|
|native_table_ui.py:244|controls|t.input|'native-name'|id='native-name'、value='表'|—|
|native_table_ui.py:247|controls|t.input|'native-rows'|id='native-rows'、type='number'、value=3|—|
|native_table_ui.py:249|controls|t.input|'native-columns'|id='native-columns'、type='number'、value=3|—|
|native_table_ui.py:250|controls|t.button|'カーソル位置に表計算を挿入'|on_click=guard(create)、type='button'|—|
|native_table_ui.py:251|controls|t.button|'変換候補を更新'|on_click=guard(refresh)、type='button'|—|
|native_table_ui.py:253|controls|t.select|'native-candidate'|id='native-candidate'|—|
|native_table_ui.py:255|controls|t.input|'native-numeric'|id='native-numeric'、value=''|—|
|native_table_ui.py:256|controls|t.button|'表計算に変換'|on_click=guard(begin_convert)、type='button'|—|
|native_table_ui.py:258|controls|t.select|'native-existing'|id='native-existing'|—|
|native_table_ui.py:260|controls|t.button|'表計算を編集'|on_click=guard(open_grid)、type='button'|—|
|native_table_ui.py:261|controls|t.button|'カーソル位置へ移動'|on_click=guard(change('move'))、type='button'|—|
|native_table_ui.py:262|controls|t.button|'表を複製'|on_click=guard(change('duplicate'))、type='button'|—|
|native_table_ui.py:263|controls|t.button|'表を削除'|on_click=guard(change('delete'))、type='button'|—|
|native_table_ui.py:264|controls|t.button|'表計算の操作を元に戻す'|on_click=guard(undo)、type='button'|—|
|native_table_ui.py:265|controls|t.button|'Markdownを書き出す'|on_click=guard(export)、type='button'|—|
|native_table_ui.py:267|controls|t.a|'最新版を別タブで確認（この入力を保持）'|—|—|
|native_table_ui.py:273|controls|t.button|'変換を確定'|on_click=guard(confirm)、type='button'|—|
|native_table_ui.py:274|controls|t.button|'変換を取消'|on_click=cancel、type='button'|—|
|native_table_ui.py:277|controls|t.button|'削除を確定'|on_click=guard(delete)、type='button'|—|
|native_table_ui.py:278|controls|t.button|'削除を取消'|on_click=lambda _: element('native-delete-confirm').close()、type='button'|—|
|native_table_ui.py:283|controls|t.textarea|'native-export'|id='native-export'|—|
|native_table_ui.py:284|controls|t.button|'閉じる'|on_click=lambda _: element('native-export-dialog').close()、type='button'|—|
|reader.py:189|drawer_controls|t.button|label|id='reader-open-' + kind、on_click=lambda _, name=kind: open_drawer(state, doc, name)、type='button'|—|
|reader.py:200|drawer_controls|t.button|'添付'|id='reader-open-files'、on_click=lambda _: reveal_attachments()、type='button'|doc.get('attachments')|
|reader.py:222|reader|t.button|'プレビュー'|id='view-preview'、on_click=lambda _: switch_mode(False)、type='button'|—|
|reader.py:230|reader|t.button|'原文'|id='view-source'、on_click=lambda _: switch_mode(True)、type='button'|—|
|reader.py:252|reader|t.button|section['heading']|on_click=lambda _, n=index: choose_heading(state, n)、type='button'|—|
|reader.py:263|reader|t.button|'本文に戻る'|id='reader-drawer-close'、on_click=lambda _: close_drawer(state)、type='button'|—|
|reader_ai.py:112|reader_panel|button|'引用した版と節を開く'|arguments=select_citation, result|—|
|reader_ai.py:114|reader_panel|t.select|'reader-scope'|id='reader-scope'、on_change=select_scope|—|
|reader_ai.py:119|reader_panel|field|'reader-question'|arguments='質問を入力', state.get('reader_question', '')、required=True|—|
|reader_ai.py:136|reader_panel|button|'質問する'|arguments=ask_reader, doc|—|
|review_ui.py:151|reviews|button|'根拠の候補を再取得'|arguments=refresh_candidates, rule|(rule := state['view'])|
|review_ui.py:158|reviews|choices|f'source-{i}'|arguments='参照する節', [(str(j), f"{h['title']} · 第{h['number']}版 §{h['section']}") for j, h in enumerate(hits)]、required=required|(rule := state['view'])|
|review_ui.py:172|reviews|field|f'quote-{i}'|arguments='判断に使う原文の引用', entered['quote']、required=required|(rule := state['view'])|
|review_ui.py:181|reviews|choices|f'truth-{i}'|arguments='レビュー担当者の確認', [('?', '根拠不足'), ('yes', '適合'), ('no', '不適合')]|(rule := state['view'])|
|review_ui.py:187|reviews|button|'判定を確定'|arguments=evaluate, rule|(rule := state['view'])|
|review_ui.py:193|reviews|field|'rule-title'|arguments='規程名'、required=True|—|
|review_ui.py:194|reviews|choices|'rule-project'|arguments='担当プロジェクト', [(g['id'], g['name']) for g in state['projects']]、required=True|—|
|review_ui.py:197|reviews|field|'checks'|arguments='満たすべき観点（1行に1件）'、required=True|—|
|review_ui.py:198|reviews|button|'承認を依頼'|arguments=propose|—|
|review_ui.py:201|reviews|field|'review-id'|arguments='レビューID'、required=True|—|
|review_ui.py:202|reviews|button|'再現する'|arguments=replay|—|
|review_ui.py:210|reviews|button|'観点を確認'|arguments=prepare, rule|rule['approved_by']|
|review_ui.py:212|reviews|button|'規程を承認'|arguments=approve, rule['id']|not (rule['approved_by']) and rule['author'] != state['me']['subject']|
|rich_editor.py:200|mount|add(p)|—|data_rich_blank='true'、data_rich_block='p'|not (kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1]))) and not (kind == 'raw') and kind == 'blank'|
|rich_editor.py:204|mount|add(table)|—|—|not (kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1]))) and not (kind == 'raw') and not (kind == 'blank') and kind == 'table'|
|rich_editor.py:521|rich_controls|t.button|'整形編集'|on_click=editor.toggle、type='button'|—|
|rich_editor.py:533|rich_controls|t.button|label|on_click=editor.format(action)、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:534|rich_controls|t.button|'元に戻す'|on_click=editor.history_action(-1)、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:537|rich_controls|t.button|'やり直す'|on_click=editor.history_action(1)、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:548|rich_controls|t.button|'太字'|on_click=editor.format('bold')、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:549|rich_controls|t.button|'マーカー'|on_click=editor.format('hiliteColor')、on_pointerdown=editor.keep_selection、type='button'|—|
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
|ui.py:396|button|t.button|label|on_click=click、type='button'|—|
|ui.py:398|button|link|'入力を中止'|arguments=state.get('board_return') or address(state['page'])|cancel|
|ui.py:436|link|t.a|label|on_click=follow|—|
|ui.py:482|field|t.textarea|initial|disabled=disabled、id=key、required=required|multiline|
|ui.py:489|field|t.input|key|disabled=disabled、id=key、required=required、value=initial|not (multiline)|
|ui.py:500|choices|t.select|key|disabled=disabled、id=key、required=required|—|
|ui.py:546|sequential_input|choices|key + '-choice'|arguments=title + 'の担当', options|—|
|ui.py:554|sequential_input|t.button|'担当を末尾に追加'|on_click=append、type='button'|—|
|ui.py:566|sequential_input|field|key|arguments=title + '（上から順に1行1段。個人は person/利用者ID）', '\n'.join(steps)|—|
|ui.py:641|auto_values|choices|'auto-values'|arguments='この階層の閲覧承認を省略する所属・役職', group_options()|—|
|ui.py:1049|section_pager|link|label|arguments=address(page, p=target)|last > 1 and 1 <= target <= last|
|workspace.py:258|cover_picker|t.select|'cover-attachment'|id='cover-attachment'、on_focus=refresh_cover|—|
|workspace.py:459|submission_controls|t.button|'公開申請へ' if plan else '公開へ'|on_click=open_submission、type='button'|—|
|workspace.py:478|submission_controls|t.button|'キャンセル'|id='submission-cancel'、on_click=close_submission、type='button'|—|
|workspace.py:479|submission_controls|button|'申請する' if plan else '即時公開する'|arguments=confirm_submission|—|
|workspace.py:596|draw_inline_links|t.a|label|—|not (not link_kind) and link_kind == 'external'|
|workspace.py:604|draw_inline_links|button|label|arguments=download, doc['document']|not (not link_kind) and not (link_kind == 'external') and work|
|workspace.py:709|reader_attachment_button|t.button|inline_label or '添付 · ' + name|on_click=click、type='button'|—|
|workspace.py:734|attachment_list|button|'添付 · ' + name|arguments=download, doc['document']|work|
|workspace.py:848|approval_preview_controls|field|'approval-preview-applicant'|arguments='試行する申請者ID', state['me']['subject']、disabled=not state['me']['admin']|—|
|workspace.py:856|approval_preview_controls|t.button|'保存せず承認経路を試行'|on_click=try_route、type='button'|—|
|workspace.py:864|restrictions|choices|'viewers'|arguments='閲覧できる部署・プロジェクト（未選択は上位設定を継承）', options|—|
|workspace.py:871|restrictions|route_input|'step-order'|arguments='公開承認順', doc.get('steps', [])|—|
|workspace.py:872|restrictions|route_input|'access-order'|arguments='閲覧承認順', doc.get('access_steps', [])|—|
|workspace.py:875|restrictions|choices|'read-mode'|arguments='閲覧方法（上位の承認経路は常に適用）', [('直接閲覧', '直接閲覧'), ('申請制', '申請制')]|document_settings|
|workspace.py:899|edit_page|button|'公開承認の件名とリンクをコピー'|arguments=copy_link, doc['title']|doc and doc.get('id') and (progress := doc.get('progress'))|
|workspace.py:915|edit_page|button|'公開申請を取り下げる'|arguments=withdraw_submission, doc|doc and doc.get('id') and doc['author'] == state['me']['subject'] and doc['status'] == '承認待ち' and doc.get('editable') and (not doc.get('actions_stale'))|
|workspace.py:920|edit_page|field|'vote-reason'|arguments='差戻し理由'|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|workspace.py:931|edit_page|button|'この版を承認'|arguments=vote, True|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|workspace.py:932|edit_page|button|'差し戻す'|arguments=vote, False|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|workspace.py:936|edit_page|button|'公開履歴を確認'|arguments=show_versions, settings_doc['id']|doc and settings_doc['published']|
|workspace.py:955|edit_page|button|action|arguments=change_publication, settings_doc|doc and settings_doc['published'] and doc.get('can_configure')|
|workspace.py:964|edit_page|button|'自分の作業を読み込む'|arguments=load_personal|doc and state.get('personal')|
|workspace.py:970|edit_page|field|'title'|arguments='文書名', saved.get('title') or intake.get('title', doc['title'])、required=TITLE_REQUIRED|doc|
|workspace.py:978|edit_page|field|'body'|arguments='本文（各節を「## 見出し」で開始）', saved.get('text') or intake.get('body') or source_with_markers(doc['sections'], native) or '## 概要\n'、required=BODY_REQUIRED|doc|
|workspace.py:1000|edit_page|choices|'doc-metadata'|arguments='文書のメタデータ', tags|doc|
|workspace.py:1002|edit_page|t.button|'本文から分類候補を選択'|on_click=suggest_metadata、type='button'|doc and tags|
|workspace.py:1020|edit_page|choices|'keep-files'|arguments='引き継ぐ添付', [(name, name) for name in names]|doc|
|workspace.py:1023|edit_page|t.input|'files'|id='files'、type='file'|doc|
|workspace.py:1025|edit_page|field|'revision-reason'|arguments='改訂理由', saved.get('reason') or ''|doc|
|workspace.py:1027|edit_page|button|'下書きを保存'|arguments=keep_personal|doc|
|workspace.py:1034|edit_page|button|'条件を更新'|arguments=settings|doc|
|workspace.py:1041|edit_page|choices|'project'|arguments='プロジェクト', [(g['id'], g['name']) for g in state['projects']]、required=True|state['projects']|
|workspace.py:1045|edit_page|button|'執筆を始める'|arguments=create_doc, pending_create|state['projects']|
|workspace.py:1062|edit_page|link|row['title']|arguments=address('編集・承認', row['id'])|—|
|workspace.py:1066|edit_page|link|'執筆の手順を確認'|arguments=address('操作ガイド', role='執筆する人')|not state['docs']|
|workspace.py:1229|change_controls|button|'変更を確定'|arguments=commit_admin_change|(item := state.get('change_preview'))|
|workspace.py:1230|change_controls|button|'変更を取り消す'|arguments=navigate, '組織'|(item := state.get('change_preview'))|
|workspace.py:1234|change_controls|choices|'change-action'|arguments='変更内容', [(v, v) for v in ('移管', '削除', '付与', '剥奪', '利用停止')]|—|
|workspace.py:1237|change_controls|field|'change-target'|arguments='対象の組織IDまたは利用者ID', ''、required=True|—|
|workspace.py:1240|change_controls|choices|'change-parent'|arguments='移管先部署', [('', '移管先を選択'), *destinations]、required=True|—|
|workspace.py:1241|change_controls|button|'影響範囲を確認'|arguments=preview_admin_change|—|
|workspace.py:1298|organizations|button|'自分のプロフィールを確認'|arguments=load_profile|group is None|
|workspace.py:1300|organizations|button|'確認済みの連絡先を確認'|arguments=load_profile_contact|group is None and (profile := state.get('profile'))|
|workspace.py:1308|organizations|field|'my-name'|arguments='自分の氏名', profile['name']|group is None and (profile := state.get('profile'))|
|workspace.py:1309|organizations|field|'my-display'|arguments='自分の表示名', profile['display_name']|group is None and (profile := state.get('profile'))|
|workspace.py:1310|organizations|button|'プロフィールを保存'|arguments=save_profile, profile|group is None and (profile := state.get('profile'))|
|workspace.py:1314|organizations|button|create_label|arguments=choose_group, {}|group is None|
|workspace.py:1319|organizations|field|'invite-email'|arguments='メールアドレス', ''、required=True|group is None and state['me']['admin']|
|workspace.py:1322|organizations|field|'invite-name'|arguments='氏名', ''、required=True|group is None and state['me']['admin']|
|workspace.py:1323|organizations|field|'invite-display_name'|arguments='表示名', ''、required=True|group is None and state['me']['admin']|
|workspace.py:1324|organizations|button|'招待を送る'|arguments=invite_person|group is None and state['me']['admin']|
|workspace.py:1332|organizations|button|'所属一覧'|arguments=show_roster, g['id']|group is None and g.get('can_list_members')|
|workspace.py:1337|organizations|button|'名簿の前へ'|arguments=show_roster, g['id']|group is None and g.get('can_list_members') and state.get('roster') and state['roster'][0] == g['id'] and offset|
|workspace.py:1339|organizations|button|'名簿の次へ'|arguments=show_roster, g['id']|group is None and g.get('can_list_members') and state.get('roster') and state['roster'][0] == g['id'] and len(people) > 20|
|workspace.py:1342|organizations|button|'設定'|arguments=choose_group, g|group is None and state['me']['admin'] or (leads and g['kind'] in ('部署', 'プロジェクト'))|
|workspace.py:1358|organizations|choices|'kind'|arguments='組織の種別', kinds、disabled=existing、required=True|—|
|workspace.py:1359|organizations|field|'name'|arguments='名称', group.get('name', '')、required=True|—|
|workspace.py:1365|organizations|field|key|arguments=label + '（1行に1語）', '\n'.join(group.get(key, []))、disabled=not allowed|state['me']['admin']|
|workspace.py:1377|organizations|choices|'parent'|arguments='上位の部署・属性値', parents、disabled=existing|—|
|workspace.py:1385|organizations|field|'leaders'|arguments='リーダーの利用者ID（1行に1人）', '\n'.join(group.get('leaders', [state['me']['subject']]))、required=True|—|
|workspace.py:1393|organizations|field|'members'|arguments='メンバーの利用者ID（1行に1人）', '\n'.join(group.get('members', []))|—|
|workspace.py:1403|organizations|button|'保存'|arguments=save_group, group|—|

### API呼出し式と応答の使用先

APIの入出力型は [入出力スキーマ](schemas.md)、権限と実測保存先は上の表で確認する。
| ソース | 関数 | メソッド | パス式 | 入力式 | 応答の代入・返却 | 分岐 |
| --- | --- | --- | --- | --- | --- | --- |
|app.py:107|ask|'POST'|'answers'|{'query': query}|state['result']|—|
|app.py:117|show_event|'GET'|'activity/' + trace + '?scope=' + state['history_scope']|—|state['history_detail']|—|
|app.py:121|contact_operations|'POST'|'activity/' + trace + '/inquiries?scope=' + (scope or state['history_scope'])|—|式／戻り値不使用|—|
|app.py:149|update_ticket|'POST'|'inquiry-threads/' + key|command|accepted|—|
|app.py:152|update_ticket|'GET'|'inquiry-threads'|—|state['inquiries']|—|
|app.py:179|update_ticket|'GET'|'inquiry-threads'|—|state['inquiries']|—|
|app.py:327|stats|'GET'|path + ('/audit' if detail else '/metrics') + '?' + urlencode(query)|—|data|—|
|app.py:359|summarize|'GET'|'usage?' + urlencode(params)|—|state['usage']|—|
|app.py:388|audit_search|'GET'|'audit-records?' + urlencode(params &#124; {'page': page or 1, 'limit': 20})|—|state['audit_view']|—|
|app.py:407|audit_download|'POST'|'audit-export?' + urlencode(previous_audit())|—|rows|—|
|app.py:584|shelf_change|'PUT'|'shelf/' + key|{'revision': revision, 'action': action}|式／戻り値不使用|—|
|app.py:632|open_messages|'GET'|'messages'|—|feed|—|
|app.py:636|read_notice|'PUT'|'messages/' + key + '/read'|—|state['feed']|—|
|app.py:641|preview_message|'POST'|'bulletins'|body|preview|—|
|app.py:646|publish_message|'POST'|'bulletins'|{**body, 'receipt': preview['receipt']}|式／戻り値不使用|—|
|app.py:851|start|'GET'|'me'|—|state['me']|bind_session()|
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
|review_ui.py:25|load_candidates|'POST'|'search'|{'query': check}|candidates[check]|—|
|review_ui.py:77|evaluate|'POST'|'rules/' + rule['id'] + '/reviews'|{'facts': facts}|state['result']|—|
|review_ui.py:91|replay|'GET'|'reviews/' + value('review-id')|—|state['result']|—|
|ui.py:674|document_hits|'POST'|'search'|{'query': query}|hits|—|
|ui.py:686|public_document|'GET'|'documents/' + key + suffix|—|view|—|
|ui.py:735|visit|'GET'|'me?catalog=true'|—|(me, groups)|—|
|ui.py:735|visit|'GET'|'groups'|—|(me, groups)|—|
|ui.py:740|visit|'GET'|'catalog?' + urlencode(options)|—|catalog|supported|
|ui.py:743|visit|'GET'|'catalog?' + urlencode({'view': 'workspace' if page == '編集・承認' else 'metrics', 'number': requested})|—|section_page|supported and paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))|
|ui.py:750|visit|'GET'|'documents?workspace=true' + ('&document=' + key if key and valid_detail(page, key, params) else '')|—|work|supported and not (paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))) and page == '編集・承認'|
|ui.py:755|visit|'GET'|'documents?workspace=true'|—|work|supported and not (paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))) and not (page == '編集・承認') and page == '操作履歴' and params.get('board')|
|ui.py:757|visit|'GET'|'documents'|—|(public, work)|not (supported)|
|ui.py:757|visit|'GET'|'documents?workspace=true'|—|(public, work)|not (supported)|
|ui.py:784|visit|'GET'|'catalog?number=1'|—|catalog|citation and supported|
|ui.py:786|visit|'GET'|'documents'|—|(public, work)|citation and not (supported)|
|ui.py:786|visit|'GET'|'documents?workspace=true'|—|(public, work)|citation and not (supported)|
|ui.py:842|visit|'GET'|'shelf?kind=' + shelf|—|candidates|not (page not in [p for pages in sections.values() for p in pages]) and page == '文書' and (not key) and not (plain) and shelf in ('お気に入り', '最近')|
|ui.py:869|visit|'GET'|'notices?' + urlencode(dict(after=next_page['cursor'], limit=11))|—|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|ui.py:871|visit|'GET'|'messages'|—|next_page['feed']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|ui.py:875|visit|'GET'|'documents'|—|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and page == '閲覧状況'|
|ui.py:877|visit|'GET'|'rules'|—|next_page['rules']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and page == 'レビュー'|
|ui.py:884|visit|'GET'|'activity?scope=' + scope|—|history_rows|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and not (scope not in ('self', 'organization') or (scope == 'organization' and (not (me['admin'] or me['auditor']))))|
|ui.py:893|visit|'GET'|'inquiry-threads'|—|inquiries|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|ui.py:894|visit|'GET'|'access-requests'|—|access_work|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|ui.py:914|visit|'GET'|'access-requests'|—|next_page['requests']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and page == '閲覧申請'|
|ui.py:916|visit|'GET'|'metadata'|—|next_page['fields']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定')|
|ui.py:918|visit|'GET'|'approval-policy'|—|next_page['policy']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定') and page == 'メタデータ・承認設定'|
|ui.py:978|visit.load_detail|'GET'|'documents/' + key + '?workspace=true' + revision_arg|—|view|key and (not destination['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and not (not row['revision'])|
|ui.py:983|visit.load_detail|'GET'|'documents/' + key + '/personal-draft'|—|destination['personal']|key and (not destination['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and destination['view'].get('editable', True)|
|workspace.py:84|created_document|'POST'|'documents'|proposed|obj|—|
|workspace.py:128|settings|'POST'|'documents/' + doc['id'] + '/approval-preview'|{'applicant': state['me']['subject'], 'settings': settings_body}|式／戻り値不使用|any((isinstance(stage, dict) for name in ('steps', 'access_steps') for stage in proposed[name]))|
|workspace.py:135|settings|'PUT'|'documents/' + doc['id'] + '/settings'|settings_body|式／戻り値不使用|—|
|workspace.py:361|save|'POST'|'documents/' + doc['id'] + '/revisions'|{'expected': doc['sequence'], 'title': validate_title(value('title'), TITLE_MAX), 'reason': value('revision-reason') or None, 'sections': draft, **({'spreadsheet': native[1]} if native else {}), 'expe…|式／戻り値不使用|—|
|workspace.py:405|keep_personal|'PUT'|'documents/' + settings['id'] + '/personal-draft'|body|state['personal']|—|
|workspace.py:490|show_versions|'GET'|'documents/' + key + '/versions'|—|state['versions']|—|
|workspace.py:506|change_publication|'POST'|'documents/' + settings['id'] + '/publication'|dict(action=action, expected=settings['sequence'])|式／戻り値不使用|—|
|workspace.py:515|withdraw_submission|'POST'|'documents/' + doc['document'] + '/withdrawal'|{'expected': doc['settings']['sequence']}|式／戻り値不使用|—|
|workspace.py:538|vote|'POST'|'documents/' + doc['document'] + '/votes'|{'revision': doc['id'], 'accept': accept, 'expected': doc['settings']['sequence'], 'reason': reason, **selected_stage(doc['progress'], 'publication-stage')}|式／戻り値不使用|—|
|workspace.py:769|try_approval_route|'POST'|'documents/' + doc['id'] + '/approval-preview'|{'applicant': applicant, 'settings': {'project': doc['project'], 'expected': doc['sequence'], **proposed}}|result|—|
|workspace.py:1135|save_group|'PUT' if key else 'POST'|'groups' + ('/' + key if key else '')|payload|式／戻り値不使用|—|
|workspace.py:1145|show_roster|'GET'|'groups/' + key + f'/members?offset={offset}&limit=21'|—|state['roster']|—|
|workspace.py:1150|invite_person|'POST'|'invitations'|body|式／戻り値不使用|—|
|workspace.py:1160|preview_admin_change|'POST'|'organization-changes/preview'|command|impact|—|
|workspace.py:1167|commit_admin_change|'POST'|'organization-changes'|{'change': command, 'receipt': impact['receipt']}|式／戻り値不使用|—|
|workspace.py:1171|commit_admin_change|'POST'|'organization-changes/preview'|command|state['change_preview']|—|
|workspace.py:1266|load_profile|'GET'|'profile'|—|state['profile']|—|
|workspace.py:1277|load_profile_contact|'GET'|'profile?contact=true'|—|state['profile']|—|
|workspace.py:1286|save_profile|'PUT'|'profile'|dict(expected=profile['generation'], name=value('my-name'), display_name=value('my-display'))|式／戻り値不使用|—|

### 画面状態の読込・更新のソース

stateへのアクセス式と条件をコードから列挙する。式が動的な場合はそのまま表示し、固定の状態値や読み出した情報を推定しない。

|ソース|操作関数|操作|状態キー／式|分岐|
|---|---|---|---|---|
|app.py:58|guides|読込|'me'|—|
|app.py:60|guides|読込|'me'|—|
|app.py:60|guides|読込|'me'|—|
|app.py:62|guides|state.get|'guide_role'|—|
|app.py:66|guides|読込|'sections'|—|
|app.py:86|authenticate|読込|'config'|—|
|app.py:90|signout|読込|'config'|—|
|app.py:95|filter_documents|state.get|'shelf'|—|
|app.py:95|filter_documents|state.get|'space'|—|
|app.py:99|example_question|state.update|query|—|
|app.py:99|example_question|state.update|result|—|
|app.py:104|ask|更新|'query'|—|
|app.py:105|ask|更新|'result'|—|
|app.py:107|ask|更新|'result'|—|
|app.py:116|show_event|更新|'history_detail'|—|
|app.py:117|show_event|更新|'history_detail'|—|
|app.py:117|show_event|読込|'history_scope'|—|
|app.py:122|contact_operations|読込|'history_scope'|—|
|app.py:124|contact_operations|更新|'message'|—|
|app.py:152|update_ticket|更新|'inquiries'|—|
|app.py:156|update_ticket|更新|'inquiries'|isinstance(failure, ResourceUnavailable)|
|app.py:156|update_ticket|読込|'inquiries'|isinstance(failure, ResourceUnavailable)|
|app.py:159|update_ticket|更新|'inquiries'|not (isinstance(failure, ResourceUnavailable)) and isinstance(failure, StaleDecision)|
|app.py:160|update_ticket|読込|'inquiries'|not (isinstance(failure, ResourceUnavailable)) and isinstance(failure, StaleDecision)|
|app.py:164|update_ticket|読込|'inquiries'|—|
|app.py:170|update_ticket|読込|'me'|—|
|app.py:173|update_ticket|state.update|message|draft and fresh and (fresh['generation'] == row['generation'] + 1) and (fresh['status'] == '回答済み') and (fresh['assignee'] == state['me']['subject']) and (fresh['answer'] == command['answer'])|
|app.py:173|update_ticket|state.update|inquiry_result_focus|draft and fresh and (fresh['generation'] == row['generation'] + 1) and (fresh['status'] == '回答済み') and (fresh['assignee'] == state['me']['subject']) and (fresh['answer'] == command['answer'])|
|app.py:179|update_ticket|更新|'inquiries'|—|
|app.py:182|update_ticket|更新|'inquiries'|—|
|app.py:182|update_ticket|読込|'inquiries'|—|
|app.py:183|update_ticket|更新|'message'|—|
|app.py:186|update_ticket|更新|'message'|draft|
|app.py:187|update_ticket|更新|'inquiry_result_focus'|—|
|app.py:195|task_board|読込|'inquiries'|—|
|app.py:198|task_board|読込|'board'|—|
|app.py:199|task_board|読込|'board_pending'|—|
|app.py:201|task_board|読込|'review_work'|—|
|app.py:201|task_board|読込|'access_work'|—|
|app.py:201|task_board|読込|'number'|—|
|app.py:272|activity_page|読込|'me'|—|
|app.py:272|activity_page|読込|'me'|—|
|app.py:274|activity_page|state.get|'history_scope'|state['me']['auditor'] or state['me']['admin']|
|app.py:276|activity_page|state.get|'history_detail'|—|
|app.py:284|activity_page|読込|'history_rows'|—|
|app.py:290|activity_page|読込|'history_rows'|—|
|app.py:292|activity_page|読込|'me'|—|
|app.py:307|preserve_audit_input|更新|'audit_input'|document.getElementById('audit-trace')|
|app.py:308|preserve_audit_input|更新|'audit_open'|document.getElementById('audit-trace')|
|app.py:313|preserve_usage_input|更新|'period'|document.getElementById('period-start')|
|app.py:321|stats|更新|'period'|—|
|app.py:329|stats|更新|'result'|—|
|app.py:331|stats|更新|'result'|—|
|app.py:333|stats|更新|'audit_result_focus'|detail|
|app.py:354|summarize|更新|'period'|—|
|app.py:357|summarize|更新|'usage'|—|
|app.py:359|summarize|更新|'usage'|—|
|app.py:372|previous_audit|state.get|'audit_view'|—|
|app.py:373|previous_audit|state.get|'audit_filters'|—|
|app.py:375|previous_audit|読込|'audit_filters'|—|
|app.py:382|audit_search|state.update|audit_input|—|
|app.py:382|audit_search|state.update|audit_open|—|
|app.py:387|audit_search|更新|'audit_filters'|page is None|
|app.py:388|audit_search|更新|'audit_view'|—|
|app.py:391|audit_search|更新|'audit_search_focus'|—|
|app.py:393|audit_search|更新|'audit_view'|—|
|app.py:404|audit_download|state.update|audit_input|—|
|app.py:404|audit_download|state.update|audit_open|—|
|app.py:409|audit_download|更新|'audit_view'|—|
|app.py:418|audit_download|更新|'message'|—|
|app.py:422|audit_panel|state.get|'audit_view'|—|
|app.py:423|audit_panel|state.get|'audit_input'|—|
|app.py:424|audit_panel|state.get|'audit_open'|—|
|app.py:502|dashboard|state.get|'period'|—|
|app.py:504|dashboard|読込|'me'|—|
|app.py:504|dashboard|読込|'me'|—|
|app.py:506|dashboard|state.get|'usage'|—|
|app.py:509|dashboard|読込|'usage'|state.get('usage') is not None|
|app.py:517|dashboard|読込|'usage'|state.get('usage') is not None and not (not state['usage'])|
|app.py:521|dashboard|読込|'result'|—|
|app.py:569|dashboard|読込|'docs'|—|
|app.py:569|dashboard|読込|'me'|—|
|app.py:570|dashboard|state.get|'section_page'|—|
|app.py:579|dashboard|読込|'me'|—|
|app.py:586|shelf_change|読込|'url'|action != '追加'|
|app.py:587|shelf_change|更新|'message'|—|
|app.py:595|list_page|state.get|'catalog_page'|—|
|app.py:600|list_page|読込|'number'|not ((catalog := state.get('catalog_page')))|
|app.py:613|list_page|読込|'metadata_filter'|last > 1 and 1 <= target <= last|
|app.py:614|list_page|読込|'query'|last > 1 and 1 <= target <= last|
|app.py:616|list_page|state.get|'shelf'|last > 1 and 1 <= target <= last|
|app.py:617|list_page|state.get|'space'|last > 1 and 1 <= target <= last|
|app.py:632|open_messages|state.update|feed|—|
|app.py:632|open_messages|state.update|feed_load_failed|—|
|app.py:636|read_notice|更新|'feed'|—|
|app.py:642|preview_message|state.update|bulletin|—|
|app.py:642|preview_message|state.update|dirty|—|
|app.py:647|publish_message|更新|'bulletin'|—|
|app.py:648|publish_message|更新|'message'|—|
|app.py:654|notifications|state.get|'feed_load_failed'|—|
|app.py:656|notifications|state.get|'feed'|—|
|app.py:669|notifications|読込|'me'|—|
|app.py:671|notifications|state.get|'bulletin'|—|
|app.py:686|notifications|読込|'groups'|not ((proposal := state.get('bulletin')))|
|app.py:695|documents|読込|'view'|—|
|app.py:697|documents|state.get|'list_url'|(view := state['view'])|
|app.py:703|documents|state.get|'space'|page == '文書'|
|app.py:704|documents|読込|'spaces'|page == '文書' and (key := state.get('space'))|
|app.py:708|documents|state.get|'space'|page == '文書'|
|app.py:709|documents|state.get|'filters_open'|page == '文書'|
|app.py:711|documents|読込|'groups'|page == '文書'|
|app.py:712|documents|読込|'query'|page == '文書'|
|app.py:714|documents|state.get|'metadata_filter'|page == '文書' and tags|
|app.py:716|documents|読込|'result'|page == '文書'|
|app.py:716|documents|読込|'result'|page == '文書'|
|app.py:716|documents|読込|'docs'|page == '文書'|
|app.py:718|documents|読込|'query'|page == '文書' and not rows|
|app.py:718|documents|読込|'metadata_filter'|page == '文書' and not rows|
|app.py:719|documents|state.get|'space'|page == '文書' and not rows|
|app.py:722|documents|state.get|'shelf'|page == '文書' and not rows and has_filters or state.get('space') and has_filters|
|app.py:722|documents|state.get|'space'|page == '文書' and not rows and has_filters or state.get('space') and has_filters|
|app.py:724|documents|state.get|'shelf'|page == '文書' and not rows and not (has_filters or state.get('space'))|
|app.py:726|documents|読込|'result'|page == '文書'|
|app.py:733|documents|読込|'docs'|not (page == '文書')|
|app.py:734|documents|読込|'cursor'|not (page == '文書')|
|app.py:736|documents|読込|'docs'|not (page == '文書')|
|app.py:748|documents|state.get|'shelf'|not (row.get('requires_request'))|
|app.py:749|documents|読込|'shelf'|not (row.get('requires_request')) and page == '文書' and state.get('shelf')|
|app.py:764|populate|読込|'me'|—|
|app.py:774|populate|読込|'config'|not signed|
|app.py:783|populate|読込|'page'|—|
|app.py:784|populate|読込|'view'|—|
|app.py:787|populate|state.get|'board_return'|—|
|app.py:788|populate|読込|'board_return'|state.get('board_return')|
|app.py:789|populate|state.get|'work_return'|not (state.get('board_return'))|
|app.py:790|populate|読込|'work_return'|not (state.get('board_return')) and state.get('work_return')|
|app.py:791|populate|state.get|'denied'|—|
|app.py:792|populate|読込|'message'|state.get('denied')|
|app.py:818|populate|読込|'query'|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:825|populate|読込|'result'|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:848|start|更新|'config'|—|
|app.py:849|start|読込|'config'|—|
|app.py:851|start|更新|'me'|bind_session()|
|app.py:852|start|更新|'index'|bind_session()|
|app.py:857|restore|読込|'busy'|—|
|app.py:864|back|読込|'me'|—|
|app.py:864|back|state.get|'url'|—|
|app.py:870|back|state.get|'index'|not (allow_leave())|
|app.py:874|back|state.get|'index'|not (allow_leave()) and not (offset)|
|app.py:874|back|読込|'url'|not (allow_leave()) and not (offset)|
|app.py:878|unload|state.get|'dirty'|—|
|app.py:896|visibility_changed|state.get|'reader_turns'|document.hidden|
|app.py:896|visibility_changed|state.get|'reader_question'|document.hidden|
|app.py:899|visibility_changed|state.get|'feed'|document.hidden|
|app.py:900|visibility_changed|state.update|feed|document.hidden and state.get('feed')|
|app.py:900|visibility_changed|state.update|refresh_feed|document.hidden and state.get('feed')|
|app.py:902|visibility_changed|state.get|'page'|document.hidden|
|app.py:904|visibility_changed|更新|'refresh_results'|document.hidden and keep|
|app.py:904|visibility_changed|state.get|'url'|document.hidden and keep|
|app.py:906|visibility_changed|state.get|'result'|document.hidden|
|app.py:907|visibility_changed|更新|'result'|document.hidden and page in ('文書', '質問') and state.get('result')|
|app.py:908|visibility_changed|更新|'refresh_results'|document.hidden and page in ('文書', '質問') and state.get('result')|
|app.py:908|visibility_changed|state.get|'url'|document.hidden and page in ('文書', '質問') and state.get('result')|
|app.py:910|visibility_changed|state.pop|'refresh_feed'|not (document.hidden)|
|app.py:910|visibility_changed|state.get|'page'|not (document.hidden)|
|app.py:912|visibility_changed|state.pop|'refresh_results'|not (document.hidden) and not (state.pop('refresh_feed', False) and state.get('page') == '公開通知')|
|app.py:912|visibility_changed|state.get|'url'|not (document.hidden) and not (state.pop('refresh_feed', False) and state.get('page') == '公開通知')|
|approval_ui.py:159|editor|読込|'me'|—|
|approval_ui.py:214|editor.changed|更新|'dirty'|—|
|governance_ui.py:36|refresh_stale_access|更新|'message'|—|
|governance_ui.py:46|withdraw_access|更新|'message'|—|
|governance_ui.py:68|vote_access|更新|'message'|—|
|governance_ui.py:84|revoke|更新|'message'|—|
|governance_ui.py:88|access_page|読込|'requests'|—|
|governance_ui.py:90|access_page|読込|'requests'|—|
|governance_ui.py:91|access_page|読込|'requests'|—|
|governance_ui.py:130|access_card|読込|'me'|—|
|governance_ui.py:135|access_card|読込|'groups'|row['can_vote']|
|governance_ui.py:150|access_card|読込|'me'|not (row['can_vote'])|
|governance_ui.py:156|choose_field|更新|'view'|—|
|governance_ui.py:177|save_policy|読込|'policy'|—|
|governance_ui.py:181|save_policy|更新|'message'|—|
|governance_ui.py:185|configuration|読込|'view'|—|
|governance_ui.py:207|configuration|読込|'fields'|—|
|governance_ui.py:213|configuration|読込|'policy'|—|
|governance_ui.py:214|configuration|読込|'policy'|—|
|governance_ui.py:215|configuration|読込|'policy'|—|
|intake_ui.py:127|import_form.refresh|更新|'dirty'|files|
|intake_ui.py:132|import_form.choose|読込|'busy'|—|
|intake_ui.py:138|import_form.remove|読込|'busy'|—|
|intake_ui.py:154|import_form.drop|読込|'busy'|—|
|reader.py:113|resume_reader|state.pop|'reader_resume'|—|
|reader.py:114|resume_reader|state.get|'reader_drawer'|—|
|reader.py:116|resume_reader|state.get|'view'|not data|
|reader.py:122|resume_reader|state.get|'view'|—|
|reader.py:123|resume_reader|state.pop|'reader_drawer'|not dialog or (state.get('view') or {}).get('id') != data['revision']|
|reader.py:134|resume_reader|読込|'message'|—|
|reader.py:134|resume_reader|読込|'error'|—|
|reader.py:138|open_drawer|state.get|'reader_drawer'|—|
|reader.py:141|open_drawer|更新|'reader_drawer'|—|
|reader.py:148|close_drawer|state.pop|'reader_drawer'|—|
|reader.py:164|close_drawer|読込|'busy'|restore|
|reader_ai.py:32|ask_reader|state.get|'reader_question'|—|
|reader_ai.py:34|ask_reader|state.get|'reader_drawer'|—|
|reader_ai.py:36|ask_reader|state.get|'reader_scope'|—|
|reader_ai.py:49|ask_reader|state.setdefault|'reader_turns'|—|
|reader_ai.py:53|ask_reader|state.update|reader_question|—|
|reader_ai.py:53|ask_reader|state.update|reader_latest|—|
|reader_ai.py:55|ask_reader|更新|'restore_scroll'|not drawer|
|reader_ai.py:56|ask_reader|state.get|'reader_drawer'|not (not drawer)|
|reader_ai.py:57|ask_reader|更新|'reader_resume'|not (not drawer) and not state.get('reader_drawer') and (returned := drawer.get('returned'))|
|reader_ai.py:63|select_citation|state.get|'reader_turns'|not await visit(target, citation=True)|
|reader_ai.py:66|select_citation|state.update|message|not await visit(target, citation=True)|
|reader_ai.py:66|select_citation|state.update|error|not await visit(target, citation=True)|
|reader_ai.py:68|select_citation|state.pop|'reader_drawer'|—|
|reader_ai.py:69|select_citation|読込|'view'|—|
|reader_ai.py:72|select_citation|更新|'reader_excerpt'|unique_quote(section['text'], result['answer'])|
|reader_ai.py:77|panel_toggle|更新|'reader_panel_open'|not event.target.closest('#reader-drawer')|
|reader_ai.py:81|keep_question|更新|'reader_question'|—|
|reader_ai.py:85|select_scope|更新|'reader_scope'|—|
|reader_ai.py:92|reader_panel|state.get|'reader_panel_open'|—|
|reader_ai.py:97|reader_panel|state.get|'reader_turns'|—|
|reader_ai.py:115|reader_panel|state.get|'reader_scope'|—|
|reader_ai.py:122|reader_panel|state.get|'reader_question'|—|
|reader_state.py:6|clear_reader_chat|state.pop|key|—|
|reader_state.py:15|prune_reader_chat|state.get|'reader_turns'|—|
|review_ui.py:30|prepare|state.update|view|—|
|review_ui.py:30|prepare|state.update|result|—|
|review_ui.py:30|prepare|state.update|candidates|—|
|review_ui.py:30|prepare|state.update|fact_draft|—|
|review_ui.py:36|refresh_candidates|更新|'candidates'|—|
|review_ui.py:41|clear_denied_candidates|更新|'fact_draft'|—|
|review_ui.py:44|clear_denied_candidates|更新|'candidates'|—|
|review_ui.py:65|evaluate|読込|'candidates'|—|
|review_ui.py:77|evaluate|更新|'result'|—|
|review_ui.py:81|evaluate|更新|'view'|—|
|review_ui.py:82|evaluate|更新|'dirty'|—|
|review_ui.py:83|evaluate|更新|'fact_draft'|—|
|review_ui.py:88|replay|更新|'result'|—|
|review_ui.py:91|replay|更新|'result'|—|
|review_ui.py:92|replay|更新|'view'|—|
|review_ui.py:93|replay|更新|'dirty'|—|
|review_ui.py:144|reviews|読込|'result'|—|
|review_ui.py:146|reviews|読込|'view'|—|
|review_ui.py:148|reviews|読込|'dirty'|(rule := state['view'])|
|review_ui.py:149|reviews|state.get|'fact_draft'|(rule := state['view'])|
|review_ui.py:157|reviews|読込|'candidates'|(rule := state['view'])|
|review_ui.py:195|reviews|読込|'projects'|—|
|review_ui.py:203|reviews|読込|'rules'|—|
|review_ui.py:206|reviews|読込|'projects'|—|
|review_ui.py:207|reviews|読込|'me'|—|
|review_ui.py:211|reviews|読込|'me'|not (rule['approved_by'])|
|shell.py:35|close_search|state.update|options|—|
|shell.py:35|close_search|state.update|active|—|
|shell.py:43|show_options|state.get|'active'|—|
|shell.py:44|show_options|state.get|'options'|—|
|shell.py:47|show_options|state.update|options|—|
|shell.py:47|show_options|state.update|active|—|
|shell.py:66|choose|state.get|'options'|—|
|shell.py:96|search_keys|state.get|'active'|not (key == 'Escape') and key == 'Enter'|
|shell.py:97|search_keys|state.get|'options'|not (key == 'Escape') and not (key == 'Enter')|
|shell.py:99|search_keys|読込|'active'|not (key == 'Escape') and not (key == 'Enter') and key in ('ArrowDown', 'ArrowUp') and (items := state.get('options'))|
|shell.py:102|search_keys|更新|'active'|not (key == 'Escape') and not (key == 'Enter') and key in ('ArrowDown', 'ArrowUp') and (items := state.get('options'))|
|shell.py:122|search_input|読込|'sections'|—|
|shell.py:127|search_input|読込|'me'|—|
|shell.py:220|header|読込|'me'|—|
|shell.py:220|header|読込|'me'|—|
|shell.py:223|header|読込|'me'|—|
|shell.py:224|header|state.get|'groups'|—|
|shell.py:240|sidebar|state.get|'url'|—|
|shell.py:241|sidebar|読込|'sections'|—|
|shell.py:259|sidebar|state.get|'spaces'|—|
|shell.py:268|sidebar|読込|'sections'|—|
|shell.py:273|location|読込|'page'|—|
|shell.py:274|location|読込|'sections'|—|
|shell.py:278|location|読込|'sections'|group|
|shell.py:280|location|state.get|'view'|group|
|shell.py:281|location|state.get|'view'|group|
|shell.py:283|location|読込|'view'|group and state.get('view') and page in ('文書', '編集・承認')|
|shell.py:286|location|読込|'sections'|group|
|shell.py:297|banner|読込|'error'|—|
|shell.py:297|banner|読込|'message'|—|
|shell.py:298|banner|読込|'message'|—|
|shell.py:298|banner|読込|'error'|—|
|ui.py:63|notify|state.update|message|—|
|ui.py:63|notify|state.update|error|—|
|ui.py:78|allow_leave|state.get|'dirty'|—|
|ui.py:185|mark_dirty|更新|'dirty'|target.closest('[data-edit]') and target.matches('input,textarea,select')|
|ui.py:190|perform|読込|'busy'|—|
|ui.py:192|perform|state.get|'url'|—|
|ui.py:196|perform|state.get|'page'|—|
|ui.py:196|perform|state.get|'view'|—|
|ui.py:203|perform|state.update|busy|—|
|ui.py:203|perform|state.update|error|—|
|ui.py:203|perform|state.update|scroll_before_notice|—|
|ui.py:224|perform|state.update|error|—|
|ui.py:224|perform|state.update|message|—|
|ui.py:226|perform|更新|'busy'|—|
|ui.py:227|perform|state.pop|'scroll_before_notice'|—|
|ui.py:235|perform|state.get|'url'|—|
|ui.py:237|perform|読込|'message'|—|
|ui.py:238|perform|更新|'message'|state['message'] == '処理中…'|
|ui.py:239|perform|state.pop|'inquiry_result_focus'|—|
|ui.py:240|perform|state.get|'url'|—|
|ui.py:243|perform|state.pop|'audit_result_focus'|—|
|ui.py:245|perform|state.get|'url'|—|
|ui.py:249|perform|state.get|'profile'|—|
|ui.py:252|perform|state.pop|'reader_latest'|—|
|ui.py:254|perform|state.get|'url'|—|
|ui.py:257|perform|state.pop|'reader_focus'|—|
|ui.py:269|perform|state.pop|'restore_scroll'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}')))|
|ui.py:271|perform|state.pop|'restore_list_link'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and (restore := state.pop('restore_scroll', None)) is not None|
|ui.py:279|perform|読込|'page'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and (restore := state.pop('restore_scroll', None)) is not None and (href := state.pop('restore_list_link', None))|
|ui.py:281|perform|state.pop|'audit_search_focus'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and not ((restore := state.pop('restore_scroll', None)) is not None)|
|ui.py:293|perform|state.get|'url'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and not ((restore := state.pop('restore_scroll', None)) is not None) and not (state.pop('audit_search_focus', False) and (heading := document.getElementById('audit-search-result'))) and not (focus_audit and (heading := document.getElementById('audit-result-heading'))) and not (focus_outcome and (outcome := (document.getElementById('inquiry-outcome-' + inquiry) or document.getElementById('task-board-heading')))) and not (keep_focus_id and (target := document.getElementById(keep_focus_id)) and (not target.matches(':disabled')))|
|ui.py:295|perform|state.get|'inquiries'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and not ((restore := state.pop('restore_scroll', None)) is not None) and not (state.pop('audit_search_focus', False) and (heading := document.getElementById('audit-search-result'))) and not (focus_audit and (heading := document.getElementById('audit-result-heading'))) and not (focus_outcome and (outcome := (document.getElementById('inquiry-outcome-' + inquiry) or document.getElementById('task-board-heading')))) and not (keep_focus_id and (target := document.getElementById(keep_focus_id)) and (not target.matches(':disabled')))|
|ui.py:296|perform|state.get|'page'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and not ((restore := state.pop('restore_scroll', None)) is not None) and not (state.pop('audit_search_focus', False) and (heading := document.getElementById('audit-search-result'))) and not (focus_audit and (heading := document.getElementById('audit-result-heading'))) and not (focus_outcome and (outcome := (document.getElementById('inquiry-outcome-' + inquiry) or document.getElementById('task-board-heading')))) and not (keep_focus_id and (target := document.getElementById(keep_focus_id)) and (not target.matches(':disabled')))|
|ui.py:398|button|state.get|'board_return'|cancel|
|ui.py:398|button|読込|'page'|cancel|
|ui.py:419|link.follow|state.get|'url'|—|
|ui.py:420|link.follow|読込|'busy'|style == 'cancel' and state.get('url') == href and event.currentTarget.closest('#profile-editor')|
|ui.py:421|link.follow|state.update|profile|style == 'cancel' and state.get('url') == href and event.currentTarget.closest('#profile-editor') and not state['busy'] and allow_leave()|
|ui.py:421|link.follow|state.update|dirty|style == 'cancel' and state.get('url') == href and event.currentTarget.closest('#profile-editor') and not state['busy'] and allow_leave()|
|ui.py:425|link.follow|state.get|'url'|—|
|ui.py:425|link.follow|state.get|'view'|—|
|ui.py:425|link.follow|state.get|'dirty'|—|
|ui.py:522|route_input|読込|'groups'|—|
|ui.py:534|route_options|読込|'groups'|—|
|ui.py:539|route_options|読込|'groups'|title == '閲覧承認順'|
|ui.py:551|sequential_input.append|更新|'dirty'|—|
|ui.py:598|draw_progress|読込|'groups'|item['stages'] and any(('id' in stage for stage in item['stages']))|
|ui.py:651|group_options|読込|'groups'|—|
|ui.py:665|record|state.get|'index'|href != current_url() or window.history.state is None|
|ui.py:666|record|state.get|'board_return'|href != current_url() or window.history.state is None|
|ui.py:666|record|state.get|'list_url'|href != current_url() or window.history.state is None|
|ui.py:669|record|更新|'index'|href != current_url() or window.history.state is None|
|ui.py:670|record|更新|'url'|—|
|ui.py:708|visit|state.get|'url'|—|
|ui.py:709|visit|state.setdefault|'positions'|—|
|ui.py:710|visit|state.get|'url'|—|
|ui.py:714|visit|state.get|'scroll_before_notice'|not old_key and (old_page in ('文書', '編集・承認') or old_params.get('board')) and state.get('url')|
|ui.py:715|visit|読込|'url'|not old_key and (old_page in ('文書', '編集・承認') or old_params.get('board')) and state.get('url')|
|ui.py:727|visit|state.get|'reader_turns'|—|
|ui.py:730|visit|state.get|'view'|—|
|ui.py:761|visit|state.get|'me'|—|
|ui.py:772|visit|state.get|'view'|citation|
|ui.py:788|visit|更新|'me'|—|
|ui.py:796|visit|state.get|'url'|—|
|ui.py:999|visit|state.update|next_page|—|
|ui.py:1001|visit|更新|'list_url'|params.get('board') and page == '操作履歴'|
|ui.py:1003|visit|更新|'list_url'|page in ('文書', '編集・承認') and (not key)|
|ui.py:1007|visit|更新|'list_url'|not (page in ('文書', '編集・承認') and (not key)) and key|
|ui.py:1013|visit|state.update|url|history|
|ui.py:1013|visit|state.update|index|history|
|ui.py:1018|visit|読込|'denied'|—|
|ui.py:1025|copy_link|更新|'message'|—|
|ui.py:1031|navigate|state.get|'page'|—|
|ui.py:1031|navigate|state.get|'board_return'|—|
|ui.py:1031|navigate|state.get|'work_return'|—|
|workspace.py:105|open_created_document|state.get|'view'|—|
|workspace.py:106|open_created_document|state.get|'denied'|—|
|workspace.py:118|prepare_import|更新|'dirty'|—|
|workspace.py:119|prepare_import|更新|'message'|—|
|workspace.py:123|settings|読込|'view'|—|
|workspace.py:131|settings|読込|'me'|any((isinstance(stage, dict) for name in ('steps', 'access_steps') for stage in proposed[name]))|
|workspace.py:142|suggest_metadata|読込|'groups'|—|
|workspace.py:149|suggest_metadata|更新|'dirty'|found|
|workspace.py:162|preview|state.get|'view'|—|
|workspace.py:173|preview|state.get|'view'|—|
|workspace.py:236|refresh_cover|読込|'view'|—|
|workspace.py:268|editor_attachment_inventory|読込|'view'|—|
|workspace.py:269|editor_attachment_inventory|state.get|'use_personal'|—|
|workspace.py:269|editor_attachment_inventory|state.get|'personal'|—|
|workspace.py:317|collect_attachments|読込|'view'|—|
|workspace.py:329|collect_attachments|state.get|'use_personal'|—|
|workspace.py:332|collect_attachments|state.get|'use_personal'|—|
|workspace.py:332|collect_attachments|state.get|'personal'|—|
|workspace.py:355|save|読込|'view'|—|
|workspace.py:377|save|更新|'message'|—|
|workspace.py:391|keep_personal|読込|'view'|—|
|workspace.py:399|keep_personal|state.get|'personal'|—|
|workspace.py:405|keep_personal|更新|'personal'|—|
|workspace.py:414|keep_personal|読込|'view'|—|
|workspace.py:415|keep_personal|state.update|use_personal|—|
|workspace.py:415|keep_personal|state.update|dirty|—|
|workspace.py:415|keep_personal|state.update|message|—|
|workspace.py:420|open_submission|読込|'busy'|—|
|workspace.py:426|close_submission|読込|'busy'|—|
|workspace.py:431|block_submission_cancel|読込|'busy'|—|
|workspace.py:440|confirm_submission|読込|'view'|—|
|workspace.py:486|load_personal|state.update|use_personal|allow_leave()|
|workspace.py:486|load_personal|state.update|dirty|allow_leave()|
|workspace.py:490|show_versions|更新|'versions'|—|
|workspace.py:510|change_publication|更新|'message'|—|
|workspace.py:525|withdraw_submission|更新|'message'|—|
|workspace.py:528|withdraw_submission|更新|'message'|—|
|workspace.py:532|vote|読込|'view'|—|
|workspace.py:556|vote|更新|'message'|—|
|workspace.py:651|content|state.get|'reader_excerpt'|—|
|workspace.py:765|try_approval_route|読込|'view'|—|
|workspace.py:783|try_approval_route|読込|'groups'|—|
|workspace.py:851|approval_preview_controls|読込|'me'|—|
|workspace.py:853|approval_preview_controls|読込|'me'|—|
|workspace.py:884|edit_page|読込|'view'|—|
|workspace.py:910|edit_page|読込|'me'|doc and doc.get('id')|
|workspace.py:918|edit_page|読込|'groups'|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|workspace.py:937|edit_page|state.get|'versions'|doc and settings_doc['published']|
|workspace.py:962|edit_page|state.get|'personal'|doc|
|workspace.py:965|edit_page|state.get|'use_personal'|doc|
|workspace.py:965|edit_page|state.get|'personal'|doc|
|workspace.py:994|edit_page|読込|'me'|doc|
|workspace.py:996|edit_page|読込|'groups'|doc|
|workspace.py:1037|edit_page|読込|'projects'|—|
|workspace.py:1041|edit_page|読込|'projects'|state['projects']|
|workspace.py:1047|edit_page|読込|'docs'|—|
|workspace.py:1048|edit_page|読込|'docs'|—|
|workspace.py:1049|edit_page|state.get|'section_page'|—|
|workspace.py:1064|edit_page|読込|'docs'|—|
|workspace.py:1073|group_dictionary_allowed|読込|'me'|—|
|workspace.py:1086|new_parent_options|読込|'groups'|—|
|workspace.py:1086|new_parent_options|読込|'me'|—|
|workspace.py:1111|group_input_validation|読込|'me'|—|
|workspace.py:1137|save_group|更新|'message'|—|
|workspace.py:1141|choose_group|更新|'view'|—|
|workspace.py:1145|show_roster|更新|'roster'|—|
|workspace.py:1152|invite_person|更新|'message'|—|
|workspace.py:1161|preview_admin_change|state.update|change_preview|—|
|workspace.py:1161|preview_admin_change|state.update|dirty|—|
|workspace.py:1165|commit_admin_change|読込|'change_preview'|—|
|workspace.py:1169|commit_admin_change|更新|'change_preview'|—|
|workspace.py:1171|commit_admin_change|更新|'change_preview'|—|
|workspace.py:1175|commit_admin_change|更新|'message'|—|
|workspace.py:1178|commit_admin_change|更新|'change_preview'|—|
|workspace.py:1184|commit_admin_change|更新|'message'|—|
|workspace.py:1187|commit_admin_change|更新|'message'|—|
|workspace.py:1203|change_controls|state.get|'change_preview'|—|
|workspace.py:1238|change_controls|読込|'groups'|—|
|workspace.py:1266|load_profile|更新|'profile'|—|
|workspace.py:1270|load_profile_contact|読込|'profile'|—|
|workspace.py:1277|load_profile_contact|更新|'profile'|—|
|workspace.py:1282|load_profile_contact|更新|'dirty'|—|
|workspace.py:1292|save_profile|更新|'message'|—|
|workspace.py:1296|organizations|読込|'view'|—|
|workspace.py:1299|organizations|state.get|'profile'|group is None|
|workspace.py:1311|organizations|読込|'me'|group is None|
|workspace.py:1313|organizations|読込|'groups'|group is None|
|workspace.py:1315|organizations|読込|'me'|group is None|
|workspace.py:1325|organizations|読込|'fields'|group is None|
|workspace.py:1326|organizations|読込|'groups'|group is None|
|workspace.py:1333|organizations|state.get|'roster'|group is None and g.get('can_list_members')|
|workspace.py:1333|organizations|読込|'roster'|group is None and g.get('can_list_members')|
|workspace.py:1334|organizations|読込|'roster'|group is None and g.get('can_list_members') and state.get('roster') and state['roster'][0] == g['id']|
|workspace.py:1340|organizations|読込|'me'|group is None|
|workspace.py:1341|organizations|読込|'me'|group is None|
|workspace.py:1352|organizations|読込|'fields'|—|
|workspace.py:1353|organizations|読込|'me'|—|
|workspace.py:1360|organizations|読込|'me'|—|
|workspace.py:1388|organizations|読込|'me'|—|
