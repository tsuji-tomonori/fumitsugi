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
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT review、SELECT rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|200|SELECT doc、SELECT governance、SELECT group、SELECT review、SELECT rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|403|SELECT governance、SELECT group、SELECT review|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|404|SELECT governance、SELECT review|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules`](apis/new_rule_api_rules_post.md)|プロジェクト所属者|201|INSERT rule、SELECT governance、SELECT group、UPDATE group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/approve`](apis/approve_rule_api_rules__key__approve_post.md)|規程作成者以外のプロジェクトリーダー|200|SELECT governance、SELECT group、SELECT rule、UPDATE group、UPDATE rule|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|201|INSERT review、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule、UPDATE doc、UPDATE group、UPDATE policy|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|201|INSERT review、SELECT governance、SELECT group、SELECT rule、UPDATE group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|422|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule、UPDATE group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|422|SELECT doc、SELECT governance、SELECT group、SELECT rule、UPDATE group|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[レビュー](screenshots/115-rule-title-invalid.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/inquiry-threads`](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|200|SELECT governance、SELECT inquiry|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT policy、SELECT rev|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|INSERT bulletin、SELECT bulletin、SELECT governance、SELECT group|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|SELECT governance、SELECT group|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|409|SELECT governance、SELECT group|
|[公開通知](screenshots/100-inquiry-reader-notice.png)|[`PUT /api/messages/{key}/read`](apis/read_message_api_messages__key__read_put.md)|本人に現在表示できる通知だけ|200|INSERT read-receipt、SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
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
|初期表示・再読込・未分類|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|403|SELECT governance|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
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
|初期表示・再読込・未分類|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT doc、SELECT governance、SELECT group|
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
|初期表示・再読込・未分類|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT doc、SELECT favorite、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile|
|初期表示・再読込・未分類|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|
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
|初期表示・再読込・未分類|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT audit-trace、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|INSERT bulletin、SELECT bulletin、SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|SELECT governance、SELECT group|
|初期表示・再読込・未分類|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、INSERT policy、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group|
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
|初期表示・再読込・未分類|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|422|SELECT doc、SELECT governance、SELECT group、SELECT profile|
|初期表示・再読込・未分類|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|INSERT audit、INSERT audit-trace、INSERT office-operation、SELECT doc、SELECT governance、SELECT group、SELECT office-draft、SELECT office-operation、SELECT policy、UPDATE group、UPDATE office-draft、UPDATE policy|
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
|初期表示・再読込・未分類|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT governance、INSERT org-audit、SELECT governance、SELECT org-audit、SELECT policy、SELECT profile、UPDATE governance、UPDATE policy|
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
|初期表示・再読込・未分類|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT group、SELECT policy、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|422|SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込・未分類|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|422|SELECT governance、SELECT group、SELECT policy、UPDATE group|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE personal-draft、UPDATE policy|
|初期表示・再読込・未分類|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|INSERT governance、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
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
|合成準備（画面なし）|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|合成準備（画面なし）|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|合成準備（画面なし）|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|合成準備（画面なし）|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|403|SELECT doc、SELECT governance、SELECT group|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|403|SELECT doc、SELECT governance、SELECT group、SELECT rev|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance|
|合成準備（画面なし）|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance、SELECT group|
|合成準備（画面なし）|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|
|合成準備（画面なし）|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file|
|合成準備（画面なし）|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|合成準備（画面なし）|[`GET /api/groups/{key}/members`](apis/group_members_api_groups__key__members_get.md)|管理者、所属者または所属先の管理担当|404|SELECT governance、SELECT group|
|合成準備（画面なし）|[`GET /api/inquiry-threads`](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|200|SELECT governance、SELECT inquiry|
|合成準備（画面なし）|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|合成準備（画面なし）|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|合成準備（画面なし）|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|合成準備（画面なし）|[`GET /api/profile`](apis/my_profile_api_profile_get.md)|利用中の本人の氏名と表示名、明示取得時の確認済み連絡先|200|SELECT governance、SELECT profile|
|合成準備（画面なし）|[`GET /api/reviews/{key}`](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT review、SELECT rule|
|合成準備（画面なし）|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|合成準備（画面なし）|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|INSERT audit、INSERT audit-trace、INSERT office-operation、SELECT doc、SELECT governance、SELECT group、SELECT office-draft、SELECT office-operation、SELECT policy、UPDATE group、UPDATE office-draft、UPDATE policy|
|合成準備（画面なし）|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|合成準備（画面なし）|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|SELECT doc、SELECT governance、SELECT group、SELECT office-draft、SELECT office-presence|
|合成準備（画面なし）|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|403|SELECT doc、SELECT governance、SELECT group|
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
|合成準備（画面なし）|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、SELECT governance、SELECT inquiry、UPDATE inquiry|
|合成準備（画面なし）|[`POST /api/invitations`](apis/invite_member_api_invitations_post.md)|管理者|403|SELECT governance|
|合成準備（画面なし）|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|DELETE group、INSERT governance、INSERT org-audit、SELECT doc、SELECT governance、SELECT group、SELECT org-audit、SELECT policy、SELECT rule|
|合成準備（画面なし）|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT governance、SELECT org-audit、SELECT policy、SELECT profile、UPDATE governance、UPDATE policy|
|合成準備（画面なし）|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule|
|合成準備（画面なし）|[`POST /api/organization-changes/preview`](apis/preview_change_api_organization_changes_preview_post.md)|管理者|200|SELECT governance、SELECT profile|
|合成準備（画面なし）|[`PUT /api/approval-policy`](apis/set_policy_api_approval_policy_put.md)|管理者|200|SELECT governance、SELECT policy、UPDATE policy|
|合成準備（画面なし）|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|合成準備（画面なし）|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|200|SELECT field、SELECT governance、SELECT group、UPDATE group|
|合成準備（画面なし）|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|403|SELECT field、SELECT governance、SELECT group|
|合成準備（画面なし）|[`PUT /api/messages/{key}/read`](apis/read_message_api_messages__key__read_put.md)|本人に現在表示できる通知だけ|404|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|合成準備（画面なし）|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|INSERT field、SELECT field、SELECT governance|
|合成準備（画面なし）|[`PUT /api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md)|管理者|200|SELECT field、SELECT governance、UPDATE field|
|合成準備（画面なし）|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|200|INSERT profile、SELECT governance、SELECT profile|
|[操作ガイド](screenshots/100-guide-index.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[操作ガイド](screenshots/100-guide-index.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[操作ガイド](screenshots/100-guide-index.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/activity/{trace}`](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|200|SELECT audit、SELECT audit-trace、SELECT governance|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT audit-trace、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT decision、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/inquiry-threads`](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|200|SELECT governance、SELECT inquiry|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT audit、SELECT audit-trace、SELECT governance、SELECT inquiry|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|SELECT audit、SELECT audit-trace、SELECT governance、SELECT inquiry|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT decision、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|200|INSERT audit-export、SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|409|SELECT doc、SELECT governance、SELECT group|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、INSERT inquiry-notice、SELECT governance、SELECT inquiry、UPDATE inquiry|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、SELECT governance、SELECT inquiry、UPDATE inquiry|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|409|SELECT governance、SELECT inquiry|
|[操作履歴](screenshots/100-inquiry-reader-complete.png)|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance、SELECT group|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT doc、SELECT governance、SELECT group|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[文書](screenshots/100-catalog-page-bounded.png)|[`GET /api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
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
|[文書](screenshots/100-catalog-page-bounded.png)|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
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
|[組織](screenshots/100-stopped-session.png)|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance、SELECT group、UPDATE group|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/invitations`](apis/invite_member_api_invitations_post.md)|管理者|201|INSERT profile、SELECT governance、SELECT profile|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/invitations`](apis/invite_member_api_invitations_post.md)|管理者|409|SELECT governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|DELETE group、INSERT org-audit、SELECT doc、SELECT governance、SELECT group、SELECT org-audit、SELECT policy、SELECT rule、UPDATE governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT governance、INSERT org-audit、INSERT policy、SELECT governance、SELECT org-audit、SELECT policy、SELECT profile、UPDATE governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT governance、INSERT org-audit、SELECT doc、SELECT governance、SELECT group、SELECT org-audit、SELECT policy、SELECT rule、UPDATE group|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT inquiry、SELECT org-audit、SELECT policy、SELECT profile、SELECT rev、UPDATE governance、UPDATE policy、UPDATE profile|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|200|INSERT org-audit、SELECT governance、SELECT org-audit、SELECT policy、SELECT profile、UPDATE governance、UPDATE policy|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|403|SELECT governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|409|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT inquiry、SELECT org-audit、SELECT profile、SELECT rev、UPDATE governance|
|[組織](screenshots/100-stopped-session.png)|[`POST /api/organization-changes`](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|409|SELECT doc、SELECT governance、SELECT group、SELECT org-audit、SELECT policy、SELECT rule、UPDATE governance|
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
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents/{key}/versions`](apis/public_history_api_documents__key__versions_get.md)|編集担当、確定した公開版のみ|200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/documents/{key}/versions/{revision}`](apis/archived_version_api_documents__key__versions__revision__get.md)|現在の編集担当、同じ文書の実公開履歴にある固定版のみ|200|INSERT audit、INSERT audit-trace、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT group、SELECT rule|
|[編集・承認](screenshots/454-office-book.png)|[`GET /api/rules`](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|200|SELECT governance、SELECT rule|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、INSERT policy、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/approval-preview`](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|INSERT audit、INSERT audit-trace、INSERT office-draft、INSERT office-operation、SELECT doc、SELECT governance、SELECT group、SELECT office-draft、SELECT office-operation、SELECT policy、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|INSERT audit、INSERT audit-trace、INSERT office-operation、SELECT doc、SELECT governance、SELECT group、SELECT office-draft、SELECT office-operation、SELECT policy、UPDATE group、UPDATE office-draft、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT office-draft|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|INSERT office-presence、SELECT doc、SELECT governance、SELECT group、SELECT office-draft、SELECT office-presence|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|SELECT doc、SELECT governance、SELECT group、SELECT office-draft|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|200|SELECT doc、SELECT governance、SELECT group、SELECT office-draft、SELECT office-operation|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/office`](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|409|SELECT doc、SELECT governance、SELECT group、SELECT office-draft、SELECT office-operation|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/publication`](apis/publication_control_api_documents__key__publication_post.md)|文書の管理担当|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT office-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE office-draft、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|403|SELECT doc、SELECT governance、SELECT group|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|422|SELECT doc、SELECT governance、SELECT group、SELECT policy|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT decision、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT audit-trace、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|409|SELECT doc、SELECT governance、SELECT group|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|[編集・承認](screenshots/454-office-book.png)|[`POST /api/documents/{key}/withdrawal`](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|409|SELECT doc、SELECT governance、SELECT group|
|[編集・承認](screenshots/454-office-book.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file|
|[編集・承認](screenshots/454-office-book.png)|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE personal-draft、UPDATE personal-draft-file、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|[編集・承認](screenshots/454-office-book.png)|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|409|SELECT doc、SELECT governance、SELECT group|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[質問](screenshots/100-deadline-ambiguity.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT governance、SELECT inquiry|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|[質問](screenshots/100-deadline-ambiguity.png)|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/audit-records`](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/catalog`](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/documents/{key}/metrics`](apis/metrics_api_documents__key__metrics_get.md)|所属内の監査担当・管理者または文書の所有者|200|SELECT audit、SELECT doc、SELECT field、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/documents/{key}/metrics`](apis/metrics_api_documents__key__metrics_get.md)|所属内の監査担当・管理者または文書の所有者|403|SELECT doc、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT profile、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|
|[閲覧状況](screenshots/100-metrics-page-bounded.png)|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT profile|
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

- `GET /api/access-requests`　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、編集・承認、質問、閲覧申請
- `GET /api/activity`　公開通知、初期表示・再読込・未分類、操作履歴、閲覧申請
- `GET /api/activity/{trace}`　初期表示・再読込・未分類、操作履歴
- `GET /api/approval-policy`　メタデータ・承認設定、初期表示・再読込・未分類、合成準備（画面なし）、文書、組織、閲覧状況
- `GET /api/audit-records`　初期表示・再読込・未分類、操作履歴、閲覧状況
- `GET /api/catalog`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/documents`　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、編集・承認
- `GET /api/documents/{key}`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `GET /api/documents/{key}/attachments/{name}`　初期表示・再読込・未分類、文書、編集・承認
- `GET /api/documents/{key}/audit`　初期表示・再読込・未分類、文書、閲覧状況
- `GET /api/documents/{key}/metrics`　初期表示・再読込・未分類、閲覧状況
- `GET /api/documents/{key}/personal-draft`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `GET /api/documents/{key}/versions`　初期表示・再読込・未分類、編集・承認
- `GET /api/documents/{key}/versions/{revision}`　編集・承認
- `GET /api/groups`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/groups/{key}/members`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `GET /api/inquiries`　画面での成功未観測
- `GET /api/inquiry-threads`　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴
- `GET /api/me`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/messages`　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、閲覧申請
- `GET /api/metadata`　メタデータ・承認設定、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、組織、質問、閲覧状況
- `GET /api/notices`　公開通知、初期表示・再読込・未分類、閲覧申請
- `GET /api/profile`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `GET /api/reviews/{key}`　レビュー、初期表示・再読込・未分類、合成準備（画面なし）
- `GET /api/rules`　レビュー、初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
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
- `POST /api/documents/{key}/office`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `POST /api/documents/{key}/publication`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `POST /api/documents/{key}/revisions`　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- `POST /api/documents/{key}/votes`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `POST /api/documents/{key}/withdrawal`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `POST /api/groups`　初期表示・再読込・未分類、合成準備（画面なし）、文書、組織
- `POST /api/inquiry-threads/{key}`　初期表示・再読込・未分類、合成準備（画面なし）、操作履歴
- `POST /api/invitations`　合成準備（画面なし）、組織
- `POST /api/organization-changes`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `POST /api/organization-changes/preview`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `POST /api/rules`　レビュー、初期表示・再読込・未分類
- `POST /api/rules/{key}/approve`　レビュー、初期表示・再読込・未分類
- `POST /api/rules/{key}/reviews`　レビュー、初期表示・再読込・未分類
- `POST /api/search`　レビュー、初期表示・再読込・未分類、操作履歴、文書
- `PUT /api/approval-policy`　メタデータ・承認設定、初期表示・再読込・未分類、合成準備（画面なし）、文書
- `PUT /api/documents/{key}/personal-draft`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `PUT /api/documents/{key}/settings`　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- `PUT /api/groups/{key}`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `PUT /api/messages/{key}/read`　公開通知、初期表示・再読込・未分類、合成準備（画面なし）
- `PUT /api/metadata/{key}`　メタデータ・承認設定、初期表示・再読込・未分類、合成準備（画面なし）
- `PUT /api/profile`　初期表示・再読込・未分類、合成準備（画面なし）、組織
- `PUT /api/shelf/{key}`　初期表示・再読込・未分類、文書

## 権限条件から画面を探す

- プロジェクトリーダー、承認済みの規程　レビュー、初期表示・再読込・未分類
- プロジェクト所属者　レビュー、初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- プロジェクト所属者、根拠の閲覧権限　レビュー、初期表示・再読込・未分類、合成準備（画面なし）
- 公開対象に含まれる閲覧申請者　初期表示・再読込・未分類、合成準備（画面なし）、文書、閲覧申請
- 公開対象内の承認管理者　初期表示・再読込・未分類、合成準備（画面なし）、閲覧申請
- 利用中の本人、読込時と同じ世代のみ　初期表示・再読込・未分類、合成準備（画面なし）、組織
- 利用中の本人の氏名と表示名、明示取得時の確認済み連絡先　初期表示・再読込・未分類、合成準備（画面なし）、組織
- 当該組織に現在所属する管理者・監査担当のみ　初期表示・再読込・未分類、操作履歴、閲覧状況
- 当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合　初期表示・再読込・未分類、操作履歴、閲覧状況
- 所属内の監査担当・管理者　初期表示・再読込・未分類、文書、閲覧状況
- 所属内の監査担当・管理者または文書の所有者　初期表示・再読込・未分類、閲覧状況
- 文書の管理担当　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- 文書の管理担当本人、他の申請者は管理者だけが試行可能　初期表示・再読込・未分類、編集・承認
- 文書の編集担当　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- 本人、現在の公開版を閲覧可能な場合のみ　初期表示・再読込・未分類、文書
- 本人が閲覧できる公開版　公開通知、初期表示・再読込・未分類、閲覧申請
- 本人が閲覧できる公開版の節　レビュー、初期表示・再読込・未分類、操作履歴、文書
- 本人が閲覧できる公開版の節からの引用　初期表示・再読込・未分類、文書、質問
- 本人が閲覧できる公開版または作業版　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、編集・承認
- 本人が閲覧できる公開版または作業版、節を含む　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- 本人に公開された文書の一覧・現在の引用資格の範囲のみ　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 本人に現在表示できる通知だけ　公開通知、初期表示・再読込・未分類、合成準備（画面なし）
- 本人に表示可能な所属先　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 本人の完了確認と、運営管理者の引受・引継・担当中の回答　初期表示・再読込・未分類、合成準備（画面なし）、操作履歴
- 本人の履歴・お気に入りのうち現在も閲覧可能な文書　初期表示・再読込・未分類、文書
- 本人または所属内の監査担当・管理者　公開通知、初期表示・再読込・未分類、操作履歴、閲覧申請
- 本人・運営担当者。回答と経緯は本人または現在の担当者のみ　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴
- 添付を含む版の閲覧権限　初期表示・再読込・未分類、文書、編集・承認
- 現在の所属と要対応状況に応じた本人の通知　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、閲覧申請
- 現在の編集担当、同じ文書の実公開履歴にある固定版のみ　編集・承認
- 現在も参照できる本人または組織の履歴　初期表示・再読込・未分類、操作履歴
- 現在も参照できる要求IDの問い合わせ　初期表示・再読込・未分類、操作履歴、質問
- 現在も編集権を持つ提出者本人、承認待ちの版のみ　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- 現在も閲覧対象である申請者本人、承認待ちの世代のみ　初期表示・再読込・未分類、閲覧申請
- 現在段の担当者、自己承認不可　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認、閲覧申請
- 現在編集できる本人、同一世代のみ　初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- 現在編集できる本人のみ　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
- 申請者または対象の承認担当　公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、編集・承認、質問、閲覧申請
- 管理者　メタデータ・承認設定、初期表示・再読込・未分類、合成準備（画面なし）、文書、組織、閲覧状況
- 管理者、影響確認の受領票が必要　初期表示・再読込・未分類、合成準備（画面なし）、組織
- 管理者、所属者または所属先の管理担当　初期表示・再読込・未分類、合成準備（画面なし）、組織
- 管理者、送信時に宛先の再照合が必要　公開通知、初期表示・再読込・未分類
- 管理者または所属先のリーダー　初期表示・再読込・未分類、合成準備（画面なし）、組織
- 編集担当、確定した公開版のみ　初期表示・再読込・未分類、編集・承認
- 規程のプロジェクト所属者　レビュー、初期表示・再読込・未分類、合成準備（画面なし）、編集・承認
- 規程作成者以外のプロジェクトリーダー　レビュー、初期表示・再読込・未分類
- 設定種別・親所属の作成条件を満たす利用者　初期表示・再読込・未分類、合成準備（画面なし）、文書、組織
- 認証した本人　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 認証済み利用者　メタデータ・承認設定、公開通知、初期表示・再読込・未分類、合成準備（画面なし）、操作履歴、文書、組織、質問、閲覧状況
- 運営管理者、本文を含まない受付一覧　画面での成功未観測
- 配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認　初期表示・再読込・未分類、合成準備（画面なし）、文書、編集・承認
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

## 添付取得の公開版切替と閲覧承認取消後の画面・通信・確定状態（QA-111）

同名・異なる内容の添付を持つ2版を用い、承認前の旧版、公開切替直後の旧画面、再読込後の新版、閲覧承認取消後を比較する。合成ブラウザー・実HTTP・全SQLite確定行・本文を照合。

| 操作 | APIと照会条件 | 応答 | ダウンロード開始 | 確定物理行・本文 |
|---|---|---|---|---|
|承認された閲覧者の添付取得| GET /api/documents/{key}/attachments/{name} revision=<revision>&workspace=false|200|1件・内容一致|監査2行のみ・本文不変|
|新版公開直後の古い画面| GET /api/documents/{key}/attachments/{name} revision=<revision>&workspace=false|404|0件・本文漏えいなし|不変|
|再読込した新版の同名添付| GET /api/documents/{key}/attachments/{name} revision=<revision>&workspace=false|200|1件・新版内容一致|監査2行のみ・本文不変|
|閲覧承認を取り消した後の同じ取得| GET /api/documents/{key}/attachments/{name} revision=<revision>&workspace=false|404|0件・本文漏えいなし|不変|
明示した操作区間に余分なHTTP要求がある場合や、対象版を取り違えた場合は失敗。実AWS・OSでの保存完了は検証範囲外。

## 管理・公開・通知の追加操作区間（QA-112）

| 操作区間 | 画面 | 全通信（件数） | 確定行の差分 | 本文オブジェクト |
|---|---|---|---|---|
|公開履歴の読込|workspace|GET /api/documents/{key}/versions 200  ×1|不変|不変|
|実公開の固定版を選択し、対象版の読取監査を確定|workspace|GET /api/documents/{key}/versions/{revision} 200  ×1|C audit、C audit-trace|不変|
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
文書内質問とは異なる質問画面では文書IDを送信しない。合成の同じ本人・対象版・質問で所属の有無を実DBと照合し、権限喪失後はHTTP 200の根拠不足（引用なし、監査更新なし）を確認する。

| 操作区間 | 全HTTP通信（手動・自動） | 確定行の差分 |
|---|---|---|
|文書検索（権限外・未承認版を除外）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・POST /api/search → 200×1|なし|
|検索結果から旧公開版を閲覧|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/documents/{key}?source=検索 → 200×1|C audit、C audit-trace|
|旧公開版を本人のお気に入りに追加|PUT /api/shelf/{key} → 200×1|C favorite、U doc、U group、U policy|
|改訂の承認待ちに旧公開版を質問|POST /api/answers → 200×1・GET /api/catalog?references=<document> → 200×1|C audit、C audit-trace|
|旧公開版の引用箇所を表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・GET /api/documents/{key}?revision=<revision> → 200×1|C audit、C audit-trace|
|最終承認後に旧引用を拒否・一覧のみ復帰|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・GET /api/documents/{key}?revision=<revision> → 404×1・GET /api/catalog?number=1 → 200×1|なし|
|一覧から対象スペースを選んで該当新版の行を表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?number=1&metadata=&space=<group> → 200×1|なし|
|対象スペースの一覧から新版の本文を表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/documents/{key} → 200×1|C audit、C audit-trace|
|最終承認後の新版を質問|POST /api/answers → 200×1・GET /api/catalog?references=<document> → 200×1|C audit、C audit-trace|
|新版の同一節を強調表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・GET /api/documents/{key}?revision=<revision> → 200×1|C audit、C audit-trace|
|本人の棚と現在の公開版を表示|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・GET /api/shelf?kind=お気に入り → 200×1|なし|
|本人の棚からお気に入りを解除|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog?references=<document> → 200×1・PUT /api/shelf/{key} → 200×1・GET /api/shelf?kind=お気に入り → 200×1|D favorite、U doc、U group、U policy|
|質問画面の入力超過：送信なし||なし|
|質問画面の横断質問：本人の閲覧可能版を引用|POST /api/answers → 200×1|C audit、C audit-trace|
|質問画面の横断質問：所属喪失後の同じ質問は根拠不足|POST /api/answers → 200×1|なし|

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

合成ブラウザーで個人下書き復元・属性付き申請・差戻し・取下げ・受付と再公開・最終承認を実行。全通信、確定原本・対象版・監査索引・閲覧承認を独立照合する。旧公開版は最終承認まで不変。取下げ前の審査担当画面を別版再申請後に操作した公開承認409には新旧申請・公開版・全確定行・監査・通知・outbox・原本の変化がないことを独立照合する。著者の自己承認ボタン・審査者の取下げボタンは表示せず、一般読者の直接取下げ拒否後も保存不変。公開確認中の執筆者の所属を剥奪し、その確定後を基準として本人の公開申請403と全行・本文・通知・監査・outbox不変を照合する。旧版の公開履歴を選択復元するUI/APIは未実装であり、個人下書き復元との混同はしない。実AWSへのキュー配送は対象外。

| 操作区間 | 全HTTP通信（手動・自動） | 確定行の差分 | 新しい本文 |
|---|---|---|---:|
|自分の作業を読み込む（個人下書き・属性・改訂理由）|なし|なし|0|
|旅費台帳の取込前に形式を検査し、確定行・原本・公開版が変わらないことを確認|POST /api/documents/{key}/office → 200×1|なし|0|
|属性付き改訂の公開申請|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/revisions → 201×1|C audit、C audit-trace、C rev、U doc、U group、U group、U policy|1|
|審査担当者が理由付き差戻し|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/votes → 200×1|C audit、C audit-trace、C decision、U doc、U group、U group、U policy、U rev|0|
|差戻し後の古い取下げ操作を拒否|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/withdrawal → 409×1|なし|0|
|執筆者本人による公開申請の取下げ|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/withdrawal → 200×1|C audit、C audit-trace、U doc、U group、U group、U policy、U rev|0|
|受付停止（既存閲覧承認は維持）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/publication → 200×1|C audit、C audit-trace、U doc、U group、U group、U policy|0|
|掲載停止後の再公開（旧閲覧承認は復活しない）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/publication → 200×1|C audit、C audit-trace、U doc、U group、U group、U policy|0|
|受付再開（閲覧承認は復活しない）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/publication → 200×1|C audit、C audit-trace、U doc、U group、U group、U policy|0|
|取下げ後に別版が申請された古い公開承認を拒否|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/votes → 409×1|なし|0|
|最終承認と新版切替（outboxと承認・公開監査を確定）|GET /api/me?catalog=true → 200×1・GET /api/groups → 200×1・GET /api/catalog → 200×1・GET /api/catalog?view=workspace&number=1 → 200×1・POST /api/documents/{key}/votes → 200×1|C audit、C audit、C audit-trace、C audit-trace、C outbox、U doc、U group、U group、U policy、U rev|0|
|確認中に執筆所属を失った本人の公開申請を拒否|POST /api/documents/{key}/revisions → 403×1|なし|0|

## 本人プロフィール・名簿・全体設定・組織削除の操作区間（QA-131）

合成利用者で本人プロフィールの保存・競合・連絡先確認、合成管理者で名簿の頁、メタデータの世代競合、全体の承認経路、削除影響の確認・取消・確定、旧確認票・権限喪失後の拒否と復帰を操作する。ブラウザーの要求全件、実SQL、SQLite確定物理行、再取得と原本不変を照合する。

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
|org-stale-confirm|organization|POST /api/organization-changes 409  ×1、POST /api/organization-changes/preview 200  ×1|不変|
|org-confirm|organization|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、POST /api/organization-changes 200  ×1|C org-audit、D group、U governance|
|org-denied-confirm|organization|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、POST /api/organization-changes 403  ×1|不変|
連絡先は検証済み合成境界で取得しDBには保存しない。本番・実AWSには接続しない。削除は専用の参照なし合成組織のみ。全体承認経路は試験後に復元する。

## レビュー規程・引用・判定再現（QA-318）

合成規程の一覧、提案・別担当の承認、根拠検索、誤った引用の拒否・再送、正常再現・未知ID・権限拒否。全通信・実SQL・確定物理版と同版原本を照合する。
誤引用のUPDATE groupは実行後に巻き戻り、確定行差分は0件。登録済の旧画面区間とは独立。

| 操作区間 | 開始画面 | 全通信 | 確定行差分 |
|---|---|---|---|
|review-list318|reviews|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/rules 200  ×1|不変|
|review-propose318|reviews|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/rules 200  ×1、POST /api/rules 201  ×1|C rule、U group|
|review-approve318|reviews|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/rules 200  ×1、POST /api/rules/{key}/approve 200  ×1|U group、U rule|
|review-source318|reviews|POST /api/search 200  ×1|不変|
|review-rejected318|reviews|POST /api/rules/{key}/reviews 422  ×1|不変|
|review-evaluate318|reviews|POST /api/rules/{key}/reviews 201  ×1|C review、U doc、U group、U policy|
|review-replay-missing318|reviews|GET /api/reviews/{key} 404  ×1|不変|
|review-replay318|reviews|GET /api/reviews/{key} 200  ×1|不変|
|review-replay-denied318|reviews|GET /api/reviews/{key} 403  ×1|不変|

## 本人履歴・問い合わせ受付・回答完了（QA-332）

本人履歴の要求IDから同一問い合わせ受付・再送、管理者競合拒否・引継・回答、公開通知からの本人完了までの全通信と実SQL・確定行を照合する。
再送・旧世代の拒否は確定行差分0件。回答時のみ通知行を1件追加する。登録済の旧画面区間とは独立。

| 操作区間 | 開始画面 | 全通信 | 確定行差分 |
|---|---|---|---|
|history-list332|activity-history|GET /api/activity 200 scope=self ×1、GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1|不変|
|history-detail332|activity-history|GET /api/activity/{trace} 200 scope=self ×1|不変|
|inquiry-create332|activity-history|POST /api/activity/{trace}/inquiries 200 scope=self ×1|C inquiry、C inquiry-audit|
|inquiry-repeat332|activity-history|POST /api/activity/{trace}/inquiries 200 scope=self ×1|不変|
|inquiry-board332|activity-history|GET /api/access-requests 200  ×1、GET /api/activity 200 scope=self ×1、GET /api/catalog 200  ×1、GET /api/documents 200 workspace=true ×1、GET /api/groups 200  ×1、GET /api/inquiry-threads 200  ×1、GET /api/me 200 catalog=true ×1|不変|
|inquiry-stale332|activity-history|GET /api/inquiry-threads 200  ×1、POST /api/inquiry-threads/{key} 409  ×1|不変|
|inquiry-handoff332|activity-history|GET /api/inquiry-threads 200  ×1、POST /api/inquiry-threads/{key} 200  ×1|C inquiry-audit、U inquiry|
|inquiry-answer332|activity-history|GET /api/inquiry-threads 200  ×1、POST /api/inquiry-threads/{key} 200  ×1|C inquiry-audit、C inquiry-notice、U inquiry|
|inquiry-reader-board332|notices|GET /api/access-requests 200  ×1、GET /api/activity 200 scope=self ×1、GET /api/catalog 200  ×1、GET /api/documents 200 workspace=true ×1、GET /api/groups 200  ×1、GET /api/inquiry-threads 200  ×1、GET /api/me 200 catalog=true ×1|不変|
|inquiry-confirm332|activity-history|GET /api/inquiry-threads 200  ×1、POST /api/inquiry-threads/{key} 200  ×1|C inquiry-audit、U inquiry|

## 組織作成・公開通知・閲覧状況集計（QA-334）

上位部署を管理する執筆者の組織作成、監査者の所属失効時の拒否、閲覧の実集計・明細、公開通知の全通信・物理行を照合する。
入力拒否・認可拒否・読取りには業務更新を許さず、正常組織作成では上位部署の物理版と新規組織の確定を照合する。通知生成は隔離した実ワーカーを先に実行する。

| 操作区間 | 開始画面 | 全通信 | 確定行差分 |
|---|---|---|---|
|group-invalid334|organization||不変|
|group-create334|organization|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/metadata 200  ×1、POST /api/groups 201  ×1|C group、U group|
|metrics-denied334|activity|GET /api/documents/{key}/metrics 403 by_group=true ×1|不変|
|metrics-view334|activity|GET /api/documents/{key}/metrics 200 by_group=true ×1|不変|
|audit-view334|activity|GET /api/documents/{key}/audit 200  ×1|不変|
|usage-view334|activity|GET /api/usage 200  ×1|不変|
|notice-list334|notices|GET /api/catalog 200  ×1、GET /api/groups 200  ×1、GET /api/me 200 catalog=true ×1、GET /api/messages 200  ×1、GET /api/notices 200 after=&limit=11 ×1|不変|
|notice-refresh334|notices|GET /api/messages 200  ×1|不変|

## 個人下書きの確定済み応答消失と再送（QA-176・QA-232）

|操作区間|サーバー実応答|ブラウザー到達|確定行差分|個人世代|
|---|---|---|---|---|
|初回保存|200|通信失敗|C personal-draft、C personal-draft-file、U doc、U group、U policy|1|
|同一要求の再送|200|200|なし|1|
|保存中に変更した入力の保存|200|200|U doc、U group、U personal-draft、U personal-draft-file、U policy|2|

合成執筆者の実HTTP応答を受け取った後にブラウザーへの配送だけを中断する。再送の要求・応答ハッシュ、別IDの新入力、SQLite物理版・添付スロット・公開版・監査・原本・別執筆者の不変を照合する。実AWSは対象外。

## 画面ソースからAPI・認可への逆引き

画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。
実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同一とみなさない。
作成確定後の復帰では、同じ文書の詳細・個人下書きを取得してからURLを確定する。通常遷移の自動読込と区別し、復帰で作成要求を再送しない。

| 画面／入口 | 起点 | ソース | API | 権限 | 応答の使用先 | 分岐 |
|---|---|---|---|---|---|---|
|メタデータ・承認設定|手動送信|pages/governance_ui.py:161 save_field|[PUT /api/metadata/{key}](apis/configure_metadata_api_metadata__key__put.md)|管理者|式／戻り値不使用|—|
|メタデータ・承認設定|手動送信|pages/governance_ui.py:170 save_policy|[PUT /api/approval-policy](apis/set_policy_api_approval_policy_put.md)|管理者|式／戻り値不使用|—|
|メタデータ・承認設定|画面遷移時の自動読込|components/ui.py:931 visit|[GET /api/approval-policy](apis/approval_policy_api_approval_policy_get.md)|管理者|next_page['policy']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定') and page == 'メタデータ・承認設定'|
|レビュー|参照する版の候補再検索|pages/review_ui.py:25 load_candidates|[POST /api/search](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|candidates[check]|—|
|レビュー|手動読込|pages/review_ui.py:91 replay|[GET /api/reviews/{key}](apis/replay_api_reviews__key__get.md)|プロジェクト所属者、根拠の閲覧権限|state['result']|—|
|レビュー|手動送信|pages/review_ui.py:18 approve|[POST /api/rules/{key}/approve](apis/approve_rule_api_rules__key__approve_post.md)|規程作成者以外のプロジェクトリーダー|式／戻り値不使用|—|
|レビュー|手動送信|pages/review_ui.py:77 evaluate|[POST /api/rules/{key}/reviews](apis/evaluate_api_rules__key__reviews_post.md)|プロジェクトリーダー、承認済みの規程|state['result']|—|
|レビュー|手動送信|pages/review_ui.py:9 propose|[POST /api/rules](apis/new_rule_api_rules_post.md)|プロジェクト所属者|式／戻り値不使用|—|
|レビュー|画面遷移時の自動読込|components/ui.py:890 visit|[GET /api/rules](apis/rules_api_rules_get.md)|規程のプロジェクト所属者|next_page['rules']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and page == 'レビュー'|
|全画面共通|初期認証・自動読込|app.py:842 start|[GET /api/me](apis/me_api_me_get.md)|認証した本人|state['me']|bind_session()|
|全画面共通|画面遷移時の自動読込|components/ui.py:747 visit|[GET /api/groups](apis/groups_api_groups_get.md)|本人に表示可能な所属先|(me, groups)|—|
|全画面共通|画面遷移時の自動読込|components/ui.py:747 visit|[GET /api/me](apis/me_api_me_get.md)|認証した本人|(me, groups)|—|
|全画面共通|画面遷移時の自動読込|components/ui.py:752 visit|[GET /api/catalog](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|catalog|supported|
|全画面共通|画面遷移時の自動読込|components/ui.py:755 visit|[GET /api/catalog](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|section_page|supported and paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))|
|全画面共通|画面遷移時の自動読込|components/ui.py:796 visit|[GET /api/catalog](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|catalog|citation and supported|
|公開通知|手動確認|app.py:614 preview_message|[POST /api/bulletins](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|preview|—|
|公開通知|手動読込・復帰時自動読込|app.py:605 open_messages|[GET /api/messages](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|feed|—|
|公開通知|手動送信|app.py:609 read_notice|[PUT /api/messages/{key}/read](apis/read_message_api_messages__key__read_put.md)|本人に現在表示できる通知だけ|state['feed']|—|
|公開通知|手動送信|app.py:619 publish_message|[POST /api/bulletins](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|式／戻り値不使用|—|
|公開通知|画面遷移時の自動読込|components/ui.py:882 visit|[GET /api/notices](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|公開通知|画面遷移時の自動読込|components/ui.py:884 visit|[GET /api/messages](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|next_page['feed']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|操作履歴|手動読込|app.py:91 show_event|[GET /api/activity/{trace}](apis/activity_detail_api_activity__trace__get.md)|現在も参照できる本人または組織の履歴|state['history_detail']|—|
|操作履歴|手動送信後の再読込|app.py:123 update_ticket|[POST /api/inquiry-threads/{key}](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|accepted|—|
|操作履歴|手動送信後の再読込|app.py:126 update_ticket|[GET /api/inquiry-threads](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|state['inquiries']|—|
|操作履歴|手動送信後の再読込|app.py:153 update_ticket|[GET /api/inquiry-threads](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|state['inquiries']|—|
|操作履歴|画面遷移時の自動読込|components/ui.py:897 visit|[GET /api/activity](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|history_rows|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and not (scope not in ('self', 'organization') or (scope == 'organization' and (not (me['admin'] or me['auditor']))))|
|操作履歴|画面遷移時の自動読込|components/ui.py:906 visit|[GET /api/inquiry-threads](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|inquiries|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|文書|公開表の出力・印刷前に固定版を再認可して読込|native_export_ui.py:327 fresh|[GET /api/documents/{key}](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|view|—|
|文書|手動送信|actions/reader_ai.py:76 ask_reader|[POST /api/answers](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|result|—|
|文書|手動送信|app.py:558 shelf_change|[PUT /api/shelf/{key}](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|式／戻り値不使用|—|
|文書|手動送信・別画面|pages/governance_ui.py:24 apply_access|[POST /api/documents/{key}/access-requests](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|式／戻り値不使用|—|
|文書|画面遷移時の自動読込|components/ui.py:855 visit|[GET /api/shelf](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|candidates|not (page not in [p for pages in sections.values() for p in pages]) and page == '文書' and (not key) and not (plain) and shelf in ('お気に入り', '最近')|
|文書|表紙の自動読込|pages/reader.py:24 fill_cover|[GET /api/documents/{key}/attachments/{name}](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|raw|—|
|文書|詳細・引用への遷移時読込|components/ui.py:698 public_document|[GET /api/documents/{key}](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|view|—|
|文書|質問後に表示する会話の引用版を再認可して読込|actions/reader_ai.py:50 recheck_reader_citations|[GET /api/catalog](apis/catalog_page_api_catalog_get.md)|本人に公開された文書の一覧・現在の引用資格の範囲のみ|rows|supported|
|文書|質問後に表示する会話の引用版を再認可して読込|actions/reader_ai.py:55 recheck_reader_citations|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|rows|not (supported)|
|文書・全画面の検索欄|検索・画面遷移中読込|components/ui.py:686 document_hits|[POST /api/search](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|hits|—|
|文書・編集・承認|手動取得・提出時再取得|actions/attachment_download.py:13 fetch_attachment|[GET /api/documents/{key}/attachments/{name}](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|return|—|
|組織|手動確認|pages/workspace.py:1321 preview_admin_change|[POST /api/organization-changes/preview](apis/preview_change_api_organization_changes_preview_post.md)|管理者|impact|—|
|組織|手動読込|pages/workspace.py:1306 show_roster|[GET /api/groups/{key}/members](apis/group_members_api_groups__key__members_get.md)|管理者、所属者または所属先の管理担当|state['roster']|—|
|組織|手動読込|pages/workspace.py:1427 load_profile|[GET /api/profile](apis/my_profile_api_profile_get.md)|利用中の本人の氏名と表示名、明示取得時の確認済み連絡先|state['profile']|—|
|組織|手動送信|pages/workspace.py:1296 save_group|[POST /api/groups](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|式／戻り値不使用|—|
|組織|手動送信|pages/workspace.py:1296 save_group|[PUT /api/groups/{key}](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|式／戻り値不使用|—|
|組織|手動送信|pages/workspace.py:1311 invite_person|[POST /api/invitations](apis/invite_member_api_invitations_post.md)|管理者|式／戻り値不使用|—|
|組織|手動送信|pages/workspace.py:1328 commit_admin_change|[POST /api/organization-changes](apis/commit_change_api_organization_changes_post.md)|管理者、影響確認の受領票が必要|式／戻り値不使用|—|
|組織|手動送信|pages/workspace.py:1332 commit_admin_change|[POST /api/organization-changes/preview](apis/preview_change_api_organization_changes_preview_post.md)|管理者|state['change_preview']|—|
|組織|手動送信|pages/workspace.py:1447 save_profile|[PUT /api/profile](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|式／戻り値不使用|—|
|組織|本人の確認済み連絡先を手動読込|pages/workspace.py:1438 load_profile_contact|[GET /api/profile](apis/my_profile_api_profile_get.md)|利用中の本人の氏名と表示名、明示取得時の確認済み連絡先|state['profile']|—|
|組織・メタデータ・承認設定|画面遷移時の自動読込|components/ui.py:929 visit|[GET /api/metadata](apis/metadata_api_metadata_get.md)|認証済み利用者|next_page['fields']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定')|
|編集・承認|下書きの手動保存と同一要求の再送|pages/workspace.py:454 personal_request|[PUT /api/documents/{key}/personal-draft](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|saved|—|
|編集・承認|公開済み履歴の固定版を明示選択・再読込|pages/workspace.py:609 show_archived_version|[GET /api/documents/{key}/versions/{revision}](apis/archived_version_api_documents__key__versions__revision__get.md)|現在の編集担当、同じ文書の実公開履歴にある固定版のみ|state['history_detail']|—|
|編集・承認|手動確認|pages/workspace.py:923 try_approval_route|[POST /api/documents/{key}/approval-preview](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|result|—|
|編集・承認|手動確認・送信|pages/workspace.py:139 settings|[POST /api/documents/{key}/approval-preview](apis/approval_preview_api_documents__key__approval_preview_post.md)|文書の管理担当本人、他の申請者は管理者だけが試行可能|式／戻り値不使用|any((isinstance(stage, dict) for name in ('steps', 'access_steps') for stage in proposed[name]))|
|編集・承認|手動確認・送信|pages/workspace.py:146 settings|[PUT /api/documents/{key}/settings](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|式／戻り値不使用|—|
|編集・承認|手動読込|pages/workspace.py:604 show_versions|[GET /api/documents/{key}/versions](apis/public_history_api_documents__key__versions_get.md)|編集担当、確定した公開版のみ|state['versions']|—|
|編集・承認|手動送信|pages/workspace.py:404 save|[POST /api/documents/{key}/revisions](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|式／戻り値不使用|—|
|編集・承認|手動送信|pages/workspace.py:623 change_publication|[POST /api/documents/{key}/publication](apis/publication_control_api_documents__key__publication_post.md)|文書の管理担当|式／戻り値不使用|—|
|編集・承認|手動送信|pages/workspace.py:632 withdraw_submission|[POST /api/documents/{key}/withdrawal](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|現在も編集権を持つ提出者本人、承認待ちの版のみ|式／戻り値不使用|—|
|編集・承認|手動送信|pages/workspace.py:655 vote|[POST /api/documents/{key}/votes](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|式／戻り値不使用|—|
|編集・承認|文書作成・Markdown取込の手動送信、確定後は再送しない|pages/workspace.py:95 created_document|[POST /api/documents](apis/doc_new_api_documents_post.md)|プロジェクト所属者|obj|—|
|編集・承認|画面遷移時の自動読込・作成確定後に同じ文書を開く復帰|components/ui.py:991 visit.load_detail|[GET /api/documents/{key}](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|view|key and (not destination['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and not (not row['revision'])|
|編集・承認|画面遷移時の自動読込・作成確定後に同じ文書を開く復帰|components/ui.py:996 visit.load_detail|[GET /api/documents/{key}/personal-draft](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|destination['personal']|key and (not destination['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and destination['view'].get('editable', True)|
|編集・承認・文書|Officeの取込、共同編集、公開範囲の確認と版別の出力|pages/office_ui.py:37 call|[POST /api/documents/{key}/office](apis/office_file_api_documents__key__office_post.md)|配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認|return|—|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|components/ui.py:762 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|work|supported and not (paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))) and page == '編集・承認'|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|components/ui.py:767 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|work|supported and not (paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))) and not (page == '編集・承認') and page == '操作履歴' and params.get('board')|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|components/ui.py:769 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|(public, work)|not (supported)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|components/ui.py:769 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|(public, work)|not (supported)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|components/ui.py:798 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|(public, work)|citation and not (supported)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|components/ui.py:798 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|(public, work)|citation and not (supported)|
|編集・承認・閲覧状況／旧APIの全画面互換|画面遷移時の自動読込|components/ui.py:888 visit|[GET /api/documents](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and page == '閲覧状況'|
|質問|手動送信|app.py:81 ask|[POST /api/answers](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|state['result']|—|
|質問・文書・操作履歴|手動送信・別画面|app.py:95 contact_operations|[POST /api/activity/{trace}/inquiries](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|式／戻り値不使用|—|
|閲覧状況|手動読込|app.py:301 stats|[GET /api/documents/{key}/audit](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|data|—|
|閲覧状況|手動読込|app.py:301 stats|[GET /api/documents/{key}/metrics](apis/metrics_api_documents__key__metrics_get.md)|所属内の監査担当・管理者または文書の所有者|data|—|
|閲覧状況|手動読込|app.py:333 summarize|[GET /api/usage](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|state['usage']|—|
|閲覧状況・操作履歴|同じ検索票による手動出力|app.py:381 audit_download|[POST /api/audit-export](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|rows|—|
|閲覧状況・操作履歴|手動検索・同検索のページ読込|app.py:362 audit_search|[GET /api/audit-records](apis/audit_records_api_audit_records_get.md)|当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合|state['audit_view']|—|
|閲覧申請|手動送信|pages/governance_ui.py:41 withdraw_access|[POST /api/access-requests/{key}/withdrawal](apis/withdraw_access_api_access_requests__key__withdrawal_post.md)|現在も閲覧対象である申請者本人、承認待ちの世代のみ|式／戻り値不使用|—|
|閲覧申請|手動送信|pages/governance_ui.py:51 vote_access|[POST /api/access-requests/{key}/votes](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|式／戻り値不使用|—|
|閲覧申請|手動送信|pages/governance_ui.py:79 revoke|[POST /api/access-requests/{key}/revocation](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|式／戻り値不使用|—|
|閲覧申請・操作履歴|画面遷移時の自動読込|components/ui.py:907 visit|[GET /api/access-requests](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|access_work|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|閲覧申請・操作履歴|画面遷移時の自動読込|components/ui.py:927 visit|[GET /api/access-requests](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|next_page['requests']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and page == '閲覧申請'|

### APIから画面起点を探す

| API | コード上の画面起点 | 実通信の成功・失敗 |
|---|---|---|
|GET /api/access-requests|閲覧申請・操作履歴|activity-history:200、documents:200、notices:200、questions:200、requests:200、workspace:200|
|GET /api/activity|操作履歴|activity-history:200、notices:200、requests:200|
|GET /api/activity/{trace}|操作履歴|activity-history:200|
|GET /api/approval-policy|メタデータ・承認設定|activity:200、documents:200、organization:200、settings:200|
|GET /api/audit-records|閲覧状況・操作履歴|activity-history:200、activity:200|
|GET /api/catalog|全画面共通、文書|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|
|GET /api/documents|文書、編集・承認・閲覧状況／旧APIの全画面互換|activity-history:200、documents:200、notices:200、workspace:200|
|GET /api/documents/{key}|文書、編集・承認|documents:200、documents:404、workspace:200|
|GET /api/documents/{key}/attachments/{name}|文書、文書・編集・承認|documents:200、documents:404、workspace:200|
|GET /api/documents/{key}/audit|閲覧状況|activity:200、documents:200|
|GET /api/documents/{key}/metrics|閲覧状況|activity:200、activity:403|
|GET /api/documents/{key}/personal-draft|編集・承認|documents:200、workspace:200|
|GET /api/documents/{key}/versions|編集・承認|workspace:200|
|GET /api/documents/{key}/versions/{revision}|編集・承認|workspace:200|
|GET /api/groups|全画面共通|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|
|GET /api/groups/{key}/members|組織|organization:200|
|GET /api/inquiry-threads|操作履歴|activity-history:200、notices:200|
|GET /api/me|全画面共通|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|
|GET /api/messages|公開通知|notices:200、requests:200|
|GET /api/metadata|組織・メタデータ・承認設定|activity-history:200、activity:200、documents:200、notices:200、organization:200、questions:200、settings:200|
|GET /api/notices|公開通知|notices:200、requests:200|
|GET /api/profile|組織|organization:200|
|GET /api/reviews/{key}|レビュー|reviews:200、reviews:403、reviews:404|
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
|POST /api/documents/{key}/office|編集・承認・文書|documents:200、workspace:200、workspace:409|
|POST /api/documents/{key}/publication|編集・承認|workspace:200|
|POST /api/documents/{key}/revisions|編集・承認|documents:201、workspace:201、workspace:403、workspace:422|
|POST /api/documents/{key}/votes|編集・承認|workspace:200、workspace:409|
|POST /api/documents/{key}/withdrawal|編集・承認|workspace:200、workspace:409|
|POST /api/groups|組織|documents:201、organization:201|
|POST /api/inquiry-threads/{key}|操作履歴|activity-history:200、activity-history:409|
|POST /api/invitations|組織|organization:201、organization:409|
|POST /api/organization-changes|組織|organization:200、organization:403、organization:409|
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

画面起点が明示された成功通信：58/58 API経路。準備要求と画面ラベルのない通信は成功数に含めない。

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
- 本人が閲覧できる公開版または作業版：文書、編集・承認・閲覧状況／旧APIの全画面互換
- 本人が閲覧できる公開版または作業版、節を含む：文書、編集・承認
- 本人に公開された文書の一覧・現在の引用資格の範囲のみ：全画面共通、文書
- 本人に現在表示できる通知だけ：公開通知
- 本人に表示可能な所属先：全画面共通
- 本人の完了確認と、運営管理者の引受・引継・担当中の回答：操作履歴
- 本人の履歴・お気に入りのうち現在も閲覧可能な文書：文書
- 本人または所属内の監査担当・管理者：操作履歴
- 本人・運営担当者。回答と経緯は本人または現在の担当者のみ：操作履歴
- 添付を含む版の閲覧権限：文書、文書・編集・承認
- 現在の所属と要対応状況に応じた本人の通知：公開通知
- 現在の編集担当、同じ文書の実公開履歴にある固定版のみ：編集・承認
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
- 配布は現在の公開版の読者、下書きは編集者、原本は管理者、編集用取得は管理者または取込者。応答直前に再確認：編集・承認・文書
- 閲覧できる公開文書の所有者または所属の監査担当：閲覧状況

### 画面に直接結び付かない経路

- GET /api/inquiries：従来の運営問い合わせ受信API。画面は状態・回答を含む inquiry-threads を利用する。API直接の受入試験を維持。
- 認証画面：apis.session.login・callback・logout は Cognito への遷移と /login/session の登録・削除。OpenAPI業務経路とは区別する。
- 非同期処理・DB移行： [CRUD](crud.md) と [デプロイ構成・AWS処理](infrastructure.md) を参照する。画面クリックを直接の呼出し元としない。
- API直接の全経路と確定物理行・SQLの照合は [受入証跡一覧](evidence.md) の QA-114 を参照する。これは画面操作の実測とは別であり、画面未観測を補完済みとはしない。
- 判定範囲：全通信呼出しの静的対応に対し、画面操作ごとの完全な通信区間照合は QA-046・QA-111・QA-112・QA-124・QA-125・QA-129・QA-131・QA-318・QA-332・QA-334 の個別契約に限る。実際の同版分母・未区間化の経路は次節で区別する。

### 通信を伴う操作の案内在庫（静的照合）

実ソースから導出した手動・手動操作に伴う通信起点：55種類。専用案内 9、共通案内 3、区間別案内 38、保存前の確認 1、隔離版 1、補助通信 3、未確認 0。別に自動読込 17種類。
この分母は同じAPIでも別の起点を別種類とし、同一起点の複数呼出箇所、完全なrequest引数式・直接ローカル代入候補、明示制御文脈、直接button/performの明示起点を保存する。案内との静的な関連であり、全役割・全分岐・実行合格を意味しない。補助通信・自動読込は独立した手動手順の対象外であって検査対象外ではない。変数の全データフロー、間接UI起点、全動的なquery・役割分岐・無通信操作は別途未確認である。固定基準を変更する場合はPRベースとの差分と受入の変更理由を独立レビューする。

|実ソースの操作|呼出箇所数|区分|案内・未確認事項|
|---|---:|---|---|
|`app.ask POST /api/answers`|1|専用案内|KNOW-037 / reader / 100-fallback-grounding / [manual-question-fallback-shown]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`app.audit_download POST /api/audit-export`|1|専用案内|OPS-051 / auditor / 100-audit-export / [usage-audit-export-file]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`app.audit_search GET /api/audit-records`|1|共通案内|OPS-051 / auditor / 100-audit-export / [usage-audit-export-snapshot]（共通元：app.audit_download POST /api/audit-export）。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`app.contact_operations POST /api/activity/{trace}/inquiries`|1|区間別案内|「この要求IDで運営に問い合わせる」 / inquiry / inquiry-create332。実測は下記の手動操作の案内と通信区間を参照。|
|`app.open_messages GET /api/messages`|1|区間別案内|「未読と要対応を確認」 / 100-notice-retry / notice-refresh334。実測は下記の手動操作の案内と通信区間を参照。|
|`app.preview_message POST /api/bulletins`|1|区間別案内|「対象と内容を確認」 / 100-bulletin-limit / bulletin-preview。実測は下記の手動操作の案内と通信区間を参照。|
|`app.publish_message POST /api/bulletins`|1|区間別案内|「この対象へ送信」 / 100-bulletin-limit / bulletin-send。実測は下記の手動操作の案内と通信区間を参照。|
|`app.read_notice PUT /api/messages/{key}/read`|1|専用案内|OPS-045 / reader / 100-inquiry-reader-notice / [inquiry-notice-read-still-pending]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`app.shelf_change PUT /api/shelf/{key}`|1|区間別案内|「お気に入りに追加」 / 94-favorites / reader-favorite-add。実測は下記の手動操作の案内と通信区間を参照。|
|`app.show_event GET /api/activity/{trace}`|1|区間別案内|「操作の詳細」 / inquiry / history-detail332。実測は下記の手動操作の案内と通信区間を参照。|
|`app.start GET /api/me`|1|独立手順対象外（自動読込）|初期認証・画面全体の読込。個別の手動API操作ではない。|
|`app.stats GET /api/documents/{key}/audit`|1|区間別案内|「閲覧明細」 / 100-audit-snapshot / audit-view334。実測は下記の手動操作の案内と通信区間を参照。|
|`app.stats GET /api/documents/{key}/metrics`|1|区間別案内|「集計」 / 100-metrics-page-bounded / metrics-view334。実測は下記の手動操作の案内と通信区間を参照。|
|`app.summarize GET /api/usage`|1|区間別案内|「文書横断で集計」 / 100-usage-after-move / usage-view334。実測は下記の手動操作の案内と通信区間を参照。|
|`app.update_ticket GET /api/inquiry-threads`|2|共通案内|OPS-045 / reader / 100-inquiry-reader-complete / [inquiry-notice-complete-removes-task]（共通元：app.update_ticket POST /api/inquiry-threads/{key}）。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`app.update_ticket POST /api/inquiry-threads/{key}`|1|専用案内|OPS-045 / reader / 100-inquiry-reader-complete / [inquiry-notice-complete-removes-task]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`actions.attachment_download.fetch_attachment GET /api/documents/{key}/attachments/{name}`|1|専用案内|UI-055 / reader / 157-quote-attachment-pc / [structured-quote-attachment]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`pages.governance_ui.apply_access POST /api/documents/{key}/access-requests`|1|区間別案内|「閲覧を申請」 / 100-catalog-page-bounded / access-apply。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.governance_ui.revoke POST /api/access-requests/{key}/revocation`|1|区間別案内|「取消を確定」 / 100-access-revoked / access-revoke。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.governance_ui.save_field PUT /api/metadata/{key}`|1|区間別案内|「項目を保存」 / metadata / field-create。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.governance_ui.save_policy PUT /api/approval-policy`|1|区間別案内|「全体の経路を保存」 / 100-policy-order-limit / policy-save。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.governance_ui.vote_access POST /api/access-requests/{key}/votes`|1|区間別案内|「閲覧を承認」 / access-vote / access-approve。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.governance_ui.withdraw_access POST /api/access-requests/{key}/withdrawal`|1|区間別案内|「閲覧申請を取り下げる」 / 94-access-withdrawn / access-withdraw。実測は下記の手動操作の案内と通信区間を参照。|
|`native_export_ui.fresh GET /api/documents/{key}`|1|隔離版の案内|[UI-259 / 表の出力・印刷](native-guide-traceability.md)。隔離版で版固定・再認可と失効時の拒否を確認。|
|`pages.reader.fill_cover GET /api/documents/{key}/attachments/{name}`|1|独立手順対象外（自動読込）|文書表示に伴う表紙の自動読込。|
|`actions.reader_ai.ask_reader POST /api/answers`|1|共通案内|UI-054 / reader / 157-quote-list-pc / [manual-reader-question-doc-scope]（共通元：components.ui.public_document GET /api/documents/{key}）。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`actions.reader_ai.recheck_reader_citations GET /api/catalog`|1|独立手順対象外（補助通信）|回答表示前の引用再認可。質問操作の内部読込であり、独立操作ではない。|
|`actions.reader_ai.recheck_reader_citations GET /api/documents`|1|独立手順対象外（補助通信）|回答表示前の引用再認可。旧版互換の内部読込であり、独立操作ではない。|
|`pages.review_ui.approve POST /api/rules/{key}/approve`|1|区間別案内|「規程を承認」 / 94-rule-approved / review-approve318。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.review_ui.evaluate POST /api/rules/{key}/reviews`|1|区間別案内|「判定を確定」 / 100-three-valued / review-evaluate318。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.review_ui.load_candidates POST /api/search`|1|区間別案内|「観点を確認」 / 100-replayed-grounding / review-source318。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.review_ui.propose POST /api/rules`|1|区間別案内|「承認を依頼」 / 115-rule-title-invalid / review-propose318。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.review_ui.replay GET /api/reviews/{key}`|1|区間別案内|「再現する」 / 100-replayed-grounding / review-replay318。実測は下記の手動操作の案内と通信区間を参照。|
|`components.ui.document_hits POST /api/search`|1|専用案内|KNOW-002 / reader / 100-semantic-search / [manual-semantic-search-shown]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`components.ui.public_document GET /api/documents/{key}`|1|専用案内|UI-054 / reader / 157-quote-list-pc / [manual-citation-version-read]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`components.ui.visit GET /api/access-requests`|2|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/activity`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/approval-policy`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/catalog`|3|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/documents`|7|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/groups`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/inquiry-threads`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/me`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/messages`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/metadata`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/notices`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/rules`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit GET /api/shelf`|1|独立手順対象外（自動読込）|画面遷移に伴う読込。通信を個別の手動操作として数えない。|
|`components.ui.visit.load_detail GET /api/documents/{key}`|1|独立手順対象外（自動読込）|詳細への遷移時・作成確定後の自動読込。|
|`components.ui.visit.load_detail GET /api/documents/{key}/personal-draft`|1|独立手順対象外（自動読込）|詳細への遷移時・作成確定後の自動読込。|
|`pages.office_ui.call POST /api/documents/{key}/office`|1|専用案内|PUB-456 / writer / 454-office-import / [office-inspection]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`pages.workspace.change_publication POST /api/documents/{key}/publication`|1|区間別案内|「掲載停止」 / 110-publication-paused / publication-stop。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.commit_admin_change POST /api/organization-changes`|1|区間別案内|「変更を確定」 / org-transfer / org-confirm。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.commit_admin_change POST /api/organization-changes/preview`|1|独立手順対象外（補助通信）|組織変更失敗時の影響再確認。確定操作の補助通信であり、独立操作ではない。|
|`pages.workspace.created_document POST /api/documents`|1|区間別案内|「執筆を始める」 / title / create。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.invite_person POST /api/invitations`|1|区間別案内|「招待を送る」 / 94-invite-accepted / invitation。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.load_profile GET /api/profile`|1|区間別案内|「自分のプロフィールを確認」 / 94-profile-saved / profile-open-first。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.load_profile_contact GET /api/profile`|1|専用案内|ACCESS-053 / reader / 100-profile-contact-open / [profile-contact-read-only]。リンクした代表操作以外の役割・分岐・実行は未確認。|
|`pages.workspace.personal_request PUT /api/documents/{key}/personal-draft`|1|区間別案内|「下書きを保存」 / 94-personal-files / draft。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.preview_admin_change POST /api/organization-changes/preview`|1|区間別案内|「影響範囲を確認」 / org-transfer / org-preview。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.save POST /api/documents/{key}/revisions`|1|区間別案内|「申請する」 / 100-publish-confirm / submit。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.save_group POST /api/groups`|1|区間別案内|「保存」 / group / group-create334。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.save_group PUT /api/groups/{key}`|1|区間別案内|「保存」 / group / group-settings。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.save_profile PUT /api/profile`|1|区間別案内|「プロフィールを保存」 / 94-profile-saved / profile-update。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.settings POST /api/documents/{key}/approval-preview`|1|保存前の確認|PUB-051 / 105-graph-edit-1280。条件を更新する直前の確認。試行とは別のPOSTと保存内容を照合。|
|`pages.workspace.settings PUT /api/documents/{key}/settings`|1|区間別案内|「条件を更新」 / 100-conditional-approval / document-settings。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.show_archived_version GET /api/documents/{key}/versions/{revision}`|1|区間別案内|「この公開版の内容を確認」 / 100-legacy-revision / archive-view。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.show_roster GET /api/groups/{key}/members`|1|区間別案内|「所属一覧」 / 100-roster-identity / roster-first。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.show_versions GET /api/documents/{key}/versions`|1|区間別案内|「公開履歴を確認」 / 100-legacy-revision / versions-view。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.try_approval_route POST /api/documents/{key}/approval-preview`|1|区間別案内|「保存せず承認経路を試行」 / 105-route-trial-1280 / approval-preview。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.vote POST /api/documents/{key}/votes`|1|区間別案内|「この版を承認」 / approval / writer-publication-approve。実測は下記の手動操作の案内と通信区間を参照。|
|`pages.workspace.withdraw_submission POST /api/documents/{key}/withdrawal`|1|区間別案内|「公開申請を取り下げる」 / 94-first-withdrawn / writer-publication-withdraw。実測は下記の手動操作の案内と通信区間を参照。|

## 画面操作区間・API応答項目・保存先の全経路索引

画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。

- 執筆基礎（QA-046）：6区間、契約要求19件。
- 添付取得（QA-111）：4区間、契約要求4件。
- 管理・通知（QA-112）：18区間、契約要求33件。
- 読者（QA-125）：15区間、契約要求44件。
- 閲覧申請（QA-124）：8区間、契約要求40件。
- 執筆審査（QA-129）：12区間、契約要求47件。
- 構成管理・本人（QA-131）：18区間、契約要求48件。
- レビュー（QA-318）：9区間、契約要求20件。
- 履歴・問い合わせ（QA-332）：10区間、契約要求29件。
- 組織・集計・通知（QA-334）：8区間、契約要求15件。
- 個人下書き再送（QA-176・QA-232）：2区間、契約要求3件。

区間の完全照合で成功した画面API：58/58。残り0経路は成功区間未確認。
正式集約では全画面APIの成功区間を必須とする。診断モードの未区間化の経路は下表で個別に表示する。非画面HTTP・単なる通信記録・保存先の独立契約は成功区間へ加算しない。
成功応答の項目名は[入出力スキーマ](schemas.md)の全プロパティと参照型から取得する。画面が全項目を使用・表示した証拠とは異なる。
確定行は物理表 entries の別契約 QA-114。audit-trace版の合成HTTP契約の期待差分行数を登録名とともに記載する。ordinary版・画面区間の実確定行とは混同しない。
S3・Cognito・Lambda・SQS・DSQL等の実AWS呼出しは合成通信から推定しない。[AWS構成](infrastructure.md)と[受入証跡](evidence.md)の外部境界・非同期処理を参照。

| API | 成功応答の項目 | 画面通信 | 厳密な区間 | 区間内実SQL | 別HTTP・保存先契約（期待値） |
|---|---|---|---|---|---|
|[GET /api/access-requests](apis/requests_api_access_requests_get.md)|200 application/json: [].assignee、[].author、[].can_revoke、[].can_vote、[].document、[].generation、[].id、[].next_action、[].stages、[].stages.[].actor、[].stages.[].after、[].stages.[].can_vote、[].stages.[].id、[].stages.[].label、[].stages.[].status、[].stages.[].【GraphStageProgress】、[].stages.[].【Stage】、[].status、[].steps、[].task_kind、[].title、[].votes、[].【AccessTask】|activity-history:200、documents:200、notices:200、questions:200、requests:200、workspace:200|access-apply:200、access-approve:200、access-reapply-rejected:200、access-reapply-revoked:200、access-reject:200、access-revoke:200、access-stale-vote:200、access-withdraw:200、inquiry-board332:200、inquiry-reader-board332:200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|access-list(200・確定差分0行)、access-list-rejected(200・確定差分0行)|
|[GET /api/activity](apis/activity_list_api_activity_get.md)|200 application/json: [].kind、[].time、[].trace、[].【Activity】|activity-history:200、notices:200、requests:200|history-list332:200、inquiry-board332:200、inquiry-reader-board332:200|SELECT audit、SELECT governance|activity(200・確定差分0行)、activity-organization(200・確定差分0行)|
|[GET /api/activity/{trace}](apis/activity_detail_api_activity__trace__get.md)|200 application/json: [].kind、[].time、[].trace、[].【Activity】|activity-history:200|history-detail332:200|SELECT audit、SELECT audit-trace、SELECT governance|activity-detail(200・確定差分0行)|
|[GET /api/approval-policy](apis/approval_policy_api_approval_policy_get.md)|200 application/json: access_steps、generation、id、steps、【Policy】|activity:200、documents:200、organization:200、settings:200|field-create:200、field-update:200、policy-save:200|SELECT governance、SELECT policy|policy-read(200・確定差分0行)|
|[GET /api/audit-records](apis/audit_records_api_audit_records_get.md)|200 application/json: as_of、page、pages、rows、rows.[].actor、rows.[].decision、rows.[].decision.actor、rows.[].decision.id、rows.[].decision.reason_recorded、rows.[].decision.result、rows.[].decision.time、rows.[].decision.【AuditDecision】、rows.[].document、rows.[].id、rows.[].kind、rows.[].reason_recorded、rows.[].revision、rows.[].time、rows.[].trace、rows.[].【ExportedEvent】、snapshot、total、【AuditPage】|activity-history:200、activity:200|audit-search:200|SELECT audit、SELECT doc、SELECT governance、SELECT group|audit-access-rejected(200・確定差分0行)、audit-document-trace(200・確定差分0行)、audit-global(200・確定差分0行)、audit-reasoned-publication(200・確定差分0行)、audit-records(200・確定差分0行)、audit-trace(200・確定差分0行)|
|[GET /api/catalog](apis/catalog_page_api_catalog_get.md)|200 application/json: metrics、number、pending_total、permitted、permitted.[].id、permitted.[].metadata、permitted.[].project、permitted.[].revision、permitted.[].【PermittedVersion】、rows、rows.[].can_view_metrics、rows.[].id、rows.[].metadata、rows.[].pending、rows.[].requires_request、rows.[].revision、rows.[].sequence、rows.[].title、rows.[].【DocumentSummary】、spaces、total、work、【CatalogPage】|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|access-apply:200、access-approve:200、access-reapply-rejected:200、access-reapply-revoked:200、access-reject:200、access-revoke:200、access-stale-vote:200、access-withdraw:200、create:200、document-settings:200、field-create:200、field-update:200、group-create334:200、group-settings:200、history-list332:200、inquiry-board332:200、inquiry-reader-board332:200、invitation:200、notice-list334:200、open:200、org-cancel:200、org-confirm:200、org-denied-confirm:200、policy-save:200、profile-update:200、publication-stop:200、reader-cite-new:200、reader-cite-old:200、reader-cite-stale:200、reader-favorite-list:200、reader-favorite-remove:200、reader-open-new:200、reader-open-space:200、reader-question-new:200、reader-question-old:200、reader-search-open:200、reader-search:200、review-approve318:200、review-list318:200、review-propose318:200、submit:200、writer-intake-close:200、writer-intake-reopen:200、writer-metadata-submit:200、writer-publication-approve:200、writer-publication-reject:200、writer-publication-stale-vote:200、writer-publication-withdraw:200、writer-republish:200、writer-withdraw-stale:200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|catalog(200・確定差分0行)、catalog-draft-preview(200・確定差分0行)、catalog-filtered(200・確定差分0行)|
|[GET /api/documents](apis/documents_api_documents_get.md)|200 application/json: [].can_view_metrics、[].id、[].metadata、[].pending、[].requires_request、[].revision、[].sequence、[].title、[].【DocumentSummary】|activity-history:200、documents:200、notices:200、workspace:200|create:200、inquiry-board332:200、inquiry-reader-board332:200、open:200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|document-list(200・確定差分0行)、document-single-list(200・確定差分0行)|
|[GET /api/documents/{key}](apis/doc_read_api_documents__key__get.md)|200 application/json: attachment_details、attachment_details.[].media_type、attachment_details.[].name、attachment_details.[].size、attachment_details.[].【AttachmentDetails】、attachments、author、cover、cover.height、cover.media_type、cover.name、cover.size、cover.width、cover.【CoverImage】、created、document、id、metadata、number、publication_comparison、publication_comparison.base、publication_comparison.base_number、publication_comparison.changes、publication_comparison.changes.[].added、publication_comparison.changes.[].removed、publication_comparison.changes.[].【TextChange】、publication_comparison.proposed、publication_comparison.reason、publication_comparison.spreadsheet_changes、publication_comparison.spreadsheet_changes.[].after、publication_comparison.spreadsheet_changes.[].after.【JsonValue】、publication_comparison.spreadsheet_changes.[].before、publication_comparison.spreadsheet_changes.[].before.【JsonValue】、publication_comparison.spreadsheet_changes.[].kind、publication_comparison.spreadsheet_changes.[].target、publication_comparison.spreadsheet_changes.[].【NativeChange】、publication_comparison.【PublicationComparison】、published_on、sections、sections.[].heading、sections.[].text、sections.[].【SectionContent】、spreadsheet、spreadsheet.chart_placements、spreadsheet.chart_placements.[].chart、spreadsheet.chart_placements.[].section、spreadsheet.chart_placements.[].【ChartPlacement】、spreadsheet.chart_views、spreadsheet.chart_views.[].alt、spreadsheet.chart_views.[].category、spreadsheet.chart_views.[].height、spreadsheet.chart_views.[].id、spreadsheet.chart_views.[].kind、spreadsheet.chart_views.[].labels、spreadsheet.chart_views.[].legend、spreadsheet.chart_views.[].named、spreadsheet.chart_views.[].orientation、spreadsheet.chart_views.[].pivot、spreadsheet.chart_views.[].range、spreadsheet.chart_views.[].range.first_column、spreadsheet.chart_views.[].range.first_row、spreadsheet.chart_views.[].range.last_column、spreadsheet.chart_views.[].range.last_row、spreadsheet.chart_views.[].range.【Range】、spreadsheet.chart_views.[].scope、spreadsheet.chart_views.[].series、spreadsheet.chart_views.[].series.[].color、spreadsheet.chart_views.[].series.[].field、spreadsheet.chart_views.[].series.[].marker、spreadsheet.chart_views.[].series.[].name、spreadsheet.chart_views.[].series.[].stroke、spreadsheet.chart_views.[].series.[].【ChartSeries】、spreadsheet.chart_views.[].sheet、spreadsheet.chart_views.[].table、spreadsheet.chart_views.[].title、spreadsheet.chart_views.[].unit、spreadsheet.chart_views.[].width、spreadsheet.chart_views.[].x_label、spreadsheet.chart_views.[].x_max、spreadsheet.chart_views.[].x_min、spreadsheet.chart_views.[].y_label、spreadsheet.chart_views.[].y_max、spreadsheet.chart_views.[].y_min、spreadsheet.chart_views.[].【ChartView】、spreadsheet.document、spreadsheet.format_version、spreadsheet.placements、spreadsheet.placements.[].section、spreadsheet.placements.[].table、spreadsheet.placements.[].【Placement】、spreadsheet.removed_charts、spreadsheet.removed_tables、spreadsheet.tables、spreadsheet.tables.[].id、spreadsheet.tables.[].initial_sheet、spreadsheet.tables.[].layout_version、spreadsheet.tables.[].name、spreadsheet.tables.[].removed_sheets、spreadsheet.tables.[].sheets、spreadsheet.tables.[].sheets.[].calculation_at、spreadsheet.tables.[].sheets.[].calculation_version、spreadsheet.tables.[].sheets.[].calculation_zone、spreadsheet.tables.[].sheets.[].cells、spreadsheet.tables.[].sheets.[].cells.[].column、spreadsheet.tables.[].sheets.[].cells.[].formula、spreadsheet.tables.[].sheets.[].cells.[].input、spreadsheet.tables.[].sheets.[].cells.[].input.kind、spreadsheet.tables.[].sheets.[].cells.[].input.value、spreadsheet.tables.[].sheets.[].cells.[].input.【Value】、spreadsheet.tables.[].sheets.[].cells.[].result、spreadsheet.tables.[].sheets.[].cells.[].result.kind、spreadsheet.tables.[].sheets.[].cells.[].result.value、spreadsheet.tables.[].sheets.[].cells.[].result.【Value】、spreadsheet.tables.[].sheets.[].cells.[].row、spreadsheet.tables.[].sheets.[].cells.[].style、spreadsheet.tables.[].sheets.[].cells.[].style.alignment、spreadsheet.tables.[].sheets.[].cells.[].style.background、spreadsheet.tables.[].sheets.[].cells.[].style.bold、spreadsheet.tables.[].sheets.[].cells.[].style.borders、spreadsheet.tables.[].sheets.[].cells.[].style.font、spreadsheet.tables.[].sheets.[].cells.[].style.font_size、spreadsheet.tables.[].sheets.[].cells.[].style.foreground、spreadsheet.tables.[].sheets.[].cells.[].style.indent、spreadsheet.tables.[].sheets.[].cells.[].style.italic、spreadsheet.tables.[].sheets.[].cells.[].style.negative、spreadsheet.tables.[].sheets.[].cells.[].style.number_format、spreadsheet.tables.[].sheets.[].cells.[].style.orientation、spreadsheet.tables.[].sheets.[].cells.[].style.strikethrough、spreadsheet.tables.[].sheets.[].cells.[].style.underline、spreadsheet.tables.[].sheets.[].cells.[].style.vertical、spreadsheet.tables.[].sheets.[].cells.[].style.wrap、spreadsheet.tables.[].sheets.[].cells.[].style.zero、spreadsheet.tables.[].sheets.[].cells.[].style.【Style】、spreadsheet.tables.[].sheets.[].cells.[].【Cell】、spreadsheet.tables.[].sheets.[].charts、spreadsheet.tables.[].sheets.[].charts.[].id、spreadsheet.tables.[].sheets.[].charts.[].kind、spreadsheet.tables.[].sheets.[].charts.[].pivot、spreadsheet.tables.[].sheets.[].charts.[].source、spreadsheet.tables.[].sheets.[].charts.[].source.first_column、spreadsheet.tables.[].sheets.[].charts.[].source.first_row、spreadsheet.tables.[].sheets.[].charts.[].source.last_column、spreadsheet.tables.[].sheets.[].charts.[].source.last_row、spreadsheet.tables.[].sheets.[].charts.[].source.【Range】、spreadsheet.tables.[].sheets.[].charts.[].title、spreadsheet.tables.[].sheets.[].charts.[].【Chart】、spreadsheet.tables.[].sheets.[].columns、spreadsheet.tables.[].sheets.[].columns.[].frozen、spreadsheet.tables.[].sheets.[].columns.[].hidden、spreadsheet.tables.[].sheets.[].columns.[].id、spreadsheet.tables.[].sheets.[].columns.[].size、spreadsheet.tables.[].sheets.[].columns.[].【Axis】、spreadsheet.tables.[].sheets.[].data_tables、spreadsheet.tables.[].sheets.[].data_tables.[].filters、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].column、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].mode、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].text、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].【DataFilter】、spreadsheet.tables.[].sheets.[].data_tables.[].id、spreadsheet.tables.[].sheets.[].data_tables.[].name、spreadsheet.tables.[].sheets.[].data_tables.[].range、spreadsheet.tables.[].sheets.[].data_tables.[].range.first_column、spreadsheet.tables.[].sheets.[].data_tables.[].range.first_row、spreadsheet.tables.[].sheets.[].data_tables.[].range.last_column、spreadsheet.tables.[].sheets.[].data_tables.[].range.last_row、spreadsheet.tables.[].sheets.[].data_tables.[].range.【Range】、spreadsheet.tables.[].sheets.[].data_tables.[].【NamedDataTable】、spreadsheet.tables.[].sheets.[].format_rules、spreadsheet.tables.[].sheets.[].format_rules.[].background、spreadsheet.tables.[].sheets.[].format_rules.[].bar、spreadsheet.tables.[].sheets.[].format_rules.[].foreground、spreadsheet.tables.[].sheets.[].format_rules.[].formula、spreadsheet.tables.[].sheets.[].format_rules.[].icon、spreadsheet.tables.[].sheets.[].format_rules.[].id、spreadsheet.tables.[].sheets.[].format_rules.[].kind、spreadsheet.tables.[].sheets.[].format_rules.[].operator、spreadsheet.tables.[].sheets.[].format_rules.[].range、spreadsheet.tables.[].sheets.[].format_rules.[].range.first_column、spreadsheet.tables.[].sheets.[].format_rules.[].range.first_row、spreadsheet.tables.[].sheets.[].format_rules.[].range.last_column、spreadsheet.tables.[].sheets.[].format_rules.[].range.last_row、spreadsheet.tables.[].sheets.[].format_rules.[].range.【Range】、spreadsheet.tables.[].sheets.[].format_rules.[].value、spreadsheet.tables.[].sheets.[].format_rules.[].value.kind、spreadsheet.tables.[].sheets.[].format_rules.[].value.value、spreadsheet.tables.[].sheets.[].format_rules.[].value.【Value】、spreadsheet.tables.[].sheets.[].format_rules.[].【ConditionalRule】、spreadsheet.tables.[].sheets.[].hidden、spreadsheet.tables.[].sheets.[].id、spreadsheet.tables.[].sheets.[].merges、spreadsheet.tables.[].sheets.[].merges.[].first_column、spreadsheet.tables.[].sheets.[].merges.[].first_row、spreadsheet.tables.[].sheets.[].merges.[].last_column、spreadsheet.tables.[].sheets.[].merges.[].last_row、spreadsheet.tables.[].sheets.[].merges.[].【Range】、spreadsheet.tables.[].sheets.[].name、spreadsheet.tables.[].sheets.[].pivot_views、spreadsheet.tables.[].sheets.[].pivot_views.[].column_depth、spreadsheet.tables.[].sheets.[].pivot_views.[].columns、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].direction、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].group、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].【PivotAxis】、spreadsheet.tables.[].sheets.[].pivot_views.[].destination、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.column、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.row、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.【PivotDestination】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].mode、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].text、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].【DataFilter】、spreadsheet.tables.[].sheets.[].pivot_views.[].id、spreadsheet.tables.[].sheets.[].pivot_views.[].row_depth、spreadsheet.tables.[].sheets.[].pivot_views.[].rows、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].direction、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].group、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].【PivotAxis】、spreadsheet.tables.[].sheets.[].pivot_views.[].scope、spreadsheet.tables.[].sheets.[].pivot_views.[].source、spreadsheet.tables.[].sheets.[].pivot_views.[].source.first_column、spreadsheet.tables.[].sheets.[].pivot_views.[].source.first_row、spreadsheet.tables.[].sheets.[].pivot_views.[].source.last_column、spreadsheet.tables.[].sheets.[].pivot_views.[].source.last_row、spreadsheet.tables.[].sheets.[].pivot_views.[].source.【Range】、spreadsheet.tables.[].sheets.[].pivot_views.[].source_sheet、spreadsheet.tables.[].sheets.[].pivot_views.[].table、spreadsheet.tables.[].sheets.[].pivot_views.[].values、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].aggregate、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].ratio、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].【PivotValue】、spreadsheet.tables.[].sheets.[].pivot_views.[].【PivotView】、spreadsheet.tables.[].sheets.[].pivots、spreadsheet.tables.[].sheets.[].pivots.[].aggregate、spreadsheet.tables.[].sheets.[].pivots.[].columns、spreadsheet.tables.[].sheets.[].pivots.[].id、spreadsheet.tables.[].sheets.[].pivots.[].rows、spreadsheet.tables.[].sheets.[].pivots.[].source、spreadsheet.tables.[].sheets.[].pivots.[].source.first_column、spreadsheet.tables.[].sheets.[].pivots.[].source.first_row、spreadsheet.tables.[].sheets.[].pivots.[].source.last_column、spreadsheet.tables.[].sheets.[].pivots.[].source.last_row、spreadsheet.tables.[].sheets.[].pivots.[].source.【Range】、spreadsheet.tables.[].sheets.[].pivots.[].value_column、spreadsheet.tables.[].sheets.[].pivots.[].【Pivot】、spreadsheet.tables.[].sheets.[].protections、spreadsheet.tables.[].sheets.[].protections.[].id、spreadsheet.tables.[].sheets.[].protections.[].range、spreadsheet.tables.[].sheets.[].protections.[].range.first_column、spreadsheet.tables.[].sheets.[].protections.[].range.first_row、spreadsheet.tables.[].sheets.[].protections.[].range.last_column、spreadsheet.tables.[].sheets.[].protections.[].range.last_row、spreadsheet.tables.[].sheets.[].protections.[].range.【Range】、spreadsheet.tables.[].sheets.[].protections.[].【Protection】、spreadsheet.tables.[].sheets.[].removed_rules、spreadsheet.tables.[].sheets.[].rows、spreadsheet.tables.[].sheets.[].rows.[].frozen、spreadsheet.tables.[].sheets.[].rows.[].hidden、spreadsheet.tables.[].sheets.[].rows.[].id、spreadsheet.tables.[].sheets.[].rows.[].size、spreadsheet.tables.[].sheets.[].rows.[].【Axis】、spreadsheet.tables.[].sheets.[].table_formula、spreadsheet.tables.[].sheets.[].validation_rules、spreadsheet.tables.[].sheets.[].validation_rules.[].allow_blank、spreadsheet.tables.[].sheets.[].validation_rules.[].choices、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].kind、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].value、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].formula、spreadsheet.tables.[].sheets.[].validation_rules.[].id、spreadsheet.tables.[].sheets.[].validation_rules.[].kind、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.kind、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.value、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.kind、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.value、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].mode、spreadsheet.tables.[].sheets.[].validation_rules.[].range、spreadsheet.tables.[].sheets.[].validation_rules.[].range.first_column、spreadsheet.tables.[].sheets.[].validation_rules.[].range.first_row、spreadsheet.tables.[].sheets.[].validation_rules.[].range.last_column、spreadsheet.tables.[].sheets.[].validation_rules.[].range.last_row、spreadsheet.tables.[].sheets.[].validation_rules.[].range.【Range】、spreadsheet.tables.[].sheets.[].validation_rules.[].【ValidationRule】、spreadsheet.tables.[].sheets.[].【Sheet】、spreadsheet.tables.[].【Table】、spreadsheet.【Workbook】、status、title、【DocumentVersion】|documents:200、documents:404、workspace:200|open:200、reader-cite-new:200、reader-cite-old:200、reader-cite-stale:404、reader-open-new:200、reader-search-open:200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|archive-ordinary-old-denied(404・確定差分0行)、compare-workspace(200・確定差分2行)、doc-read(200・確定差分2行)、leader-workspace(200・確定差分2行)、native-new-read(200・確定差分2行)、native-old-read(200・確定差分2行)、publication-rejected-workspace(200・確定差分2行)、revoked-read(404・確定差分0行)|
|[GET /api/documents/{key}/attachments/{name}](apis/download_api_documents__key__attachments__name__get.md)|200 application/octet-stream: 項目なし／単一値|documents:200、documents:404、workspace:200|attachment-allowed:200、attachment-current-version:200、attachment-revoked:404、attachment-stale-version:404|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|archive-attachment-old-denied(404・確定差分0行)、download(200・確定差分2行)|
|[GET /api/documents/{key}/audit](apis/audit_api_documents__key__audit_get.md)|200 application/json: [].actor、[].document、[].id、[].kind、[].revision、[].time、[].【AuditEvent】|activity:200、documents:200|audit-view334:200|SELECT audit、SELECT doc、SELECT governance、SELECT group|audit(200・確定差分0行)|
|[GET /api/documents/{key}/metrics](apis/metrics_api_documents__key__metrics_get.md)|200 application/json: citations、readers、views、【Metrics】|activity:200、activity:403|metrics-denied334:403、metrics-view334:200|SELECT audit、SELECT doc、SELECT field、SELECT governance、SELECT group|metrics(200・確定差分0行)|
|[GET /api/documents/{key}/personal-draft](apis/draft_read_api_documents__key__personal_draft_get.md)|200 application/json: draft、draft.attachments、draft.attachments.[].data、draft.attachments.[].name、draft.attachments.[].【DraftAttachment】、draft.cover_attachment、draft.expected、draft.generation、draft.metadata、draft.reason、draft.spreadsheet、draft.spreadsheet.chart_placements、draft.spreadsheet.chart_placements.[].chart、draft.spreadsheet.chart_placements.[].section、draft.spreadsheet.chart_placements.[].【ChartPlacement】、draft.spreadsheet.chart_views、draft.spreadsheet.chart_views.[].alt、draft.spreadsheet.chart_views.[].category、draft.spreadsheet.chart_views.[].height、draft.spreadsheet.chart_views.[].id、draft.spreadsheet.chart_views.[].kind、draft.spreadsheet.chart_views.[].labels、draft.spreadsheet.chart_views.[].legend、draft.spreadsheet.chart_views.[].named、draft.spreadsheet.chart_views.[].orientation、draft.spreadsheet.chart_views.[].pivot、draft.spreadsheet.chart_views.[].range、draft.spreadsheet.chart_views.[].range.first_column、draft.spreadsheet.chart_views.[].range.first_row、draft.spreadsheet.chart_views.[].range.last_column、draft.spreadsheet.chart_views.[].range.last_row、draft.spreadsheet.chart_views.[].range.【Range】、draft.spreadsheet.chart_views.[].scope、draft.spreadsheet.chart_views.[].series、draft.spreadsheet.chart_views.[].series.[].color、draft.spreadsheet.chart_views.[].series.[].field、draft.spreadsheet.chart_views.[].series.[].marker、draft.spreadsheet.chart_views.[].series.[].name、draft.spreadsheet.chart_views.[].series.[].stroke、draft.spreadsheet.chart_views.[].series.[].【ChartSeries】、draft.spreadsheet.chart_views.[].sheet、draft.spreadsheet.chart_views.[].table、draft.spreadsheet.chart_views.[].title、draft.spreadsheet.chart_views.[].unit、draft.spreadsheet.chart_views.[].width、draft.spreadsheet.chart_views.[].x_label、draft.spreadsheet.chart_views.[].x_max、draft.spreadsheet.chart_views.[].x_min、draft.spreadsheet.chart_views.[].y_label、draft.spreadsheet.chart_views.[].y_max、draft.spreadsheet.chart_views.[].y_min、draft.spreadsheet.chart_views.[].【ChartView】、draft.spreadsheet.document、draft.spreadsheet.format_version、draft.spreadsheet.placements、draft.spreadsheet.placements.[].section、draft.spreadsheet.placements.[].table、draft.spreadsheet.placements.[].【Placement】、draft.spreadsheet.removed_charts、draft.spreadsheet.removed_tables、draft.spreadsheet.tables、draft.spreadsheet.tables.[].id、draft.spreadsheet.tables.[].initial_sheet、draft.spreadsheet.tables.[].layout_version、draft.spreadsheet.tables.[].name、draft.spreadsheet.tables.[].removed_sheets、draft.spreadsheet.tables.[].sheets、draft.spreadsheet.tables.[].sheets.[].calculation_at、draft.spreadsheet.tables.[].sheets.[].calculation_version、draft.spreadsheet.tables.[].sheets.[].calculation_zone、draft.spreadsheet.tables.[].sheets.[].cells、draft.spreadsheet.tables.[].sheets.[].cells.[].column、draft.spreadsheet.tables.[].sheets.[].cells.[].formula、draft.spreadsheet.tables.[].sheets.[].cells.[].input、draft.spreadsheet.tables.[].sheets.[].cells.[].input.kind、draft.spreadsheet.tables.[].sheets.[].cells.[].input.value、draft.spreadsheet.tables.[].sheets.[].cells.[].input.【Value】、draft.spreadsheet.tables.[].sheets.[].cells.[].result、draft.spreadsheet.tables.[].sheets.[].cells.[].result.kind、draft.spreadsheet.tables.[].sheets.[].cells.[].result.value、draft.spreadsheet.tables.[].sheets.[].cells.[].result.【Value】、draft.spreadsheet.tables.[].sheets.[].cells.[].row、draft.spreadsheet.tables.[].sheets.[].cells.[].style、draft.spreadsheet.tables.[].sheets.[].cells.[].style.alignment、draft.spreadsheet.tables.[].sheets.[].cells.[].style.background、draft.spreadsheet.tables.[].sheets.[].cells.[].style.bold、draft.spreadsheet.tables.[].sheets.[].cells.[].style.borders、draft.spreadsheet.tables.[].sheets.[].cells.[].style.font、draft.spreadsheet.tables.[].sheets.[].cells.[].style.font_size、draft.spreadsheet.tables.[].sheets.[].cells.[].style.foreground、draft.spreadsheet.tables.[].sheets.[].cells.[].style.indent、draft.spreadsheet.tables.[].sheets.[].cells.[].style.italic、draft.spreadsheet.tables.[].sheets.[].cells.[].style.negative、draft.spreadsheet.tables.[].sheets.[].cells.[].style.number_format、draft.spreadsheet.tables.[].sheets.[].cells.[].style.orientation、draft.spreadsheet.tables.[].sheets.[].cells.[].style.strikethrough、draft.spreadsheet.tables.[].sheets.[].cells.[].style.underline、draft.spreadsheet.tables.[].sheets.[].cells.[].style.vertical、draft.spreadsheet.tables.[].sheets.[].cells.[].style.wrap、draft.spreadsheet.tables.[].sheets.[].cells.[].style.zero、draft.spreadsheet.tables.[].sheets.[].cells.[].style.【Style】、draft.spreadsheet.tables.[].sheets.[].cells.[].【Cell】、draft.spreadsheet.tables.[].sheets.[].charts、draft.spreadsheet.tables.[].sheets.[].charts.[].id、draft.spreadsheet.tables.[].sheets.[].charts.[].kind、draft.spreadsheet.tables.[].sheets.[].charts.[].pivot、draft.spreadsheet.tables.[].sheets.[].charts.[].source、draft.spreadsheet.tables.[].sheets.[].charts.[].source.first_column、draft.spreadsheet.tables.[].sheets.[].charts.[].source.first_row、draft.spreadsheet.tables.[].sheets.[].charts.[].source.last_column、draft.spreadsheet.tables.[].sheets.[].charts.[].source.last_row、draft.spreadsheet.tables.[].sheets.[].charts.[].source.【Range】、draft.spreadsheet.tables.[].sheets.[].charts.[].title、draft.spreadsheet.tables.[].sheets.[].charts.[].【Chart】、draft.spreadsheet.tables.[].sheets.[].columns、draft.spreadsheet.tables.[].sheets.[].columns.[].frozen、draft.spreadsheet.tables.[].sheets.[].columns.[].hidden、draft.spreadsheet.tables.[].sheets.[].columns.[].id、draft.spreadsheet.tables.[].sheets.[].columns.[].size、draft.spreadsheet.tables.[].sheets.[].columns.[].【Axis】、draft.spreadsheet.tables.[].sheets.[].data_tables、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].column、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.kind、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.value、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.【Value】、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].mode、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].text、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.kind、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.value、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.【Value】、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].kind、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].value、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].【Value】、draft.spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].【DataFilter】、draft.spreadsheet.tables.[].sheets.[].data_tables.[].id、draft.spreadsheet.tables.[].sheets.[].data_tables.[].name、draft.spreadsheet.tables.[].sheets.[].data_tables.[].range、draft.spreadsheet.tables.[].sheets.[].data_tables.[].range.first_column、draft.spreadsheet.tables.[].sheets.[].data_tables.[].range.first_row、draft.spreadsheet.tables.[].sheets.[].data_tables.[].range.last_column、draft.spreadsheet.tables.[].sheets.[].data_tables.[].range.last_row、draft.spreadsheet.tables.[].sheets.[].data_tables.[].range.【Range】、draft.spreadsheet.tables.[].sheets.[].data_tables.[].【NamedDataTable】、draft.spreadsheet.tables.[].sheets.[].format_rules、draft.spreadsheet.tables.[].sheets.[].format_rules.[].background、draft.spreadsheet.tables.[].sheets.[].format_rules.[].bar、draft.spreadsheet.tables.[].sheets.[].format_rules.[].foreground、draft.spreadsheet.tables.[].sheets.[].format_rules.[].formula、draft.spreadsheet.tables.[].sheets.[].format_rules.[].icon、draft.spreadsheet.tables.[].sheets.[].format_rules.[].id、draft.spreadsheet.tables.[].sheets.[].format_rules.[].kind、draft.spreadsheet.tables.[].sheets.[].format_rules.[].operator、draft.spreadsheet.tables.[].sheets.[].format_rules.[].range、draft.spreadsheet.tables.[].sheets.[].format_rules.[].range.first_column、draft.spreadsheet.tables.[].sheets.[].format_rules.[].range.first_row、draft.spreadsheet.tables.[].sheets.[].format_rules.[].range.last_column、draft.spreadsheet.tables.[].sheets.[].format_rules.[].range.last_row、draft.spreadsheet.tables.[].sheets.[].format_rules.[].range.【Range】、draft.spreadsheet.tables.[].sheets.[].format_rules.[].value、draft.spreadsheet.tables.[].sheets.[].format_rules.[].value.kind、draft.spreadsheet.tables.[].sheets.[].format_rules.[].value.value、draft.spreadsheet.tables.[].sheets.[].format_rules.[].value.【Value】、draft.spreadsheet.tables.[].sheets.[].format_rules.[].【ConditionalRule】、draft.spreadsheet.tables.[].sheets.[].hidden、draft.spreadsheet.tables.[].sheets.[].id、draft.spreadsheet.tables.[].sheets.[].merges、draft.spreadsheet.tables.[].sheets.[].merges.[].first_column、draft.spreadsheet.tables.[].sheets.[].merges.[].first_row、draft.spreadsheet.tables.[].sheets.[].merges.[].last_column、draft.spreadsheet.tables.[].sheets.[].merges.[].last_row、draft.spreadsheet.tables.[].sheets.[].merges.[].【Range】、draft.spreadsheet.tables.[].sheets.[].name、draft.spreadsheet.tables.[].sheets.[].pivot_views、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].column_depth、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].columns、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].column、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].direction、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].group、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].【PivotAxis】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].destination、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].destination.column、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].destination.row、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].destination.【PivotDestination】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].column、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.kind、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.value、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.【Value】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].mode、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].text、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.kind、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.value、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.【Value】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].kind、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].value、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].【Value】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].【DataFilter】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].id、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].row_depth、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].rows、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].column、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].direction、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].group、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].【PivotAxis】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].scope、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].source、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].source.first_column、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].source.first_row、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].source.last_column、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].source.last_row、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].source.【Range】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].source_sheet、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].table、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].values、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].aggregate、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].column、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].ratio、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].【PivotValue】、draft.spreadsheet.tables.[].sheets.[].pivot_views.[].【PivotView】、draft.spreadsheet.tables.[].sheets.[].pivots、draft.spreadsheet.tables.[].sheets.[].pivots.[].aggregate、draft.spreadsheet.tables.[].sheets.[].pivots.[].columns、draft.spreadsheet.tables.[].sheets.[].pivots.[].id、draft.spreadsheet.tables.[].sheets.[].pivots.[].rows、draft.spreadsheet.tables.[].sheets.[].pivots.[].source、draft.spreadsheet.tables.[].sheets.[].pivots.[].source.first_column、draft.spreadsheet.tables.[].sheets.[].pivots.[].source.first_row、draft.spreadsheet.tables.[].sheets.[].pivots.[].source.last_column、draft.spreadsheet.tables.[].sheets.[].pivots.[].source.last_row、draft.spreadsheet.tables.[].sheets.[].pivots.[].source.【Range】、draft.spreadsheet.tables.[].sheets.[].pivots.[].value_column、draft.spreadsheet.tables.[].sheets.[].pivots.[].【Pivot】、draft.spreadsheet.tables.[].sheets.[].protections、draft.spreadsheet.tables.[].sheets.[].protections.[].id、draft.spreadsheet.tables.[].sheets.[].protections.[].range、draft.spreadsheet.tables.[].sheets.[].protections.[].range.first_column、draft.spreadsheet.tables.[].sheets.[].protections.[].range.first_row、draft.spreadsheet.tables.[].sheets.[].protections.[].range.last_column、draft.spreadsheet.tables.[].sheets.[].protections.[].range.last_row、draft.spreadsheet.tables.[].sheets.[].protections.[].range.【Range】、draft.spreadsheet.tables.[].sheets.[].protections.[].【Protection】、draft.spreadsheet.tables.[].sheets.[].removed_rules、draft.spreadsheet.tables.[].sheets.[].rows、draft.spreadsheet.tables.[].sheets.[].rows.[].frozen、draft.spreadsheet.tables.[].sheets.[].rows.[].hidden、draft.spreadsheet.tables.[].sheets.[].rows.[].id、draft.spreadsheet.tables.[].sheets.[].rows.[].size、draft.spreadsheet.tables.[].sheets.[].rows.[].【Axis】、draft.spreadsheet.tables.[].sheets.[].table_formula、draft.spreadsheet.tables.[].sheets.[].validation_rules、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].allow_blank、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].choices、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].kind、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].value、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].【Value】、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].formula、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].id、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].kind、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].maximum、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.kind、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.value、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.【Value】、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].minimum、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.kind、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.value、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.【Value】、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].mode、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].range、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].range.first_column、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].range.first_row、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].range.last_column、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].range.last_row、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].range.【Range】、draft.spreadsheet.tables.[].sheets.[].validation_rules.[].【ValidationRule】、draft.spreadsheet.tables.[].sheets.[].【Sheet】、draft.spreadsheet.tables.[].【Table】、draft.spreadsheet.【Workbook】、draft.text、draft.title、draft.【SavedDraft】、【DraftLookup】|documents:200、workspace:200|create:200、open:200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|draft-read(200・確定差分0行)|
|[GET /api/documents/{key}/versions](apis/public_history_api_documents__key__versions_get.md)|200 application/json: [].current、[].id、[].number、[].reason、[].time、[].title、[].【PublishedVersion】|workspace:200|versions-view:200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|versions(200・確定差分0行)|
|[GET /api/documents/{key}/versions/{revision}](apis/archived_version_api_documents__key__versions__revision__get.md)|200 application/json: author、created、document、id、number、sections、sections.[].heading、sections.[].text、sections.[].【SectionContent】、spreadsheet、spreadsheet.chart_placements、spreadsheet.chart_placements.[].chart、spreadsheet.chart_placements.[].section、spreadsheet.chart_placements.[].【ChartPlacement】、spreadsheet.chart_views、spreadsheet.chart_views.[].alt、spreadsheet.chart_views.[].category、spreadsheet.chart_views.[].height、spreadsheet.chart_views.[].id、spreadsheet.chart_views.[].kind、spreadsheet.chart_views.[].labels、spreadsheet.chart_views.[].legend、spreadsheet.chart_views.[].named、spreadsheet.chart_views.[].orientation、spreadsheet.chart_views.[].pivot、spreadsheet.chart_views.[].range、spreadsheet.chart_views.[].range.first_column、spreadsheet.chart_views.[].range.first_row、spreadsheet.chart_views.[].range.last_column、spreadsheet.chart_views.[].range.last_row、spreadsheet.chart_views.[].range.【Range】、spreadsheet.chart_views.[].scope、spreadsheet.chart_views.[].series、spreadsheet.chart_views.[].series.[].color、spreadsheet.chart_views.[].series.[].field、spreadsheet.chart_views.[].series.[].marker、spreadsheet.chart_views.[].series.[].name、spreadsheet.chart_views.[].series.[].stroke、spreadsheet.chart_views.[].series.[].【ChartSeries】、spreadsheet.chart_views.[].sheet、spreadsheet.chart_views.[].table、spreadsheet.chart_views.[].title、spreadsheet.chart_views.[].unit、spreadsheet.chart_views.[].width、spreadsheet.chart_views.[].x_label、spreadsheet.chart_views.[].x_max、spreadsheet.chart_views.[].x_min、spreadsheet.chart_views.[].y_label、spreadsheet.chart_views.[].y_max、spreadsheet.chart_views.[].y_min、spreadsheet.chart_views.[].【ChartView】、spreadsheet.document、spreadsheet.format_version、spreadsheet.placements、spreadsheet.placements.[].section、spreadsheet.placements.[].table、spreadsheet.placements.[].【Placement】、spreadsheet.removed_charts、spreadsheet.removed_tables、spreadsheet.tables、spreadsheet.tables.[].id、spreadsheet.tables.[].initial_sheet、spreadsheet.tables.[].layout_version、spreadsheet.tables.[].name、spreadsheet.tables.[].removed_sheets、spreadsheet.tables.[].sheets、spreadsheet.tables.[].sheets.[].calculation_at、spreadsheet.tables.[].sheets.[].calculation_version、spreadsheet.tables.[].sheets.[].calculation_zone、spreadsheet.tables.[].sheets.[].cells、spreadsheet.tables.[].sheets.[].cells.[].column、spreadsheet.tables.[].sheets.[].cells.[].formula、spreadsheet.tables.[].sheets.[].cells.[].input、spreadsheet.tables.[].sheets.[].cells.[].input.kind、spreadsheet.tables.[].sheets.[].cells.[].input.value、spreadsheet.tables.[].sheets.[].cells.[].input.【Value】、spreadsheet.tables.[].sheets.[].cells.[].result、spreadsheet.tables.[].sheets.[].cells.[].result.kind、spreadsheet.tables.[].sheets.[].cells.[].result.value、spreadsheet.tables.[].sheets.[].cells.[].result.【Value】、spreadsheet.tables.[].sheets.[].cells.[].row、spreadsheet.tables.[].sheets.[].cells.[].style、spreadsheet.tables.[].sheets.[].cells.[].style.alignment、spreadsheet.tables.[].sheets.[].cells.[].style.background、spreadsheet.tables.[].sheets.[].cells.[].style.bold、spreadsheet.tables.[].sheets.[].cells.[].style.borders、spreadsheet.tables.[].sheets.[].cells.[].style.font、spreadsheet.tables.[].sheets.[].cells.[].style.font_size、spreadsheet.tables.[].sheets.[].cells.[].style.foreground、spreadsheet.tables.[].sheets.[].cells.[].style.indent、spreadsheet.tables.[].sheets.[].cells.[].style.italic、spreadsheet.tables.[].sheets.[].cells.[].style.negative、spreadsheet.tables.[].sheets.[].cells.[].style.number_format、spreadsheet.tables.[].sheets.[].cells.[].style.orientation、spreadsheet.tables.[].sheets.[].cells.[].style.strikethrough、spreadsheet.tables.[].sheets.[].cells.[].style.underline、spreadsheet.tables.[].sheets.[].cells.[].style.vertical、spreadsheet.tables.[].sheets.[].cells.[].style.wrap、spreadsheet.tables.[].sheets.[].cells.[].style.zero、spreadsheet.tables.[].sheets.[].cells.[].style.【Style】、spreadsheet.tables.[].sheets.[].cells.[].【Cell】、spreadsheet.tables.[].sheets.[].charts、spreadsheet.tables.[].sheets.[].charts.[].id、spreadsheet.tables.[].sheets.[].charts.[].kind、spreadsheet.tables.[].sheets.[].charts.[].pivot、spreadsheet.tables.[].sheets.[].charts.[].source、spreadsheet.tables.[].sheets.[].charts.[].source.first_column、spreadsheet.tables.[].sheets.[].charts.[].source.first_row、spreadsheet.tables.[].sheets.[].charts.[].source.last_column、spreadsheet.tables.[].sheets.[].charts.[].source.last_row、spreadsheet.tables.[].sheets.[].charts.[].source.【Range】、spreadsheet.tables.[].sheets.[].charts.[].title、spreadsheet.tables.[].sheets.[].charts.[].【Chart】、spreadsheet.tables.[].sheets.[].columns、spreadsheet.tables.[].sheets.[].columns.[].frozen、spreadsheet.tables.[].sheets.[].columns.[].hidden、spreadsheet.tables.[].sheets.[].columns.[].id、spreadsheet.tables.[].sheets.[].columns.[].size、spreadsheet.tables.[].sheets.[].columns.[].【Axis】、spreadsheet.tables.[].sheets.[].data_tables、spreadsheet.tables.[].sheets.[].data_tables.[].filters、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].column、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].mode、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].text、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].【DataFilter】、spreadsheet.tables.[].sheets.[].data_tables.[].id、spreadsheet.tables.[].sheets.[].data_tables.[].name、spreadsheet.tables.[].sheets.[].data_tables.[].range、spreadsheet.tables.[].sheets.[].data_tables.[].range.first_column、spreadsheet.tables.[].sheets.[].data_tables.[].range.first_row、spreadsheet.tables.[].sheets.[].data_tables.[].range.last_column、spreadsheet.tables.[].sheets.[].data_tables.[].range.last_row、spreadsheet.tables.[].sheets.[].data_tables.[].range.【Range】、spreadsheet.tables.[].sheets.[].data_tables.[].【NamedDataTable】、spreadsheet.tables.[].sheets.[].format_rules、spreadsheet.tables.[].sheets.[].format_rules.[].background、spreadsheet.tables.[].sheets.[].format_rules.[].bar、spreadsheet.tables.[].sheets.[].format_rules.[].foreground、spreadsheet.tables.[].sheets.[].format_rules.[].formula、spreadsheet.tables.[].sheets.[].format_rules.[].icon、spreadsheet.tables.[].sheets.[].format_rules.[].id、spreadsheet.tables.[].sheets.[].format_rules.[].kind、spreadsheet.tables.[].sheets.[].format_rules.[].operator、spreadsheet.tables.[].sheets.[].format_rules.[].range、spreadsheet.tables.[].sheets.[].format_rules.[].range.first_column、spreadsheet.tables.[].sheets.[].format_rules.[].range.first_row、spreadsheet.tables.[].sheets.[].format_rules.[].range.last_column、spreadsheet.tables.[].sheets.[].format_rules.[].range.last_row、spreadsheet.tables.[].sheets.[].format_rules.[].range.【Range】、spreadsheet.tables.[].sheets.[].format_rules.[].value、spreadsheet.tables.[].sheets.[].format_rules.[].value.kind、spreadsheet.tables.[].sheets.[].format_rules.[].value.value、spreadsheet.tables.[].sheets.[].format_rules.[].value.【Value】、spreadsheet.tables.[].sheets.[].format_rules.[].【ConditionalRule】、spreadsheet.tables.[].sheets.[].hidden、spreadsheet.tables.[].sheets.[].id、spreadsheet.tables.[].sheets.[].merges、spreadsheet.tables.[].sheets.[].merges.[].first_column、spreadsheet.tables.[].sheets.[].merges.[].first_row、spreadsheet.tables.[].sheets.[].merges.[].last_column、spreadsheet.tables.[].sheets.[].merges.[].last_row、spreadsheet.tables.[].sheets.[].merges.[].【Range】、spreadsheet.tables.[].sheets.[].name、spreadsheet.tables.[].sheets.[].pivot_views、spreadsheet.tables.[].sheets.[].pivot_views.[].column_depth、spreadsheet.tables.[].sheets.[].pivot_views.[].columns、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].direction、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].group、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].【PivotAxis】、spreadsheet.tables.[].sheets.[].pivot_views.[].destination、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.column、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.row、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.【PivotDestination】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].mode、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].text、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].【DataFilter】、spreadsheet.tables.[].sheets.[].pivot_views.[].id、spreadsheet.tables.[].sheets.[].pivot_views.[].row_depth、spreadsheet.tables.[].sheets.[].pivot_views.[].rows、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].direction、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].group、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].【PivotAxis】、spreadsheet.tables.[].sheets.[].pivot_views.[].scope、spreadsheet.tables.[].sheets.[].pivot_views.[].source、spreadsheet.tables.[].sheets.[].pivot_views.[].source.first_column、spreadsheet.tables.[].sheets.[].pivot_views.[].source.first_row、spreadsheet.tables.[].sheets.[].pivot_views.[].source.last_column、spreadsheet.tables.[].sheets.[].pivot_views.[].source.last_row、spreadsheet.tables.[].sheets.[].pivot_views.[].source.【Range】、spreadsheet.tables.[].sheets.[].pivot_views.[].source_sheet、spreadsheet.tables.[].sheets.[].pivot_views.[].table、spreadsheet.tables.[].sheets.[].pivot_views.[].values、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].aggregate、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].ratio、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].【PivotValue】、spreadsheet.tables.[].sheets.[].pivot_views.[].【PivotView】、spreadsheet.tables.[].sheets.[].pivots、spreadsheet.tables.[].sheets.[].pivots.[].aggregate、spreadsheet.tables.[].sheets.[].pivots.[].columns、spreadsheet.tables.[].sheets.[].pivots.[].id、spreadsheet.tables.[].sheets.[].pivots.[].rows、spreadsheet.tables.[].sheets.[].pivots.[].source、spreadsheet.tables.[].sheets.[].pivots.[].source.first_column、spreadsheet.tables.[].sheets.[].pivots.[].source.first_row、spreadsheet.tables.[].sheets.[].pivots.[].source.last_column、spreadsheet.tables.[].sheets.[].pivots.[].source.last_row、spreadsheet.tables.[].sheets.[].pivots.[].source.【Range】、spreadsheet.tables.[].sheets.[].pivots.[].value_column、spreadsheet.tables.[].sheets.[].pivots.[].【Pivot】、spreadsheet.tables.[].sheets.[].protections、spreadsheet.tables.[].sheets.[].protections.[].id、spreadsheet.tables.[].sheets.[].protections.[].range、spreadsheet.tables.[].sheets.[].protections.[].range.first_column、spreadsheet.tables.[].sheets.[].protections.[].range.first_row、spreadsheet.tables.[].sheets.[].protections.[].range.last_column、spreadsheet.tables.[].sheets.[].protections.[].range.last_row、spreadsheet.tables.[].sheets.[].protections.[].range.【Range】、spreadsheet.tables.[].sheets.[].protections.[].【Protection】、spreadsheet.tables.[].sheets.[].removed_rules、spreadsheet.tables.[].sheets.[].rows、spreadsheet.tables.[].sheets.[].rows.[].frozen、spreadsheet.tables.[].sheets.[].rows.[].hidden、spreadsheet.tables.[].sheets.[].rows.[].id、spreadsheet.tables.[].sheets.[].rows.[].size、spreadsheet.tables.[].sheets.[].rows.[].【Axis】、spreadsheet.tables.[].sheets.[].table_formula、spreadsheet.tables.[].sheets.[].validation_rules、spreadsheet.tables.[].sheets.[].validation_rules.[].allow_blank、spreadsheet.tables.[].sheets.[].validation_rules.[].choices、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].kind、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].value、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].formula、spreadsheet.tables.[].sheets.[].validation_rules.[].id、spreadsheet.tables.[].sheets.[].validation_rules.[].kind、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.kind、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.value、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.kind、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.value、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].mode、spreadsheet.tables.[].sheets.[].validation_rules.[].range、spreadsheet.tables.[].sheets.[].validation_rules.[].range.first_column、spreadsheet.tables.[].sheets.[].validation_rules.[].range.first_row、spreadsheet.tables.[].sheets.[].validation_rules.[].range.last_column、spreadsheet.tables.[].sheets.[].validation_rules.[].range.last_row、spreadsheet.tables.[].sheets.[].validation_rules.[].range.【Range】、spreadsheet.tables.[].sheets.[].validation_rules.[].【ValidationRule】、spreadsheet.tables.[].sheets.[].【Sheet】、spreadsheet.tables.[].【Table】、spreadsheet.【Workbook】、title、【ArchivedVersion】|workspace:200|archive-view:200|INSERT audit、INSERT audit-trace、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|archive-current(200・確定差分2行)、archive-old(200・確定差分2行)、archive-other-document(404・確定差分0行)、archive-reader-denied(403・確定差分0行)、archive-unpublished(404・確定差分0行)|
|[GET /api/groups](apis/groups_api_groups_get.md)|200 application/json: [].can_list_members、[].id、[].is_member、[].kind、[].name、[].【VisibleGroup】|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|access-apply:200、access-approve:200、access-reapply-rejected:200、access-reapply-revoked:200、access-reject:200、access-revoke:200、access-stale-vote:200、access-withdraw:200、create:200、document-settings:200、field-create:200、field-update:200、group-create334:200、group-settings:200、history-list332:200、inquiry-board332:200、inquiry-reader-board332:200、invitation:200、notice-list334:200、open:200、org-cancel:200、org-confirm:200、org-denied-confirm:200、policy-save:200、profile-update:200、publication-stop:200、reader-cite-new:200、reader-cite-old:200、reader-cite-stale:200、reader-favorite-list:200、reader-favorite-remove:200、reader-open-new:200、reader-open-space:200、reader-search-open:200、reader-search:200、review-approve318:200、review-list318:200、review-propose318:200、submit:200、writer-intake-close:200、writer-intake-reopen:200、writer-metadata-submit:200、writer-publication-approve:200、writer-publication-reject:200、writer-publication-stale-vote:200、writer-publication-withdraw:200、writer-republish:200、writer-withdraw-stale:200|SELECT field、SELECT governance、SELECT group|groups(200・確定差分0行)|
|[GET /api/groups/{key}/members](apis/group_members_api_groups__key__members_get.md)|200 application/json: [].display_name、[].group、[].membership、[].name、[].role、[].source、[].status、[].subject、[].【Membership】|organization:200|roster-first:200、roster-next:200|SELECT governance、SELECT group、SELECT profile|members(200・確定差分0行)|
|[GET /api/inquiries](apis/operator_inbox_api_inquiries_get.md)|200 application/json: [].id、[].reporter、[].status、[].time、[].trace、[].【Inquiry】|未観測|非画面|区間内SQL未観測／SQLなし|inquiry-list(200・確定差分0行)|
|[GET /api/inquiry-threads](apis/inquiry_threads_api_inquiry_threads_get.md)|200 application/json: [].actions、[].answer、[].assignee、[].generation、[].history、[].id、[].reporter、[].status、[].time、[].trace、[].【InquiryThread】|activity-history:200、notices:200|inquiry-answer332:200、inquiry-board332:200、inquiry-confirm332:200、inquiry-handoff332:200、inquiry-reader-board332:200、inquiry-stale332:200|SELECT governance、SELECT inquiry|inquiry-threads(200・確定差分0行)|
|[GET /api/me](apis/me_api_me_get.md)|200 application/json: admin、approval_graph_enabled、auditor、catalog_paging、catalog_views、native_spreadsheets、subject、【Identity】|activity-history:200、activity:200、documents:200、guide:200、notices:200、organization:200、questions:200、requests:200、reviews:200、settings:200、workspace:200|access-apply:200、access-approve:200、access-reapply-rejected:200、access-reapply-revoked:200、access-reject:200、access-revoke:200、access-stale-vote:200、access-withdraw:200、create:200、document-settings:200、field-create:200、field-update:200、group-create334:200、group-settings:200、history-list332:200、inquiry-board332:200、inquiry-reader-board332:200、invitation:200、notice-list334:200、open:200、org-cancel:200、org-confirm:200、org-denied-confirm:200、policy-save:200、profile-update:200、publication-stop:200、reader-cite-new:200、reader-cite-old:200、reader-cite-stale:200、reader-favorite-list:200、reader-favorite-remove:200、reader-open-new:200、reader-open-space:200、reader-search-open:200、reader-search:200、review-approve318:200、review-list318:200、review-propose318:200、submit:200、writer-intake-close:200、writer-intake-reopen:200、writer-metadata-submit:200、writer-publication-approve:200、writer-publication-reject:200、writer-publication-stale-vote:200、writer-publication-withdraw:200、writer-republish:200、writer-withdraw-stale:200|SELECT governance|me(200・確定差分0行)、recover(200・確定差分1行)|
|[GET /api/messages](apis/messages_list_api_messages_get.md)|200 application/json: items、items.[].action、items.[].id、items.[].kind、items.[].read、items.[].target、items.[].title、items.[].【Message】、pending、unread、【Feed】|notices:200、requests:200|bulletin-send:200、notice-list334:200、notice-refresh334:200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|messages(200・確定差分0行)|
|[GET /api/metadata](apis/metadata_api_metadata_get.md)|200 application/json: [].generation、[].id、[].label、[].visibility、[].【FieldDefinition】|activity-history:200、activity:200、documents:200、notices:200、organization:200、questions:200、settings:200|field-create:200、field-update:200、group-create334:200、group-settings:200、invitation:200、org-cancel:200、org-confirm:200、org-denied-confirm:200、policy-save:200、profile-update:200|SELECT field、SELECT governance|metadata(200・確定差分0行)|
|[GET /api/notices](apis/notices_api_notices_get.md)|200 application/json: [].can_view_metrics、[].id、[].metadata、[].pending、[].requires_request、[].revision、[].sequence、[].title、[].【DocumentSummary】|notices:200、requests:200|notice-list334:200|SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT policy、SELECT rev|notices(200・確定差分0行)、notices-page(200・確定差分0行)|
|[GET /api/profile](apis/my_profile_api_profile_get.md)|200 application/json: contact_status、display_name、generation、id、name、verified_contact、【OwnProfileContact】|organization:200|profile-contact:200、profile-open-first:200、profile-open-second:200、profile-reopen:200|SELECT governance、SELECT profile|profile-contact(200・確定差分0行)、profile-contact-mismatch(503・確定差分0行)、profile-read(200・確定差分0行)|
|[GET /api/reviews/{key}](apis/replay_api_reviews__key__get.md)|200 application/json: id、project、reviewer、rule、time、trace、trace.[].check、trace.[].criterion_id、trace.[].evidence、trace.[].【ReviewTrace】、verdict、【ReviewRecord】|reviews:200、reviews:403、reviews:404|review-replay-denied318:403、review-replay-missing318:404、review-replay318:200|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT review、SELECT rule|review-read(200・確定差分0行)|
|[GET /api/rules](apis/rules_api_rules_get.md)|200 application/json: [].approved_by、[].author、[].checks、[].id、[].project、[].title、[].【RuleRecord】|reviews:200、workspace:200|review-approve318:200、review-list318:200、review-propose318:200|SELECT governance、SELECT group、SELECT rule|rules(200・確定差分0行)|
|[GET /api/shelf](apis/personal_shelf_api_shelf_get.md)|200 application/json: [].can_view_metrics、[].id、[].metadata、[].pending、[].requires_request、[].revision、[].sequence、[].title、[].【DocumentSummary】|documents:200|reader-favorite-list:200、reader-favorite-remove:200|SELECT access、SELECT doc、SELECT favorite、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|shelf(200・確定差分0行)、shelf-recent(200・確定差分0行)|
|[GET /api/usage](apis/usage_summary_api_usage_get.md)|200 application/json: [].arrivals、[].audience、[].citations、[].document、[].readers、[].title、[].views、[].【Usage】|activity:200|usage-view334:200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev|usage(200・確定差分0行)、usage-restricted(200・確定差分0行)|
|[POST /api/access-requests/{key}/revocation](apis/revoke_access_api_access_requests__key__revocation_post.md)|200 application/json: author、document、generation、id、status、steps、votes、【AccessRequest】|requests:200|access-revoke:200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|access-revoke(200・確定差分6行)、access-revoke-reasoned(200・確定差分6行)|
|[POST /api/access-requests/{key}/votes](apis/access_vote_api_access_requests__key__votes_post.md)|200 application/json: author、document、generation、id、status、steps、votes、【AccessRequest】|requests:200、requests:409|access-approve:200、access-reject:200、access-stale-vote:409|INSERT audit、INSERT audit-trace、INSERT decision、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|access-approve(200・確定差分6行)、access-approve-reason(200・確定差分7行)、access-reject(200・確定差分7行)、access-self-denial-reason(403・確定差分0行)、access-stale-reason(409・確定差分0行)|
|[POST /api/access-requests/{key}/withdrawal](apis/withdraw_access_api_access_requests__key__withdrawal_post.md)|200 application/json: author、document、generation、id、status、steps、votes、【AccessRequest】|requests:200|access-withdraw:200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|access-withdraw(200・確定差分6行)|
|[POST /api/activity/{trace}/inquiries](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|200 application/json: id、reporter、status、time、trace、【Inquiry】|activity-history:200、questions:200|inquiry-create332:200、inquiry-repeat332:200|INSERT inquiry、INSERT inquiry-audit、SELECT audit、SELECT audit-trace、SELECT governance、SELECT inquiry|inquire(200・確定差分2行)|
|[POST /api/answers](apis/answer_api_answers_post.md)|200 application/json: answer、citations、citations.[].document、citations.[].heading、citations.[].native、citations.[].native.column、citations.[].native.kind、citations.[].native.range、citations.[].native.row、citations.[].native.sheet、citations.[].native.source_range、citations.[].native.source_sheet、citations.[].native.source_sheet_name、citations.[].native.table、citations.[].native.target、citations.[].native.【NativeCitation】、citations.[].number、citations.[].revision、citations.[].section、citations.[].text、citations.[].title、citations.[].【Citation】、inquiry_proof、request_id、status、【Answer】|documents:200、questions:200|global-question-allowed:200、global-question-revoked:200、reader-question-new:200、reader-question-old:200|INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|answer(200・確定差分2行)|
|[POST /api/audit-export](apis/audit_export_api_audit_export_post.md)|200 application/json: [].actor、[].decision、[].decision.actor、[].decision.id、[].decision.reason_recorded、[].decision.result、[].decision.time、[].decision.【AuditDecision】、[].document、[].id、[].kind、[].reason_recorded、[].revision、[].time、[].trace、[].【ExportedEvent】|activity-history:200、activity-history:409、activity:200|audit-export:200|INSERT audit-export、SELECT audit、SELECT doc、SELECT governance、SELECT group|audit-export(200・確定差分1行)|
|[POST /api/bulletins](apis/send_bulletin_api_bulletins_post.md)|200 application/json: count、kind、receipt、sent、target、title、【BulletinPreview】|notices:200、notices:409|bulletin-preview:200、bulletin-send:200、bulletin-stale:409|INSERT bulletin、SELECT bulletin、SELECT governance、SELECT group|bulletin-preview(200・確定差分0行)、bulletin-send(200・確定差分1行)|
|[POST /api/documents](apis/doc_new_api_documents_post.md)|201 application/json: draft、id、owner、project、publication_plan、published、sequence、steps、viewers、【NewDocument】|documents:201、workspace:201|create:201|INSERT doc、INSERT policy、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group|approval-doc(201・確定差分3行)、doc-new(201・確定差分3行)、graph-doc(201・確定差分3行)、office-document(201・確定差分3行)、other-doc(201・確定差分3行)、restricted-doc(201・確定差分3行)|
|[POST /api/documents/{key}/access-requests](apis/request_access_api_documents__key__access_requests_post.md)|201 application/json: author、document、generation、id、status、steps、votes、【AccessRequest】|documents:201、requests:201|access-apply:201、access-reapply-rejected:201、access-reapply-revoked:201|INSERT access、INSERT access-history、INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|access-apply(201・確定差分6行)、access-apply-again(201・確定差分7行)、access-reapply(201・確定差分7行)、access-reapply-reason(201・確定差分7行)|
|[POST /api/documents/{key}/approval-preview](apis/approval_preview_api_documents__key__approval_preview_post.md)|200 application/json: applicant、candidate、candidate.access、candidate.access_blocked、candidate.access_graph、candidate.access_graph.[].after、candidate.access_graph.[].assignee、candidate.access_graph.[].id、candidate.access_graph.[].【ResolvedStage】、candidate.audience、candidate.editor、candidate.publication、candidate.publication_blocked、candidate.publication_graph、candidate.publication_graph.[].after、candidate.publication_graph.[].assignee、candidate.publication_graph.[].id、candidate.publication_graph.[].【ResolvedStage】、candidate.requires_access、candidate.【GraphPreviewRoute】、candidate.【PreviewRoute】、document、pending_access、pending_access.status、pending_access.steps、pending_access.【PendingRoute】、pending_publication、pending_publication.status、pending_publication.steps、pending_publication.【PendingRoute】、saved、saved.access、saved.access_blocked、saved.access_graph、saved.access_graph.[].after、saved.access_graph.[].assignee、saved.access_graph.[].id、saved.access_graph.[].【ResolvedStage】、saved.audience、saved.editor、saved.publication、saved.publication_blocked、saved.publication_graph、saved.publication_graph.[].after、saved.publication_graph.[].assignee、saved.publication_graph.[].id、saved.publication_graph.[].【ResolvedStage】、saved.requires_access、saved.【GraphPreviewRoute】、saved.【PreviewRoute】、sequence、【ApprovalPreview-Output】|workspace:200|approval-preview:200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|graph-preview(200・確定差分0行)、preview(200・確定差分0行)、preview-draft(200・確定差分0行)、preview-known-group(200・確定差分0行)|
|[POST /api/documents/{key}/office](apis/office_file_api_documents__key__office_post.md)|200 application/json: action、generation、【OfficeResult】|documents:200、workspace:200、workspace:409|writer-office-inspect:200|SELECT doc、SELECT governance、SELECT group、SELECT office-draft|office-distribution(200・確定差分2行)、office-import(200・確定差分6行)、office-location(200・確定差分1行)、office-original(200・確定差分2行)、office-preview(200・確定差分0行)|
|[POST /api/documents/{key}/publication](apis/publication_control_api_documents__key__publication_post.md)|200 application/json: draft、id、owner、project、published、sequence、steps、viewers、【DocumentRecord】|workspace:200|publication-stop:200、writer-intake-close:200、writer-intake-reopen:200、writer-republish:200|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|resume(200・確定差分5行)、stop(200・確定差分5行)|
|[POST /api/documents/{key}/revisions](apis/revision_api_documents__key__revisions_post.md)|201 application/json: draft、id、owner、project、published、sequence、steps、viewers、【DocumentRecord】|documents:201、workspace:201、workspace:403、workspace:422|submit:201、writer-metadata-submit:201、writer-publication-revoked:403|INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|native-graph-new(201・確定差分8行)、native-old(201・確定差分9行)、native-old-client-denied(409・確定差分0行)、office-release(201・確定差分10行)、publish(201・確定差分9行)、restricted-publish(201・確定差分9行)、resubmit(201・確定差分6行)、resubmit-after-rejection(201・確定差分6行)、submit(201・確定差分6行)|
|[POST /api/documents/{key}/votes](apis/vote_api_documents__key__votes_post.md)|200 application/json: draft、id、owner、project、published、sequence、steps、viewers、【DocumentRecord】|workspace:200、workspace:409|writer-publication-approve:200、writer-publication-reject:200、writer-publication-stale-vote:409|INSERT audit、INSERT audit-trace、INSERT decision、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|approve(200・確定差分9行)、graph-first(200・確定差分8行)、graph-last(200・確定差分11行)、graph-person(200・確定差分9行)、publication-reject(200・確定差分7行)、self-denial(403・確定差分0行)|
|[POST /api/documents/{key}/withdrawal](apis/withdraw_publication_api_documents__key__withdrawal_post.md)|200 application/json: draft、id、owner、project、published、sequence、steps、viewers、【DocumentRecord】|workspace:200、workspace:409|writer-publication-withdraw:200、writer-withdraw-stale:409|INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|withdraw(200・確定差分6行)|
|[POST /api/groups](apis/group_new_api_groups_post.md)|201 application/json: generation、id、kind、leaders、members、name、【GroupRecord】|documents:201、organization:201|group-create334:201|INSERT group、SELECT field、SELECT governance、SELECT group、UPDATE group|department(201・確定差分1行)、graph-project(201・確定差分1行)、other-project(201・確定差分1行)、project(201・確定差分1行)、scoped-project(201・確定差分4行)、unused-group(201・確定差分1行)|
|[POST /api/inquiry-threads/{key}](apis/inquiry_action_api_inquiry_threads__key__post.md)|200 application/json: actions、answer、assignee、generation、history、id、reporter、status、time、trace、【InquiryThread】|activity-history:200、activity-history:409|inquiry-answer332:200、inquiry-confirm332:200、inquiry-handoff332:200、inquiry-stale332:409|INSERT inquiry-audit、INSERT inquiry-notice、SELECT governance、SELECT inquiry、UPDATE inquiry|inquiry-answer(200・確定差分3行)、inquiry-assign(200・確定差分2行)、inquiry-confirm(200・確定差分2行)|
|[POST /api/invitations](apis/invite_member_api_invitations_post.md)|201 application/json: display_name、id、name、【Profile】|organization:201、organization:409|invitation-conflict:409、invitation:201|INSERT profile、SELECT governance、SELECT profile|invite(201・確定差分1行)|
|[POST /api/organization-changes](apis/commit_change_api_organization_changes_post.md)|200 application/json: actor、command、command.action、command.parent、command.target、command.【OrganizationChange】、id、impact、impact.admin_possible、impact.admin_retained、impact.basis、impact.documents、impact.generation、impact.grants、impact.groups、impact.pending、impact.profile_generation、impact.receipt、impact.references、impact.reviews、impact.sole、impact.tickets、impact.【ChangeImpact】、time、【ChangeAudit】|organization:200、organization:403、organization:409|org-confirm:200、org-denied-confirm:403、org-stale-confirm:409|DELETE group、INSERT org-audit、SELECT doc、SELECT governance、SELECT group、SELECT org-audit、SELECT policy、SELECT rule、UPDATE governance|organization-change(200・確定差分3行)、transfer(200・確定差分7行)、付与(200・確定差分3行)、利用停止(200・確定差分4行)、剥奪(200・確定差分3行)|
|[POST /api/organization-changes/preview](apis/preview_change_api_organization_changes_preview_post.md)|200 application/json: admin_possible、admin_retained、basis、documents、generation、grants、groups、pending、profile_generation、receipt、references、reviews、sole、tickets、【ChangeImpact】|organization:200|org-preview:200、org-stale-confirm:200|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule|graph-stop-impact(200・確定差分0行)、organization-preview(200・確定差分0行)、transfer-preview(200・確定差分0行)、付与-preview(200・確定差分0行)、利用停止-preview(200・確定差分0行)、剥奪-preview(200・確定差分0行)|
|[POST /api/rules](apis/new_rule_api_rules_post.md)|201 application/json: approved_by、author、checks、id、project、title、【RuleRecord】|reviews:201|review-propose318:201|INSERT rule、SELECT governance、SELECT group、UPDATE group|rule-new(201・確定差分2行)|
|[POST /api/rules/{key}/approve](apis/approve_rule_api_rules__key__approve_post.md)|200 application/json: approved_by、author、checks、id、project、title、【RuleRecord】|reviews:200|review-approve318:200|SELECT governance、SELECT group、SELECT rule、UPDATE group、UPDATE rule|rule-approve(200・確定差分2行)|
|[POST /api/rules/{key}/reviews](apis/evaluate_api_rules__key__reviews_post.md)|201 application/json: id、project、reviewer、rule、time、trace、trace.[].check、trace.[].criterion_id、trace.[].evidence、trace.[].【ReviewTrace】、verdict、【ReviewRecord】|reviews:201、reviews:422|review-evaluate318:201、review-rejected318:422|INSERT review、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule、UPDATE doc、UPDATE group、UPDATE policy|rule-review(201・確定差分4行)|
|[POST /api/search](apis/search_api_search_post.md)|200 application/json: [].document、[].heading、[].native、[].native.column、[].native.kind、[].native.range、[].native.row、[].native.sheet、[].native.source_range、[].native.source_sheet、[].native.source_sheet_name、[].native.table、[].native.target、[].native.【NativeCitation】、[].number、[].revision、[].section、[].text、[].title、[].【Citation】|activity-history:200、documents:200、reviews:200|reader-search:200、review-source318:200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|indexed-search-source-binding(200・確定差分0行)、native-search(200・確定差分0行)、search(200・確定差分0行)|
|[PUT /api/approval-policy](apis/set_policy_api_approval_policy_put.md)|200 application/json: access_steps、generation、id、steps、【Policy】|documents:200、settings:200|policy-save:200|SELECT governance、SELECT policy、UPDATE policy|policy(200・確定差分1行)|
|[PUT /api/documents/{key}/personal-draft](apis/draft_store_api_documents__key__personal_draft_put.md)|200 application/json: attachments、attachments.[].data、attachments.[].name、attachments.[].【DraftAttachment】、cover_attachment、expected、generation、metadata、reason、spreadsheet、spreadsheet.chart_placements、spreadsheet.chart_placements.[].chart、spreadsheet.chart_placements.[].section、spreadsheet.chart_placements.[].【ChartPlacement】、spreadsheet.chart_views、spreadsheet.chart_views.[].alt、spreadsheet.chart_views.[].category、spreadsheet.chart_views.[].height、spreadsheet.chart_views.[].id、spreadsheet.chart_views.[].kind、spreadsheet.chart_views.[].labels、spreadsheet.chart_views.[].legend、spreadsheet.chart_views.[].named、spreadsheet.chart_views.[].orientation、spreadsheet.chart_views.[].pivot、spreadsheet.chart_views.[].range、spreadsheet.chart_views.[].range.first_column、spreadsheet.chart_views.[].range.first_row、spreadsheet.chart_views.[].range.last_column、spreadsheet.chart_views.[].range.last_row、spreadsheet.chart_views.[].range.【Range】、spreadsheet.chart_views.[].scope、spreadsheet.chart_views.[].series、spreadsheet.chart_views.[].series.[].color、spreadsheet.chart_views.[].series.[].field、spreadsheet.chart_views.[].series.[].marker、spreadsheet.chart_views.[].series.[].name、spreadsheet.chart_views.[].series.[].stroke、spreadsheet.chart_views.[].series.[].【ChartSeries】、spreadsheet.chart_views.[].sheet、spreadsheet.chart_views.[].table、spreadsheet.chart_views.[].title、spreadsheet.chart_views.[].unit、spreadsheet.chart_views.[].width、spreadsheet.chart_views.[].x_label、spreadsheet.chart_views.[].x_max、spreadsheet.chart_views.[].x_min、spreadsheet.chart_views.[].y_label、spreadsheet.chart_views.[].y_max、spreadsheet.chart_views.[].y_min、spreadsheet.chart_views.[].【ChartView】、spreadsheet.document、spreadsheet.format_version、spreadsheet.placements、spreadsheet.placements.[].section、spreadsheet.placements.[].table、spreadsheet.placements.[].【Placement】、spreadsheet.removed_charts、spreadsheet.removed_tables、spreadsheet.tables、spreadsheet.tables.[].id、spreadsheet.tables.[].initial_sheet、spreadsheet.tables.[].layout_version、spreadsheet.tables.[].name、spreadsheet.tables.[].removed_sheets、spreadsheet.tables.[].sheets、spreadsheet.tables.[].sheets.[].calculation_at、spreadsheet.tables.[].sheets.[].calculation_version、spreadsheet.tables.[].sheets.[].calculation_zone、spreadsheet.tables.[].sheets.[].cells、spreadsheet.tables.[].sheets.[].cells.[].column、spreadsheet.tables.[].sheets.[].cells.[].formula、spreadsheet.tables.[].sheets.[].cells.[].input、spreadsheet.tables.[].sheets.[].cells.[].input.kind、spreadsheet.tables.[].sheets.[].cells.[].input.value、spreadsheet.tables.[].sheets.[].cells.[].input.【Value】、spreadsheet.tables.[].sheets.[].cells.[].result、spreadsheet.tables.[].sheets.[].cells.[].result.kind、spreadsheet.tables.[].sheets.[].cells.[].result.value、spreadsheet.tables.[].sheets.[].cells.[].result.【Value】、spreadsheet.tables.[].sheets.[].cells.[].row、spreadsheet.tables.[].sheets.[].cells.[].style、spreadsheet.tables.[].sheets.[].cells.[].style.alignment、spreadsheet.tables.[].sheets.[].cells.[].style.background、spreadsheet.tables.[].sheets.[].cells.[].style.bold、spreadsheet.tables.[].sheets.[].cells.[].style.borders、spreadsheet.tables.[].sheets.[].cells.[].style.font、spreadsheet.tables.[].sheets.[].cells.[].style.font_size、spreadsheet.tables.[].sheets.[].cells.[].style.foreground、spreadsheet.tables.[].sheets.[].cells.[].style.indent、spreadsheet.tables.[].sheets.[].cells.[].style.italic、spreadsheet.tables.[].sheets.[].cells.[].style.negative、spreadsheet.tables.[].sheets.[].cells.[].style.number_format、spreadsheet.tables.[].sheets.[].cells.[].style.orientation、spreadsheet.tables.[].sheets.[].cells.[].style.strikethrough、spreadsheet.tables.[].sheets.[].cells.[].style.underline、spreadsheet.tables.[].sheets.[].cells.[].style.vertical、spreadsheet.tables.[].sheets.[].cells.[].style.wrap、spreadsheet.tables.[].sheets.[].cells.[].style.zero、spreadsheet.tables.[].sheets.[].cells.[].style.【Style】、spreadsheet.tables.[].sheets.[].cells.[].【Cell】、spreadsheet.tables.[].sheets.[].charts、spreadsheet.tables.[].sheets.[].charts.[].id、spreadsheet.tables.[].sheets.[].charts.[].kind、spreadsheet.tables.[].sheets.[].charts.[].pivot、spreadsheet.tables.[].sheets.[].charts.[].source、spreadsheet.tables.[].sheets.[].charts.[].source.first_column、spreadsheet.tables.[].sheets.[].charts.[].source.first_row、spreadsheet.tables.[].sheets.[].charts.[].source.last_column、spreadsheet.tables.[].sheets.[].charts.[].source.last_row、spreadsheet.tables.[].sheets.[].charts.[].source.【Range】、spreadsheet.tables.[].sheets.[].charts.[].title、spreadsheet.tables.[].sheets.[].charts.[].【Chart】、spreadsheet.tables.[].sheets.[].columns、spreadsheet.tables.[].sheets.[].columns.[].frozen、spreadsheet.tables.[].sheets.[].columns.[].hidden、spreadsheet.tables.[].sheets.[].columns.[].id、spreadsheet.tables.[].sheets.[].columns.[].size、spreadsheet.tables.[].sheets.[].columns.[].【Axis】、spreadsheet.tables.[].sheets.[].data_tables、spreadsheet.tables.[].sheets.[].data_tables.[].filters、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].column、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].lower.【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].mode、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].text、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].upper.【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].kind、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].value、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].values.[].【Value】、spreadsheet.tables.[].sheets.[].data_tables.[].filters.[].【DataFilter】、spreadsheet.tables.[].sheets.[].data_tables.[].id、spreadsheet.tables.[].sheets.[].data_tables.[].name、spreadsheet.tables.[].sheets.[].data_tables.[].range、spreadsheet.tables.[].sheets.[].data_tables.[].range.first_column、spreadsheet.tables.[].sheets.[].data_tables.[].range.first_row、spreadsheet.tables.[].sheets.[].data_tables.[].range.last_column、spreadsheet.tables.[].sheets.[].data_tables.[].range.last_row、spreadsheet.tables.[].sheets.[].data_tables.[].range.【Range】、spreadsheet.tables.[].sheets.[].data_tables.[].【NamedDataTable】、spreadsheet.tables.[].sheets.[].format_rules、spreadsheet.tables.[].sheets.[].format_rules.[].background、spreadsheet.tables.[].sheets.[].format_rules.[].bar、spreadsheet.tables.[].sheets.[].format_rules.[].foreground、spreadsheet.tables.[].sheets.[].format_rules.[].formula、spreadsheet.tables.[].sheets.[].format_rules.[].icon、spreadsheet.tables.[].sheets.[].format_rules.[].id、spreadsheet.tables.[].sheets.[].format_rules.[].kind、spreadsheet.tables.[].sheets.[].format_rules.[].operator、spreadsheet.tables.[].sheets.[].format_rules.[].range、spreadsheet.tables.[].sheets.[].format_rules.[].range.first_column、spreadsheet.tables.[].sheets.[].format_rules.[].range.first_row、spreadsheet.tables.[].sheets.[].format_rules.[].range.last_column、spreadsheet.tables.[].sheets.[].format_rules.[].range.last_row、spreadsheet.tables.[].sheets.[].format_rules.[].range.【Range】、spreadsheet.tables.[].sheets.[].format_rules.[].value、spreadsheet.tables.[].sheets.[].format_rules.[].value.kind、spreadsheet.tables.[].sheets.[].format_rules.[].value.value、spreadsheet.tables.[].sheets.[].format_rules.[].value.【Value】、spreadsheet.tables.[].sheets.[].format_rules.[].【ConditionalRule】、spreadsheet.tables.[].sheets.[].hidden、spreadsheet.tables.[].sheets.[].id、spreadsheet.tables.[].sheets.[].merges、spreadsheet.tables.[].sheets.[].merges.[].first_column、spreadsheet.tables.[].sheets.[].merges.[].first_row、spreadsheet.tables.[].sheets.[].merges.[].last_column、spreadsheet.tables.[].sheets.[].merges.[].last_row、spreadsheet.tables.[].sheets.[].merges.[].【Range】、spreadsheet.tables.[].sheets.[].name、spreadsheet.tables.[].sheets.[].pivot_views、spreadsheet.tables.[].sheets.[].pivot_views.[].column_depth、spreadsheet.tables.[].sheets.[].pivot_views.[].columns、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].direction、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].group、spreadsheet.tables.[].sheets.[].pivot_views.[].columns.[].【PivotAxis】、spreadsheet.tables.[].sheets.[].pivot_views.[].destination、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.column、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.row、spreadsheet.tables.[].sheets.[].pivot_views.[].destination.【PivotDestination】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].lower.【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].mode、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].text、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].upper.【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].kind、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].value、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].values.[].【Value】、spreadsheet.tables.[].sheets.[].pivot_views.[].filters.[].【DataFilter】、spreadsheet.tables.[].sheets.[].pivot_views.[].id、spreadsheet.tables.[].sheets.[].pivot_views.[].row_depth、spreadsheet.tables.[].sheets.[].pivot_views.[].rows、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].direction、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].group、spreadsheet.tables.[].sheets.[].pivot_views.[].rows.[].【PivotAxis】、spreadsheet.tables.[].sheets.[].pivot_views.[].scope、spreadsheet.tables.[].sheets.[].pivot_views.[].source、spreadsheet.tables.[].sheets.[].pivot_views.[].source.first_column、spreadsheet.tables.[].sheets.[].pivot_views.[].source.first_row、spreadsheet.tables.[].sheets.[].pivot_views.[].source.last_column、spreadsheet.tables.[].sheets.[].pivot_views.[].source.last_row、spreadsheet.tables.[].sheets.[].pivot_views.[].source.【Range】、spreadsheet.tables.[].sheets.[].pivot_views.[].source_sheet、spreadsheet.tables.[].sheets.[].pivot_views.[].table、spreadsheet.tables.[].sheets.[].pivot_views.[].values、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].aggregate、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].column、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].ratio、spreadsheet.tables.[].sheets.[].pivot_views.[].values.[].【PivotValue】、spreadsheet.tables.[].sheets.[].pivot_views.[].【PivotView】、spreadsheet.tables.[].sheets.[].pivots、spreadsheet.tables.[].sheets.[].pivots.[].aggregate、spreadsheet.tables.[].sheets.[].pivots.[].columns、spreadsheet.tables.[].sheets.[].pivots.[].id、spreadsheet.tables.[].sheets.[].pivots.[].rows、spreadsheet.tables.[].sheets.[].pivots.[].source、spreadsheet.tables.[].sheets.[].pivots.[].source.first_column、spreadsheet.tables.[].sheets.[].pivots.[].source.first_row、spreadsheet.tables.[].sheets.[].pivots.[].source.last_column、spreadsheet.tables.[].sheets.[].pivots.[].source.last_row、spreadsheet.tables.[].sheets.[].pivots.[].source.【Range】、spreadsheet.tables.[].sheets.[].pivots.[].value_column、spreadsheet.tables.[].sheets.[].pivots.[].【Pivot】、spreadsheet.tables.[].sheets.[].protections、spreadsheet.tables.[].sheets.[].protections.[].id、spreadsheet.tables.[].sheets.[].protections.[].range、spreadsheet.tables.[].sheets.[].protections.[].range.first_column、spreadsheet.tables.[].sheets.[].protections.[].range.first_row、spreadsheet.tables.[].sheets.[].protections.[].range.last_column、spreadsheet.tables.[].sheets.[].protections.[].range.last_row、spreadsheet.tables.[].sheets.[].protections.[].range.【Range】、spreadsheet.tables.[].sheets.[].protections.[].【Protection】、spreadsheet.tables.[].sheets.[].removed_rules、spreadsheet.tables.[].sheets.[].rows、spreadsheet.tables.[].sheets.[].rows.[].frozen、spreadsheet.tables.[].sheets.[].rows.[].hidden、spreadsheet.tables.[].sheets.[].rows.[].id、spreadsheet.tables.[].sheets.[].rows.[].size、spreadsheet.tables.[].sheets.[].rows.[].【Axis】、spreadsheet.tables.[].sheets.[].table_formula、spreadsheet.tables.[].sheets.[].validation_rules、spreadsheet.tables.[].sheets.[].validation_rules.[].allow_blank、spreadsheet.tables.[].sheets.[].validation_rules.[].choices、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].kind、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].value、spreadsheet.tables.[].sheets.[].validation_rules.[].choices.[].【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].formula、spreadsheet.tables.[].sheets.[].validation_rules.[].id、spreadsheet.tables.[].sheets.[].validation_rules.[].kind、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.kind、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.value、spreadsheet.tables.[].sheets.[].validation_rules.[].maximum.【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.kind、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.value、spreadsheet.tables.[].sheets.[].validation_rules.[].minimum.【Value】、spreadsheet.tables.[].sheets.[].validation_rules.[].mode、spreadsheet.tables.[].sheets.[].validation_rules.[].range、spreadsheet.tables.[].sheets.[].validation_rules.[].range.first_column、spreadsheet.tables.[].sheets.[].validation_rules.[].range.first_row、spreadsheet.tables.[].sheets.[].validation_rules.[].range.last_column、spreadsheet.tables.[].sheets.[].validation_rules.[].range.last_row、spreadsheet.tables.[].sheets.[].validation_rules.[].range.【Range】、spreadsheet.tables.[].sheets.[].validation_rules.[].【ValidationRule】、spreadsheet.tables.[].sheets.[].【Sheet】、spreadsheet.tables.[].【Table】、spreadsheet.【Workbook】、text、title、【SavedDraft】|workspace:200|draft-response-lost99:200、draft-response-replay99:200、draft:200|INSERT personal-draft、INSERT personal-draft-file、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE personal-draft、UPDATE personal-draft-file、UPDATE policy|draft-cover(200・確定差分5行)、draft-cover-retain(200・確定差分4行)、draft-remove-file(200・確定差分5行)、draft-save(200・確定差分5行)|
|[PUT /api/documents/{key}/settings](apis/doc_settings_api_documents__key__settings_put.md)|200 application/json: draft、id、owner、project、published、sequence、steps、viewers、【DocumentRecord】|workspace:200、workspace:409|document-settings-stale:409、document-settings:200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|doc-settings(200・確定差分3行)、graph-settings(200・確定差分5行)|
|[PUT /api/groups/{key}](apis/group_edit_api_groups__key__put.md)|200 application/json: generation、id、kind、leaders、members、name、【GroupRecord】|organization:200、organization:409|group-settings-stale:409、group-settings:200|SELECT field、SELECT governance、SELECT group、UPDATE group|group-update(200・確定差分1行)|
|[PUT /api/messages/{key}/read](apis/read_message_api_messages__key__read_put.md)|200 application/json: items、items.[].action、items.[].id、items.[].kind、items.[].read、items.[].target、items.[].title、items.[].【Message】、pending、unread、【Feed】|notices:200|notice-read:200|INSERT read-receipt、SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|message-read(200・確定差分1行)|
|[PUT /api/metadata/{key}](apis/configure_metadata_api_metadata__key__put.md)|200 application/json: generation、id、label、visibility、【FieldDefinition】|settings:200、settings:409|field-create:200、field-stale:409、field-update:200|INSERT field、SELECT field、SELECT governance、UPDATE field|field(200・確定差分1行)|
|[PUT /api/profile](apis/save_profile_api_profile_put.md)|200 application/json: display_name、generation、id、name、【OwnProfile】|organization:200、organization:403、organization:409|profile-stale:409、profile-update:200|SELECT governance、SELECT profile、UPDATE profile|graph-actor-profile(200・確定差分1行)、profile(200・確定差分1行)|
|[PUT /api/shelf/{key}](apis/change_shelf_api_shelf__key__put.md)|200 application/json: favorite、【Favorite】|documents:200|reader-favorite-add:200、reader-favorite-remove:200|DELETE favorite、INSERT favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|favorite-add(200・確定差分4行)、favorite-remove(200・確定差分4行)、hide-history(200・確定差分4行)|
- 画面非経由 WORKER consume：native-worker(200・確定差分3行)、native-worker-duplicate(200・確定差分0行)、worker(200・確定差分3行)、worker-duplicate(200・確定差分0行)
- 画面非経由 WORKER cleanup：cleanup(200・確定差分16行)

### 製品コード内のAWS呼出し箇所（静的抽出）

|ソース|関数|AWSクライアント|明示された呼出し・メソッド参照|
|---|---|---|---|
|packages/agent/src/embeddings.py:38|encode|lambda|invoke|
|packages/backend/src/directory.py:23|provision|cognito-idp|admin_create_user、admin_get_user|
|packages/backend/src/directory.py:68|directory_request|lambda|invoke|
|packages/backend/src/operations.py:149|notify|stepfunctions|start_execution|
|packages/backend/src/outbox.py:18|dispatch|sqs|send_message|
|packages/backend/src/verification_cleanup.py:174|handler|cognito-idp|admin_get_user|
|packages/backend/src/verification_cleanup.py:186|handler|s3|delete_object、get_paginator|
|packages/database/src/objects.py:19|__init__|s3|get_object、put_object|
|packages/database/src/store.py:242|connect|dsql|generate_db_connect_admin_auth_token、generate_db_connect_auth_token|
同じ関数・クラスの変数を使用する呼出しを記録した静的在庫。全経路からサービスへ到達する条件・実AWS成功・クライアントを引き渡す動的経路は別検証であり、合成SQLiteの画面区間を代用しない。

## 手動操作の案内と通信区間

案内の役割は表示対象です。試験では各区間の操作権限を持つ合成利用者で確認しました。
操作前後の状態・確定行と拒否の詳細は同じ区間の検証結果を参照してください。

| 画面・案内の役割 | 操作名 | 関連手順 | 起点 | 区間 | 実通信 |
|---|---|---|---|---|---|
|操作履歴・閲覧する人|この要求IDで運営に問い合わせる|[OPS-030](screenshots/inquiry.png)|`app.contact_operations`|`inquiry-create332`|`POST /api/activity/{trace}/inquiries` 200|
|公開通知・閲覧する人|未読と要対応を確認|[UI-061](screenshots/100-notice-retry.png)|`app.open_messages`|`notice-refresh334`|`GET /api/messages` 200|
|公開通知・管理者|対象と内容を確認|[UI-068](screenshots/100-bulletin-limit.png)|`app.preview_message`|`bulletin-preview`|`POST /api/bulletins` 200|
|公開通知・管理者|この対象へ送信|[UI-068](screenshots/100-bulletin-limit.png)|`app.publish_message`|`bulletin-send`|`POST /api/bulletins` 200|
|文書・閲覧する人|お気に入りに追加|[PUB-039](screenshots/94-favorites.png)|`app.shelf_change`|`reader-favorite-add`|`PUT /api/shelf/{key}` 200|
|操作履歴・閲覧する人|操作の詳細|[OPS-030](screenshots/inquiry.png)|`app.show_event`|`history-detail332`|`GET /api/activity/{trace}` 200|
|閲覧状況・監査担当|閲覧明細|[OPS-059](screenshots/100-audit-snapshot.png)|`app.stats`|`audit-view334`|`GET /api/documents/{key}/audit` 200|
|閲覧状況・監査担当|集計|[QA-141](screenshots/100-metrics-page-bounded.png)|`app.stats`|`metrics-view334`|`GET /api/documents/{key}/metrics` 200|
|閲覧状況・監査担当|文書横断で集計|[OPS-053](screenshots/100-usage-after-move.png)|`app.summarize`|`usage-view334`|`GET /api/usage` 200|
|文書・閲覧する人|閲覧を申請|[PUB-052](screenshots/100-catalog-page-bounded.png)|`pages.governance_ui.apply_access`|`access-apply`|`POST /api/documents/{key}/access-requests` 201|
|閲覧申請・承認する人|取消を確定|[ACCESS-014](screenshots/100-access-revoked.png)|`pages.governance_ui.revoke`|`access-revoke`|`POST /api/access-requests/{key}/revocation` 200|
|メタデータ・承認設定・管理者|項目を保存|[ACCESS-004](screenshots/metadata.png)|`pages.governance_ui.save_field`|`field-create`|`PUT /api/metadata/{key}` 200|
|メタデータ・承認設定・管理者|全体の経路を保存|[UI-077](screenshots/100-policy-order-limit.png)|`pages.governance_ui.save_policy`|`policy-save`|`PUT /api/approval-policy` 200|
|閲覧申請・承認する人|閲覧を承認|[ACCESS-008](screenshots/access-vote.png)|`pages.governance_ui.vote_access`|`access-approve`|`POST /api/access-requests/{key}/votes` 200|
|閲覧申請・閲覧する人|閲覧申請を取り下げる|[ACCESS-042](screenshots/94-access-withdrawn.png)|`pages.governance_ui.withdraw_access`|`access-withdraw`|`POST /api/access-requests/{key}/withdrawal` 200|
|レビュー・承認する人|規程を承認|[KNOW-005](screenshots/94-rule-approved.png)|`pages.review_ui.approve`|`review-approve318`|`POST /api/rules/{key}/approve` 200|
|レビュー・承認する人|判定を確定|[KNOW-007](screenshots/100-three-valued.png)|`pages.review_ui.evaluate`|`review-evaluate318`|`POST /api/rules/{key}/reviews` 201|
|レビュー・承認する人|観点を確認|[KNOW-004](screenshots/100-replayed-grounding.png)|`pages.review_ui.load_candidates`|`review-source318`|`POST /api/search` 200|
|レビュー・執筆する人|承認を依頼|[UI-092](screenshots/115-rule-title-invalid.png)|`pages.review_ui.propose`|`review-propose318`|`POST /api/rules` 201|
|レビュー・承認する人|再現する|[KNOW-004](screenshots/100-replayed-grounding.png)|`pages.review_ui.replay`|`review-replay318`|`GET /api/reviews/{key}` 200|
|編集・承認・執筆する人|掲載停止|[PUB-042](screenshots/110-publication-paused.png)|`pages.workspace.change_publication`|`publication-stop`|`POST /api/documents/{key}/publication` 200|
|組織・管理者|変更を確定|[ACCESS-027](screenshots/org-transfer.png)|`pages.workspace.commit_admin_change`|`org-confirm`|`POST /api/organization-changes` 200|
|編集・承認・執筆する人|執筆を始める|[UI-001](screenshots/title.png)|`pages.workspace.created_document`|`create`|`POST /api/documents` 201|
|組織・管理者|招待を送る|[ACCESS-025](screenshots/94-invite-accepted.png)|`pages.workspace.invite_person`|`invitation`|`POST /api/invitations` 201|
|組織・閲覧する人|自分のプロフィールを確認|[ACCESS-043](screenshots/94-profile-saved.png)|`pages.workspace.load_profile`|`profile-open-first`|`GET /api/profile` 200|
|編集・承認・執筆する人|下書きを保存|[PUB-046](screenshots/94-personal-files.png)|`pages.workspace.personal_request`|`draft`|`PUT /api/documents/{key}/personal-draft` 200|
|組織・管理者|影響範囲を確認|[ACCESS-027](screenshots/org-transfer.png)|`pages.workspace.preview_admin_change`|`org-preview`|`POST /api/organization-changes/preview` 200|
|編集・承認・執筆する人|申請する|[PUB-001](screenshots/100-publish-confirm.png)|`pages.workspace.save`|`submit`|`POST /api/documents/{key}/revisions` 201|
|組織・管理者|保存|[ACCESS-006](screenshots/group.png)|`pages.workspace.save_group`|`group-create334`|`POST /api/groups` 201|
|組織・管理者|保存|[ACCESS-006](screenshots/group.png)|`pages.workspace.save_group`|`group-settings`|`PUT /api/groups/{key}` 200|
|組織・閲覧する人|プロフィールを保存|[ACCESS-043](screenshots/94-profile-saved.png)|`pages.workspace.save_profile`|`profile-update`|`PUT /api/profile` 200|
|編集・承認・執筆する人|条件を更新|[ACCESS-012](screenshots/100-conditional-approval.png)|`pages.workspace.settings`|`document-settings`|`PUT /api/documents/{key}/settings` 200|
|編集・承認・執筆する人|この公開版の内容を確認|[PUB-034](screenshots/100-legacy-revision.png)|`pages.workspace.show_archived_version`|`archive-view`|`GET /api/documents/{key}/versions/{revision}` 200|
|組織・管理者|所属一覧|[ACCESS-024](screenshots/100-roster-identity.png)|`pages.workspace.show_roster`|`roster-first`|`GET /api/groups/{key}/members` 200|
|編集・承認・執筆する人|公開履歴を確認|[PUB-034](screenshots/100-legacy-revision.png)|`pages.workspace.show_versions`|`versions-view`|`GET /api/documents/{key}/versions` 200|
|編集・承認・執筆する人|保存せず承認経路を試行|[ACCESS-044](screenshots/105-route-trial-1280.png)|`pages.workspace.try_approval_route`|`approval-preview`|`POST /api/documents/{key}/approval-preview` 200|
|編集・承認・承認する人|この版を承認|[PUB-003](screenshots/approval.png)|`pages.workspace.vote`|`writer-publication-approve`|`POST /api/documents/{key}/votes` 200|
|編集・承認・執筆する人|公開申請を取り下げる|[PUB-038](screenshots/94-first-withdrawn.png)|`pages.workspace.withdraw_submission`|`writer-publication-withdraw`|`POST /api/documents/{key}/withdrawal` 200|

## コード上の出典（静的な在庫）

画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。
下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全分岐の実行確認ではない。動的な式を固定値と扱わない。
長い式は先頭200文字を表示し、完全な式は記載したファイル・行を参照する。
動的ID、補助入力関数、生成したDOM、編集可能領域と反復の式も記載する。生成後の全DOM・属性変更・実イベント発火は静的在庫から推定しない。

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
|actions/attachment_download.py:32|attachment_saver.save_attachment|document.createElement|'a'|結果=anchor、download=name、href='data:application/octet-stream;base64,' + base64.b64encode(data).decode()|—|
|actions/reader_ai.py:180|reader_panel|t.details（表示部品）|—|id='reader-panel-ai'、classes='panel reader-ai'、open=state.get('reader_panel_open', False)、on_toggle=panel_toggle|—|
|actions/reader_ai.py:186|reader_panel|t.summary（表示部品）|'文継 AI'|—|—|
|actions/reader_ai.py:187|reader_panel|t.div（表示部品）|—|classes='reader-conversation'、aria_label='文継 AIの会話'、aria_live='polite'|—|
|actions/reader_ai.py:189|reader_panel|t.div（表示部品）|—|classes='reader-turn'|— / turn in state.get('reader_turns', ())|
|actions/reader_ai.py:190|reader_panel|t.small（表示部品）|turn['scope']|—|— / turn in state.get('reader_turns', ())|
|actions/reader_ai.py:191|reader_panel|t.p（表示部品）|turn['question']|classes='reader-question'|— / turn in state.get('reader_turns', ())|
|actions/reader_ai.py:193|reader_panel|t.p（表示部品）|'参照元の閲覧権限を確認できませんでした。もう一度質問してください。' if turn.get('unverified') else '引用した版を参照できません。'|role='status'|not (result := turn.get('result')) / turn in state.get('reader_turns', ())|
|actions/reader_ai.py:200|reader_panel|t.h3（表示部品）|'回答' if result['citations'] else '根拠不足'|—|— / turn in state.get('reader_turns', ())|
|actions/reader_ai.py:202|reader_panel|t.p（表示部品）|—|—|result['citations'] / turn in state.get('reader_turns', ())|
|actions/reader_ai.py:205|reader_panel|t.p（表示部品）|result['answer']|—|not (result['citations']) / turn in state.get('reader_turns', ())|
|actions/reader_ai.py:207|reader_panel|t.p（表示部品）|f"参照元：{hit['title']} · 第{hit['number']}版 · §{hit['section']} {hit['heading']}"|—|— / turn in state.get('reader_turns', ()) / hit in result['citations']|
|actions/reader_ai.py:209|reader_panel|t.p（表示部品）|'引用箇所：' + (ref.get('range') or 'グラフ数値表') + (' · 元表 ' + (ref.get('source_sheet_name') or '') + ' ' + ref['source_range'] if ref.get('source_range') else '')|—|(ref := hit.get('native')) / turn in state.get('reader_turns', ()) / hit in result['citations']|
|actions/reader_ai.py:218|reader_panel|button|'引用した版と節を開く'|arguments=select_citation, result|— / turn in state.get('reader_turns', ()) / hit in result['citations']|
|actions/reader_ai.py:219|reader_panel|t.label（表示部品）|'検索範囲'|for_='reader-scope'|—|
|actions/reader_ai.py:220|reader_panel|t.select|'reader-scope'|id='reader-scope'、on_change=select_scope|—|
|actions/reader_ai.py:222|reader_panel|t.option（表示部品）|'この文書 · ' + doc['title']|value='document'、selected=not all_documents|—|
|actions/reader_ai.py:223|reader_panel|t.option（表示部品）|'閲覧できるすべての公開文書'|value='all'、selected=all_documents|—|
|actions/reader_ai.py:224|reader_panel|t.div（表示部品）|—|on_input=keep_question|—|
|actions/reader_ai.py:225|reader_panel|field|'reader-question'|arguments='質問を入力', state.get('reader_question', '')、required=True|—|
|actions/reader_ai.py:233|reader_panel|t.p（表示部品）|'質問を入力してください。'|id='validation-for-reader-question'、classes='required'、hidden=True、role='status'、data_inline_validation='true'、data_required_hint='質問を入力してください。'|—|
|actions/reader_ai.py:242|reader_panel|button|'質問する'|arguments=ask_reader, doc|—|
|actions/reader_ai.py:243|reader_panel|t.p（表示部品）|—|classes='reader-answer-feedback'、data_reader_answer_feedback=True、aria_hidden='true'|—|
|actions/reader_ai.py:257|draw_evidence|t.strong（表示部品）|—|—|not (render and render(kind, text, selected)) and not selected and kind == 'strong_mark' / (kind, text) in pieces|
|actions/reader_ai.py:258|draw_evidence|t.mark（表示部品）|text|—|not (render and render(kind, text, selected)) and not selected and kind == 'strong_mark' / (kind, text) in pieces|
|actions/reader_ai.py:260|draw_evidence|getattr(t, kind)（表示部品）|text|—|not (render and render(kind, text, selected)) and not selected and not (kind == 'strong_mark') / (kind, text) in pieces|
|actions/reader_ai.py:264|draw_evidence|getattr(t, wrapper)（表示部品）|—|—|not (render and render(kind, text, selected)) and not (not selected) / (kind, text) in pieces|
|actions/reader_ai.py:267|draw_evidence|t.mark（表示部品）|text[lead:last]|data_reader_quote=True、tabindex='-1'|not (render and render(kind, text, selected)) and not (not selected) / (kind, text) in pieces|
|app.py:177|task_board|t.h2（表示部品）|'承認待ち' if pending else '自分のタスク'|id='task-board-heading'、tabindex='-1'|—|
|app.py:178|task_board|t.nav（表示部品）|—|classes='row'、aria_label='タスクの絞り込み'|—|
|app.py:180|task_board|link|f'{label}（{count}）'|arguments=address('操作履歴', board=label, pending=pending)|— / (label, count) in counts.items()|
|app.py:186|task_board|t.p（表示部品）|'該当するタスクはありません。'|—|not cards|
|app.py:189|task_board|t.div（表示部品）|—|classes='panel'、data_ticket=row['id']|— / (kind, row) in cards|
|app.py:191|task_board|t.h3（表示部品）|kind + ' ・ ' + row['status']|**heading|— / (kind, row) in cards|
|app.py:192|task_board|t.p（表示部品）|'申請者\u3000' + row['author'] + '\u3000担当\u3000' + (row.get('assignee') or '未割当')|—|— / (kind, row) in cards|
|app.py:194|task_board|t.small（表示部品）|'受付\u3000' + audit_time(row['time']) + '\u3000' + elapsed(row['time'], observed)|—|row.get('time') / (kind, row) in cards|
|app.py:196|task_board|t.p（表示部品）|row['title']|—|kind == '閲覧承認' and (not access_detail_available(row['status'])) / (kind, row) in cards|
|app.py:199|task_board|t.p（表示部品）|row['next_action']|—|kind != '問い合わせ' / (kind, row) in cards|
|app.py:200|task_board|link|row['title']|arguments=address('閲覧申請' if kind == '閲覧承認' else '編集・承認', row['id'])|kind != '問い合わせ' / (kind, row) in cards|
|app.py:202|task_board|t.small（表示部品）|'要求ID\u3000' + row['trace']|—|— / (kind, row) in cards|
|app.py:204|task_board|t.p（表示部品）|row['answer']|—|row['answer'] / (kind, row) in cards|
|app.py:206|task_board|t.details（表示部品）|—|—|row['history'] / (kind, row) in cards|
|app.py:207|task_board|t.summary（表示部品）|'対応履歴'|—|row['history'] / (kind, row) in cards|
|app.py:209|task_board|t.p（表示部品）|audit_time(item['time']) + '\u3000' + item['actor'] + '\u3000' + item['operation']|—|row['history'] / (kind, row) in cards / item in row['history']|
|app.py:212|task_board|field|'reply-' + row['id']|arguments='回答'|action == '回答' / (kind, row) in cards / action in row['actions']|
|app.py:213|task_board|t.p（表示部品）|'回答を入力してください。'|id='validation-for-reply-' + row['id']、classes='required'、hidden=True、data_inline_validation='true'、data_required_hint='回答を入力してください。'|action == '回答' / (kind, row) in cards / action in row['actions']|
|app.py:227|task_board|button|label|arguments=update_ticket, row|— / (kind, row) in cards / action in row['actions']|
|app.py:236|task_board|t.nav（表示部品）|—|classes='row'、aria_label='タスクのページ'|last > 1|
|app.py:239|task_board|link|str(n)|arguments=address('操作履歴', board=selection, p=n, pending=pending)|last > 1 and 1 <= n <= last / n in sorted({1, number - 1, number, number + 1, last})|
|app.py:243|activity_page|button|'自分のタスクを開く'|arguments=show_inquiries|—|
|app.py:245|activity_page|link|'自分の履歴'|arguments=address('操作履歴')、id='activity-history-link'|—|
|app.py:247|activity_page|link|'所属組織の監査'|arguments=address('操作履歴', scope='organization')|state['me']['auditor'] or state['me']['admin']|
|app.py:252|activity_page|t.h2（表示部品）|'操作の詳細'|—|rows|
|app.py:253|activity_page|t.p（表示部品）|'要求ID：' + rows[0]['trace']|—|rows|
|app.py:254|activity_page|t.p（表示部品）|f'参照可能な操作履歴：{len(rows)}件'|id='activity-count'|rows|
|app.py:256|activity_page|t.p（表示部品）|'操作時間帯（JST）：' + audit_time(stamps[0]) + '〜' + audit_time(stamps[-1])|id='activity-window'|rows|
|app.py:257|activity_page|button|'この要求IDで運営に問い合わせる'|arguments=contact_operations, rows[0]['trace']|rows|
|app.py:259|activity_page|t.div（表示部品）|—|classes='entry'|— / event in rows if rows is not None else state['history_rows']|
|app.py:260|activity_page|t.strong（表示部品）|event['kind']|—|— / event in rows if rows is not None else state['history_rows']|
|app.py:261|activity_page|t.small（表示部品）|audit_time(event['time'])|—|— / event in rows if rows is not None else state['history_rows']|
|app.py:263|activity_page|button|'操作の詳細'|arguments=show_event, event['trace']|event['trace'] and rows is None / event in rows if rows is not None else state['history_rows']|
|app.py:265|activity_page|t.p（表示部品）|'表示できる履歴はありません。'|—|not state['history_rows']|
|app.py:267|activity_page|button|'問い合わせ受付一覧'|arguments=show_inquiries|state['me']['admin']|
|app.py:386|audit_download|document.createElement|'a'|結果=anchor、download='audit.json'、href='data:application/json;base64,' + base64.b64encode(json.dumps(rows, ensure_ascii=False).encode()).decode()|—|
|app.py:398|audit_panel|t.details（表示部品）|—|classes='panel'、id='audit-filters'、open=bool(state.get('audit_open') or current or filters)|—|
|app.py:399|audit_panel|t.summary（表示部品）|'所属組織の監査を出力'|—|—|
|app.py:400|audit_panel|t.p（表示部品）|'開始日の午前0時から終了日の翌日午前0時未満（日本時間）。空欄は指定なし。'|—|—|
|app.py:401|audit_panel|t.p（表示部品）|'承認理由の本文と文書本文は出力しません。記録された理由の有無と判断結果を照合できます。'|—|—|
|app.py:402|audit_panel|t.div（表示部品）|—|classes='row'|—|
|app.py:404|audit_panel|t.div（表示部品）|—|—|— / (key, label) in (('start', '監査開始日'), ('end', '監査終了日'))|
|app.py:405|audit_panel|t.label（表示部品）|label + '（日本時間）'|for_='audit-' + key|— / (key, label) in (('start', '監査開始日'), ('end', '監査終了日'))|
|app.py:406|audit_panel|t.input|'audit-' + key|id='audit-' + key、type='date'、value=filters.get(key, '')|— / (key, label) in (('start', '監査開始日'), ('end', '監査終了日'))|
|app.py:408|audit_panel|field|'audit-' + key|arguments=label, filters.get(key, '')|— / (key, label) in (('trace', '要求ID'), ('document', '文書ID'), ('operation', '操作名'))|
|app.py:409|audit_panel|t.div（表示部品）|—|classes='row'|—|
|app.py:410|audit_panel|button|'監査記録を検索'|arguments=audit_search|—|
|app.py:411|audit_panel|button|'監査記録を出力'|arguments=audit_download|—|
|app.py:414|audit_panel|t.h2（表示部品）|'監査記録の検索結果'|id='audit-search-result'、tabindex='-1'|—|
|app.py:415|audit_panel|t.p（表示部品）|'検索時点（日本時間・この時刻未満）：' + audit_time(current['as_of'])|—|—|
|app.py:416|audit_panel|t.p（表示部品）|f"{current['total']}件・{current['page']}/{current['pages']}ページ"|—|—|
|app.py:418|audit_panel|t.p（表示部品）|'対象の監査記録はありません。'|—|not current['rows']|
|app.py:420|audit_panel|t.small（表示部品）|'横にスクロールすると、すべての項目を確認できます。'|—|not (not current['rows'])|
|app.py:422|audit_panel|t.div（表示部品）|—|classes='table-scroll'、tabindex='0'、aria_label='監査記録の横スクロール'|not (not current['rows'])|
|app.py:423|audit_panel|t.table（表示部品）|—|classes='audit audit-records'、aria_label='監査記録'|not (not current['rows'])|
|app.py:425|audit_panel|t.thead（表示部品）|—|—|not (not current['rows'])|
|app.py:425|audit_panel|t.tr（表示部品）|—|—|not (not current['rows'])|
|app.py:427|audit_panel|t.th（表示部品）|name|scope='col'|not (not current['rows']) / name in ('日時（日本時間）', '要求ID', '文書ID', '版ID', '操作・結果', '担当', '判断記録')|
|app.py:428|audit_panel|t.tbody（表示部品）|—|—|not (not current['rows'])|
|app.py:430|audit_panel|t.tr（表示部品）|—|—|not (not current['rows']) / row in current['rows']|
|app.py:439|audit_panel|t.td（表示部品）|item or '未記録'|—|not (not current['rows']) / row in current['rows'] / item in (audit_time(row['time']), row.get('trace'), row['document'], row.get('revision'), row['kind'], row['actor'])|
|app.py:440|audit_panel|t.td（表示部品）|—|—|not (not current['rows']) / row in current['rows']|
|app.py:442|audit_panel|t.p（表示部品）|decision['result'] + '：' + decision['id']|—|not (not current['rows']) and (decision := row.get('decision')) / row in current['rows']|
|app.py:443|audit_panel|t.small（表示部品）|'判断日時：' + audit_time(decision['time'])|—|not (not current['rows']) and (decision := row.get('decision')) / row in current['rows']|
|app.py:444|audit_panel|t.p（表示部品）|'理由記録あり' if decision['reason_recorded'] else '理由未記録'|—|not (not current['rows']) and (decision := row.get('decision')) / row in current['rows']|
|app.py:446|audit_panel|t.p（表示部品）|'理由未記入'|—|not (not current['rows']) and not ((decision := row.get('decision'))) and row.get('reason_recorded') is False / row in current['rows']|
|app.py:448|audit_panel|t.p（表示部品）|'未記録'|—|not (not current['rows']) and not ((decision := row.get('decision'))) and not (row.get('reason_recorded') is False) / row in current['rows']|
|app.py:449|audit_panel|t.div（表示部品）|—|classes='row'|—|
|app.py:451|audit_panel|button|'前の監査ページ'|arguments=audit_search, current['page'] - 1|current['page'] > 1|
|app.py:458|audit_panel|button|'次の監査ページ'|arguments=audit_search, current['page'] + 1|current['page'] < current['pages']|
|app.py:467|dashboard|t.p（表示部品）|'期間を指定し、文書ごとの集計または閲覧明細を開きます。'|—|—|
|app.py:468|dashboard|t.div（表示部品）|—|classes='row'|—|
|app.py:470|dashboard|edit_button|f'直近{days}日'|on_click=lambda _, d=days: period_preset(d)|— / days in (7, 30)|
|app.py:471|dashboard|t.div（表示部品）|—|id='usage-filters'|—|
|app.py:472|dashboard|t.div（表示部品）|—|classes='row'、id='period-fields'|—|
|app.py:474|dashboard|t.div（表示部品）|—|—|— / (key, label) in (('start', '開始日'), ('end', '終了日'))|
|app.py:475|dashboard|t.label（表示部品）|label + '（日本時間）'|for_='period-' + key|— / (key, label) in (('start', '開始日'), ('end', '終了日'))|
|app.py:476|dashboard|t.input|'period-' + key|id='period-' + key、type='date'、value=state.get('period', {}).get(key, '')|— / (key, label) in (('start', '開始日'), ('end', '終了日'))|
|app.py:477|dashboard|button|'文書横断で集計'|arguments=summarize|—|
|app.py:481|dashboard|t.h2（表示部品）|'文書別の利用状況'|id='usage-title'|state.get('usage') is not None|
|app.py:482|dashboard|t.p（表示部品）|'現在の名簿・所属から閲覧可能な人を対象に集計します。検索経由は検索結果から開いた回数です。'|—|state.get('usage') is not None|
|app.py:484|dashboard|t.p（表示部品）|'集計できる公開文書はありません。'|—|state.get('usage') is not None and not state['usage']|
|app.py:486|dashboard|t.div（表示部品）|—|classes='table-scroll'|state.get('usage') is not None and not (not state['usage'])|
|app.py:486|dashboard|t.table（表示部品）|—|aria_labelledby='usage-title'|state.get('usage') is not None and not (not state['usage'])|
|app.py:487|dashboard|t.thead（表示部品）|—|—|state.get('usage') is not None and not (not state['usage'])|
|app.py:487|dashboard|t.tr（表示部品）|—|—|state.get('usage') is not None and not (not state['usage'])|
|app.py:489|dashboard|t.th（表示部品）|header|scope='col'|state.get('usage') is not None and not (not state['usage']) / header in ('文書', '対象者', '閲覧者', '閲覧', '検索経由', '回答引用')|
|app.py:490|dashboard|t.tbody（表示部品）|—|—|state.get('usage') is not None and not (not state['usage'])|
|app.py:492|dashboard|t.tr（表示部品）|—|—|state.get('usage') is not None and not (not state['usage']) / row in state['usage']|
|app.py:494|dashboard|t.td（表示部品）|str(row[k])|—|state.get('usage') is not None and not (not state['usage']) / row in state['usage'] / k in ('title', 'audience', 'readers', 'views', 'arrivals', 'citations')|
|app.py:497|dashboard|t.div（表示部品）|—|classes='panel'|result|
|app.py:499|dashboard|t.h2（表示部品）|result['title']|**attrs|result|
|app.py:503|dashboard|t.p（表示部品）|f'この文書の集計・明細の取得期間（日本時間）：開始日 {start}、終了日 {end}'|—|result and (period := result.get('period'))|
|app.py:505|dashboard|t.p（表示部品）|'集計情報を取得できませんでした。もう一度集計できます。'|—|result and result.get('unavailable')|
|app.py:507|dashboard|t.p（表示部品）|f'閲覧明細\u3000{len(data)}件'|—|result and not (result.get('unavailable')) and result['detail']|
|app.py:508|dashboard|t.div（表示部品）|—|classes='table-scroll'|result and not (result.get('unavailable')) and result['detail']|
|app.py:508|dashboard|t.table（表示部品）|—|classes='audit'、aria_label='閲覧明細'|result and not (result.get('unavailable')) and result['detail']|
|app.py:509|dashboard|t.thead（表示部品）|—|—|result and not (result.get('unavailable')) and result['detail']|
|app.py:510|dashboard|t.tr（表示部品）|—|—|result and not (result.get('unavailable')) and result['detail']|
|app.py:512|dashboard|t.th（表示部品）|title|scope='col'|result and not (result.get('unavailable')) and result['detail'] / title in ('日時（日本時間）', '利用者', '操作', '版')|
|app.py:513|dashboard|t.tbody（表示部品）|—|—|result and not (result.get('unavailable')) and result['detail']|
|app.py:515|dashboard|t.tr（表示部品）|—|—|result and not (result.get('unavailable')) and result['detail'] / item in data|
|app.py:517|dashboard|t.td（表示部品）|audit_time(item[key]) if key == 'time' else item[key]|—|result and not (result.get('unavailable')) and result['detail'] / item in data / key in ('time', 'actor', 'kind', 'revision')|
|app.py:519|dashboard|t.div（表示部品）|—|classes='row'|result and not (result.get('unavailable')) and not (result['detail'])|
|app.py:525|dashboard|t.div（表示部品）|—|classes='panel'|result and not (result.get('unavailable')) and not (result['detail']) / (key, label) in (('views', '閲覧回数'), ('readers', '閲覧者数'), ('citations', '回答の引用回数'))|
|app.py:526|dashboard|t.small（表示部品）|label|—|result and not (result.get('unavailable')) and not (result['detail']) / (key, label) in (('views', '閲覧回数'), ('readers', '閲覧者数'), ('citations', '回答の引用回数'))|
|app.py:527|dashboard|t.div（表示部品）|str(data[key]) if data.get(key) is not None else '取得できません'|classes='metric'|result and not (result.get('unavailable')) and not (result['detail']) / (key, label) in (('views', '閲覧回数'), ('readers', '閲覧者数'), ('citations', '回答の引用回数'))|
|app.py:531|dashboard|t.h3（表示部品）|'所属別の閲覧状況'|id='group-metrics-title'|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group'))|
|app.py:532|dashboard|t.p（表示部品）|'名簿を参照できる現在の所属で集計します。複数所属の利用者は各所属に含まれます。'|—|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group'))|
|app.py:533|dashboard|t.table（表示部品）|—|aria_labelledby='group-metrics-title'|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group'))|
|app.py:534|dashboard|t.thead（表示部品）|—|—|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group'))|
|app.py:535|dashboard|t.tr（表示部品）|—|—|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group'))|
|app.py:537|dashboard|t.th（表示部品）|label|scope='col'|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group')) / label in ('所属', '種別', '閲覧者数', '閲覧回数')|
|app.py:538|dashboard|t.tbody（表示部品）|—|—|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group'))|
|app.py:540|dashboard|t.tr（表示部品）|—|—|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group')) / group in groups|
|app.py:542|dashboard|t.td（表示部品）|str(group[key])|—|result and not (result.get('unavailable')) and not (result['detail']) and (groups := data.get('by_group')) / group in groups / key in ('name', 'kind', 'readers', 'views')|
|app.py:547|dashboard|t.p（表示部品）|'閲覧状況を確認できる文書はありません。'|—|not measured|
|app.py:549|dashboard|t.div（表示部品）|—|classes='entry'|— / row in measured|
|app.py:550|dashboard|t.strong（表示部品）|row['title']|—|— / row in measured|
|app.py:551|dashboard|t.div（表示部品）|—|classes='row'|— / row in measured|
|app.py:552|dashboard|button|'集計'|arguments=stats, row|— / row in measured|
|app.py:554|dashboard|button|'閲覧明細'|arguments=stats, row|state['me']['auditor'] / row in measured|
|app.py:575|list_page|t.p（表示部品）|f'{count}件' + (f'\u3000{number} / {last} ページ' if last > 1 else '')|classes='count'|—|
|app.py:577|list_page|t.nav（表示部品）|—|aria_label='ページ送り'、classes='row'|last > 1|
|app.py:583|list_page|link|label|arguments=address('文書', tag=state['metadata_filter'], q=state['query'], p=target, shelf=state.get('shelf'), space=state.get('space'))|last > 1 and 1 <= target <= last / (label, target) in [('前へ', number - 1), *((str(n), n) for n in positions), ('次へ', number + 1)]|
|app.py:600|reader_side|t.div（表示部品）|—|classes='panel'、aria_label='文書の添付'|doc.get('attachments')|
|app.py:626|notifications|button|'未読と要対応を確認'|arguments=open_messages|—|
|app.py:628|notifications|t.p（表示部品）|'通知を読み込めませんでした。未読と要対応を確認から再試行できます。'|role='status'|state.get('feed_load_failed')|
|app.py:630|notifications|t.p（表示部品）|f"未読 {feed['unread']}件\u3000要対応 {feed['pending']}件"|id='notice-count'、role='status'|(feed := state.get('feed'))|
|app.py:632|notifications|t.div（表示部品）|—|classes='entry'|(feed := state.get('feed')) / row in feed['items']|
|app.py:633|notifications|t.strong（表示部品）|row['kind'] + '\u3000' + row['title']|—|(feed := state.get('feed')) / row in feed['items']|
|app.py:635|notifications|link|'対応する'|arguments=address('操作履歴', board='すべて')|(feed := state.get('feed')) and row['action'] / row in feed['items']|
|app.py:637|notifications|link|'公開版へ'|arguments=address('文書', row['target'])|(feed := state.get('feed')) and not (row['action']) and row['kind'] == '公開' / row in feed['items']|
|app.py:639|notifications|button|'既読にする'|arguments=read_notice, row['id']|(feed := state.get('feed')) and not row['read'] / row in feed['items']|
|app.py:641|notifications|t.small（表示部品）|'既読'|—|(feed := state.get('feed')) and not (not row['read']) / row in feed['items']|
|app.py:646|notifications|t.div（表示部品）|—|classes='panel'|(proposal := state.get('bulletin'))|
|app.py:647|notifications|t.p（表示部品）|f"{preview['kind']}「{preview['target']}」の{preview['count']}人に周知します。"|—|(proposal := state.get('bulletin'))|
|app.py:648|notifications|t.p（表示部品）|body['title']|—|(proposal := state.get('bulletin'))|
|app.py:649|notifications|button|'この対象へ送信'|arguments=publish_message, body|(proposal := state.get('bulletin'))|
|app.py:650|notifications|button|'送信せず戻る'|arguments=visit, address('公開通知')|(proposal := state.get('bulletin'))|
|app.py:652|notifications|t.details（表示部品）|—|classes='panel'、data_edit='true'|not ((proposal := state.get('bulletin')))|
|app.py:653|notifications|t.summary（表示部品）|'部署・プロジェクトへ周知'|—|not ((proposal := state.get('bulletin')))|
|app.py:654|notifications|choices|'audience-id'|arguments='対象', [(g['id'], g['kind'] + ' ・ ' + g['name']) for g in state['groups'] if g['kind'] in ('部署', 'プロジェクト')]|not ((proposal := state.get('bulletin')))|
|app.py:663|notifications|field|'bulletin-title'|arguments='周知内容'|not ((proposal := state.get('bulletin')))|
|app.py:664|notifications|button|'対象と内容を確認'|arguments=preview_message|not ((proposal := state.get('bulletin')))|
|app.py:669|documents|t.div（表示部品）|—|classes='row detail-actions'|(view := state['view'])|
|app.py:670|documents|link|'一覧に戻る'|arguments=state.get('list_url') or address(page)|(view := state['view'])|
|app.py:671|documents|button|'お気に入りに追加'|arguments=shelf_change, view['document']|(view := state['view'])|
|app.py:672|documents|button|'文書名とリンクをコピー'|arguments=copy_link, view['title']|(view := state['view'])|
|app.py:684|documents|t.p（表示部品）|'スペース： ' + label|classes='badge space-badge'|page == '文書' and (key := state.get('space'))|
|app.py:685|documents|t.nav（表示部品）|—|classes='row'、aria_label='文書の表示範囲'|page == '文書'|
|app.py:687|documents|link|label|arguments=address('文書', shelf=select, space=state.get('space'))|page == '文書' / (label, select) in (('すべての文書', ''), ('最近開いた文書', '最近'), ('お気に入り', 'お気に入り'))|
|app.py:688|documents|t.details（表示部品）|—|classes='panel filters'、open=state.get('filters_open', True)|page == '文書'|
|app.py:689|documents|t.summary（表示部品）|'検索条件'|—|page == '文書'|
|app.py:691|documents|field|'search'|arguments='文書名・本文を検索', state['query']|page == '文書'|
|app.py:693|documents|choices|'metadata-filter'|arguments='メタデータ', tags|page == '文書' and tags|
|app.py:694|documents|button|'検索'|arguments=filter_documents|page == '文書'|
|app.py:699|documents|t.p（表示部品）|'該当する公開文書がありません。'|—|page == '文書' and not rows and has_filters or state.get('space')|
|app.py:701|documents|link|'検索条件を解除'|arguments=address('文書', shelf=state.get('shelf'), space=state.get('space'))|page == '文書' and not rows and has_filters or state.get('space') and has_filters|
|app.py:703|documents|t.p（表示部品）|'該当する文書はありません。' if state.get('shelf') else '閲覧できる公開文書はまだありません。'|—|page == '文書' and not rows and not (has_filters or state.get('space'))|
|app.py:704|documents|link|'操作ガイドを読む'|arguments=address('操作ガイド', role='閲覧する人')|page == '文書' and not rows and not (has_filters or state.get('space'))|
|app.py:709|documents|button|'引用箇所を開く'|arguments=select_citation, None|page == '文書' and state['result'] is not None and hit.get('native') / hit in list_page(rows)|
|app.py:711|documents|link|'文書を開く'|arguments=address('文書', hit['document'], source='検索')|page == '文書' and state['result'] is not None and not (hit.get('native')) / hit in list_page(rows)|
|app.py:717|documents|link|'最新の一覧を開く'|arguments=address('公開通知')|not (page == '文書') and state['cursor']|
|app.py:719|documents|link|'次の通知へ'|arguments=address('公開通知', after=rows[-1]['id'])|not (page == '文書') and len(state['docs']) > 10|
|app.py:721|documents|t.p（表示部品）|'公開通知はまだありません。'|—|not (page == '文書') and not rows|
|app.py:722|documents|link|'文書一覧を開く'|arguments=address('文書')|not (page == '文書') and not rows|
|app.py:724|documents|t.div（表示部品）|—|classes='entry'|— / row in list_page(rows) if page == '文書' else rows|
|app.py:726|documents|t.strong（表示部品）|row['title']|—|row.get('requires_request') / row in list_page(rows) if page == '文書' else rows|
|app.py:727|documents|button|'閲覧を申請'|arguments=apply_access, row['id']|row.get('requires_request') / row in list_page(rows) if page == '文書' else rows|
|app.py:729|documents|link|row['title']|arguments=address('文書', row['id'])|not (row.get('requires_request')) / row in list_page(rows) if page == '文書' else rows|
|app.py:732|documents|button|action|arguments=shelf_change, row['id']|not (row.get('requires_request')) and page == '文書' and state.get('shelf') / row in list_page(rows) if page == '文書' else rows|
|app.py:734|documents|t.span（表示部品）|' · '.join(row['metadata'].values())|—|not (row.get('requires_request')) and row.get('metadata') / row in list_page(rows) if page == '文書' else rows|
|app.py:736|documents|t.small（表示部品）|' · '.join(row['organizations'])|—|row.get('organizations') / row in list_page(rows) if page == '文書' else rows|
|app.py:737|documents|t.small（表示部品）|f"第{row['sequence']}版"|—|— / row in list_page(rows) if page == '文書' else rows|
|app.py:751|populate|t.article（表示部品）|—|classes='login'|not signed|
|app.py:753|populate|t.h1（表示部品）|'文継にログイン'|—|not signed|
|app.py:754|populate|t.p（表示部品）|'社内アカウントでログインして、文書の閲覧・編集・承認を行います。'|—|not signed|
|app.py:755|populate|t.p（表示部品）|'初回は招待の仮パスワードを変更し、認証アプリで二次元コードを読み取って確認コードを入力します。'|—|not signed|
|app.py:759|populate|button|'社内アカウントでログイン'|arguments=authenticate|not signed and state['config']|
|app.py:762|populate|t.div（表示部品）|—|classes='workspace'|—|
|app.py:764|populate|t.div（表示部品）|—|classes='work-area'|—|
|app.py:766|populate|t.article（表示部品）|—|—|—|
|app.py:771|populate|t.h1（表示部品）|page|—|page not in ('文書', '公開通知') or not view|
|app.py:773|populate|link|'タスク一覧へ戻る'|arguments=state['board_return']|state.get('board_return')|
|app.py:775|populate|link|'作業版一覧へ戻る'|arguments=state['work_return']|not (state.get('board_return')) and state.get('work_return')|
|app.py:778|populate|t.p（表示部品）|'この画面を開く権限がないか、画面が見つかりません。'|—|state.get('denied') and not state['message']|
|app.py:779|populate|link|'文書一覧を開く'|arguments=address('文書')|state.get('denied')|
|app.py:799|populate|t.div（表示部品）|—|classes='panel'|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:800|populate|field|'question'|arguments='公開文書への質問', state['query']、required=True|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:808|populate|button|'質問例を入力'|arguments=example_question|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:809|populate|button|'根拠を調べる'|arguments=ask|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:811|populate|t.h2（表示部品）|'回答' if result['citations'] else '根拠不足'|—|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result'])|
|app.py:812|populate|t.p（表示部品）|result['answer']|—|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result'])|
|app.py:816|populate|button|'引用した版と節を開く'|arguments=select_citation, result|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result']) and hit.get('native') / hit in result['citations']|
|app.py:818|populate|link|'引用した版と節を開く'|arguments=address('文書', hit['document'], revision=hit['revision'], section=hit['section'])|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result']) and not (hit.get('native')) / hit in result['citations']|
|app.py:827|populate|t.p（表示部品）|'問い合わせでは受付用の要求IDだけを送ります。'|—|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result'])|
|app.py:828|populate|button|'この回答について運営に問い合わせる'|arguments=contact_operations, result['request_id']|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問' and (result := state['result'])|
|components/approval_ui.py:42|graph_label|t.label（表示部品）|—|**{'for_': key} if key else {}|—|
|components/approval_ui.py:44|graph_label|t.span（表示部品）|'* '|classes='required'、title='必須'、aria_hidden='true'|graph_spec(name)['required']|
|components/approval_ui.py:45|graph_label|t.span（表示部品）|label|data_graph_label='true'|—|
|components/approval_ui.py:140|graph_cards|document.createElement|'p'|結果=arrow、textContent='↓ 先行段階がすべて完了すると進む'、className='approval-graph-arrow'|index / (index, layer) in enumerate(layers(stages))|
|components/approval_ui.py:144|graph_cards|document.createElement|'div'|結果=lane、className='approval-graph-lane'、lane.setAttribute('role', 'group')、lane.setAttribute('aria-label', '並列段階' if len(layer) > 1 else '承認段階')|— / (index, layer) in enumerate(layers(stages))|
|components/approval_ui.py:149|graph_cards|document.createElement|'p'|結果=caption、className='approval-graph-caption'、textContent=f'並列：{len(layer)}段階'|len(layer) > 1 / (index, layer) in enumerate(layers(stages))|
|components/approval_ui.py:155|graph_cards|dom_button|'view'|結果=card、className='approval-graph-node'|editable / (index, layer) in enumerate(layers(stages)) / stage in layer|
|components/approval_ui.py:155|graph_cards|document.createElement|'div'|結果=card、className='approval-graph-node'|not (editable) / (index, layer) in enumerate(layers(stages)) / stage in layer|
|components/approval_ui.py:214|editor|t.p（表示部品）|'並列承認は現在設定できません。保存済みの経路は変更しません。'|—|not enabled|
|components/approval_ui.py:215|editor|t.textarea|'\n'.join(entries)|disabled=True、id=key|not enabled|
|components/approval_ui.py:216|editor|t.ol（表示部品）|—|classes='stages'、aria_label=title|not enabled|
|components/approval_ui.py:218|editor|t.li（表示部品）|stage['id'] + '：' + roles.get(stage['assignee'], stage['assignee'])|—|not enabled / stage in stages|
|components/approval_ui.py:325|editor|t.label（表示部品）|title + 'の方式'|for_=key + '-mode'|—|
|components/approval_ui.py:326|editor|t.select|key + '-mode'|id=key + '-mode'、on_input=switch|—|
|components/approval_ui.py:327|editor|t.option（表示部品）|'順次承認'|value='serial'、selected=not graph|—|
|components/approval_ui.py:328|editor|t.option（表示部品）|'並列・条件分岐'|value='graph'、selected=graph|—|
|components/approval_ui.py:329|editor|t.div（表示部品）|—|id=key + '-sequential'、hidden=graph|—|
|components/approval_ui.py:331|editor|t.div（表示部品）|—|id=key + '-graph-editor'、hidden=not graph、data_converted='yes' if graph else 'no'|—|
|components/approval_ui.py:332|editor|t.p（表示部品）|'同じ先行段階を持つ担当は並列に判断できます。合流する段階には先行IDをすべて指定します。'|—|—|
|components/approval_ui.py:334|editor|view_button|'担当・条件に指定できるID'|on_click=reveal_ids、aria_expanded='false'、aria_controls=key + '-known-ids'|—|
|components/approval_ui.py:341|editor|t.div（表示部品）|—|id=key + '-known-ids'、classes='muted'、hidden=True|—|
|components/approval_ui.py:342|editor|t.p（表示部品）|before|—|—|
|components/approval_ui.py:343|editor|t.p（表示部品）|'条件のID：' + '、'.join((name + ' (' + identifier + ')' for identifier, name in groups.items()))|—|—|
|components/approval_ui.py:344|editor|t.fieldset（表示部品）|—|id=key + '-graph-template'、hidden=True|—|
|components/approval_ui.py:347|editor|t.input|—|disabled=True|— / (name, label, _initial) in FIELDS|
|components/approval_ui.py:348|editor|remove_button|'この段階を削除'|data_remove_graph='true'、disabled=True|—|
|components/approval_ui.py:349|editor|t.div（表示部品）|—|id=key + '-graph-rows'、on_input=refresh、on_click=remove、data_next_row=str(len(stages))|—|
|components/approval_ui.py:351|editor|t.fieldset（表示部品）|—|—|— / (index, stage) in enumerate(stages)|
|components/approval_ui.py:355|editor|t.input|k|id=k、value=stage[name] if name in ('id', 'assignee') else ' '.join(stage[name])|— / (index, stage) in enumerate(stages) / (name, label, _initial) in FIELDS|
|components/approval_ui.py:361|editor|remove_button|'この段階を削除'|data_remove_graph='true'|— / (index, stage) in enumerate(stages)|
|components/approval_ui.py:362|editor|edit_button|'承認段階を追加'|id=key + '-add-stage'、on_click=add|—|
|components/approval_ui.py:363|editor|t.p（表示部品）|''|id=key + '-graph-error'、role='status'、classes='error'|—|
|components/approval_ui.py:365|editor|t.div（表示部品）|—|id=key + '-diagram'、on_click=select_card、classes='approval-graph'、aria_label=title + 'の図'|—|
|components/approval_ui.py:368|editor|t.p（表示部品）|'↓ 先行段階がすべて完了すると進む'|classes='approval-graph-arrow'|index / (index, layer) in enumerate(layers(stages))|
|components/approval_ui.py:370|editor|t.p（表示部品）|f'並列：{len(layer)}段階'|classes='approval-graph-caption'|len(layer) > 1 / (index, layer) in enumerate(layers(stages))|
|components/approval_ui.py:371|editor|t.div（表示部品）|—|classes='approval-graph-lane'、role='group'、aria_label='承認段階'|— / (index, layer) in enumerate(layers(stages))|
|components/approval_ui.py:373|editor|view_button|stage['id'] + '\u3000' + roles.get(stage['assignee'], stage['assignee']) + ('\n先行：' + '、'.join(stage['after']) if stage['after'] else '\n開始') + ('\n条件：' + '、'.join((groups.get(g, g) for g in stage['wh…|data_stage_id=stage['id']、classes='approval-graph-node'|— / (index, layer) in enumerate(layers(stages)) / stage in layer|
|components/approval_ui.py:407|stage_selection|t.label（表示部品）|—|for_=key|any(('id' in stage for stage in item['stages']))|
|components/approval_ui.py:408|stage_selection|t.span（表示部品）|'判断する承認段階'|—|any(('id' in stage for stage in item['stages']))|
|components/approval_ui.py:409|stage_selection|t.span（表示部品）|' *'|classes='required'|any(('id' in stage for stage in item['stages']))|
|components/approval_ui.py:410|stage_selection|t.select|key|id=key、required=True|any(('id' in stage for stage in item['stages']))|
|components/approval_ui.py:411|stage_selection|t.option（表示部品）|'指定なし'|value=''|any(('id' in stage for stage in item['stages']))|
|components/approval_ui.py:414|stage_selection|t.option（表示部品）|stage['label'] + '（' + aliases[stage['id']] + '）'|value=stage['id']|any(('id' in stage for stage in item['stages'])) and stage.get('can_vote') / stage in item['stages']|
|components/controls.py:93|control|t.button|—|—|render_label|
|components/controls.py:96|control|t.button|label|—|not (render_label)|
|components/controls.py:127|dom_button|document.createElement|'button'|結果=node、type='button'|—|
|components/office_charts.py:136|gallery|add(section)|—|style='office-figure'|— / item in items|
|components/office_charts.py:137|gallery|add(strong)|name|—|— / item in items|
|components/office_charts.py:143|gallery|add(small)|text|—|— / item in items|
|components/office_charts.py:150|gallery|add(canvas)|—|—|item.get('series') / item in items|
|components/office_charts.py:154|gallery|add(details)|—|—|item.get('series') / item in items|
|components/office_charts.py:155|gallery|add(summary)|item['chart'] + 'の系列（簡易表示・先頭40点）'|—|item.get('series') / item in items|
|components/office_charts.py:157|gallery|add(small)|row['name'] + '\u3000' + row['ref']|—|item.get('series') / item in items / row in item['series']|
|components/office_charts.py:159|gallery|add(p)|' / '.join(((labels[i] + ' ' if i < len(labels) else '') + (v or '空') for i, v in enumerate(row['values'])))|—|item.get('series') / item in items / row in item['series']|
|components/office_charts.py:169|gallery|add(p)|item['text']|—|not (item.get('series')) and item['text'] / item in items|
|components/office_controls.py:12|import_controls|t.div（表示部品）|—|id='office-start'|—|
|components/office_controls.py:13|import_controls|t.p（表示部品）|'原本と共同下書きは本文・添付と別に保管します。原本は管理者だけが取得できます。'|—|—|
|components/office_controls.py:14|import_controls|t.div（表示部品）|—|classes='office-fields'|—|
|components/office_controls.py:15|import_controls|t.div（表示部品）|—|—|—|
|components/office_controls.py:16|import_controls|t.label（表示部品）|'新規ファイル'|for_='office-format'|—|
|components/office_controls.py:17|import_controls|t.select|'office-format'|id='office-format'|—|
|components/office_controls.py:18|import_controls|t.option（表示部品）|'Excel ブック'|value='xlsx'|—|
|components/office_controls.py:19|import_controls|t.option（表示部品）|'Word 文書'|value='docx'|—|
|components/office_controls.py:20|import_controls|t.option（表示部品）|'文継の出張申請書（Word）'|value='application'|—|
|components/office_controls.py:21|import_controls|edit_button|'新規作成'|on_click=self.action('create')|—|
|components/office_controls.py:22|import_controls|t.div（表示部品）|—|—|—|
|components/office_controls.py:23|import_controls|t.label（表示部品）|'取込ファイル'|for_='office-file'|—|
|components/office_controls.py:24|import_controls|t.input|'office-file'|id='office-file'、on_change=self.clear_file、type='file'|—|
|components/office_controls.py:25|import_controls|view_button|'形式と差分を確認'|on_click=self.action('inspect')|—|
|components/office_controls.py:26|import_controls|t.details（表示部品）|—|—|—|
|components/office_controls.py:27|import_controls|t.summary（表示部品）|'外部接続のあるExcelの保存値を確認'|—|—|
|components/office_controls.py:28|import_controls|t.p（表示部品）|'シートの順番と100セル以内の範囲を指定して「形式と差分を確認」を押します。外部更新は行いません。'|—|—|
|components/office_controls.py:29|import_controls|t.div（表示部品）|—|classes='office-fields'|—|
|components/office_controls.py:30|import_controls|t.label（表示部品）|—|—|—|
|components/office_controls.py:31|import_controls|t.span（表示部品）|'シート番号（左から）'|—|—|
|components/office_controls.py:32|import_controls|t.input|'office-sample-sheet'|id='office-sample-sheet'、type='number'、value='1'|—|
|components/office_controls.py:33|import_controls|t.label（表示部品）|—|—|—|
|components/office_controls.py:34|import_controls|t.span（表示部品）|'保存値の範囲'|—|—|
|components/office_controls.py:35|import_controls|t.input|'office-sample-area'|id='office-sample-area'|—|
|components/office_controls.py:36|import_controls|t.div（表示部品）|—|id='office-report'、classes='office-report'|—|
|components/office_controls.py:37|import_controls|t.label（表示部品）|—|—|—|
|components/office_controls.py:38|import_controls|t.input|'office-replace'|id='office-replace'、type='checkbox'|—|
|components/office_controls.py:39|import_controls|t.span（表示部品）|'取込・差替えの内容を確認し、現在の共同下書きがあれば置き換えます'|—|—|
|components/office_controls.py:40|import_controls|t.div（表示部品）|—|classes='row'|—|
|components/office_controls.py:41|import_controls|edit_button|'取り込んで編集'|id='office-import'、on_click=self.action('import')、disabled=True|—|
|components/office_controls.py:43|import_controls|edit_button|'確認中の公開履歴から下書きを復元'|on_click=self.action('restore')|self.archive|
|components/office_controls.py:44|import_controls|view_button|'最新の状態を読む'|on_click=self.action('open')|—|
|components/office_controls.py:49|editor_controls|t.p（表示部品）|—|id='office-summary'、classes='office-summary'|—|
|components/office_controls.py:50|editor_controls|t.p（表示部品）|—|id='office-people'、aria_live='polite'|—|
|components/office_controls.py:51|editor_controls|t.div（表示部品）|—|classes='office-fields'|—|
|components/office_controls.py:52|editor_controls|t.div（表示部品）|—|id='office-excel'|—|
|components/office_controls.py:53|editor_controls|t.label（表示部品）|'表示シート'|for_='office-sheet'|—|
|components/office_controls.py:54|editor_controls|t.select|'office-sheet'|id='office-sheet'、on_change=self.invalidate|—|
|components/office_controls.py:55|editor_controls|t.div（表示部品）|—|id='office-word'|—|
|components/office_controls.py:56|editor_controls|t.label（表示部品）|'校閲表示'|for_='office-mode'|—|
|components/office_controls.py:57|editor_controls|t.select|'office-mode'|id='office-mode'|—|
|components/office_controls.py:58|editor_controls|t.option（表示部品）|'変更後'|value='after'|—|
|components/office_controls.py:59|editor_controls|t.option（表示部品）|'変更前'|value='before'|—|
|components/office_controls.py:60|editor_controls|t.option（表示部品）|'挿入と削除を表示'|value='all'|—|
|components/office_controls.py:61|editor_controls|t.label（表示部品）|'本文の表示'|for_='office-layout'|—|
|components/office_controls.py:62|editor_controls|t.select|'office-layout'|id='office-layout'、on_change=office_text.layout|—|
|components/office_controls.py:63|editor_controls|t.option（表示部品）|'ページ表示'|value='page'|—|
|components/office_controls.py:64|editor_controls|t.option（表示部品）|'連続表示'|value='continuous'|—|
|components/office_controls.py:65|editor_controls|t.div（表示部品）|—|—|—|
|components/office_controls.py:66|editor_controls|t.label（表示部品）|'表示範囲'|for_='office-region'|—|
|components/office_controls.py:67|editor_controls|t.input|'office-region'|id='office-region'|—|
|components/office_controls.py:68|editor_controls|view_button|'範囲を表示'|on_click=self.action('open')|—|
|components/office_controls.py:70|editor_controls|edit_button|label|id='office-' + key、on_click=self.action(key)|— / (key, label) in (('undo', '元に戻す'), ('redo', 'やり直す'))|
|components/office_controls.py:72|editor_controls|t.div（表示部品）|—|id='office-inputs'、classes='office-inputs'、on_click=self.pick、hidden=True|—|
|components/office_controls.py:73|editor_controls|t.details（表示部品）|—|id='office-navigation'、on_click=self.pick、hidden=True|—|
|components/office_controls.py:74|editor_controls|t.div（表示部品）|—|classes='office-canvas'、on_click=self.pick、on_keydown=lambda e: office_reader.move(self, e)、on_copy=lambda e: office_reader.copy(self, e)、on_paste=lambda e: office_reader.paste(self, e)|—|
|components/office_controls.py:81|editor_controls|t.div（表示部品）|—|id='office-paper'、tabindex='0'、aria_label='編集対象'、role='region'|—|
|components/office_controls.py:82|editor_controls|t.div（表示部品）|—|id='office-threads'、aria_label='コメントと変更'、role='region'|—|
|components/office_controls.py:83|editor_controls|t.div（表示部品）|—|classes='office-fields'|—|
|components/office_controls.py:84|editor_controls|t.div（表示部品）|—|—|—|
|components/office_controls.py:85|editor_controls|t.label（表示部品）|'操作'|for_='office-operation'|—|
|components/office_controls.py:86|editor_controls|t.select|'office-operation'|id='office-operation'、on_change=self.operation|—|
|components/office_controls.py:87|editor_controls|t.div（表示部品）|—|—|—|
|components/office_controls.py:88|editor_controls|t.label（表示部品）|'対象'|id='office-target-label'、for_='office-target'|—|
|components/office_controls.py:89|editor_controls|t.input|'office-target'|id='office-target'、on_input=self.input|—|
|components/office_controls.py:90|editor_controls|t.div（表示部品）|—|on_input=self.input|—|
|components/office_controls.py:91|editor_controls|t.div（表示部品）|—|id='office-options'、classes='office-fields'|—|
|components/office_controls.py:93|editor_controls|t.div（表示部品）|—|id='office-substitute'、hidden=True|—|
|components/office_controls.py:94|editor_controls|t.div（表示部品）|—|id='office-compare-box'、hidden=True|—|
|components/office_controls.py:95|editor_controls|t.label（表示部品）|'比較する校閲版（.docx）'|for_='office-compare-file'|—|
|components/office_controls.py:96|editor_controls|t.input|'office-compare-file'|id='office-compare-file'、type='file'|—|
|components/office_controls.py:97|editor_controls|t.div（表示部品）|—|id='office-image-box'、hidden=True|—|
|components/office_controls.py:98|editor_controls|t.label（表示部品）|'画像（PNG・JPEG、1 MBまで）'|for_='office-image-file'|—|
|components/office_controls.py:99|editor_controls|t.input|'office-image-file'|id='office-image-file'、type='file'|—|
|components/office_controls.py:100|editor_controls|t.div（表示部品）|—|id='office-value-box'|—|
|components/office_controls.py:101|editor_controls|t.label（表示部品）|'内容'|id='office-value-label'、for_='office-value'|—|
|components/office_controls.py:102|editor_controls|t.textarea|'office-value'|id='office-value'、on_compositionend=self.composition、on_compositionstart=self.composition|—|
|components/office_controls.py:109|editor_controls|t.pre（表示部品）|—|id='office-analysis'、on_click=self.pick|—|
|components/office_controls.py:110|editor_controls|t.div（表示部品）|—|id='office-print-box'、hidden=True|—|
|components/office_controls.py:111|editor_controls|t.label（表示部品）|'プレビューの倍率（%）'|for_='office-zoom'|—|
|components/office_controls.py:112|editor_controls|t.input|'office-zoom'|id='office-zoom'、on_input=office_text.zoom、type='range'、value='100'|—|
|components/office_controls.py:121|editor_controls|t.div（表示部品）|—|id='office-pages'、tabindex='0'、role='region'、aria_label='印刷プレビュー'|—|
|components/office_controls.py:122|editor_controls|edit_button|'確認した紙面のPDFを取得'|id='office-pdf'、on_click=self.action('pdf')|—|
|components/office_controls.py:124|editor_controls|t.p（表示部品）|—|id='office-local-state'、role='status'|—|
|components/office_controls.py:125|editor_controls|t.div（表示部品）|—|id='office-conflict'、classes='publication-change'、hidden=True|—|
|components/office_controls.py:126|editor_controls|t.pre（表示部品）|—|id='office-theirs'|—|
|components/office_controls.py:127|editor_controls|t.pre（表示部品）|—|id='office-mine'|—|
|components/office_controls.py:128|editor_controls|t.div（表示部品）|—|classes='row'|—|
|components/office_controls.py:129|editor_controls|view_button|'置換件数を確認'|id='office-find'、on_click=self.action('analyze')、hidden=True|—|
|components/office_controls.py:130|editor_controls|edit_button|'初期化したひな形を取得（.dotx）'|id='office-export-template'、on_click=self.action('export-template')、hidden=True|—|
|components/office_controls.py:137|editor_controls|edit_button|'確認した範囲をMarkdownで取得'|id='office-export-markdown'、on_click=self.action('export-markdown')、hidden=True|—|
|components/office_controls.py:144|editor_controls|edit_button|'変更を保存'|classes='primary'、id='office-apply'、on_click=self.action('edit')|—|
|components/office_controls.py:145|editor_controls|remove_button|'入力を破棄'|on_click=self.action('discard')|—|
|components/office_controls.py:146|editor_controls|t.label（表示部品）|—|—|—|
|components/office_controls.py:147|editor_controls|t.input|'office-auto'|id='office-auto'、type='checkbox'|—|
|components/office_controls.py:148|editor_controls|t.span（表示部品）|'セル・段落の入力を自動保存'|—|—|
|components/office_controls.py:149|editor_controls|t.small（表示部品）|'Ctrl＋Enterで保存。競合時は双方を確認し、手元の入力を保存するか破棄してください。'|—|—|
|components/office_controls.py:150|editor_controls|t.details（表示部品）|—|id='office-functions'|—|
|components/office_controls.py:151|editor_controls|t.summary（表示部品）|'関数を探す'|—|—|
|components/office_controls.py:152|editor_controls|t.small（表示部品）|'表にフォーカスして Ctrl＋矢印で端へ移動、Shift＋矢印で選択。表示中の列は Ctrl＋Space、行は Shift＋Space で選択します。'|—|—|
|components/office_controls.py:155|editor_controls|t.label（表示部品）|'関数名または分類'|for_='office-function-search'|—|
|components/office_controls.py:156|editor_controls|t.input|'office-function-search'|id='office-function-search'、on_input=self.suggestions|—|
|components/office_controls.py:157|editor_controls|t.p（表示部品）|—|id='office-count'|—|
|components/office_controls.py:158|editor_controls|t.ul（表示部品）|—|id='office-candidates'|—|
|components/office_controls.py:159|editor_controls|t.details（表示部品）|—|—|—|
|components/office_controls.py:160|editor_controls|t.summary（表示部品）|'直近の編集者と変更位置'|—|—|
|components/office_controls.py:161|editor_controls|t.p（表示部品）|—|id='office-history'|—|
|components/office_controls.py:162|editor_controls|t.div（表示部品）|—|classes='row'|—|
|components/office_controls.py:163|editor_controls|edit_button|'編集用ファイルを取得'|id='office-editable'、on_click=self.action('editable')|—|
|components/office_controls.py:164|editor_controls|edit_button|'取込原本を取得'|id='office-original'、on_click=self.action('original')|—|
|components/office_controls.py:165|editor_controls|t.small（表示部品）|'編集用には、保護や未検証の部品がない場合、再取込時に照合する基準版を文書プロパティに追加します。'|—|—|
|components/office_controls.py:166|editor_controls|t.section（表示部品）|—|classes='office-public'|—|
|components/office_controls.py:167|editor_controls|t.h4（表示部品）|'申請に含める範囲'|—|—|
|components/office_controls.py:168|editor_controls|t.p（表示部品）|'入力した範囲から抜粋を作成し、本文と一緒に公開します。編集後は再確認が必要です。'|—|—|
|components/office_controls.py:169|editor_controls|t.div（表示部品）|—|classes='office-fields'|—|
|components/office_controls.py:170|editor_controls|t.div（表示部品）|—|—|—|
|components/office_controls.py:171|editor_controls|t.label（表示部品）|'公開するセルまたは段落の範囲'|for_='office-publish-area'|—|
|components/office_controls.py:172|editor_controls|t.input|'office-publish-area'|id='office-publish-area'、on_input=self.invalidate|—|
|components/office_controls.py:173|editor_controls|view_button|'配布内容を確認'|on_click=self.action('preview')|—|
|components/office_controls.py:174|editor_controls|t.div（表示部品）|—|id='office-preview'|—|
|components/office_controls.py:175|editor_controls|t.label（表示部品）|—|id='office-confirm'、hidden=True|—|
|components/office_controls.py:176|editor_controls|t.input|'office-consent'|id='office-consent'、type='checkbox'|—|
|components/office_controls.py:177|editor_controls|t.span（表示部品）|'抜粋と変換で除かれる内容を確認し、この範囲を申請に含めます'|—|—|
|components/office_mail.py:14|published|t.details（表示部品）|—|—|—|
|components/office_mail.py:15|published|t.summary（表示部品）|'差し込み印刷の宛先に使う版と表'|—|—|
|components/office_mail.py:16|published|t.p（表示部品）|'文書ID\u3000' + doc['document']|—|—|
|components/office_mail.py:17|published|t.p（表示部品）|'公開版ID\u3000' + doc['id']|—|—|
|components/office_mail.py:20|published|t.p（表示部品）|row['name'] + '\u3000表示シート\u3000' + '、'.join((s['name'] for s in row['sheets'] if not s.get('hidden')))|—|table / row in table['tables']|
|components/office_mail.py:26|published|t.p（表示部品）|'Excel配布版のシート名は「公開範囲」です。'|—|(doc.get('office') or {}).get('format') == 'xlsx'|
|components/office_mail.py:30|controls|t.div（表示部品）|—|id='office-mail'、hidden=True|—|
|components/office_mail.py:31|controls|t.p（表示部品）|'公開版のID・表名は文書の閲覧画面で確認できます。非表示の行列は使いません。メールは送信しません。'|—|—|
|components/office_mail.py:32|controls|t.div（表示部品）|—|id='office-mail-local'|—|
|components/office_mail.py:33|controls|t.label（表示部品）|'宛先ファイル（CSV または .xlsx）'|for_='office-mail-file'|—|
|components/office_mail.py:34|controls|t.input|'office-mail-file'|id='office-mail-file'、type='file'|—|
|components/office_mail.py:35|controls|view_button|'宛先の列と項目を確認'|id='office-check-fields'、on_click=editor.action('columns')|—|
|components/office_mail.py:36|controls|t.div（表示部品）|—|id='office-mappings'|—|
|components/office_mail.py:37|controls|t.details（表示部品）|—|—|—|
|components/office_mail.py:38|controls|t.summary（表示部品）|'列との対応・条件の書き方'|—|—|
|components/office_mail.py:39|controls|t.p（表示部品）|'列名だけならそのまま差し込みます。表示は文字、郵便、日付、金額、敬称、条件から選べます。'|—|—|
|components/office_mail.py:40|controls|t.p（表示部品）|'敬称には空欄のときに使う語を指定します。条件は照合する値、一致した場合、その他の順で指定します。'|—|—|
|components/office_mail.py:41|controls|t.pre（表示部品）|—|id='office-map-example'|—|
|components/office_mail.py:45|output|edit_button|'確認した宛先の印刷物を取得'|on_click=editor.action('mail-export')、id='office-mail-export'、hidden=True|—|
|components/office_mail.py:91|assign|add(p)|f"見出しの次から {data['rows']}件。表示方法は下の対応欄で指定できます。"|—|—|
|components/office_mail.py:93|assign|add(div)|—|style='office-proof'|— / (i, name) in enumerate(data['fields'])|
|components/office_mail.py:94|assign|add(label)|name|—|— / (i, name) in enumerate(data['fields'])|
|components/office_mail.py:95|assign|add(select)|—|—|— / (i, name) in enumerate(data['fields'])|
|components/office_reader.py:29|marks|add(small)|body + '¶'|—|enabled and text / row in paper.querySelectorAll('.office-page button')|
|components/office_reader.py:102|controls|t.div（表示部品）|—|id='office-word-tools'、hidden=True|—|
|components/office_reader.py:103|controls|t.div（表示部品）|—|classes='row'|—|
|components/office_reader.py:104|controls|t.label（表示部品）|—|—|—|
|components/office_reader.py:105|controls|t.input|'office-marks'|id='office-marks'、on_change=marks、type='checkbox'|—|
|components/office_reader.py:106|controls|t.span（表示部品）|'編集記号を表示'|—|—|
|components/office_reader.py:107|controls|t.label（表示部品）|'本文の倍率'|for_='office-body-zoom'|—|
|components/office_reader.py:108|controls|t.input|'office-body-zoom'|id='office-body-zoom'、on_input=zoom、type='range'、value='100'|—|
|components/office_reader.py:111|controls|t.span（表示部品）|'100%'|id='office-scale'|—|
|components/office_reader.py:112|controls|view_button|'読み上げ'|id='office-speak'、on_click=lambda e: speak(editor)|—|
|components/office_reader.py:113|controls|view_button|'読み上げを終了'|id='office-stop'、on_click=end_reading|—|
|components/office_reader.py:114|controls|t.small（表示部品）|'Ctrl＋F で検索、F7 で校正、Ctrl＋P で印刷確認。本文の段落を選ぶと矢印キーで移動できます。'|—|—|
|components/office_reader.py:115|controls|t.pre（表示部品）|—|id='office-reading'、hidden=True、tabindex='0'、aria_label='読み上げ用本文'、role='document'|—|
|components/office_reader.py:211|suggestions|add(div)|—|style='office-proof'|— / item in data['suggestions']|
|components/office_reader.py:213|suggestions|add(span)|name|—|— / item in data['suggestions']|
|components/office_reader.py:239|form_panel|add(strong)|info['title'] or '申請書・編集制限'|—|—|
|components/office_reader.py:241|form_panel|add(span)|'\u3000第' + info['version'] + '版'|—|info['version']|
|components/office_reader.py:245|form_panel|add(p)|note|—|—|
|components/office_reader.py:247|form_panel|add(div)|—|style='office-proof'|— / field in view['controls']|
|components/office_reader.py:253|form_panel|add(span)|—|—|— / field in view['controls']|
|components/office_reader.py:254|form_panel|add(b)|name + '\u3000'|—|— / field in view['controls']|
|components/office_reader.py:255|form_panel|add(small)|field['target'] + '・' + field['type'] + '\u3000' + field['lock']|—|— / field in view['controls']|
|components/office_reader.py:256|form_panel|add(span)|caption|—|— / field in view['controls']|
|components/office_reader.py:258|form_panel|add(small)|field['error']|—|field['error'] / field in view['controls']|
|components/office_reader.py:274|prepare|add(label)|field['label']|—|—|
|components/office_reader.py:276|prepare|add(select)|—|—|kind == 'dropDownList'|
|components/office_reader.py:282|prepare|add(input)|—|—|not (kind == 'dropDownList')|
|components/office_text.py:76|paragraph|add(span)|''|—|—|
|components/office_text.py:104|paragraph|add(rt)|segment['ruby']|—|segment.get('ruby') / segment in item.get('segments', [])|
|components/office_text.py:115|ruler|add(input)|—|—|—|
|components/office_text.py:123|ruler|add(small)|'0\u3000\u3000\u3000\u3000\u3000216\u3000\u3000\u3000\u3000\u3000432 pt'|—|—|
|components/office_text.py:146|navigation|add(summary)|'章・参照先へ移動'|—|—|
|components/office_text.py:148|navigation|add(div)|—|style='office-chapter'|— / entry in view.get('chapters', [])|
|components/office_text.py:166|navigation|add(p)|text|—|not (link['target']) / link in view.get('links', [])|
|components/office_text.py:189|tables|add(p)|caption + '\u3000' + info['reason']|—|'reason' in info / info in data|
|components/office_text.py:191|tables|add(details)|—|—|— / info in data|
|components/office_text.py:192|tables|add(summary)|caption + f"\u3000{info['total']}行 {len(info['widths'])}列" + ('（入れ子）' if info['nested'] else '')|—|— / info in data|
|components/office_text.py:197|tables|add(table)|—|style='office-doc-table'|— / info in data|
|components/office_text.py:198|tables|add(caption)|caption + '\u3000表示中の段落を含む行'|—|— / info in data|
|components/office_text.py:200|tables|add(tr)|—|—|— / info in data / entry in info['rows']|
|components/office_text.py:257|references|add(strong)|'文書内の出典（' + info['style'] + '）'|—|info|
|components/office_text.py:258|references|add(small)|'引用は簡易表示です。最終的な引用形式はWordでフィールドを更新して確認してください。'|—|info|
|components/office_text.py:266|references|add(section)|—|style='office-figure'|— / item in view['equations']|
|components/office_text.py:268|references|add(strong)|label|—|— / item in view['equations']|
|components/office_text.py:272|references|add(small)|'表示対象外の構造を保持しています。'|—|not (item['formula']) / item in view['equations']|
|components/office_view.py:55|option|add(option)|label|—|—|
|components/office_view.py:64|details|add(strong)|summary + '\u3000' + report.get('state', '')|—|—|
|components/office_view.py:66|details|add(p)|guide|—|(guide := report.get('guidance'))|
|components/office_view.py:68|details|add(pre)|template|—|(template := report.get('template'))|
|components/office_view.py:72|details|add(p)|f"{item['kind']}\u3000{names}\u3000{item['refresh']}\u3000最終更新 {last}。{item['affects']}"|—|— / item in report.get('dependencies', [])|
|components/office_view.py:74|details|add(pre)|'保存値\u3000' + ('\u3000'.join((x['ref'] + ' ' + x['value'] for x in report['sample'])) or '表示対象なし')|—|'sample' in report|
|components/office_view.py:80|details|add(details)|—|—|report.get('parts_by_type')|
|components/office_view.py:81|details|add(summary)|'部品と実機検証の範囲'|—|report.get('parts_by_type')|
|components/office_view.py:82|details|add(p)|report['environment']|—|report.get('parts_by_type')|
|components/office_view.py:83|details|add(p)|'・'.join(report['operations'])|—|report.get('parts_by_type')|
|components/office_view.py:84|details|add(ul)|—|—|report.get('parts_by_type')|
|components/office_view.py:86|details|add(li)|f"{row['kind']} {row['count']}件\u3000{row['mode']}"|—|report.get('parts_by_type') / row in report['parts_by_type']|
|components/office_view.py:88|details|add(p)|'\u3000'.join((f'{reason} {count}件' for reason, count in counts.items()))|—|(counts := report.get('counts'))|
|components/office_view.py:89|details|add(ul)|—|—|(counts := report.get('counts'))|
|components/office_view.py:91|details|add(li)|f"{item['mode']}\u3000{item['position']}\u3000{item['reason']}\u3000{item['remedy']}"|—|(counts := report.get('counts')) / item in report['findings']|
|components/office_view.py:93|details|add(small)|'先頭150件を表示しています。'|—|(counts := report.get('counts')) and sum(counts.values()) > len(report['findings'])|
|components/office_view.py:95|details|add(p)|'取込を妨げる部品は検出されませんでした。実機未検証の機能を含みます。'|—|not ((counts := report.get('counts'))) and report.get('standard')|
|components/office_view.py:99|target|dom_button|'view'|結果=button、button.setAttribute('aria-label', label)、button.setAttribute('aria-pressed', 'false')、textContent=text|—|
|components/office_view.py:141|grid|add(table)|—|style='office-grid'|—|
|components/office_view.py:142|grid|add(caption)|view['sheet'] + '\u3000' + view['area']|—|—|
|components/office_view.py:143|grid|add(tr)|—|—|—|
|components/office_view.py:143|grid|add(thead)|—|—|—|
|components/office_view.py:144|grid|add(th)|'行・列'|—|—|
|components/office_view.py:146|grid|add(th)|cell['target'].rstrip('0123456789')|—|— / cell in view['rows'][0]|
|components/office_view.py:147|grid|add(tbody)|—|—|—|
|components/office_view.py:149|grid|add(tr)|—|—|— / (i, row) in enumerate(view['rows'])|
|components/office_view.py:150|grid|add(th)|row[0]['target'].lstrip('ABCDEFGHIJKLMNOPQRSTUVWXYZ')|—|— / (i, row) in enumerate(view['rows'])|
|components/office_view.py:152|grid|add(td)|—|—|— / (i, row) in enumerate(view['rows']) / (j, cell) in enumerate(row)|
|components/office_view.py:178|paragraphs|add(section)|—|style='office-page'|item['page'] != page / item in view['rows']|
|components/office_view.py:179|paragraphs|add(small)|f"{page}ページ\u3000{view['layout']}"|—|item['page'] != page / item in view['rows']|
|components/office_view.py:182|paragraphs|add(span)|item['target']|—|— / item in view['rows']|
|components/office_view.py:184|paragraphs|add(strong)|number['label']|—|(number := item.get('number')) / item in view['rows']|
|components/office_view.py:192|paragraphs|add(small)|' · '.join(labels)|—|item['blocks'] / item in view['rows']|
|components/office_view.py:213|paragraphs|add(small)|title + '\u3000' + entry['date'][:10]|—|— / (kind, items) in (('reply', view['comments']), ('accept', view['changes'])) / entry in items|
|components/office_view.py:214|paragraphs|add(span)|entry['text']|—|— / (kind, items) in (('reply', view['comments']), ('accept', view['changes'])) / entry in items|
|components/office_view.py:252|draw|add(small)|label + '\u3000' + entry.get('author', '')|—|excel / entry in view.get('notes', [])|
|components/office_view.py:281|parameters|add(div)|—|—|— / spec in op['options']|
|components/office_view.py:282|parameters|add(label)|spec['label']|—|— / spec in op['options']|
|components/office_view.py:284|parameters|add(select)|—|—|spec['choices'] / spec in op['options']|
|components/office_view.py:289|parameters|add(textarea)|—|—|not (spec['choices']) and spec['key'] == 'list' and value('operation') == 'addControl' / spec in op['options']|
|components/office_view.py:291|parameters|add(input)|—|—|not (spec['choices']) and not (spec['key'] == 'list' and value('operation') == 'addControl') / spec in op['options']|
|components/office_view.py:326|limits|t.details（表示部品）|—|—|—|
|components/office_view.py:327|limits|t.summary（表示部品）|'取込・編集・公開の上限'|—|—|
|components/office_view.py:328|limits|t.p（表示部品）|f"Office 原本と編集用は各{office['bytes']:,}バイト。展開後{office['expanded']:,}バイト、{office['parts']}部品、{office['sheets']}シート、{office['cells']:,}セル、数式{office['formulas']:,}件、{office['paragraphs']:,}段落まで。圧縮率は{office[…|—|—|
|components/office_view.py:335|limits|t.p（表示部品）|f"本文の表は{book['rows']:,}行、{book['columns']}列、{book['cells']:,}セル、{book['sheets']}シート、保存{book['workbook_bytes']:,}バイトまで。範囲取込は{book['import_file']:,}バイト、展開後{book['import_expanded']:,}バイトまで。"|—|—|
|components/office_view.py:340|limits|t.p（表示部品）|f"公開する抜粋は本文と合わせて1節{text['section_chars']:,}文字、{text['sections']}節、合計{text['bytes']:,}バイトまで。添付は{files['count']}件、1件あたりBase64で{files['encoded_each']:,}文字、元の合計で{files['total']:,}バイトまで。"|—|—|
|components/publication_review.py:28|render_side|t.div（表示部品）|—|—|—|
|components/publication_review.py:29|render_side|t.h3（表示部品）|label|—|—|
|components/publication_review.py:31|render_side|t.p（表示部品）|—|—|— / line in lines|
|components/publication_review.py:35|render_side|getattr(t, tag)（表示部品）|changed|—|changed / line in lines|
|components/publication_review.py:38|render_side|t.p（表示部品）|'なし'|—|not lines|
|components/publication_review.py:65|render_comparison|t.section（表示部品）|—|classes='publication-comparison'、aria_label='公開承認の差分'|—|
|components/publication_review.py:66|render_comparison|t.h2（表示部品）|'公開承認の差分'|—|—|
|components/publication_review.py:68|render_comparison|t.p（表示部品）|details['reason']|role='status'|details['reason']|
|components/publication_review.py:71|render_comparison|t.p（表示部品）|f"{old} → 申請 第{doc['number']}版"|—|—|
|components/publication_review.py:73|render_comparison|t.p（表示部品）|'文書名・本文に差分はありません。'|—|not details['changes']|
|components/publication_review.py:77|render_comparison|t.div（表示部品）|—|classes='publication-change'|— / change in details['changes']|
|components/publication_review.py:82|render_comparison|t.h3（表示部品）|'表計算・集計・グラフの差分'|—|native|
|components/publication_review.py:84|render_comparison|t.details（表示部品）|—|data_native_change=change['kind']|native / change in native|
|components/publication_review.py:85|render_comparison|t.summary（表示部品）|change['kind'] + '：' + change['target']|—|native / change in native|
|components/publication_review.py:86|render_comparison|t.div（表示部品）|—|classes='publication-change'|native / change in native|
|components/publication_review.py:88|render_comparison|t.div（表示部品）|—|—|native / change in native / (key, label, tag) in (('before', '変更前', 'del'), ('after', '変更後', 'ins'))|
|components/publication_review.py:89|render_comparison|t.h4（表示部品）|label|—|native / change in native / (key, label, tag) in (('before', '変更前', 'del'), ('after', '変更後', 'ins'))|
|components/publication_review.py:90|render_comparison|t.pre（表示部品）|native_text(change['kind'], change[key])|data_native_change_side=key|native / change in native / (key, label, tag) in (('before', '変更前', 'del'), ('after', '変更後', 'ins'))|
|components/shell.py:50|show_options|document.createElement|'div'|結果=option、option.setAttribute('role', 'option')、id=f'candidate-{index}'、textContent=kind + '\u3000' + title、option.setAttribute('aria-selected', 'true' if index == active else 'false')|— / (index, (kind, title, href)) in enumerate(items)|
|components/shell.py:178|header|t.header（表示部品）|—|classes='mast'|—|
|components/shell.py:179|header|t.div（表示部品）|—|classes='identity'|—|
|components/shell.py:180|header|t.span（表示部品）|'文'|classes='mark'、aria_hidden='true'|—|
|components/shell.py:181|header|t.strong（表示部品）|'文継'|—|—|
|components/shell.py:184|header|t.div（表示部品）|—|classes='global-search'、on_focusout=lambda e: close_search() if not e.currentTarget.contains(e.relatedTarget) else None|—|
|components/shell.py:188|header|t.input|'screen-search'|id='screen-search'、on_compositionend=lambda e: finish_search_composition(e, guides)、on_compositionstart=start_search_composition、on_input=lambda e: search_input(e, guides)、on_keydown=search_keys、type='search'|—|
|components/shell.py:205|header|t.div（表示部品）|—|id='suggestions'、hidden=True|—|
|components/shell.py:213|header|t.div（表示部品）|—|id='search-options'、role='listbox'、aria_label='検索候補'、on_mousedown=select|—|
|components/shell.py:214|header|t.div（表示部品）|—|id='search-status'、role='status'|—|
|components/shell.py:215|header|t.div（表示部品）|—|classes='tools'|—|
|components/shell.py:216|header|t.select|—|on_change=change_theme|—|
|components/shell.py:218|header|t.option（表示部品）|title|value=mode、selected=(store.getItem('visual-mode') or 'system') == mode|— / (mode, title) in (('system', '端末設定'), ('light', 'ライト'), ('dark', 'ダーク'))|
|components/shell.py:219|header|link|'🔔︎'|arguments=address('公開通知')|—|
|components/shell.py:220|header|t.details（表示部品）|—|classes='account'|—|
|components/shell.py:222|header|t.summary（表示部品）|person|classes='account-name'、aria_label='利用者・所属'|—|
|components/shell.py:223|header|t.div（表示部品）|—|classes='account-card'|—|
|components/shell.py:224|header|t.strong（表示部品）|state['me']['subject']|—|—|
|components/shell.py:226|header|t.p（表示部品）|'、'.join(names) or '所属の登録はありません。'|—|—|
|components/shell.py:227|header|button|'ログアウト'|arguments=signout|—|
|components/shell.py:231|sidebar|view_button|'メニュー'|id='nav-toggle'、aria_controls='purpose'、aria_expanded='false'、on_click=toggle、on_keydown=dismiss_menu|—|
|components/shell.py:240|sidebar|t.nav（表示部品）|—|id='purpose'、aria_label='目的別ナビ'、on_keydown=dismiss_menu|—|
|components/shell.py:244|sidebar|t.div（表示部品）|—|classes='primary-nav'|—|
|components/shell.py:258|sidebar|link|label|arguments=address(target, **options)|— / (label, target, options, style) in [('文書', '文書', {}, ''), ('AI に質問', '質問', {}, 'nav-ai'), ('編集・承認', '編集・承認', {}, ''), ('承認待ち', '操作履歴', {'board': '公開承認', 'pending': '1'}, ''), ('お気に入り', '文書', {'shelf': 'お気に入り'}, ''), ('最近見た文書', '文書', {'…|
|components/shell.py:261|sidebar|t.div（表示部品）|—|classes='space-nav'|(spaces := state.get('spaces'))|
|components/shell.py:262|sidebar|t.p（表示部品）|'スペース'|classes='nav-caption'|(spaces := state.get('spaces'))|
|components/shell.py:265|sidebar|link|label|arguments=address('文書', space=key)|(spaces := state.get('spaces')) / (key, (label, _)) in spaces.items()|
|components/shell.py:267|sidebar|t.div（表示部品）|—|classes='utility-nav'|—|
|components/shell.py:268|sidebar|t.p（表示部品）|'その他の操作'|classes='nav-caption'|—|
|components/shell.py:270|sidebar|link|group|arguments=address(pages[0])|— / (group, pages) in state['sections'].items()|
|components/shell.py:277|location|t.div（表示部品）|—|classes='context'|group|
|components/shell.py:278|location|t.nav（表示部品）|—|classes='crumb'、aria_label='現在地'|group|
|components/shell.py:279|location|link|group|arguments=address(state['sections'][group][0])|group|
|components/shell.py:280|location|t.span（表示部品）|'›'|aria_hidden='true'|group|
|components/shell.py:281|location|link|page|arguments=address(page)|group|
|components/shell.py:283|location|t.span（表示部品）|'›'|aria_hidden='true'|group and state.get('view') and page in ('文書', '編集・承認')|
|components/shell.py:284|location|t.span（表示部品）|state['view'].get('title') or '新版の編集'|aria_current='page'|group and state.get('view') and page in ('文書', '編集・承認')|
|components/shell.py:285|location|link|'操作ガイド'|arguments=address('操作ガイド')|group|
|components/shell.py:286|location|t.nav（表示部品）|—|classes='section-links'、aria_label='目的内メニュー'|group|
|components/shell.py:288|location|link|entry|arguments=address(entry)|group / entry in state['sections'][group]|
|components/shell.py:298|banner|t.div（表示部品）|—|classes='notice error' if state['error'] else 'notice'、hidden=not state['message']|—|
|components/shell.py:299|banner|t.span（表示部品）|state['message']|id='operation-status'、role='alert' if state['error'] else 'status'|—|
|components/shell.py:300|banner|view_button|'閉じる'|classes='notice-close'、on_click=dismiss|—|
|components/shell.py:307|banner|t.div（表示部品）|—|id='validation'、role='alert'、hidden=True、on_click=return_to_field|—|
|components/ui.py:338|validation|document.createElement|'div'|結果=row|— / item in invalid|
|components/ui.py:339|validation|dom_button|'view'|結果=link、textContent=str(item.labels.item(0).textContent).replace('*', '').strip() if item.labels.length else item.id|— / item in invalid|
|components/ui.py:344|validation|document.createElement|'span'|結果=hint、id=field_error_id(item)、textContent='必須項目です。入力してください。' if item.required and (not str(item.value).strip()) else '入力内容を確認してください。'|— / item in invalid|
|components/ui.py:407|button|link|'入力を中止'|arguments=state.get('board_return') or address(state['page'])|cancel|
|components/ui.py:448|link|t.a|label|on_click=follow|—|
|components/ui.py:452|input_label|t.label（表示部品）|—|for_=key|—|
|components/ui.py:454|input_label|t.span（表示部品）|'* '|classes='required'、title='必須'、aria_hidden='true'|required|
|components/ui.py:455|input_label|t.span（表示部品）|label|—|—|
|components/ui.py:494|field|t.textarea|initial|disabled=disabled、id=key、required=required|multiline|
|components/ui.py:501|field|t.input|key|disabled=disabled、id=key、required=required、value=initial|not (multiline)|
|components/ui.py:512|choices|t.select|key|disabled=disabled、id=key、required=required|—|
|components/ui.py:514|choices|t.option（表示部品）|'指定なし'|value=''、selected=not any(current)|optional|
|components/ui.py:516|choices|t.option（表示部品）|name|value=val、selected=val in current|— / (val, name) in options|
|components/ui.py:558|sequential_input|choices|key + '-choice'|arguments=title + 'の担当', options|—|
|components/ui.py:566|sequential_input|edit_button|'担当を末尾に追加'|on_click=append|—|
|components/ui.py:573|sequential_input.show_order|document.createElement|'li'|結果=item、textContent=labels.get(stage, stage)|— / stage in words(key)|
|components/ui.py:577|sequential_input|t.div（表示部品）|—|on_input=show_order|—|
|components/ui.py:578|sequential_input|field|key|arguments=title + '（上から順に1行1段。個人は person/利用者ID）', '\n'.join(steps)|—|
|components/ui.py:579|sequential_input|t.ol（表示部品）|—|id=key + '-stages'、classes='stages'、aria_label=title|—|
|components/ui.py:581|sequential_input|t.li（表示部品）|labels.get(stage, stage)|—|— / stage in steps|
|components/ui.py:598|draw_progress|t.strong（表示部品）|progress_summary(item)|classes='badge'|—|
|components/ui.py:605|draw_progress|t.p（表示部品）|' ／ '.join(details)|—|item.get('next_action')|
|components/ui.py:611|draw_progress|t.div（表示部品）|—|classes='approval-graph'、aria_label='並列承認の進捗'|item['stages'] and any(('id' in stage for stage in item['stages']))|
|components/ui.py:614|draw_progress|t.p（表示部品）|'↓ 先行段階がすべて完了すると進む'|classes='approval-graph-arrow'|item['stages'] and any(('id' in stage for stage in item['stages'])) and index / (index, layer) in enumerate(layers(item['stages']))|
|components/ui.py:616|draw_progress|t.p（表示部品）|f'並列：{len(layer)}段階'|classes='approval-graph-caption'|item['stages'] and any(('id' in stage for stage in item['stages'])) and len(layer) > 1 / (index, layer) in enumerate(layers(item['stages']))|
|components/ui.py:617|draw_progress|t.div（表示部品）|—|classes='approval-graph-lane'、role='group'、aria_label='並列段階' if len(layer) > 1 else '承認段階'|item['stages'] and any(('id' in stage for stage in item['stages'])) / (index, layer) in enumerate(layers(item['stages']))|
|components/ui.py:623|draw_progress|t.div（表示部品）|aliases[stage['id']] + '\u3000' + stage['label'] + '\n' + stage['status'] + ('（あなたが判断可能）' if stage['can_vote'] else '') + ('\n先行：' + '、'.join((aliases.get(p, p) for p in stage['after'])) if stage['aft…|classes='approval-graph-node'|item['stages'] and any(('id' in stage for stage in item['stages'])) / (index, layer) in enumerate(layers(item['stages'])) / stage in layer|
|components/ui.py:640|draw_progress|t.div（表示部品）|—|classes='table-scroll'|item['stages']|
|components/ui.py:640|draw_progress|t.table（表示部品）|—|**attrs|item['stages']|
|components/ui.py:641|draw_progress|t.thead（表示部品）|—|—|item['stages']|
|components/ui.py:642|draw_progress|t.tr（表示部品）|—|—|item['stages']|
|components/ui.py:644|draw_progress|t.th（表示部品）|label|scope='col'|item['stages'] / label in ('順番', '承認担当', '状況', '処理者')|
|components/ui.py:645|draw_progress|t.tbody（表示部品）|—|—|item['stages']|
|components/ui.py:647|draw_progress|t.tr（表示部品）|—|—|item['stages'] / (i, stage) in enumerate(item['stages'], 1)|
|components/ui.py:649|draw_progress|t.td（表示部品）|label|—|item['stages'] / (i, stage) in enumerate(item['stages'], 1) / label in (str(i), stage['label'], stage['status'], stage['actor'] or '—')|
|components/ui.py:653|auto_values|choices|'auto-values'|arguments='この階層の閲覧承認を省略する所属・役職', group_options()|—|
|components/ui.py:1052|section_pager|t.p（表示部品）|f'{count}件' + (f'\u3000{number} / {last} ページ' if last > 1 else '')|classes='count'、data_section_page=number|—|
|components/ui.py:1058|section_pager|t.nav（表示部品）|—|aria_label='ページ送り'、classes='row'|last > 1|
|components/ui.py:1062|section_pager|link|label|arguments=address(page, p=target)|last > 1 and 1 <= target <= last / (label, target) in [('前へ', number - 1), *((str(n), n) for n in positions), ('次へ', number + 1)]|
|components/ui.py:1070|citation|t.div（表示部品）|—|classes='panel'|—|
|components/ui.py:1071|citation|t.strong（表示部品）|hit['title']|—|—|
|components/ui.py:1072|citation|t.p（表示部品）|f"第{hit['number']}版 · §{hit['section']} {hit['heading']}"|classes='muted'|—|
|components/ui.py:1073|citation|t.p（表示部品）|hit['text']|classes='quote'|—|
|native_chart_ui.py:36|raw_chart|append(h4)|chart['title']|—|—|
|native_chart_ui.py:38|raw_chart|append(p)|chart['alt']|—|—|
|native_chart_ui.py:40|raw_chart|append(p)|observed['error']|role='alert'|observed['error']|
|native_chart_ui.py:67|raw_chart|append(p)|'X: ' + chart['x_label'] + ' / Y: ' + chart['y_label'] + ' ' + chart['unit']|—|—|
|native_chart_ui.py:69|raw_chart|append(p)|'凡例: ' + ' / '.join((f"{s['name']} ({s['color']}, {s['stroke']}, {s['marker']})" for s in observed['series']))|—|chart['legend']|
|native_chart_ui.py:76|raw_chart|append(p)|warning|role='status'|— / warning in observed['warnings']|
|native_chart_ui.py:77|raw_chart|append(details)|—|open=''|—|
|native_chart_ui.py:78|raw_chart|append(summary)|'数値表・欠測値'|—|—|
|native_chart_ui.py:79|raw_chart|append(table)|—|aria_label=chart['title'] + ' 数値表'|—|
|native_chart_ui.py:80|raw_chart|append(tr)|—|—|—|
|native_chart_ui.py:80|raw_chart|append(thead)|—|—|—|
|native_chart_ui.py:82|raw_chart|append(th)|title|—|— / title in ['項目', *[s['name'] for s in observed['series']]]|
|native_chart_ui.py:83|raw_chart|append(tbody)|—|—|—|
|native_chart_ui.py:85|raw_chart|append(tr)|—|—|— / item in observed['items']|
|native_chart_ui.py:86|raw_chart|append(th)|item['label']|—|— / item in observed['items']|
|native_chart_ui.py:88|raw_chart|append(td)|'欠測' if val is None else str(val)|—|— / item in observed['items'] / val in item['values']|
|native_chart_ui.py:93|draw_chart|t.figure（表示部品）|—|id=title_id(chart['id'], scope)、data_chart_id=chart['id']、classes='table-scroll'|—|
|native_chart_ui.py:94|draw_chart|t.figcaption（表示部品）|chart['title']|—|—|
|native_chart_ui.py:95|draw_chart|t.p（表示部品）|chart['alt']|—|—|
|native_chart_ui.py:97|draw_chart|t.p（表示部品）|observed['error']|role='alert'|observed['error']|
|native_chart_ui.py:100|draw_chart|t.svg（表示部品）|—|xmlns=SVG、viewBox=f"0 0 {shape['width']} {shape['height']}"、width=chart['width']、height=chart['height']、role='img'、aria_label=chart['alt']、style=f"max-width:100%;height:auto;aspect-ratio:{chart['width']}/{chart['height']}"|—|
|native_chart_ui.py:111|draw_chart|getattr(t, tag)（表示部品）|label|xmlns=SVG、**attrs|tag == 'text' / (tag, attrs, label) in shape['shapes']|
|native_chart_ui.py:114|draw_chart|getattr(t, tag)（表示部品）|—|xmlns=SVG、tabindex=0、role='img'、aria_label=label、data_chart_mark='true'、**attrs|label / (tag, attrs, label) in shape['shapes']|
|native_chart_ui.py:117|draw_chart|t.title（表示部品）|label|xmlns=SVG|label / (tag, attrs, label) in shape['shapes']|
|native_chart_ui.py:119|draw_chart|getattr(t, tag)（表示部品）|—|xmlns=SVG、**attrs|not (label) / (tag, attrs, label) in shape['shapes']|
|native_chart_ui.py:120|draw_chart|t.p（表示部品）|'X: ' + chart['x_label'] + ' / Y: ' + chart['y_label'] + ' ' + chart['unit']|—|—|
|native_chart_ui.py:122|draw_chart|t.p（表示部品）|'凡例: ' + ' / '.join((f"{s['name']} ({s['color']}, {s['stroke']}, {s['marker']})" for s in observed['series']))|—|chart['legend']|
|native_chart_ui.py:129|draw_chart|t.p（表示部品）|warning|role='status'|— / warning in observed['warnings']|
|native_chart_ui.py:130|draw_chart|t.details（表示部品）|—|open=True|—|
|native_chart_ui.py:131|draw_chart|t.summary（表示部品）|'数値表・欠測値'|—|—|
|native_chart_ui.py:132|draw_chart|t.table（表示部品）|—|aria_label=chart['title'] + ' 数値表'|—|
|native_chart_ui.py:133|draw_chart|t.thead（表示部品）|—|—|—|
|native_chart_ui.py:134|draw_chart|t.tr（表示部品）|—|—|—|
|native_chart_ui.py:135|draw_chart|t.th（表示部品）|'項目'|—|—|
|native_chart_ui.py:137|draw_chart|t.th（表示部品）|item['name']|—|— / item in observed['series']|
|native_chart_ui.py:138|draw_chart|t.tbody（表示部品）|—|—|—|
|native_chart_ui.py:140|draw_chart|t.tr（表示部品）|—|—|— / (i, item) in enumerate(observed['items'])|
|native_chart_ui.py:141|draw_chart|t.th（表示部品）|item['label']|scope='row'|— / (i, item) in enumerate(observed['items'])|
|native_chart_ui.py:154|draw_chart|t.td（表示部品）|'欠測' if value is None else str(value)|**quote|— / (i, item) in enumerate(observed['items']) / (j, value) in enumerate(item['values'])|
|native_chart_ui.py:219|options|append(option)|label|value=value|— / (value, label) in choices|
|native_chart_ui.py:533|controls.select|t.label（表示部品）|label|for_=key(item)|not (required)|
|native_chart_ui.py:534|controls.select|t.select|key(item)|id=key(item)|—|
|native_chart_ui.py:536|controls.select|t.option（表示部品）|name|value=value|— / (value, name) in values|
|native_chart_ui.py:543|controls.field|t.label（表示部品）|—|for_=key(item)|not (required) and conditional|
|native_chart_ui.py:544|controls.field|t.span（表示部品）|'* '|id=key(item + '-required')、classes='required'、title='必須'、aria_hidden='true'、hidden=True|not (required) and conditional|
|native_chart_ui.py:552|controls.field|t.span（表示部品）|label|—|not (required) and conditional|
|native_chart_ui.py:554|controls.field|t.label（表示部品）|label|for_=key(item)|not (required) and not (conditional)|
|native_chart_ui.py:555|controls.field|t.input|key(item)|id=key(item)|—|
|native_chart_ui.py:557|controls|t.details（表示部品）|—|id=key('controls')、on_toggle=self.safe(self.refresh)|—|
|native_chart_ui.py:558|controls|t.summary（表示部品）|'グラフの挿入・編集'|—|—|
|native_chart_ui.py:559|controls|t.p（表示部品）|'元の表は変更せず、グラフをMarkdownのカーソル位置に配置します。'|—|—|
|native_chart_ui.py:560|controls|select（補助選択）|'existing'|'既存グラフ'、on_change=self.load|—|
|native_chart_ui.py:561|controls|select（補助選択）|'table'|'元の表'、on_change=self.refresh_sheets、required=True|—|
|native_chart_ui.py:562|controls|select（補助選択）|'sheet'|'元シート'、on_change=self.refresh_sources、required=True|—|
|native_chart_ui.py:563|controls|select（補助選択）|'source'|'元データ'、on_change=self.source_visibility、required=True|—|
|native_chart_ui.py:564|controls|field|'range'|arguments='セル範囲（元データがセル範囲の場合は必須、A1:B5）'、value='A1:B5'|—|
|native_chart_ui.py:570|controls|select（補助選択）|'orientation'|'系列の向き'、(('columns', '列ごと'), ('rows', '行ごと'))|—|
|native_chart_ui.py:571|controls|select（補助選択）|'scope'|'対象行'、(('all', '全件'), ('visible', '表示行のみ'))|—|
|native_chart_ui.py:572|controls|t.button|'参照する項目を更新'|on_click=self.safe(self.fields)、type='button'|—|
|native_chart_ui.py:573|controls|select（補助選択）|'category'|'項目名・X軸'、required=True|—|
|native_chart_ui.py:574|controls|t.p（表示部品）|'系列は1〜6件の指定が必須です。'|—|—|
|native_chart_ui.py:576|controls|select（補助選択）|f'series-{i}'|f'系列{i + 1}'、on_change=self.series_visibility|— / i in range(6)|
|native_chart_ui.py:577|controls|field|f'name-{i}'|arguments=f'系列名{i + 1}（系列選択時必須、200文字まで）'、value=f'系列{i + 1}'|— / i in range(6)|
|native_chart_ui.py:584|controls|field|f'color-{i}'|arguments=f'系列色{i + 1}'、type='color'、value=chart_engine.PALETTE[i]|— / i in range(6)|
|native_chart_ui.py:585|controls|select（補助選択）|f'stroke-{i}'|f'線種{i + 1}'、(('solid', '実線'), ('dash', '破線'), ('dot', '点線'))|— / i in range(6)|
|native_chart_ui.py:586|controls|select（補助選択）|f'marker-{i}'|f'マーカー{i + 1}'、(('circle', '丸'), ('square', '四角'), ('none', 'なし'))|— / i in range(6)|
|native_chart_ui.py:587|controls|select（補助選択）|'kind'|'グラフ種別'、TYPE_NAMES.items()|—|
|native_chart_ui.py:588|controls|field|'title'|arguments='タイトル（200文字まで）'、required=True、value='集計'|—|
|native_chart_ui.py:589|controls|field|'alt'|arguments='代替説明（500文字まで）'、required=True、value='集計の数値・推移を表すグラフ'|—|
|native_chart_ui.py:590|controls|field|'x-label'|arguments='X軸名（任意、200文字まで）'、value=''|—|
|native_chart_ui.py:591|controls|field|'y-label'|arguments='Y軸名（任意、200文字まで）'、value=''|—|
|native_chart_ui.py:592|controls|field|'unit'|arguments='単位（任意、50文字まで）'、value=''|—|
|native_chart_ui.py:594|controls|field|item|arguments=item + '（任意）'、type='number'|— / item in ('x-min', 'x-max', 'y-min', 'y-max')|
|native_chart_ui.py:595|controls|field|'width'|arguments='幅（240〜1200px）'、required=True、type='number'、value=640|—|
|native_chart_ui.py:596|controls|field|'height'|arguments='高さ（180〜900px）'、required=True、type='number'、value=360|—|
|native_chart_ui.py:598|controls|field|item|arguments=label、checked=True、type='checkbox'|— / (item, label) in (('legend', '凡例'), ('labels', '値ラベル'))|
|native_chart_ui.py:599|controls|t.button|'グラフをプレビュー'|on_click=self.safe(self.preview)、type='button'|—|
|native_chart_ui.py:600|controls|t.button|'グラフを本文へ反映'|on_click=self.safe(self.apply)、type='button'|—|
|native_chart_ui.py:601|controls|t.button|'グラフをカーソル位置へ移動'|on_click=self.safe(self.change('move'))、type='button'|—|
|native_chart_ui.py:602|controls|t.button|'グラフを複製'|on_click=self.safe(self.change('duplicate'))、type='button'|—|
|native_chart_ui.py:603|controls|t.button|'グラフを削除'|on_click=lambda _: self.node('delete-dialog').showModal()、type='button'|—|
|native_chart_ui.py:604|controls|t.p（表示部品）|—|id=key('status')、role='status'|—|
|native_chart_ui.py:605|controls|t.div（表示部品）|—|id=key('preview')|—|
|native_chart_ui.py:606|controls|t.dialog（表示部品）|—|id=key('delete-dialog')、aria_label='グラフの削除確認'|—|
|native_chart_ui.py:607|controls|t.p（表示部品）|'グラフだけを削除し、元の表を保持します。'|—|—|
|native_chart_ui.py:608|controls|t.button|'グラフ削除を確定'|on_click=self.safe(self.change('delete'))、type='button'|—|
|native_chart_ui.py:609|controls|t.button|'グラフ削除を取消'|on_click=lambda _: self.node('delete-dialog').close()、type='button'|—|
|native_data_ui.py:12|append|document.createElement|tag|結果=node、textContent=text|—|
|native_data_ui.py:106|options|append(option)|label|value=key|— / (key, label) in values|
|native_data_ui.py:174|filter_choices|append(label)|—|—|— / (i, value) in enumerate(values)|
|native_data_ui.py:175|filter_choices|append(input)|—|data_filter_choice='true'、type='checkbox'、value=i|— / (i, value) in enumerate(values)|
|native_data_ui.py:177|filter_choices|append(span)|value['kind'] + ': ' + (raw_text({'input': value}) if value['kind'] != 'blank' else '空欄')|—|— / (i, value) in enumerate(values)|
|native_data_ui.py:305|controls|t.details（表示部品）|—|on_toggle=self.safe(self.refresh)|—|
|native_data_ui.py:306|controls|t.summary（表示部品）|'明細テーブル・並べ替え・絞り込み'|—|—|
|native_data_ui.py:307|controls|t.p（表示部品）|'読者の一時操作（公開版は変更しません）。' if self.temporary else '見出しを含む範囲を名前付き明細にします。並べ替えは行全体を移動します。'|—|—|
|native_data_ui.py:313|controls|t.label（表示部品）|—|for_=key('name')|not self.temporary|
|native_data_ui.py:314|controls|t.span（表示部品）|'* '|classes='required'、title='必須'、aria_hidden='true'|not self.temporary|
|native_data_ui.py:315|controls|t.span（表示部品）|'明細テーブル名'|—|not self.temporary|
|native_data_ui.py:316|controls|t.input|key('name')|id=key('name')、on_input=self.name_changed、type='text'|not self.temporary|
|native_data_ui.py:324|controls|t.p（表示部品）|f'新規テーブル名は必須、最大{data_engine.NAME_MAX_CHARACTERS}文字です。'|id=key('name-hint')|not self.temporary|
|native_data_ui.py:328|controls|t.button|'選択範囲をテーブル化'|on_click=self.safe(self.create)、type='button'|not self.temporary|
|native_data_ui.py:329|controls|t.label（表示部品）|'操作する明細テーブル'|for_=key('select')|—|
|native_data_ui.py:330|controls|t.select|key('select')|id=key('select')、on_change=self.safe(self.changed_table)|—|
|native_data_ui.py:332|controls|t.button|'明細行を追記'|on_click=self.safe(self.append_row)、type='button'|not self.temporary|
|native_data_ui.py:333|controls|t.p（表示部品）|—|id=key('status')、role='status'|—|
|native_data_ui.py:334|controls|t.p（表示部品）|—|id=key('counts')、role='status'|—|
|native_data_ui.py:335|controls|t.p（表示部品）|—|id=key('sort-required')|—|
|native_data_ui.py:336|controls|t.span（表示部品）|'* '|classes='required'、title='必須'、aria_hidden='true'|—|
|native_data_ui.py:337|controls|t.span（表示部品）|'並べ替え時は重複しないキーを1〜3件指定してください。'|—|—|
|native_data_ui.py:339|controls|t.label（表示部品）|f'第{i}並べ替えキー'|for_=key(f'sort-col-{i}')|— / i in range(1, 4)|
|native_data_ui.py:340|controls|t.select|key(f'sort-col-{i}')|id=key(f'sort-col-{i}')|— / i in range(1, 4)|
|native_data_ui.py:341|controls|t.label（表示部品）|f'第{i}並べ替えの型'|for_=key(f'sort-kind-{i}')|— / i in range(1, 4)|
|native_data_ui.py:342|controls|t.select|key(f'sort-kind-{i}')|id=key(f'sort-kind-{i}')|— / i in range(1, 4)|
|native_data_ui.py:351|controls|t.option（表示部品）|label|value=kind|— / i in range(1, 4) / (kind, label) in (('text', '文字列'), ('number', '数値'), ('date', '日付'), ('datetime', '日時'), ('time', '時刻'), ('boolean', '真偽値'))|
|native_data_ui.py:352|controls|t.label（表示部品）|f'第{i}並べ替え方向'|for_=key(f'sort-dir-{i}')|— / i in range(1, 4)|
|native_data_ui.py:353|controls|t.select|key(f'sort-dir-{i}')|id=key(f'sort-dir-{i}')|— / i in range(1, 4)|
|native_data_ui.py:354|controls|t.option（表示部品）|'昇順'|value='asc'|— / i in range(1, 4)|
|native_data_ui.py:355|controls|t.option（表示部品）|'降順'|value='desc'|— / i in range(1, 4)|
|native_data_ui.py:356|controls|t.button|'並べ替えを適用'|on_click=self.safe(self.sort)、type='button'|—|
|native_data_ui.py:357|controls|t.label（表示部品）|'絞り込む列'|for_=key('filter-column')|—|
|native_data_ui.py:358|controls|t.select|key('filter-column')|id=key('filter-column')、on_change=self.safe(self.load_filter)|—|
|native_data_ui.py:359|controls|t.label（表示部品）|'絞り込み方式'|for_=key('filter-mode')|—|
|native_data_ui.py:360|controls|t.select|key('filter-mode')|id=key('filter-mode')、on_change=self.safe(self.filter_visibility)|—|
|native_data_ui.py:369|controls|t.option（表示部品）|label|value=mode|— / (mode, label) in (('values', '値をチェック'), ('contains', '部分一致'), ('number', '数値範囲'), ('date', '日付範囲'), ('blank', '空欄のみ'), ('nonblank', '空欄以外'))|
|native_data_ui.py:370|controls|t.div（表示部品）|—|id=key('filter-values')|—|
|native_data_ui.py:371|controls|t.label（表示部品）|—|for_=key('filter-text')|—|
|native_data_ui.py:372|controls|t.span（表示部品）|'* '|id=key('filter-text-required')、classes='required'、title='必須'、aria_hidden='true'、hidden=True|—|
|native_data_ui.py:380|controls|t.span（表示部品）|'部分一致文字列'|—|—|
|native_data_ui.py:381|controls|t.input|key('filter-text')|id=key('filter-text')、type='text'|—|
|native_data_ui.py:382|controls|t.p（表示部品）|—|id=key('filter-bounds-required')、hidden=True|—|
|native_data_ui.py:383|controls|t.span（表示部品）|'* '|classes='required'、title='必須'、aria_hidden='true'|—|
|native_data_ui.py:384|controls|t.span（表示部品）|'下限または上限のどちらかが必須です。'|—|—|
|native_data_ui.py:385|controls|t.label（表示部品）|'数値/日付の下限（空欄は制限なし）'|for_=key('filter-low')|—|
|native_data_ui.py:386|controls|t.input|key('filter-low')|id=key('filter-low')、type='text'|—|
|native_data_ui.py:391|controls|t.label（表示部品）|'数値/日付の上限（空欄は制限なし）'|for_=key('filter-high')|—|
|native_data_ui.py:392|controls|t.input|key('filter-high')|id=key('filter-high')、type='text'|—|
|native_data_ui.py:397|controls|t.button|'絞り込みを適用'|on_click=self.safe(self.filter)、type='button'|—|
|native_data_ui.py:398|controls|t.button|'この列の絞り込みを解除'|on_click=self.safe(lambda _: self.clear(False))、type='button'|—|
|native_data_ui.py:399|controls|t.button|'すべての絞り込みを解除'|on_click=self.safe(lambda _: self.clear(True))、type='button'|—|
|native_data_ui.py:400|controls|t.p（表示部品）|—|id=key('active')|—|
|native_data_ui.py:401|controls|t.p（表示部品）|'SUMは全件、SUBTOTAL(9)は絞り込み表示行、109は手動非表示も除外します。ピボットは表示行のみ/全件を選択できます。グラフへの条件適用は未対応です。'|—|—|
|native_export_ui.py:37|option|append(option)|text|value=value|—|
|native_export_ui.py:58|print_preview|append(section)|—|classes='native-export-page'|— / (n, rows) in enumerate(pages['pages'], 1)|
|native_export_ui.py:60|print_preview|append(div)|—|classes='native-export-paper'|— / (n, rows) in enumerate(pages['pages'], 1)|
|native_export_ui.py:63|print_preview|append(h3)|f"{projected['table']} / {projected['sheet']}\u3000{projected['range']}\u3000公開版 {revision}"|—|— / (n, rows) in enumerate(pages['pages'], 1)|
|native_export_ui.py:66|print_preview|append(p)|f"{pages['paper']} {pages['orientation']}\u3000余白 {pages['margin']} mm・" + ('9999 / 9999' if measuring else f"{n} / {len(pages['pages'])}")|—|— / (n, rows) in enumerate(pages['pages'], 1)|
|native_export_ui.py:72|print_preview|append(table)|—|aria_label='選択範囲の印刷 ' + str(n)|— / (n, rows) in enumerate(pages['pages'], 1)|
|native_export_ui.py:74|print_preview|append(colgroup)|—|—|— / (n, rows) in enumerate(pages['pages'], 1)|
|native_export_ui.py:77|print_preview|append(col)|—|—|— / (n, rows) in enumerate(pages['pages'], 1) / size in projected['column_sizes']|
|native_export_ui.py:79|print_preview|append(thead)|—|—|pages['repeat'] / (n, rows) in enumerate(pages['pages'], 1)|
|native_export_ui.py:80|print_preview|append(tbody)|—|—|— / (n, rows) in enumerate(pages['pages'], 1)|
|native_export_ui.py:91|print_preview|append(tr)|—|data_export_row_index=r|— / (n, rows) in enumerate(pages['pages'], 1) / r in rows|
|native_export_ui.py:120|print_preview|append(div)|—|classes='native-export-chart-block'、data_export_chart_index=index|— / (n, rows) in enumerate(pages['pages'], 1) / index in pages['chart_pages'][n - 1]|
|native_export_ui.py:122|print_preview|append(h4)|chart['title']|—|— / (n, rows) in enumerate(pages['pages'], 1) / index in pages['chart_pages'][n - 1]|
|native_export_ui.py:124|print_preview|append(img)|—|alt=chart['alt']、src='data:image/svg+xml;base64,' + raw|— / (n, rows) in enumerate(pages['pages'], 1) / index in pages['chart_pages'][n - 1]|
|native_export_ui.py:134|print_plan|append(div)|—|aria_hidden='true'、id='native-export-layout-probe'|—|
|native_export_ui.py:409|perform|append(p)|str(exc)|—|kind == 'preview'|
|native_export_ui.py:445|perform|append(div)|—|id='native-export-print-sheet'|not (kind == 'csv') and not (kind == 'xlsx') and not (kind == 'charts') and kind == 'print'|
|native_export_ui.py:456|perform|append(style)|f"@page {{size: {pages['paper']} {pages['orientation']}; margin: {pages['margin']}mm;}}"|id='native-export-page-style'|not (kind == 'csv') and not (kind == 'xlsx') and not (kind == 'charts') and kind == 'print'|
|native_export_ui.py:488|controls|t.details（表示部品）|—|id='native-export-tools'、classes='panel'、on_toggle=self.toggle、data_export_owner=self.owner、aria_busy='false'|—|
|native_export_ui.py:495|controls|t.summary（表示部品）|'表の出力・印刷'|on_click=self.invalidate|—|
|native_export_ui.py:496|controls|t.p（表示部品）|f'{self.title} / 表示中の公開版 {self.revision}。保存データは変更しません。'|—|—|
|native_export_ui.py:498|controls|t.select|'native-export-table'|id='native-export-table'、on_change=self.switch_table|—|
|native_export_ui.py:506|controls|t.option（表示部品）|table['name']|value=table['id']|any((not s.get('hidden') for s in table['sheets'])) / table in self.book['tables']|
|native_export_ui.py:508|controls|t.select|'native-export-sheet'|id='native-export-sheet'、on_change=self.switch_sheet|—|
|native_export_ui.py:515|controls|t.input|'native-export-range'|id='native-export-range'、on_input=self.invalidate、type='text'|—|
|native_export_ui.py:522|controls|t.label（表示部品）|'出力列 (A,C など。空欄は全可視列)'|for_='native-export-columns'|—|
|native_export_ui.py:523|controls|t.input|'native-export-columns'|id='native-export-columns'、on_input=self.invalidate、type='text'|—|
|native_export_ui.py:524|controls|t.label（表示部品）|'Excel出力'|for_='native-export-formula'|—|
|native_export_ui.py:525|controls|t.select|'native-export-formula'|id='native-export-formula'、on_change=self.invalidate|—|
|native_export_ui.py:526|controls|t.option（表示部品）|'対応数式と書式を保持'|value='formula'|—|
|native_export_ui.py:527|controls|t.option（表示部品）|'値のみ・書式を保持'|value='value'|—|
|native_export_ui.py:529|controls|t.label（表示部品）|—|—|— / (key, text) in (('pivots', '集計は表示値として出力'), ('charts', '範囲内グラフは画像として出力'))|
|native_export_ui.py:530|controls|t.input|'native-export-' + key|id='native-export-' + key、on_change=self.invalidate、type='checkbox'|— / (key, text) in (('pivots', '集計は表示値として出力'), ('charts', '範囲内グラフは画像として出力'))|
|native_export_ui.py:531|controls|t.span（表示部品）|text|—|— / (key, text) in (('pivots', '集計は表示値として出力'), ('charts', '範囲内グラフは画像として出力'))|
|native_export_ui.py:532|controls|t.label（表示部品）|'CSV文字コード'|for_='native-export-encoding'|—|
|native_export_ui.py:533|controls|t.select|'native-export-encoding'|id='native-export-encoding'、on_change=self.invalidate|—|
|native_export_ui.py:534|controls|t.option（表示部品）|'UTF-8 BOM付き'|value='utf-8-sig'|—|
|native_export_ui.py:535|controls|t.option（表示部品）|'CP932'|value='cp932'|—|
|native_export_ui.py:536|controls|t.label（表示部品）|'CSV区切り'|for_='native-export-delimiter'|—|
|native_export_ui.py:537|controls|t.select|'native-export-delimiter'|id='native-export-delimiter'、on_change=self.invalidate|—|
|native_export_ui.py:539|controls|t.option（表示部品）|text|value=key|— / (key, text) in (('comma', 'カンマ'), ('tab', 'タブ'), ('semicolon', 'セミコロン'))|
|native_export_ui.py:540|controls|t.label（表示部品）|'用紙'|for_='native-export-paper'|—|
|native_export_ui.py:541|controls|t.select|'native-export-paper'|id='native-export-paper'、on_change=self.invalidate|—|
|native_export_ui.py:543|controls|t.option（表示部品）|value|value=value|— / value in ('A4', 'A3', 'Letter')|
|native_export_ui.py:544|controls|t.label（表示部品）|'向き'|for_='native-export-orientation'|—|
|native_export_ui.py:545|controls|t.select|'native-export-orientation'|id='native-export-orientation'、on_change=self.invalidate|—|
|native_export_ui.py:546|controls|t.option（表示部品）|'縦'|value='portrait'|—|
|native_export_ui.py:547|controls|t.option（表示部品）|'横'|value='landscape'|—|
|native_export_ui.py:549|controls|t.input|'native-export-margin'|id='native-export-margin'、on_input=self.invalidate、type='number'、value=10|—|
|native_export_ui.py:560|controls|t.label（表示部品）|—|—|— / (key, text) in (('fit', '用紙の横幅に合わせる'), ('repeat', '各ページに1行目の見出しを繰り返す'))|
|native_export_ui.py:561|controls|t.input|'native-export-' + key|checked=True、id='native-export-' + key、on_change=self.invalidate、type='checkbox'|— / (key, text) in (('fit', '用紙の横幅に合わせる'), ('repeat', '各ページに1行目の見出しを繰り返す'))|
|native_export_ui.py:562|controls|t.span（表示部品）|text|—|— / (key, text) in (('fit', '用紙の横幅に合わせる'), ('repeat', '各ページに1行目の見出しを繰り返す'))|
|native_export_ui.py:563|controls|t.label（表示部品）|'改ページを始める出力順の行 (例 4,7)'|for_='native-export-breaks'|—|
|native_export_ui.py:564|controls|t.input|'native-export-breaks'|id='native-export-breaks'、on_input=self.invalidate、type='text'|—|
|native_export_ui.py:570|controls|t.button|'出力・印刷プレビューを作成'|on_click=self.run('preview')、type='button'|—|
|native_export_ui.py:571|controls|t.pre（表示部品）|—|id='native-export-issues'、tabindex='0'、aria_label='未対応機能と出力変換'|—|
|native_export_ui.py:572|controls|t.div（表示部品）|—|id='native-export-preview'、aria_label='印刷プレビュー'|—|
|native_export_ui.py:573|controls|t.p（表示部品）|'まだプレビューを作成していません。'|—|—|
|native_export_ui.py:574|controls|t.label（表示部品）|—|—|—|
|native_export_ui.py:575|controls|t.input|'native-export-ack'|id='native-export-ack'、on_change=self.consent_changed、type='checkbox'|—|
|native_export_ui.py:582|controls|t.span（表示部品）|'* '|classes='required'、title='出力時必須'、aria_hidden='true'|—|
|native_export_ui.py:583|controls|t.span（表示部品）|'出力変換・除外内容を確認しました（出力時必須）'|—|—|
|native_export_ui.py:590|controls|t.button|label|on_click=self.run(kind)、type='button'|— / (kind, label) in (('xlsx', 'Excelを取得'), ('csv', 'CSVを取得'), ('charts', 'グラフ画像を取得'), ('print', '印刷・PDFへ'))|
|native_export_ui.py:591|controls|t.p（表示部品）|—|id='native-export-status'、role='status'|—|
|native_format.py:96|append_marked_runs|append(strong)|text|—|kind == 'strong_mark' / (kind, text) in runs|
|native_format.py:96|append_marked_runs|append(mark)|—|data_native_emphasis='mark'|kind == 'strong_mark' / (kind, text) in runs|
|native_format.py:98|append_marked_runs|append(mark)|text|data_native_emphasis='mark'|not (kind == 'strong_mark') and kind == 'mark' / (kind, text) in runs|
|native_grid_ui.py:45|add|document.createElement|tag|結果=child、textContent=text|—|
|native_grid_ui.py:74|__init__|DataControls（表の操作群）|'grid-table'|lambda: self.grid、self.render、report=self.message、guard=self.guard_table_controls|—|
|native_grid_ui.py:236|render|add(table)|—|aria_colcount=len(sheet['columns']) + 1、aria_label='表計算セル'、aria_rowcount=len(sheet['rows']) + 1、data_grid_guides=str(bool(node('grid-show-guides').checked)).lower()、role='grid'|—|
|native_grid_ui.py:257|render|add(tr)|—|role='row'|—|
|native_grid_ui.py:257|render|add(thead)|—|—|—|
|native_grid_ui.py:258|render|add(th)|''|role='columnheader'|—|
|native_grid_ui.py:260|render|add(th)|column_label(c)|role='columnheader'、scope='col'|— / c in cols|
|native_grid_ui.py:262|render|add(button)|'↔'|None={'class': 'grid-resize'}、aria_label=f'{column_label(c)}列の幅を調整'、data_resize_axis='column'、data_resize_index=c、type='button'|— / c in cols|
|native_grid_ui.py:272|render|add(tbody)|—|—|—|
|native_grid_ui.py:279|render|add(tr)|—|aria_rowindex=r + 2、role='row'|— / r in rows|
|native_grid_ui.py:280|render|add(th)|str(r + 1)|role='rowheader'、scope='row'|— / r in rows|
|native_grid_ui.py:282|render|add(button)|'↕'|None={'class': 'grid-resize'}、aria_label=f'{r + 1}行の高さを調整'、data_resize_axis='row'、data_resize_index=r、type='button'|— / r in rows|
|native_grid_ui.py:316|render|add(td)|'' if runs else text|aria_colindex=ac + 2、aria_colspan=rect[3] - rect[2] + 1、aria_label=f"{label} {text or '空欄'}" + (' 集計結果' if derived else '')、aria_readonly=str(bool(derived) or (ar, ac) in locked).lower()、aria_rowspan=rect[1] - rect[0] + 1、aria_selected=str(selected).lower()、colspan=len(cc)、data_formula_reference=''、data_grid_column=ac、data_grid_columns=','.join(map(str, cc))、data_grid_row=ar、data_grid_rows=','.join(map(str, rr))、data_pivot_output=str(bool(derived)).lower()、data_rule_protected=str((ar, ac) in locked).lower()、role='gridcell'、rowspan=len(rr)、tabindex=0 if (ar, ac) == grid.active else -1|— / r in rows / c in cols|
|native_grid_ui.py:393|handles|add(button)|—|None={'class': 'grid-range-handle ' + end}、aria_label='範囲の始点ハンドル' if end == 'anchor' else '範囲の終点ハンドル'、data_range_handle=end、tabindex=-1、type='button'|cell / (end, (r, c)) in (('anchor', self.grid.anchor), ('focus', self.grid.active))|
|native_grid_ui.py:407|handles|add(button)|—|None={'class': 'grid-fill-handle'}、aria_label='フィルハンドル'、data_fill_handle='true'、tabindex=-1、type='button'|node('grid-batch-controls').open and cell|
|native_grid_ui.py:858|refresh_sheets|add(option)|label|value=i|— / (i, sheet) in enumerate(self.grid.table['sheets'])|
|native_grid_ui.py:860|refresh_sheets|add(button)|label|aria_pressed=str(i == self.grid.sheet_index).lower()、data_sheet_index=i、type='button'|not sheet.get('hidden') / (i, sheet) in enumerate(self.grid.table['sheets'])|
|native_grid_ui.py:886|refresh_sheets|add(option)|item['name']|value=item['id']|— / item in self.grid.table['sheets']|
|native_grid_ui.py:1154|filter_functions|add(option)|f'{spec[0]} / {name} — {spec[1]}'|value=name|query in ' '.join((name, *spec[:3])).casefold() / (name, spec) in engine.FUNCTIONS.items()|
|native_grid_ui.py:1209|refresh_cross_named|add(option)|'セルまたは範囲'|value=''|—|
|native_grid_ui.py:1211|refresh_cross_named|add(option)|named['name']|value=named['id']|— / named in sheet.get('data_tables', [])|
|native_grid_ui.py:1415|search_batch|add(option)|f'{cell_label(r, c)}: {text}'|value=i|— / (i, (r, c, text)) in enumerate(matches)|
|native_grid_ui.py:1640|controls|t.dialog（表示部品）|—|id='native-grid-dialog'、aria_label='表計算のセル編集'、on_cancel=lambda e: (e.preventDefault(), self.finish(False))|—|
|native_grid_ui.py:1645|controls|t.div（表示部品）|—|classes='row'|—|
|native_grid_ui.py:1646|controls|t.h3（表示部品）|'表計算のセル編集'|—|—|
|native_grid_ui.py:1647|controls|t.button|'拡大・標準を切り替える'|on_click=lambda _: node('native-grid-dialog').classList.toggle('native-grid-expanded')、type='button'|—|
|native_grid_ui.py:1652|controls|t.button|'本文へ反映して戻る'|on_click=self.safe(lambda _: self.finish(True))、type='button'|—|
|native_grid_ui.py:1653|controls|t.button|'表の編集を取消'|on_click=self.safe(lambda _: self.finish(False))、type='button'|—|
|native_grid_ui.py:1654|controls|t.label（表示部品）|'シート'|for_='grid-sheet'|—|
|native_grid_ui.py:1655|controls|t.select|'grid-sheet'|id='grid-sheet'、on_change=self.safe(self.select_sheet)|—|
|native_grid_ui.py:1656|controls|t.div（表示部品）|—|id='grid-sheet-tabs'、classes='row'、on_click=self.safe(self.select_sheet_tab)、aria_label='シートタブ'|—|
|native_grid_ui.py:1662|controls|t.details（表示部品）|—|—|—|
|native_grid_ui.py:1663|controls|t.summary（表示部品）|'シートの管理'|—|—|
|native_grid_ui.py:1664|controls|t.p（表示部品）|—|id='grid-sheet-status'、role='status'|—|
|native_grid_ui.py:1666|controls|t.input|'grid-sheet-name'|id='grid-sheet-name'、type='text'|—|
|native_grid_ui.py:1668|controls|t.input|'grid-sheet-rows'|id='grid-sheet-rows'、type='number'、value=10|—|
|native_grid_ui.py:1678|controls|t.input|'grid-sheet-columns'|id='grid-sheet-columns'、type='number'、value=5|—|
|native_grid_ui.py:1695|controls|t.button|label|on_click=self.safe(lambda _, key=action: self.sheet_action(key))、type='button'|— / (label, action) in (('シートを追加', 'add'), ('シート名を変更', 'rename'), ('シートを複製', 'duplicate'), ('シートを左へ', 'up'), ('シートを右へ', 'down'), ('本文の初期シートに指定', 'initial'))|
|native_grid_ui.py:1698|controls|t.button|'シートを非表示'|id='grid-sheet-hide'、on_click=self.safe(lambda _: self.sheet_action('hide'))、type='button'|—|
|native_grid_ui.py:1704|controls|t.button|'シートを削除'|on_click=self.safe(self.prepare_sheet_remove)、type='button'|—|
|native_grid_ui.py:1705|controls|t.div（表示部品）|—|id='grid-sheet-remove-confirm'、hidden=True、role='group'、aria_label='シート削除の確認'|—|
|native_grid_ui.py:1708|controls|t.p（表示部品）|—|id='grid-sheet-remove-impact'|—|
|native_grid_ui.py:1709|controls|t.button|'シート削除を取消'|id='grid-sheet-remove-cancel'、on_click=self.cancel_sheet_remove、type='button'|—|
|native_grid_ui.py:1715|controls|t.button|'シートの削除を確定'|on_click=self.safe(self.confirm_sheet_remove)、type='button'|—|
|native_grid_ui.py:1716|controls|t.p（表示部品）|—|id='grid-message'、role='status'、aria_live='polite'|—|
|native_grid_ui.py:1717|controls|t.details（表示部品）|—|—|—|
|native_grid_ui.py:1718|controls|t.summary（表示部品）|'数式バー'|—|—|
|native_grid_ui.py:1719|controls|t.p（表示部品）|—|id='grid-formula-target'|—|
|native_grid_ui.py:1721|controls|t.input|'grid-formula-text'|id='grid-formula-text'、on_input=self.safe(self.edit_formula)、type='text'|—|
|native_grid_ui.py:1728|controls|t.button|'選択範囲を数式へ挿入'|on_click=self.safe(self.insert_reference)、type='button'|—|
|native_grid_ui.py:1730|controls|t.select|'grid-cross-sheet'|id='grid-cross-sheet'、on_change=self.safe(self.refresh_cross_named)|—|
|native_grid_ui.py:1733|controls|t.label（表示部品）|'名前付き明細またはセル'|for_='grid-cross-named'|—|
|native_grid_ui.py:1734|controls|t.select|'grid-cross-named'|id='grid-cross-named'、on_change=self.safe(self.cross_address_required)|—|
|native_grid_ui.py:1735|controls|t.label（表示部品）|—|for_='grid-cross-address'|—|
|native_grid_ui.py:1736|controls|t.span（表示部品）|'* '|id='grid-cross-address-required'、classes='required'、title='必須'、aria_hidden='true'|—|
|native_grid_ui.py:1743|controls|t.span（表示部品）|'別シートのセルまたは範囲'|—|—|
|native_grid_ui.py:1744|controls|t.input|'grid-cross-address'|id='grid-cross-address'、type='text'|—|
|native_grid_ui.py:1747|controls|t.button|'別シートの参照を挿入'|on_click=self.safe(self.insert_cross_reference)、type='button'|—|
|native_grid_ui.py:1748|controls|t.button|'数式を確定'|on_click=self.safe(self.commit_formula)、type='button'|—|
|native_grid_ui.py:1749|controls|t.button|'数式欄を取消'|on_click=self.safe(self.cancel_formula)、type='button'|—|
|native_grid_ui.py:1750|controls|t.p（表示部品）|—|id='grid-formula-status'、role='status'|—|
|native_grid_ui.py:1751|controls|t.p（表示部品）|—|id='grid-formula-clock'、role='status'|—|
|native_grid_ui.py:1752|controls|t.label（表示部品）|'用途・関数名で候補検索'|for_='grid-function-query'|—|
|native_grid_ui.py:1753|controls|t.input|'grid-function-query'|id='grid-function-query'、on_input=self.safe(self.filter_functions)、type='text'|—|
|native_grid_ui.py:1755|controls|t.select|'grid-function-choice'|id='grid-function-choice'、on_change=self.safe(self.function_help)|—|
|native_grid_ui.py:1761|controls|t.p（表示部品）|—|id='grid-function-help'、role='status'|—|
|native_grid_ui.py:1762|controls|t.button|'関数の入力例を挿入'|on_click=self.safe(self.insert_function)、type='button'|—|
|native_grid_ui.py:1763|controls|t.details（表示部品）|—|on_toggle=self.safe(self.refresh_chart)|—|
|native_grid_ui.py:1764|controls|t.summary（表示部品）|'関連グラフの更新プレビュー'|—|—|
|native_grid_ui.py:1765|controls|t.div（表示部品）|—|id='grid-live-charts'、aria_label='未保存の同じ表のグラフ結果'|—|
|native_grid_ui.py:1766|controls|t.p（表示部品）|'矢印で移動、Shift＋矢印で範囲選択、Enter/F2で編集、Alt＋Enterで改行。'|—|—|
|native_grid_ui.py:1767|controls|t.div（表示部品）|—|classes='row'|—|
|native_grid_ui.py:1768|controls|t.button|'タッチ範囲の終点を選択'|on_click=lambda _: setattr(self, 'extend_touch', True)、type='button'|—|
|native_grid_ui.py:1772|controls|t.button|'範囲を' + label + 'へ'|on_click=lambda _, r=dr, c=dc: (self.grid.move(r, c, True), self.render())、type='button'|— / (label, dr, dc) in (('上', -1, 0), ('下', 1, 0), ('左', 0, -1), ('右', 0, 1))|
|native_grid_ui.py:1777|controls|t.button|'セルを編集'|on_click=self.safe(self.edit)、type='button'|—|
|native_grid_ui.py:1778|controls|t.button|'選択セルを消去'|on_click=self.safe(self.clear_cells)、type='button'|—|
|native_grid_ui.py:1783|controls|t.button|'行列・セルの操作を元に戻す'|on_click=self.safe(self.undo)、type='button'|—|
|native_grid_ui.py:1784|controls|t.button|'表計算の操作をやり直す'|on_click=self.safe(self.redo)、type='button'|—|
|native_grid_ui.py:1785|controls|t.details（表示部品）|—|—|—|
|native_grid_ui.py:1786|controls|t.summary（表示部品）|'罫線'|—|—|
|native_grid_ui.py:1787|controls|t.label（表示部品）|'描画方法'|for_='grid-pen-mode'|—|
|native_grid_ui.py:1788|controls|t.select|'grid-pen-mode'|id='grid-pen-mode'、on_change=self.safe(self.pen_mode)|—|
|native_grid_ui.py:1790|controls|t.option（表示部品）|label|value=value|— / (value, label) in (('select', '選択'), ('pen', '罫線ペン'), ('eraser', '消しゴム'))|
|native_grid_ui.py:1791|controls|t.p（表示部品）|'ペン・消しゴムはセルの辺に沿ってなぞります。指を離すと一操作として確定します。'|—|—|
|native_grid_ui.py:1792|controls|t.label（表示部品）|'罫線の位置'|for_='grid-border-placement'|—|
|native_grid_ui.py:1793|controls|t.select|'grid-border-placement'|id='grid-border-placement'、on_change=self.safe(self.border_requirement)|—|
|native_grid_ui.py:1807|controls|t.option（表示部品）|label|value=value|— / (value, label) in (('top', '上'), ('bottom', '下'), ('left', '左'), ('right', '右'), ('outer', '外枠'), ('vertical', '内側の縦だけ'), ('horizontal', '内側の横だけ'), ('grid', '格子'), ('diagonal_down', '右下への斜線'), ('diagonal_up', '右上への斜線')…|
|native_grid_ui.py:1808|controls|t.label（表示部品）|'線種'|for_='grid-border-line'|—|
|native_grid_ui.py:1809|controls|t.select|'grid-border-line'|id='grid-border-line'、on_change=self.safe(self.border_preview)|—|
|native_grid_ui.py:1816|controls|t.option（表示部品）|label|value=value|— / (value, label) in (('solid', '実線'), ('double', '二重線'), ('dotted', '点線'), ('dashed', '破線'))|
|native_grid_ui.py:1817|controls|t.label（表示部品）|—|for_='grid-border-width'|—|
|native_grid_ui.py:1818|controls|t.span（表示部品）|'* '|id='grid-border-width-required'、classes='required'、title='必須'、aria_hidden='true'|—|
|native_grid_ui.py:1821|controls|t.span（表示部品）|'線幅（描画・設定時必須、1〜6px）'|—|—|
|native_grid_ui.py:1822|controls|t.input|'grid-border-width'|id='grid-border-width'、on_input=self.safe(self.border_preview)、type='number'、value=1|—|
|native_grid_ui.py:1832|controls|t.div（表示部品）|—|classes='row'|—|
|native_grid_ui.py:1834|controls|t.button|label|on_click=self.safe(lambda _, n=width: (setattr(node('grid-border-width'), 'value', str(n)), self.border_preview(None)))、type='button'|— / (width, label) in ((1, '細'), (2, '中'), (4, '太'))|
|native_grid_ui.py:1844|controls|t.label（表示部品）|'罫線色（RGB）'|for_='grid-border-color'|—|
|native_grid_ui.py:1845|controls|t.input|'grid-border-color'|id='grid-border-color'、on_input=self.safe(self.border_preview)、type='color'、value='#223366'|—|
|native_grid_ui.py:1848|controls|t.div（表示部品）|—|classes='row'|—|
|native_grid_ui.py:1855|controls|t.button|label|on_click=self.safe(lambda _, v=color: (setattr(node('grid-border-color'), 'value', v), self.border_preview(None)))、type='button'|— / (color, label) in (('#223366', '紺'), ('#808080', '灰'), ('#d03030', '赤'), ('#111111', '黒'))|
|native_grid_ui.py:1865|controls|t.p（表示部品）|'罫線の見本'|id='grid-border-sample'|—|
|native_grid_ui.py:1866|controls|t.p（表示部品）|—|id='grid-border-hint'、role='status'|—|
|native_grid_ui.py:1867|controls|t.button|'選択範囲に罫線を適用'|on_click=self.safe(self.apply_border)、type='button'|—|
|native_grid_ui.py:1868|controls|t.label（表示部品）|—|—|—|
|native_grid_ui.py:1869|controls|t.input|'grid-show-guides'|checked=True、id='grid-show-guides'、on_change=self.safe(lambda _: self.render())、type='checkbox'|—|
|native_grid_ui.py:1875|controls|t.span（表示部品）|'補助グリッドを表示'|—|—|
|native_grid_ui.py:1876|controls|t.div（表示部品）|—|id='grid-scroll'、classes='native-grid-scroll'、on_keydown=self.safe(self.key)、on_copy=self.safe(lambda e: self.copy_batch(False, e))、on_cut=self.safe(lambda e: self.copy_batch(True, e))、on_paste=self.safe(lambda e: self.paste_batch(event=e))、on_dblclick=self.safe(self.edit)、on_pointerdown=self.safe(self.pointer_down)、on_pointermove=self.safe(self.pointer_move)、on_pointerup=self.safe(self.pointer_up)、on_pointercancel=self.pointer_cancel|—|
|native_grid_ui.py:1889|controls|t.div（表示部品）|—|id='grid-cell-editor'、hidden=True、classes='panel'|—|
|native_grid_ui.py:1890|controls|t.label（表示部品）|'セル入力'|for_='grid-value'|—|
|native_grid_ui.py:1891|controls|t.textarea|'grid-value'|id='grid-value'、on_compositionend=lambda _: setattr(self, 'composing', False)、on_compositionstart=lambda _: setattr(self, 'composing', True)、on_keydown=self.safe(self.editor_key)|—|
|native_grid_ui.py:1898|controls|t.label（表示部品）|'入力の型'|for_='grid-value-kind'|—|
|native_grid_ui.py:1899|controls|t.select|'grid-value-kind'|id='grid-value-kind'|—|
|native_grid_ui.py:1900|controls|t.option（表示部品）|'文字列'|value='text'|—|
|native_grid_ui.py:1901|controls|t.option（表示部品）|'数値'|value='number'|—|
|native_grid_ui.py:1902|controls|t.option（表示部品）|'数式（=から）'|value='formula'|—|
|native_grid_ui.py:1910|controls|t.option（表示部品）|label|value=kind|— / (label, kind) in (('日付', 'date'), ('時刻', 'time'), ('日時', 'datetime'), ('真偽値', 'boolean'), ('エラー値', 'error'))|
|native_grid_ui.py:1911|controls|t.button|'セル入力を確定'|on_click=self.safe(lambda _: self.finish_cell())、type='button'|—|
|native_grid_ui.py:1912|controls|t.button|'計算を中断（入力を保持）'|id='grid-calculation-cancel'、on_click=self.stop_calculation、type='button'|—|
|native_grid_ui.py:1919|controls|t.button|'セル入力を取消'|on_click=self.cancel_cell、type='button'|—|
|native_grid_ui.py:1920|controls|t.details（表示部品）|—|id='grid-batch-controls'、on_toggle=self.safe(self.batch_toggle)|—|
|native_grid_ui.py:1921|controls|t.summary（表示部品）|'コピー・連続入力・検索置換'|—|—|
|native_grid_ui.py:1922|controls|t.button|'範囲をコピー'|on_click=self.safe(lambda _: self.copy_batch())、type='button'|—|
|native_grid_ui.py:1923|controls|t.button|'範囲を切り取り'|on_click=self.safe(lambda _: self.copy_batch(True))、type='button'|—|
|native_grid_ui.py:1924|controls|t.label（表示部品）|'貼り付ける形式'|for_='grid-paste-mode'|—|
|native_grid_ui.py:1925|controls|t.select|'grid-paste-mode'|id='grid-paste-mode'|—|
|native_grid_ui.py:1933|controls|t.option（表示部品）|label|value=key|— / (key, label) in (('all', 'すべて'), ('values', '値のみ'), ('formats', '書式のみ'), ('transpose', '行列入れ替え'), ('formulas', '式のみ'))|
|native_grid_ui.py:1934|controls|t.button|'コピーした範囲を貼り付け'|on_click=self.safe(lambda _: self.paste_batch())、type='button'|—|
|native_grid_ui.py:1937|controls|t.label（表示部品）|'外部のタブ区切り文字列（文字列のみ、式は実行しない）'|for_='grid-paste-text'|—|
|native_grid_ui.py:1938|controls|t.textarea|'grid-paste-text'|id='grid-paste-text'|—|
|native_grid_ui.py:1939|controls|t.button|'TSVを値として貼り付け'|on_click=self.safe(lambda _: self.paste_batch(True))、type='button'|—|
|native_grid_ui.py:1942|controls|t.label（表示部品）|'消去対象'|for_='grid-clear-mode'|—|
|native_grid_ui.py:1943|controls|t.select|'grid-clear-mode'|id='grid-clear-mode'|—|
|native_grid_ui.py:1945|controls|t.option（表示部品）|label|value=key|— / (key, label) in (('values', '内容のみ'), ('formats', '書式のみ'), ('all', '内容と書式'))|
|native_grid_ui.py:1946|controls|t.button|'選択範囲を消去'|on_click=self.safe(self.clear_batch)、type='button'|—|
|native_grid_ui.py:1947|controls|t.label（表示部品）|'連続入力の方向'|for_='grid-fill-direction'|—|
|native_grid_ui.py:1948|controls|t.select|'grid-fill-direction'|id='grid-fill-direction'|—|
|native_grid_ui.py:1949|controls|t.option（表示部品）|'下'|value='down'|—|
|native_grid_ui.py:1950|controls|t.option（表示部品）|'右'|value='right'|—|
|native_grid_ui.py:1952|controls|t.input|'grid-fill-count'|id='grid-fill-count'、type='number'、value=1|—|
|native_grid_ui.py:1961|controls|t.label（表示部品）|—|—|—|
|native_grid_ui.py:1962|controls|t.input|'grid-fill-series'|id='grid-fill-series'、type='checkbox'|—|
|native_grid_ui.py:1963|controls|t.span（表示部品）|'数値・日付の連続値（オフは複製）'|—|—|
|native_grid_ui.py:1964|controls|t.button|'選択範囲から連続入力'|on_click=self.safe(self.fill_batch)、type='button'|—|
|native_grid_ui.py:1965|controls|t.p（表示部品）|'フィルハンドルで下・右へドラッグ。Ctrl+D/Rで選択範囲内を複製できます。'|—|—|
|native_grid_ui.py:1967|controls|t.input|'grid-search-query'|id='grid-search-query'、type='text'|—|
|native_grid_ui.py:1968|controls|t.label（表示部品）|'検索対象'|for_='grid-search-mode'|—|
|native_grid_ui.py:1969|controls|t.select|'grid-search-mode'|id='grid-search-mode'|—|
|native_grid_ui.py:1970|controls|t.option（表示部品）|'表示値'|value='values'|—|
|native_grid_ui.py:1971|controls|t.option（表示部品）|'数式'|value='formulas'|—|
|native_grid_ui.py:1972|controls|t.label（表示部品）|—|—|—|
|native_grid_ui.py:1973|controls|t.input|'grid-search-whole'|checked=True、id='grid-search-whole'、type='checkbox'|—|
|native_grid_ui.py:1974|controls|t.span（表示部品）|'シート全体（オフは選択範囲）'|—|—|
|native_grid_ui.py:1975|controls|t.button|'セルを検索'|on_click=self.safe(self.search_batch)、type='button'|—|
|native_grid_ui.py:1976|controls|t.label（表示部品）|'検索結果'|for_='grid-search-results'|—|
|native_grid_ui.py:1977|controls|t.select|'grid-search-results'|id='grid-search-results'|—|
|native_grid_ui.py:1978|controls|t.button|'選択した結果へ移動'|on_click=self.safe(self.move_to_match)、type='button'|—|
|native_grid_ui.py:1979|controls|t.label（表示部品）|'置換後の文字列'|for_='grid-replace-text'|—|
|native_grid_ui.py:1980|controls|t.input|'grid-replace-text'|id='grid-replace-text'、type='text'|—|
|native_grid_ui.py:1981|controls|t.button|'選択した一件を置換'|on_click=self.safe(lambda _: self.begin_replace(False))、type='button'|—|
|native_grid_ui.py:1984|controls|t.button|'検索結果を一括置換'|on_click=self.safe(lambda _: self.begin_replace(True))、type='button'|—|
|native_grid_ui.py:1987|controls|t.div（表示部品）|—|id='grid-replace-confirm'、hidden=True、classes='panel'、role='alert'|—|
|native_grid_ui.py:1988|controls|t.p（表示部品）|'置換対象を確認してください。'|—|—|
|native_grid_ui.py:1989|controls|t.pre（表示部品）|—|id='grid-replace-list'|—|
|native_grid_ui.py:1990|controls|t.button|'置換を取消'|id='grid-replace-cancel'、on_click=self.cancel_replace、type='button'|—|
|native_grid_ui.py:1991|controls|t.button|'対象を置換する'|on_click=self.safe(self.confirm_replace)、type='button'|—|
|native_grid_ui.py:1992|controls|t.details（表示部品）|—|on_toggle=self.update_mixed|—|
|native_grid_ui.py:1993|controls|t.summary（表示部品）|'文字・表示書式'|—|—|
|native_grid_ui.py:1994|controls|t.p（表示部品）|—|id='grid-format-mixed'、role='status'|—|
|native_grid_ui.py:2011|controls|t.label（表示部品）|label|for_='grid-format-' + key|— / (key, label) in (('font', 'フォント'), ('font_size', '文字サイズ'), ('bold', '太字'), ('italic', '斜体'), ('underline', '下線'), ('strikethrough', '取り消し線'), ('alignment', '横揃え'), ('vertical', '縦揃え'), ('indent', 'インデント'), ('wrap', '…|
|native_grid_ui.py:2012|controls|t.select|'grid-format-' + key|id='grid-format-' + key、on_change=self.safe(self.preview_format)|— / (key, label) in (('font', 'フォント'), ('font_size', '文字サイズ'), ('bold', '太字'), ('italic', '斜体'), ('underline', '下線'), ('strikethrough', '取り消し線'), ('alignment', '横揃え'), ('vertical', '縦揃え'), ('indent', 'インデント'), ('wrap', '…|
|native_grid_ui.py:2013|controls|t.option（表示部品）|'変更しない'|value=''|— / (key, label) in (('font', 'フォント'), ('font_size', '文字サイズ'), ('bold', '太字'), ('italic', '斜体'), ('underline', '下線'), ('strikethrough', '取り消し線'), ('alignment', '横揃え'), ('vertical', '縦揃え'), ('indent', 'インデント'), ('wrap', '…|
|native_grid_ui.py:2014|controls|t.option（表示部品）|'既定に戻す'|value='reset'|— / (key, label) in (('font', 'フォント'), ('font_size', '文字サイズ'), ('bold', '太字'), ('italic', '斜体'), ('underline', '下線'), ('strikethrough', '取り消し線'), ('alignment', '横揃え'), ('vertical', '縦揃え'), ('indent', 'インデント'), ('wrap', '…|
|native_grid_ui.py:2016|controls|t.option（表示部品）|option|value=str(value)|— / (key, label) in (('font', 'フォント'), ('font_size', '文字サイズ'), ('bold', '太字'), ('italic', '斜体'), ('underline', '下線'), ('strikethrough', '取り消し線'), ('alignment', '横揃え'), ('vertical', '縦揃え'), ('indent', 'インデント'), ('wrap', '… / (value, option) in self.format_options(key)|
|native_grid_ui.py:2018|controls|t.label（表示部品）|label + '（#RRGGBB、空欄は変更しない）'|for_='grid-format-' + key|— / (key, label) in (('foreground', '文字色'), ('background', '背景色'))|
|native_grid_ui.py:2019|controls|t.input|'grid-format-' + key|id='grid-format-' + key、type='text'|— / (key, label) in (('foreground', '文字色'), ('background', '背景色'))|
|native_grid_ui.py:2025|controls|t.p（表示部品）|—|id='grid-format-example'、role='status'|—|
|native_grid_ui.py:2026|controls|t.button|'選択範囲に文字・表示書式を適用'|on_click=self.safe(self.apply_format)、type='button'|—|
|native_grid_ui.py:2027|controls|t.button|'文字・表示書式を解除'|on_click=self.safe(lambda _: (self.grid.clear_format(), self.render()))、type='button'|—|
|native_grid_ui.py:2032|controls|t.button|'文字・表示書式をコピー'|on_click=self.safe(self.copy_format)、type='button'|—|
|native_grid_ui.py:2033|controls|t.button|'文字・表示書式を貼り付け'|on_click=self.safe(self.paste_format)、type='button'|—|
|native_grid_ui.py:2039|controls|t.button|label|on_click=self.safe(lambda _, n=name: (self.grid.format_preset(n), self.render()))、type='button'|— / (name, label) in (('heading', '見出し書式'), ('stripe', '交互色'), ('total', '最終行を合計書式'))|
|native_grid_ui.py:2048|controls|t.button|'選択範囲をグラフ元に指定'|on_click=self.safe(self.use_chart_range)、type='button'|self.chart_source|
|native_grid_ui.py:2049|controls|t.details（表示部品）|—|—|—|
|native_grid_ui.py:2050|controls|t.summary（表示部品）|'セルの結合・解除'|—|—|
|native_grid_ui.py:2051|controls|t.label（表示部品）|'結合範囲'|for_='grid-merge-mode'|—|
|native_grid_ui.py:2052|controls|t.select|'grid-merge-mode'|id='grid-merge-mode'、on_change=self.invalidate_merge_options|—|
|native_grid_ui.py:2053|controls|t.option（表示部品）|'長方形'|value='rectangle'|—|
|native_grid_ui.py:2054|controls|t.option（表示部品）|'行ごと'|value='rows'|—|
|native_grid_ui.py:2055|controls|t.option（表示部品）|'列ごと'|value='columns'|—|
|native_grid_ui.py:2056|controls|t.label（表示部品）|—|—|—|
|native_grid_ui.py:2057|controls|t.input|'grid-merge-center'|id='grid-merge-center'、on_change=self.invalidate_merge_options、type='checkbox'|—|
|native_grid_ui.py:2058|controls|t.span（表示部品）|'結合して中央揃え'|—|—|
|native_grid_ui.py:2059|controls|t.button|'結合する'|on_click=self.safe(self.begin_merge)、type='button'|—|
|native_grid_ui.py:2060|controls|t.button|'結合を解除'|on_click=self.safe(lambda _: (self.grid.unmerge(), self.render()))、type='button'|—|
|native_grid_ui.py:2063|controls|t.div（表示部品）|—|id='grid-merge-confirm'、hidden=True、classes='panel'、role='alert'|—|
|native_grid_ui.py:2064|controls|t.p（表示部品）|'左上以外の入力が空欄になります。対象番地と内容を確認してください。'|—|—|
|native_grid_ui.py:2065|controls|t.pre（表示部品）|—|id='grid-merge-lost'|—|
|native_grid_ui.py:2066|controls|t.button|'結合を取消'|id='grid-merge-cancel'、on_click=self.cancel_merge、type='button'|—|
|native_grid_ui.py:2067|controls|t.button|'左上だけ残して結合'|on_click=self.safe(self.confirm_merge)、type='button'|—|
|native_grid_ui.py:2069|controls|t.details（表示部品）|—|—|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2070|controls|t.summary（表示部品）|label + 'の操作'|—|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2071|controls|t.div（表示部品）|—|classes='row'|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2078|controls|t.button|label + 'を' + name|on_click=self.operation(axis, action)、type='button'|— / (axis, label) in (('row', '行'), ('column', '列')) / (action, name) in (('insert', '挿入'), ('delete', '削除'), ('up', '前へ移動'), ('down', '後へ移動'))|
|native_grid_ui.py:2080|controls|t.input|'grid-size-' + axis|id='grid-size-' + axis、type='number'、value=SIZES[axis]|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2089|controls|t.button|label + 'の寸法を設定'|on_click=self.axis_action(axis, 'resize')、type='button'|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2090|controls|t.button|label + 'を自動調整'|on_click=self.axis_action(axis, 'auto_size')、type='button'|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2092|controls|t.input|'grid-frozen-' + axis|id='grid-frozen-' + axis、type='number'、value=0|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2100|controls|t.button|label + 'の固定を設定'|on_click=self.axis_action(axis, 'freeze')、type='button'|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2101|controls|t.button|label + 'を非表示'|on_click=self.axis_action(axis, 'hide')、type='button'|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_grid_ui.py:2102|controls|t.button|label + 'を再表示'|on_click=self.axis_action(axis, 'unhide')、type='button'|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_import_ui.py:143|option|document.createElement|'option'|結果=item、value=value、textContent=caption|—|
|native_import_ui.py:169|columns|document.createElement|'div'|結果=holder|— / (i, name) in enumerate(rows[0])|
|native_import_ui.py:170|columns|document.createElement|'label'|結果=label、textContent=f'{i + 1}列目: {name}' if self.node('header').checked else f'{i + 1}列目'、htmlFor=key|— / (i, name) in enumerate(rows[0])|
|native_import_ui.py:174|columns|document.createElement|'select'|結果=chooser、id=key、key=f'native-import-column-{i + 1}'、chooser.setAttribute('data-import-column', str(i + 1))|— / (i, name) in enumerate(rows[0])|
|native_import_ui.py:260|controls|t.details（表示部品）|—|classes='panel'、id='native-import-tools'|—|
|native_import_ui.py:261|controls|t.summary（表示部品）|'Excel・CSVの内容を表へ取り込む'|—|—|
|native_import_ui.py:262|controls|t.p（表示部品）|'ファイルを添付する操作とは別です。元のファイルや添付は変更しません。'|—|—|
|native_import_ui.py:264|controls|t.input|'native-import-file'|id='native-import-file'、on_change=self.reset、type='file'|—|
|native_import_ui.py:272|controls|t.button|'ファイル内容を確認'|id='native-import-read'、on_click=self.read、type='button'|—|
|native_import_ui.py:274|controls|t.input|'native-import-name'|id='native-import-name'、type='text'|—|
|native_import_ui.py:277|controls|t.div（表示部品）|—|id='native-import-xlsx'、hidden=True|—|
|native_import_ui.py:279|controls|t.select|'native-import-sheet'|id='native-import-sheet'、on_change=self.safe(self.switch_sheet)|—|
|native_import_ui.py:286|controls|t.input|'native-import-range'|id='native-import-range'、on_input=self.invalidate、type='text'|—|
|native_import_ui.py:293|controls|t.div（表示部品）|—|id='native-import-csv'、hidden=True|—|
|native_import_ui.py:294|controls|t.label（表示部品）|'文字コード'|for_='native-import-encoding'|—|
|native_import_ui.py:295|controls|t.select|'native-import-encoding'|id='native-import-encoding'、on_change=self.safe(self.columns)|—|
|native_import_ui.py:300|controls|t.option（表示部品）|'UTF-8（BOM対応）'|value='utf-8-sig'|—|
|native_import_ui.py:301|controls|t.option（表示部品）|'CP932（Windows日本語）'|value='cp932'|—|
|native_import_ui.py:302|controls|t.label（表示部品）|'区切り'|for_='native-import-delimiter'|—|
|native_import_ui.py:303|controls|t.select|'native-import-delimiter'|id='native-import-delimiter'、on_change=self.safe(self.columns)|—|
|native_import_ui.py:304|controls|t.option（表示部品）|'カンマ'|value='comma'|—|
|native_import_ui.py:305|controls|t.option（表示部品）|'タブ'|value='tab'|—|
|native_import_ui.py:306|controls|t.option（表示部品）|'セミコロン'|value='semicolon'|—|
|native_import_ui.py:307|controls|t.label（表示部品）|—|—|—|
|native_import_ui.py:308|controls|t.input|'native-import-header'|checked=True、id='native-import-header'、on_change=self.safe(self.columns)、type='checkbox'|—|
|native_import_ui.py:311|controls|t.span（表示部品）|'1行目は見出し'|—|—|
|native_import_ui.py:312|controls|t.div（表示部品）|—|id='native-import-types'、on_change=self.safe(self.invalidate)|—|
|native_import_ui.py:313|controls|t.button|'取込プレビューを作成'|on_click=self.safe(self.show)、type='button'|—|
|native_import_ui.py:314|controls|t.pre（表示部品）|—|id='native-import-preview'、tabindex='0'、aria_label='取込結果'|—|
|native_import_ui.py:315|controls|t.pre（表示部品）|—|id='native-import-issues'、tabindex='0'、aria_label='未対応と変換への影響'|—|
|native_import_ui.py:316|controls|t.label（表示部品）|—|—|—|
|native_import_ui.py:317|controls|t.input|'native-import-loss'|id='native-import-loss'、type='checkbox'|—|
|native_import_ui.py:318|controls|t.span（表示部品）|'* '|id='native-import-loss-required'、classes='required'、title='必須'、aria_hidden='true'、hidden=True|—|
|native_import_ui.py:326|controls|t.span（表示部品）|'上記の未対応箇所は保持可能な値に変換することに同意する'|—|—|
|native_import_ui.py:327|controls|t.button|'新規表として取り込む'|disabled=True、id='native-import-apply'、on_click=self.safe(self.apply)、type='button'|—|
|native_import_ui.py:334|controls|t.button|'ファイル取込を取消'|on_click=self.cancel、type='button'|—|
|native_import_ui.py:335|controls|t.p（表示部品）|—|id='native-import-status'、role='status'|—|
|native_inline_ui.py:21|append|document.createElement|tag|結果=child、textContent=text|—|
|native_inline_ui.py:42|render|append(strong)|table['name']|—|—|
|native_inline_ui.py:47|render|append(button)|'表を拡大表示'|data_inline_action='expand'、type='button'|enabled|
|native_inline_ui.py:48|render|append(p)|cell_label(*position[1]) + ' 選択中'|data_inline_selection='true'、role='status'|enabled|
|native_inline_ui.py:56|render|append(div)|—|None={'class': 'row'}、aria_label='表のシートタブ'|configured and enabled|
|native_inline_ui.py:59|render|append(button)|item['name']|aria_pressed=str(index == selected).lower()、data_inline_action='sheet'、data_inline_index=index、type='button'|configured and enabled and not item.get('hidden') / (index, item) in enumerate(table['sheets'])|
|native_inline_ui.py:71|render|append(div)|—|data_inline_pane=index|— / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:77|render|append(small)|sheet['name']|—|— / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:79|render|append(small)|'計算時点（UTC）: ' + sheet['calculation_at'] + ' / ' + sheet['calculation_zone']|data_formula_clock='true'|sheet.get('calculation_at') / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:92|render|append(div)|—|None={'class': 'row'}|enabled and pages / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:93|render|append(small)|f'{row_positions[0] + 1}〜{row_positions[-1] + 1}行を表示'|role='status'|enabled and pages / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:95|render|append(button)|label|data_inline_action='page'、data_inline_target=target、type='button'|enabled and pages / (index, sheet) in enumerate(table['sheets']) / (label, target) in pages.items()|
|native_inline_ui.py:99|render|append(div)|—|None={'class': 'native-inline-scroll'}|— / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:100|render|append(table)|—|aria_colcount=len(sheet['columns']) + 1、aria_label=sheet['name']、aria_rowcount=len(sheet['rows']) + 1、role='grid'|— / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:108|render|append(tr)|—|role='row'|— / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:108|render|append(thead)|—|—|— / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:109|render|append(th)|''|role='columnheader'|— / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:111|render|append(th)|column_label(c)|aria_colindex=c + 2、role='columnheader'、scope='col'|— / (index, sheet) in enumerate(table['sheets']) / c in col_positions|
|native_inline_ui.py:116|render|append(tbody)|—|—|— / (index, sheet) in enumerate(table['sheets'])|
|native_inline_ui.py:118|render|append(tr)|—|aria_rowindex=r + 2、role='row'|— / (index, sheet) in enumerate(table['sheets']) / r in row_positions|
|native_inline_ui.py:119|render|append(th)|str(r + 1)|role='rowheader'、scope='row'|— / (index, sheet) in enumerate(table['sheets']) / r in row_positions|
|native_inline_ui.py:137|render|append(td)|—|aria_colindex=ac + 2、aria_colspan=rect[3] - rect[2] + 1、aria_label=f"{sheet['name']} {label} {(pivot_engine.text(derived) if derived else visual or '空欄')}"、aria_rowspan=rect[1] - rect[0] + 1、aria_selected=str(enabled and position == (index, (ar, ac))).lower()、colspan=len(cc)、data_inline_column=ac、data_inline_row=ar、data_inline_sheet=index、data_inline_table=table['id']、role='gridcell'、rowspan=len(rr)|— / (index, sheet) in enumerate(table['sheets']) / r in row_positions / c in col_positions|
|native_inline_ui.py:173|render|append(button)|'' if runs else text or '空欄'|None={'class': 'native-inline-cell'}、aria_label=f"{sheet['name']} {label} {text or '空欄'} を編集"、data_inline_action='edit'、tabindex=0 if position == (index, (ar, ac)) else -1、type='button'|not (derived) and enabled / (index, sheet) in enumerate(table['sheets']) / r in row_positions / c in col_positions|
|native_inline_ui.py:229|start|append(textarea)|—|aria_describedby='rich-status'、aria_label=f'{label} セル入力'、rows=2|—|
|native_inline_ui.py:231|start|append(select)|—|aria_label=f'{label} 入力の型'|—|
|native_inline_ui.py:232|start|append(option)|'文字列'|value='text'|—|
|native_inline_ui.py:233|start|append(option)|'数値'|value='number'|—|
|native_inline_ui.py:234|start|append(option)|'数式（=から）'|value='formula'|—|
|native_inline_ui.py:242|start|append(option)|type_label|value=value|— / (type_label, value) in (('日付', 'date'), ('時刻', 'time'), ('日時', 'datetime'), ('真偽値', 'boolean'), ('エラー値', 'error'))|
|native_inline_ui.py:244|start|append(button)|'確定'|aria_label=f'{label} セル入力を確定'、data_inline_action='commit'、type='button'|—|
|native_inline_ui.py:252|start|append(button)|'取消'|aria_label=f'{label} セル入力を取消'、data_inline_action='cancel'、type='button'|—|
|native_pivot_ui.py:18|draw_result|append(p)|error|role='alert'|(error := result.get('error'))|
|native_pivot_ui.py:20|draw_result|append(p)|f"集計 {len(result['included'])} / 全 {result['total']}件"|role='status'|—|
|native_pivot_ui.py:21|draw_result|append(table)|—|aria_label='ピボット集計のプレビュー'|—|
|native_pivot_ui.py:22|draw_result|append(tr)|—|—|—|
|native_pivot_ui.py:22|draw_result|append(thead)|—|—|—|
|native_pivot_ui.py:24|draw_result|append(th)|header|—|— / header in result['headers']|
|native_pivot_ui.py:25|draw_result|append(tbody)|—|—|—|
|native_pivot_ui.py:29|draw_result|append(tr)|—|—|— / row in result['matrix']|
|native_pivot_ui.py:31|draw_result|append(td)|—|—|— / row in result['matrix'] / (i, value) in enumerate(row)|
|native_pivot_ui.py:33|draw_result|append(details)|—|—|i / row in result['matrix'] / (i, value) in enumerate(row)|
|native_pivot_ui.py:34|draw_result|append(summary)|pivot_engine.text(value)|—|i / row in result['matrix'] / (i, value) in enumerate(row)|
|native_pivot_ui.py:35|draw_result|append(p)|f"根拠明細 {len(value['rows'])}件"|—|i / row in result['matrix'] / (i, value) in enumerate(row)|
|native_pivot_ui.py:36|draw_result|append(p)|' / '.join((str(row_map[identifier]) + '行: ' + ', '.join((pivot_engine.text(data_engine.visible_value(index.get((row_map[identifier] - 1, c), {}))) for c in result['source_columns'])) for identifier i…|data_pivot_detail='true'|i / row in result['matrix'] / (i, value) in enumerate(row)|
|native_pivot_ui.py:60|render_results|t.details（表示部品）|—|—|— / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:61|render_results|t.summary（表示部品）|'集計根拠 ' + item['id'][-6:]|—|— / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:63|render_results|t.p（表示部品）|result['error']|role='alert'|result.get('error') / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:65|render_results|t.p（表示部品）|f"集計 {len(result['included'])} / 全 {result['total']}件"|—|— / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:68|render_results|t.p（表示部品）|'集計元シート: ' + source['name']|—|source['id'] != sheet['id'] / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:70|render_results|t.table（表示部品）|—|aria_label='ピボット集計のプレビュー'|— / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:71|render_results|t.thead（表示部品）|—|—|— / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:72|render_results|t.tr（表示部品）|—|—|— / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:74|render_results|t.th（表示部品）|header|—|— / item in sheet.get('pivot_views', []) / header in result['headers']|
|native_pivot_ui.py:75|render_results|t.tbody（表示部品）|—|—|— / item in sheet.get('pivot_views', [])|
|native_pivot_ui.py:77|render_results|t.tr（表示部品）|—|—|— / item in sheet.get('pivot_views', []) / line in result['matrix']|
|native_pivot_ui.py:79|render_results|t.td（表示部品）|—|—|— / item in sheet.get('pivot_views', []) / line in result['matrix'] / (i, value) in enumerate(line)|
|native_pivot_ui.py:81|render_results|t.span（表示部品）|pivot_engine.text(value)|—|not i / item in sheet.get('pivot_views', []) / line in result['matrix'] / (i, value) in enumerate(line)|
|native_pivot_ui.py:83|render_results|t.details（表示部品）|—|—|not (not i) / item in sheet.get('pivot_views', []) / line in result['matrix'] / (i, value) in enumerate(line)|
|native_pivot_ui.py:84|render_results|t.summary（表示部品）|pivot_engine.text(value)|—|not (not i) / item in sheet.get('pivot_views', []) / line in result['matrix'] / (i, value) in enumerate(line)|
|native_pivot_ui.py:85|render_results|t.p（表示部品）|'根拠明細 ' + str(len(value['rows'])) + '件'|—|not (not i) / item in sheet.get('pivot_views', []) / line in result['matrix'] / (i, value) in enumerate(line)|
|native_pivot_ui.py:87|render_results|t.p（表示部品）|'、'.join((str(row_map[r]) + '行' for r in value['rows']))|—|not (not i) and not source.get('hidden') / item in sheet.get('pivot_views', []) / line in result['matrix'] / (i, value) in enumerate(line)|
|native_pivot_ui.py:123|options|append(option)|label|value=value|— / (value, label) in items|
|native_pivot_ui.py:147|refresh|append(section)|—|—|— / config in sheet.get('pivot_views', [])|
|native_pivot_ui.py:148|refresh|append(h4)|'保存済み集計 ' + config['id'][-6:]|—|— / config in sheet.get('pivot_views', [])|
|native_pivot_ui.py:150|refresh|append(div)|—|—|— / config in sheet.get('pivot_views', [])|
|native_pivot_ui.py:457|controls.select|t.label（表示部品）|label|for_=key(item)|—|
|native_pivot_ui.py:459|controls.select|t.select|key(item)|id=key(item)|—|
|native_pivot_ui.py:461|controls.select|t.option（表示部品）|title|value=value|— / (value, title) in options|
|native_pivot_ui.py:463|controls|t.details（表示部品）|—|on_toggle=self.safe(self.refresh)|—|
|native_pivot_ui.py:464|controls|t.summary（表示部品）|'ピボットテーブル'|—|—|
|native_pivot_ui.py:465|controls|t.p（表示部品）|'集計結果は読み取り専用です。行列項目は欄ごとの選択で順番を組み替えられます。'|—|—|
|native_pivot_ui.py:466|controls|t.label（表示部品）|'既存集計'|for_=key('existing')|—|
|native_pivot_ui.py:467|controls|t.select|key('existing')|id=key('existing')、on_change=self.safe(self.load)|—|
|native_pivot_ui.py:468|controls|t.label（表示部品）|'集計元シート'|for_=key('source-sheet')|—|
|native_pivot_ui.py:469|controls|t.select|key('source-sheet')|id=key('source-sheet')、on_change=self.source_changed('source-sheet', self.refresh_source_options)|—|
|native_pivot_ui.py:472|controls|select（補助選択）|'named'|'集計元（指定必須）'、on_change=self.source_changed('named', self.source_visibility)|—|
|native_pivot_ui.py:473|controls|t.label（表示部品）|'別シートの範囲（名前付き表を指定しない場合は必須、A1:B10）'|for_=key('source-range')|—|
|native_pivot_ui.py:474|controls|t.input|key('source-range')|id=key('source-range')、on_input=self.source_changed('source-range')、type='text'|—|
|native_pivot_ui.py:480|controls|t.button|'集計元を指定'|on_click=self.safe(self.source_selected)、type='button'|—|
|native_pivot_ui.py:481|controls|t.p（表示部品）|—|id=key('source-label')|—|
|native_pivot_ui.py:483|controls|t.input|key('destination')|id=key('destination')、type='text'|—|
|native_pivot_ui.py:484|controls|t.button|'選択セルを出力先にする'|on_click=self.safe(self.use_selection)、type='button'|—|
|native_pivot_ui.py:487|controls|select（補助選択）|f'{axis}-{i}'|f'{label}項目{i + 1}'|— / (axis, label) in (('row', '行'), ('column', '列')) / i in range(3)|
|native_pivot_ui.py:488|controls|select（補助選択）|f'{axis}-group-{i}'|f'{label}グループ{i + 1}'、(('value', '値'), ('month', '年月'))|— / (axis, label) in (('row', '行'), ('column', '列')) / i in range(3)|
|native_pivot_ui.py:489|controls|select（補助選択）|f'{axis}-dir-{i}'|f'{label}順序{i + 1}'、(('asc', '昇順'), ('desc', '降順'))|— / (axis, label) in (('row', '行'), ('column', '列')) / i in range(3)|
|native_pivot_ui.py:490|controls|select（補助選択）|axis + '-depth'|label + 'の展開階層'、(('3', '全展開'), ('2', '2階層'), ('1', '1階層'), ('0', '総計のみ'))|— / (axis, label) in (('row', '行'), ('column', '列'))|
|native_pivot_ui.py:495|controls|t.p（表示部品）|'集計値は1〜6件の指定が必須です。'|—|—|
|native_pivot_ui.py:497|controls|select（補助選択）|f'value-{i}'|f'集計値{i + 1}'|— / i in range(6)|
|native_pivot_ui.py:498|controls|select（補助選択）|f'aggregate-{i}'|f'集計方法{i + 1}'、pivot_engine.AGG_LABELS.items()|— / i in range(6)|
|native_pivot_ui.py:499|controls|select（補助選択）|f'ratio-{i}'|f'比率{i + 1}'、(('none', 'なし'), ('row', '行総計比'), ('column', '列総計比'))|— / i in range(6)|
|native_pivot_ui.py:502|controls|select（補助選択）|'scope'|'明細の抽出範囲'、(('all', '全件'), ('visible', '表示行のみ'))|—|
|native_pivot_ui.py:504|controls|select（補助選択）|f'filter-col-{i}'|f'集計内絞り込み列{i + 1}'、on_change=self.safe(self.filter_visibility)|— / i in range(3)|
|native_pivot_ui.py:505|controls|select（補助選択）|f'filter-mode-{i}'|f'集計内絞り込み方式{i + 1}'、(('contains', '部分一致'), ('date', '日付範囲'), ('number', '数値範囲'), ('blank', '空欄'), ('nonblank', '空欄以外'))、on_change=self.safe(self.filter_visibility)|— / i in range(3)|
|native_pivot_ui.py:517|controls|t.p（表示部品）|—|id=key(f'filter-bounds-required-{i}')、hidden=True|— / i in range(3)|
|native_pivot_ui.py:518|controls|t.span（表示部品）|'* '|classes='required'、title='必須'、aria_hidden='true'|— / i in range(3)|
|native_pivot_ui.py:519|controls|t.span（表示部品）|'下限または上限のどちらかが必須です。'|—|— / i in range(3)|
|native_pivot_ui.py:521|controls|t.label（表示部品）|—|for_=key(f'{item}-{i}')|— / i in range(3) / (item, label) in (('filter-low', '検索語または下限'), ('filter-high', '上限'))|
|native_pivot_ui.py:523|controls|t.span（表示部品）|'* '|id=key(f'filter-text-required-{i}')、classes='required'、title='必須'、aria_hidden='true'、hidden=True|item == 'filter-low' / i in range(3) / (item, label) in (('filter-low', '検索語または下限'), ('filter-high', '上限'))|
|native_pivot_ui.py:531|controls|t.span（表示部品）|f'{label}{i + 1}'|—|— / i in range(3) / (item, label) in (('filter-low', '検索語または下限'), ('filter-high', '上限'))|
|native_pivot_ui.py:532|controls|t.input|key(f'{item}-{i}')|id=key(f'{item}-{i}')、type='text'|— / i in range(3) / (item, label) in (('filter-low', '検索語または下限'), ('filter-high', '上限'))|
|native_pivot_ui.py:537|controls|t.button|'集計を更新・プレビュー'|on_click=self.safe(self.preview)、type='button'|—|
|native_pivot_ui.py:538|controls|t.button|'集計を反映'|on_click=self.safe(self.save)、type='button'|—|
|native_pivot_ui.py:539|controls|t.p（表示部品）|—|id=key('status')、role='status'|—|
|native_pivot_ui.py:540|controls|t.div（表示部品）|—|id=key('preview')|—|
|native_pivot_ui.py:541|controls|t.div（表示部品）|—|id=key('saved')|—|
|native_rule_ui.py:59|append_decorations|append(span)|ICONS[icon]|None={'class': 'native-rule-icon'}、aria_label='条件書式 ' + icon、data_rule_icon=icon|(icon := overlay.get('icon'))|
|native_rule_ui.py:68|append_decorations|append(span)|—|None={'class': 'native-rule-bar'}、aria_label=f"データバー {overlay['bar']:g}%"、data_rule_bar='true'、role='img'|'bar' in overlay|
|native_rule_ui.py:81|draw_decorations|t.span（表示部品）|ICONS[icon]|data_rule_icon=icon、aria_label='条件書式 ' + icon、classes='native-rule-icon'|(icon := overlay.get('icon'))|
|native_rule_ui.py:83|draw_decorations|t.span（表示部品）|—|data_rule_bar=True、role='img'、aria_label=f"データバー {overlay['bar']:g}%"、classes='native-rule-bar'、style=f"width:{overlay['bar']}%"|'bar' in overlay|
|native_rule_ui.py:118|refresh|document.createElement|'option'|結果=item、value=key、textContent=label|— / (key, label) in [('', '新しい規則')] + [(r['id'], f"{i + 1}. {rule_engine.label(sheet, r)} {r.get('kind', '保護')}") for i, r in enumerate(sheet.get(self.group(), []))]|
|native_rule_ui.py:343|select|t.label（表示部品）|label|for_='grid-rule-' + key|—|
|native_rule_ui.py:344|select|t.select|'grid-rule-' + key|id='grid-rule-' + key|—|
|native_rule_ui.py:346|select|t.option（表示部品）|name|value=value|— / (value, name) in choices|
|native_rule_ui.py:355|input|t.label（表示部品）|label|for_=identifier|not (required)|
|native_rule_ui.py:357|input|t.textarea|'grid-rule-' + key|id='grid-rule-' + key|multi|
|native_rule_ui.py:359|input|t.input|'grid-rule-' + key|id='grid-rule-' + key、type='text'|not (multi)|
|native_rule_ui.py:362|controls|t.details（表示部品）|—|on_toggle=lambda e: self.refresh() if e.target.open and self.grid() else None|—|
|native_rule_ui.py:363|controls|t.summary（表示部品）|'入力規則・条件書式・セル保護'|—|—|
|native_rule_ui.py:364|controls|t.p（表示部品）|'選択した長方形の範囲に設定します。保護・非表示は閲覧権限ではありません。解除には編集操作が必要です。'|—|—|
|native_rule_ui.py:367|controls|t.label（表示部品）|'規則の種類'|for_='grid-rule-group'|—|
|native_rule_ui.py:368|controls|t.select|'grid-rule-group'|id='grid-rule-group'、on_change=self.safe(self.switch)|—|
|native_rule_ui.py:370|controls|t.option（表示部品）|name|value=value|— / (value, name) in GROUPS.items()|
|native_rule_ui.py:371|controls|t.label（表示部品）|'既存の規則'|for_='grid-rule-existing'|—|
|native_rule_ui.py:372|controls|t.select|'grid-rule-existing'|id='grid-rule-existing'、on_change=self.safe(self.restore)|—|
|native_rule_ui.py:373|controls|t.div（表示部品）|—|id='grid-rule-validation'|—|
|native_rule_ui.py:374|controls|self.select（規則入力）|'validation-kind'|'入力制限'、VALIDATIONS.items()、self.visibility|—|
|native_rule_ui.py:375|controls|t.div（表示部品）|—|id='grid-rule-choice-fields'|—|
|native_rule_ui.py:376|controls|self.select（規則入力）|'choice-kind'|'選択肢の型'、(('text', '文字列'), ('number', '数値'), ('date', '日付'), ('boolean', '真偽値'), ('mixed', '型付き配列(JSON)'))|—|
|native_rule_ui.py:387|controls|self.input（規則入力）|'choices'|'選択肢（1行に1件、型付き配列はJSON）'、True、required=True|—|
|native_rule_ui.py:388|controls|t.div（表示部品）|—|id='grid-rule-bound-fields'|—|
|native_rule_ui.py:389|controls|self.input（規則入力）|'minimum'|'下限（数値・日付・文字数）'、required=True|—|
|native_rule_ui.py:390|controls|self.input（規則入力）|'maximum'|'上限（数値・日付・文字数）'、required=True|—|
|native_rule_ui.py:391|controls|t.div（表示部品）|—|id='grid-rule-validation-formula-field'|—|
|native_rule_ui.py:392|controls|self.input（規則入力）|'validation-formula'|'数式条件（=で開始、選択範囲の左上基準）'、required=True|—|
|native_rule_ui.py:393|controls|t.label（表示部品）|'空欄を許可'|for_='grid-rule-allow-blank'|—|
|native_rule_ui.py:394|controls|t.input|'grid-rule-allow-blank'|checked=True、id='grid-rule-allow-blank'、type='checkbox'|—|
|native_rule_ui.py:395|controls|self.select（規則入力）|'mode'|'違反時'、(('reject', '拒否'), ('warn', '警告のみ'))|—|
|native_rule_ui.py:396|controls|t.div（表示部品）|—|id='grid-rule-format'、hidden=True|—|
|native_rule_ui.py:397|controls|self.select（規則入力）|'format-kind'|'適用条件'、FORMATS.items()、self.visibility|—|
|native_rule_ui.py:398|controls|t.div（表示部品）|—|id='grid-rule-compare-fields'|—|
|native_rule_ui.py:399|controls|self.select（規則入力）|'operator'|'比較'、(('eq', '一致'), ('ne', '不一致'), ('gt', 'より大'), ('ge', '以上'), ('lt', '未満'), ('le', '以下'))|—|
|native_rule_ui.py:411|controls|self.select（規則入力）|'value-kind'|'比較する値の型'、(('number', '数値'), ('text', '文字列'), ('date', '日付'), ('boolean', '真偽値'))|—|
|native_rule_ui.py:416|controls|self.input（規則入力）|'value'|'比較する値'、required=True|—|
|native_rule_ui.py:417|controls|t.div（表示部品）|—|id='grid-rule-format-formula-field'|—|
|native_rule_ui.py:418|controls|self.input（規則入力）|'format-formula'|'条件数式（=で開始、選択範囲の左上基準）'、required=True|—|
|native_rule_ui.py:419|controls|t.div（表示部品）|—|id='grid-rule-format-style'、role='group'、tabindex='-1'、aria_label='適用する書式（いずれか一つ以上必須）'、aria_describedby='grid-message'|—|
|native_rule_ui.py:426|controls|t.p（表示部品）|'文字色・背景色・アイコン・データバーのいずれか一つ以上を指定してください（必須）。'|—|—|
|native_rule_ui.py:427|controls|self.input（規則入力）|'foreground'|'文字色（#RRGGBB）'|—|
|native_rule_ui.py:428|controls|self.input（規則入力）|'background'|'背景色（#RRGGBB）'|—|
|native_rule_ui.py:429|controls|self.select（規則入力）|'icon'|'アイコン'、(('', 'なし'), ('check', 'チェック'), ('warning', '注意'), ('dot', '丸'))|—|
|native_rule_ui.py:434|controls|t.label（表示部品）|'データバー（範囲内の最大絶対値を100%）'|for_='grid-rule-bar'|—|
|native_rule_ui.py:435|controls|t.input|'grid-rule-bar'|id='grid-rule-bar'、type='checkbox'|—|
|native_rule_ui.py:436|controls|t.p（表示部品）|'後の規則による色・アイコンを優先し、元の書式は変更しません。'|—|—|
|native_rule_ui.py:437|controls|t.button|'選択範囲に規則を設定'|on_click=self.safe(self.save)、type='button'|—|
|native_rule_ui.py:438|controls|t.button|'選択した規則を解除'|on_click=self.safe(self.remove)、type='button'|—|
|native_rule_ui.py:439|controls|t.div（表示部品）|—|id='grid-rule-remove-confirm'、hidden=True、role='group'、aria_label='規則の解除確認'|—|
|native_rule_ui.py:440|controls|t.p（表示部品）|—|id='grid-rule-remove-message'|—|
|native_rule_ui.py:441|controls|t.button|'解除を取消'|id='grid-rule-remove-cancel'、on_click=self.cancel_remove、type='button'|—|
|native_rule_ui.py:442|controls|t.button|'規則の解除を確定'|on_click=self.safe(self.confirm_remove)、type='button'|—|
|native_rule_ui.py:443|controls|t.button|'規則を上へ'|on_click=self.safe(lambda _: self.move(-1))、type='button'|—|
|native_rule_ui.py:444|controls|t.button|'規則を下へ'|on_click=self.safe(lambda _: self.move(1))、type='button'|—|
|native_rule_ui.py:445|controls|t.p（表示部品）|—|id='grid-rule-info'、role='status'、aria_live='polite'|—|
|native_state.py:42|required_label|t.label（表示部品）|—|for_=key|—|
|native_state.py:43|required_label|t.span（表示部品）|'* '|classes='required'、title='必須'、aria_hidden='true'|—|
|native_state.py:44|required_label|t.span（表示部品）|label|—|—|
|native_table_ui.py:71|redraw_reader_table|append(div)|—|—|panel is not None and selected is None / config in sheet.get('pivot_views', [])|
|native_table_ui.py:72|redraw_reader_table|append(tbody)|—|—|—|
|native_table_ui.py:74|redraw_reader_table|append(tr)|—|—|— / r in rows|
|native_table_ui.py:94|redraw_reader_table|append(td)|'' if runs else text|aria_label=f'{label} {text}'、colspan=len(cc)、data_native_column=ac、data_native_number_nowrap=str(reader_number_no_wrap(item, derived)).lower()、data_native_row=ar、rowspan=len(rr)|— / r in rows / c in cols|
|native_table_ui.py:131|reader_pages|t.div（表示部品）|—|id=identifier + '-pages'、classes='row'|—|
|native_table_ui.py:132|reader_pages|t.small（表示部品）|f'{rows[0] + 1}〜{rows[-1] + 1}行を表示'|role='status'|—|
|native_table_ui.py:134|reader_pages|t.button|label|disabled=row == rows[0]、on_click=navigate、type='button'|— / (label, row) in pages.items()|
|native_table_ui.py:158|draw_marked_runs|t.mark（表示部品）|—|data_native_emphasis='mark'|kind == 'strong_mark' / (kind, text) in runs|
|native_table_ui.py:159|draw_marked_runs|t.strong（表示部品）|text|—|kind == 'strong_mark' / (kind, text) in runs|
|native_table_ui.py:161|draw_marked_runs|t.strong（表示部品）|text|—|not (kind == 'strong_mark') and kind == 'strong' / (kind, text) in runs|
|native_table_ui.py:163|draw_marked_runs|t.mark（表示部品）|text|data_native_emphasis='mark'|not (kind == 'strong_mark') and not (kind == 'strong') and kind == 'mark' / (kind, text) in runs|
|native_table_ui.py:165|draw_marked_runs|t.span（表示部品）|text|—|not (kind == 'strong_mark') and not (kind == 'strong') and not (kind == 'mark') / (kind, text) in runs|
|native_table_ui.py:169|draw_table|t.div（表示部品）|—|classes='table-scroll native-table'、tabindex='0'、data_native_table=table['id']|—|
|native_table_ui.py:170|draw_table|t.strong（表示部品）|table['name']|—|—|
|native_table_ui.py:182|draw_table|t.div（表示部品）|—|classes='row'、aria_label='表示するシート'|configured|
|native_table_ui.py:184|draw_table|t.button|item['name']|on_click=lambda e, identifier=item['id']: select_reader_sheet(e, identifier)、type='button'|configured / item in layout_engine.visible(table)|
|native_table_ui.py:194|draw_table|t.div（表示部品）|—|data_reader_sheet_view=sheet['id']、hidden=bool(configured and selected != sheet['id'])|— / (index, sheet) in enumerate(table['sheets'])|
|native_table_ui.py:195|draw_table|t.small（表示部品）|sheet['name']|—|— / (index, sheet) in enumerate(table['sheets'])|
|native_table_ui.py:197|draw_table|t.small（表示部品）|'計算時点（UTC）: ' + sheet['calculation_at'] + ' / ' + sheet['calculation_zone']|data_formula_clock='true'|sheet.get('calculation_at') / (index, sheet) in enumerate(table['sheets'])|
|native_table_ui.py:202|draw_table|t.p（表示部品）|'旧形式の集計・グラフは検証済み描画を保存していません。セルの保存値だけを表示します。'|—|scope == 'archive' and (sheet.get('pivots') or sheet.get('charts')) / (index, sheet) in enumerate(table['sheets'])|
|native_table_ui.py:208|draw_table|t.p（表示部品）|'セル保護・非表示は閲覧権限を意味しません。'|—|any((sheet.get(g) for g in rule_engine.GROUPS)) / (index, sheet) in enumerate(table['sheets'])|
|native_table_ui.py:211|draw_table|DataControls（表の操作群）|identifier + '-view'|lambda g=temporary, i=index: reader_grid(g, i)、lambda g=temporary: redraw_reader_workbook(g, book, scope)、temporary=True|sheet.get('data_tables') and scope != 'archive' / (index, sheet) in enumerate(table['sheets'])|
|native_table_ui.py:220|draw_table|t.div（表示部品）|—|id=identifier + '-pivots'|sheet.get('pivot_views') / (index, sheet) in enumerate(table['sheets'])|
|native_table_ui.py:233|draw_table|t.table（表示部品）|—|id=identifier|— / (index, sheet) in enumerate(table['sheets'])|
|native_table_ui.py:235|draw_table|t.tr（表示部品）|—|—|— / (index, sheet) in enumerate(table['sheets']) / r in rows|
|native_table_ui.py:275|draw_table|t.td（表示部品）|—|style=style、**quote、data_native_row=ar、data_native_column=ac、data_native_number_nowrap=str(reader_number_no_wrap(item, derived)).lower()、rowspan=len(rr)、colspan=len(cc)、aria_label=f'{label} {text}'|— / (index, sheet) in enumerate(table['sheets']) / r in rows / c in cols|
|native_table_ui.py:288|draw_table|t.span（表示部品）|text|—|not (runs) / (index, sheet) in enumerate(table['sheets']) / r in rows / c in cols|
|native_table_ui.py:316|controls.options|document.createElement|'option'|結果=option、value=value、textContent=label|— / (value, label) in values|
|native_table_ui.py:459|controls.chart_preview|append(div)|—|—|chart['table'] == table['id'] / chart in current.get('chart_views', [])|
|native_table_ui.py:493|controls|t.textarea|json.dumps(book, ensure_ascii=False)|id='native-book'|—|
|native_table_ui.py:501|controls|t.p（表示部品）|'表計算は現在編集できません。既存の版を保持します。'|—|not enabled and book is not None|
|native_table_ui.py:503|controls|t.details（表示部品）|—|classes='panel'、id='native-tools'、on_toggle=guard(refresh)|—|
|native_table_ui.py:504|controls|t.summary（表示部品）|'表計算の挿入・変換'|—|—|
|native_table_ui.py:505|controls|t.p（表示部品）|'Markdown原文で挿入位置を選択します。既存表は対象を選び、変換前に確認できます。'|—|—|
|native_table_ui.py:507|controls|t.input|'native-name'|id='native-name'、value='表'|—|
|native_table_ui.py:508|controls|t.div（表示部品）|—|classes='row'|—|
|native_table_ui.py:509|controls|t.label（表示部品）|'行数'|for_='native-rows'|—|
|native_table_ui.py:510|controls|t.input|'native-rows'|id='native-rows'、type='number'、value=3|—|
|native_table_ui.py:511|controls|t.label（表示部品）|'列数'|for_='native-columns'|—|
|native_table_ui.py:512|controls|t.input|'native-columns'|id='native-columns'、type='number'、value=3|—|
|native_table_ui.py:513|controls|t.button|'カーソル位置に表計算を挿入'|on_click=guard(create)、type='button'|—|
|native_table_ui.py:514|controls|t.button|'変換候補を更新'|on_click=guard(refresh)、type='button'|—|
|native_table_ui.py:515|controls|t.label（表示部品）|'変換するMarkdown表'|for_='native-candidate'|—|
|native_table_ui.py:516|controls|t.select|'native-candidate'|id='native-candidate'|—|
|native_table_ui.py:517|controls|t.label（表示部品）|'数値として取り込む列番号（任意、例 3,4）'|for_='native-numeric'|—|
|native_table_ui.py:518|controls|t.input|'native-numeric'|id='native-numeric'、value=''|—|
|native_table_ui.py:519|controls|t.button|'表計算に変換'|on_click=guard(begin_convert)、type='button'|—|
|native_table_ui.py:520|controls|t.label（表示部品）|'操作する表計算'|for_='native-existing'|—|
|native_table_ui.py:521|controls|t.select|'native-existing'|id='native-existing'|—|
|native_table_ui.py:522|controls|t.div（表示部品）|—|classes='row'|—|
|native_table_ui.py:523|controls|t.button|'表計算を編集'|on_click=guard(open_grid)、type='button'|—|
|native_table_ui.py:524|controls|t.button|'カーソル位置へ移動'|on_click=guard(change('move'))、type='button'|—|
|native_table_ui.py:525|controls|t.button|'表を複製'|on_click=guard(change('duplicate'))、type='button'|—|
|native_table_ui.py:526|controls|t.button|'表を削除'|on_click=guard(change('delete'))、type='button'|—|
|native_table_ui.py:527|controls|t.button|'表計算の操作を元に戻す'|on_click=guard(undo)、type='button'|—|
|native_table_ui.py:528|controls|t.button|'Markdownを書き出す'|on_click=guard(export)、type='button'|—|
|native_table_ui.py:529|controls|t.p（表示部品）|—|id='native-status'、role='status'|—|
|native_table_ui.py:530|controls|t.a|'最新版を別タブで確認（この入力を保持）'|—|—|
|native_table_ui.py:531|controls|t.p（表示部品）|'保存が競合した場合は最新版と入力を比較してください。自動上書きはしません。'|—|—|
|native_table_ui.py:532|controls|t.dialog（表示部品）|—|id='native-confirm'、aria_label='表の変換前確認'|—|
|native_table_ui.py:533|controls|t.h3（表示部品）|'変換内容の確認'|—|—|
|native_table_ui.py:534|controls|t.p（表示部品）|'数値の列を指定しない値や001、=1+2は文字列です。'|—|—|
|native_table_ui.py:535|controls|t.pre（表示部品）|—|id='native-confirm-preview'|—|
|native_table_ui.py:536|controls|t.button|'変換を確定'|on_click=guard(confirm)、type='button'|—|
|native_table_ui.py:537|controls|t.button|'変換を取消'|on_click=cancel、type='button'|—|
|native_table_ui.py:538|controls|t.dialog（表示部品）|—|id='native-delete-confirm'、aria_label='表計算の削除確認'|—|
|native_table_ui.py:539|controls|t.p（表示部品）|'この表と参照を削除します。保存前に元へ戻せます。'|—|—|
|native_table_ui.py:540|controls|t.p（表示部品）|'この表を参照するグラフがある場合は、先にグラフを削除してください。'|—|—|
|native_table_ui.py:541|controls|t.button|'削除を確定'|on_click=guard(delete)、type='button'|—|
|native_table_ui.py:542|controls|t.button|'削除を取消'|on_click=lambda _: element('native-delete-confirm').close()、type='button'|—|
|native_table_ui.py:543|controls|t.dialog（表示部品）|—|id='native-export-dialog'、aria_label='Markdown書き出し'|—|
|native_table_ui.py:544|controls|t.p（表示部品）|'先頭シートの表示値を書き出します。数式・結合・罫線・集計・グラフ・他シートは失われます。セル内の改行は空白に置き換えます。元の表は変更しません。'|—|—|
|native_table_ui.py:547|controls|t.textarea|'native-export'|id='native-export'|—|
|native_table_ui.py:548|controls|t.button|'閉じる'|on_click=lambda _: element('native-export-dialog').close()、type='button'|—|
|pages/governance_ui.py:89|access_page|t.p（表示部品）|'自分の申請と担当する申請はありません。'|—|not state['requests']|
|pages/governance_ui.py:94|access_page|t.h2（表示部品）|f'{label}（{len(rows)}件）'|—|rows / (label, rows) in (('自分の承認待ち', pending), ('申請と処理履歴', others))|
|pages/governance_ui.py:114|access_card|t.div（表示部品）|—|classes='panel'|—|
|pages/governance_ui.py:115|access_card|t.h2（表示部品）|row['title']|—|—|
|pages/governance_ui.py:117|access_card|link|'この閲覧承認を開く'|arguments=address('閲覧申請', row['id'])|access_detail_available(row['status'])|
|pages/governance_ui.py:118|access_card|button|'閲覧承認の件名とリンクをコピー'|arguments=copy_link, row['title']|access_detail_available(row['status'])|
|pages/governance_ui.py:119|access_card|t.p（表示部品）|'申請者\u3000' + row['author']|—|—|
|pages/governance_ui.py:122|access_card|t.details（表示部品）|—|classes='access-revocation'、on_focusin=reveal_revocation_focus|row.get('can_revoke')|
|pages/governance_ui.py:123|access_card|t.summary（表示部品）|'閲覧承認の取消'|—|row.get('can_revoke')|
|pages/governance_ui.py:124|access_card|t.p（表示部品）|row['author'] + ' のこの文書に対する閲覧承認を取り消します。'|—|row.get('can_revoke')|
|pages/governance_ui.py:125|access_card|button|'取消を確定'|arguments=revoke, row|row.get('can_revoke')|
|pages/governance_ui.py:127|access_card|t.p（表示部品）|'差戻し理由\u3000' + row['decision']['reason']|—|row.get('decision')|
|pages/governance_ui.py:133|access_card|button|'閲覧申請を取り下げる'|arguments=withdraw_access, row|row['status'] == '承認待ち' and row['author'] == state['me']['subject'] and (not row.get('actions_stale'))|
|pages/governance_ui.py:137|access_card|field|reason_key|arguments='差戻し理由'|row['can_vote']|
|pages/governance_ui.py:138|access_card|t.p（表示部品）|'文字数の上限を確認してください。'|id='validation-for-' + reason_key、classes='required'、hidden=True、data_inline_validation='true'、data_required_hint='文字数の上限を確認してください。'|row['can_vote']|
|pages/governance_ui.py:146|access_card|button|'閲覧を承認'|arguments=vote_access, row|row['can_vote']|
|pages/governance_ui.py:147|access_card|button|'閲覧を差し戻す'|arguments=vote_access, row|row['can_vote']|
|pages/governance_ui.py:152|access_card|button|'再申請'|arguments=apply_access, row['document']|not (row['can_vote']) and row['status'] in ('再申請が必要', '差戻し', '取消済み', '取下げ') and row['author'] == state['me']['subject']|
|pages/governance_ui.py:187|configuration|t.div（表示部品）|—|classes='panel'、data_edit='true'|item is not None|
|pages/governance_ui.py:189|configuration|field|'field-key'|arguments='項目キー（英小文字で始め、英小文字・数字・ハイフンを使用）'|item is not None and 'id' not in item|
|pages/governance_ui.py:194|configuration|field|'field-label'|arguments='項目名', item.get('label', '')、required=True|item is not None|
|pages/governance_ui.py:196|configuration|choices|'field-scope'|arguments='値を表示する相手', [(s, s) for s in scopes]|item is not None|
|pages/governance_ui.py:202|configuration|button|'項目を保存'|arguments=save_field, item|item is not None|
|pages/governance_ui.py:206|configuration|button|'メタデータ項目を追加'|arguments=choose_field, {}|—|
|pages/governance_ui.py:208|configuration|t.div（表示部品）|—|classes='entry'|— / item in state['fields']|
|pages/governance_ui.py:209|configuration|t.span（表示部品）|item['label'] + ' · ' + item['visibility']|—|— / item in state['fields']|
|pages/governance_ui.py:210|configuration|button|item['label'] + 'を設定'|arguments=choose_field, item|— / item in state['fields']|
|pages/governance_ui.py:211|configuration|t.details（表示部品）|—|classes='panel'、data_edit='true'、data_collapse_on_cancel='true'|—|
|pages/governance_ui.py:212|configuration|t.summary（表示部品）|'全体の承認経路'|—|—|
|pages/governance_ui.py:213|configuration|route_input|'publish-order'|arguments='公開承認順', state['policy']['steps']|—|
|pages/governance_ui.py:214|configuration|route_input|'read-order'|arguments='閲覧承認順', state['policy']['access_steps']|—|
|pages/governance_ui.py:216|configuration|button|'全体の経路を保存'|arguments=save_policy|—|
|pages/intake_ui.py:61|draw_failures|document.createElement|'ul'|結果=listing|—|
|pages/intake_ui.py:65|draw_failures|document.createElement|'li'|結果=item、id=f'import-problem-{number}'、textContent=f'{problem.name}：{problem.message}'|— / (number, problem) in enumerate(problems)|
|pages/intake_ui.py:82|draw_failures|document.createElement|'strong'|結果=warning、warning.setAttribute('data-import-warning', '')、textContent='要確認'|— / (index, ids) in descriptions.items()|
|pages/intake_ui.py:117|import_form.refresh|document.createElement|'li'|結果=row、id=f'import-queue-item-{index}'|— / (index, file) in enumerate(files)|
|pages/intake_ui.py:123|import_form.refresh|dom_button|'danger'|結果=action、textContent='外す'、action.setAttribute('aria-label', f'{file.name}（{index + 1}件目）を外す')|— / (index, file) in enumerate(files)|
|pages/intake_ui.py:198|import_form|t.div（表示部品）|—|id='markdown-import'、classes='panel import-zone'、on_dragover=drag、on_dragleave=leave、on_drop=drop、role='group'、aria_label='Markdownと添付の取り込み'|—|
|pages/intake_ui.py:207|import_form|t.h3（表示部品）|'文書の取り込み'|—|—|
|pages/intake_ui.py:208|import_form|t.p（表示部品）|—|classes='import-path'|—|
|pages/intake_ui.py:209|import_form|t.span（表示部品）|'保存先\u3000'|—|—|
|pages/intake_ui.py:210|import_form|t.strong（表示部品）|state['projects'][0]['name']|id='import-destination'、aria_live='polite'|—|
|pages/intake_ui.py:211|import_form|t.p（表示部品）|'Markdownと添付をまとめてドロップ'|classes='drop-prompt'|—|
|pages/intake_ui.py:212|import_form|t.div（表示部品）|—|classes='import-picker'|—|
|pages/intake_ui.py:213|import_form|t.label（表示部品）|'ファイルを選択'|for_='import-files'|—|
|pages/intake_ui.py:214|import_form|t.input|'import-files'|id='import-files'、on_change=choose、type='file'|—|
|pages/intake_ui.py:215|import_form|t.small（表示部品）|'保存前に文書名・本文・添付を確認できます。'|—|—|
|pages/intake_ui.py:216|import_form|t.ul（表示部品）|—|id='import-queue'、on_click=remove、aria_label='選択中のファイル'|—|
|pages/intake_ui.py:217|import_form|t.div（表示部品）|—|id='import-errors'、role='alert'、tabindex='-1'|—|
|pages/intake_ui.py:218|import_form|button|'取り込んで編集'|arguments=apply|—|
|pages/intake_ui.py:233|draw_imported_files|t.fieldset（表示部品）|—|classes='imported-attachments'|—|
|pages/intake_ui.py:234|draw_imported_files|t.legend（表示部品）|'取り込む添付'|—|—|
|pages/intake_ui.py:237|draw_imported_files|t.label（表示部品）|—|for_=f'import-file-{index}'|— / (index, file) in enumerate(intake['files'])|
|pages/intake_ui.py:238|draw_imported_files|t.input|f'import-file-{index}'|checked=True、id=f'import-file-{index}'、type='checkbox'|— / (index, file) in enumerate(intake['files'])|
|pages/intake_ui.py:239|draw_imported_files|t.span（表示部品）|f' {name}（{size:,}バイト）'|—|— / (index, file) in enumerate(intake['files'])|
|pages/manual.py:22|preview|t.figure（表示部品）|—|classes='guide-preview'|—|
|pages/manual.py:23|preview|t.iframe（表示部品）|—|title=page + 'の操作例（閲覧専用）'、src=path + '#preview'、sandbox=''、inert=True、tabindex='-1'、loading='lazy'、referrerpolicy='no-referrer'|—|
|pages/manual.py:32|preview|t.figcaption（表示部品）|—|—|—|
|pages/manual.py:33|preview|t.span（表示部品）|'赤枠が操作する箇所です。'|—|—|
|pages/manual.py:34|preview|t.a|'画面全体を見る'|—|—|
|pages/manual.py:38|login_help|t.details（表示部品）|—|classes='login-guide'|—|
|pages/manual.py:39|login_help|t.summary（表示部品）|'ログイン前の操作ガイド'|—|—|
|pages/manual.py:41|login_help|t.section（表示部品）|—|id='guide-' + cid|— / (key, (cid, text)) in PUBLIC_GUIDES.items()|
|pages/manual.py:42|login_help|t.h2（表示部品）|'ログインする' if key == '100-login' else 'ログインが必要なとき'|—|— / (key, (cid, text)) in PUBLIC_GUIDES.items()|
|pages/manual.py:43|login_help|t.p（表示部品）|text|—|— / (key, (cid, text)) in PUBLIC_GUIDES.items()|
|pages/manual.py:44|login_help|t.small（表示部品）|cid|—|— / (key, (cid, text)) in PUBLIC_GUIDES.items()|
|pages/manual.py:47|login_help|t.div（表示部品）|—|classes='guide-' + mode|— / (key, (cid, text)) in PUBLIC_GUIDES.items() / mode in ('light', 'dark')|
|pages/manual.py:48|login_help|t.a|'操作箇所を見る'|—|— / (key, (cid, text)) in PUBLIC_GUIDES.items() / mode in ('light', 'dark')|
|pages/manual.py:49|login_help|t.span（表示部品）|'\u3000'|—|— / (key, (cid, text)) in PUBLIC_GUIDES.items() / mode in ('light', 'dark')|
|pages/manual.py:50|login_help|t.a|'画面全体を見る'|—|— / (key, (cid, text)) in PUBLIC_GUIDES.items() / mode in ('light', 'dark')|
|pages/manual.py:56|originals|t.div（表示部品）|—|classes='guide-shot guide-' + mode|— / mode in ('light', 'dark')|
|pages/manual.py:59|originals|t.a|—|—|— / mode in ('light', 'dark')|
|pages/manual.py:60|originals|t.img（表示部品）|—|src=prefix + '-original.png'、alt=page + 'の実画面を原寸表示'、loading='lazy'|— / mode in ('light', 'dark')|
|pages/manual.py:61|originals|t.details（表示部品）|—|—|— / mode in ('light', 'dark')|
|pages/manual.py:62|originals|t.summary（表示部品）|'赤枠で操作箇所を見る'|—|— / mode in ('light', 'dark')|
|pages/manual.py:63|originals|t.img（表示部品）|—|src=prefix + '-marked.png'、alt=page + 'の操作箇所'、loading='lazy'|— / mode in ('light', 'dark')|
|pages/manual.py:67|article_link|link|title + ' · ' + cid|arguments=address('操作ガイド', article=cid, term=term)|—|
|pages/manual.py:72|show_operations|t.div（表示部品）|—|data_control=control|— / (control, step, result) in CATALOG['procedures'].get(key, ())|
|pages/manual.py:73|show_operations|t.p（表示部品）|step|—|— / (control, step, result) in CATALOG['procedures'].get(key, ())|
|pages/manual.py:74|show_operations|t.p（表示部品）|result|—|— / (control, step, result) in CATALOG['procedures'].get(key, ())|
|pages/manual.py:78|article|link|'記事の一覧に戻る'|arguments=address('操作ガイド', term=term)|—|
|pages/manual.py:80|article|t.p（表示部品）|'この記事を表示できません。利用できる手順を一覧から選んでください。'|role='status'|cid not in rows|
|pages/manual.py:83|article|t.article（表示部品）|—|id='guide-' + cid、classes='manual-article'|—|
|pages/manual.py:84|article|t.small（表示部品）|'操作ガイド\u3000' + cid|—|—|
|pages/manual.py:85|article|t.h2（表示部品）|row['steps'][0]['title']|—|—|
|pages/manual.py:88|article|t.section（表示部品）|—|data_instruction=step['key']|— / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:90|article|t.h3（表示部品）|f'{n}\u3000' + step['title']|—|len(row['steps']) > 1 / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:91|article|t.strong（表示部品）|'前提'|—|— / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:92|article|t.p（表示部品）|step['role'] + 'として「' + page + '」を開けることを確認します。'|—|— / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:93|article|t.strong（表示部品）|'操作'|—|— / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:94|article|t.p（表示部品）|step['instruction']|—|— / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:96|article|t.div（表示部品）|—|data_procedure=step['key']|step['operation'] / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:97|article|t.strong（表示部品）|'関連する操作と結果'|—|step['operation'] / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:100|article|link|page + 'で操作する'|arguments=address(page)|— / (n, step) in enumerate(row['steps'], 1)|
|pages/manual.py:101|article|t.strong（表示部品）|'操作後の確認'|—|—|
|pages/manual.py:102|article|t.p（表示部品）|row['result']|classes='manual-result'|—|
|pages/manual.py:104|article|t.h3（表示部品）|'関連する手順'|—|(others := related(rows, cid))|
|pages/manual.py:105|article|t.ul（表示部品）|—|—|(others := related(rows, cid))|
|pages/manual.py:107|article|t.li（表示部品）|—|—|(others := related(rows, cid)) / other in others|
|pages/manual.py:119|directory|t.section（表示部品）|—|classes='manual-search'、aria_label='記事を探す'|—|
|pages/manual.py:120|directory|t.label（表示部品）|'操作や条件IDで記事を探す'|for_='manual-search'|—|
|pages/manual.py:121|directory|t.div（表示部品）|—|classes='row'|—|
|pages/manual.py:122|directory|t.input|'manual-search'|id='manual-search'、on_keydown=search、type='search'、value=term|—|
|pages/manual.py:130|directory|view_button|'記事を検索'|on_click=search|—|
|pages/manual.py:132|directory|link|'検索条件を解除'|arguments=address('操作ガイド')|term|
|pages/manual.py:134|directory|t.details（表示部品）|—|open=bool(term)|—|
|pages/manual.py:135|directory|t.summary（表示部品）|f'該当する記事\u3000{len(hits)}件' if term else f'条件別の記事をすべて見る\u3000{len(hits)}件'|—|—|
|pages/manual.py:137|directory|t.p（表示部品）|'条件に合う記事がありません。別の語句で検索してください。'|role='status'|not hits|
|pages/manual.py:138|directory|t.ul（表示部品）|—|classes='manual-list'|—|
|pages/manual.py:140|directory|t.li（表示部品）|—|—|— / cid in hits|
|pages/manual.py:152|guides|t.section（表示部品）|—|aria_label='利用できる画面'|—|
|pages/manual.py:153|guides|t.h2（表示部品）|'画面から探す'|—|—|
|pages/manual.py:154|guides|t.div（表示部品）|—|classes='row manual-screens'|—|
|pages/manual.py:156|guides|link|page|arguments=address(page)|— / page in screens|
|pages/manual.py:157|guides|t.section（表示部品）|—|aria_label='クイックスタート'|—|
|pages/manual.py:158|guides|t.h2（表示部品）|'役割ごとのはじめ方'|—|—|
|pages/manual.py:159|guides|t.div（表示部品）|—|classes='manual-start'|—|
|pages/manual.py:161|guides|t.div（表示部品）|—|—|— / (role, starts) in quick_start(rows, visible)|
|pages/manual.py:162|guides|t.h3（表示部品）|role + 'の手順'|—|— / (role, starts) in quick_start(rows, visible)|
|pages/manual.py:163|guides|t.ol（表示部品）|—|—|— / (role, starts) in quick_start(rows, visible)|
|pages/manual.py:165|guides|t.li（表示部品）|—|—|— / (role, starts) in quick_start(rows, visible) / (cid, title) in starts|
|pages/manual.py:167|guides|t.details（表示部品）|—|classes='panel'、id='manual-operations'|—|
|pages/manual.py:168|guides|t.summary（表示部品）|'操作名から手順と結果を確認する'|—|—|
|pages/manual.py:172|guides|t.details（表示部品）|—|classes='panel'、data_procedure=key|(actions := CATALOG['procedures'].get(key)) / (role, steps) in visible.items() / (page, key, _) in steps|
|pages/manual.py:174|guides|t.summary（表示部品）|role + '／' + page + '\u3000' + labels|—|(actions := CATALOG['procedures'].get(key)) / (role, steps) in visible.items() / (page, key, _) in steps|
|pages/manual.py:176|guides|link|page + 'を開く'|arguments=address(page)|(actions := CATALOG['procedures'].get(key)) / (role, steps) in visible.items() / (page, key, _) in steps|
|pages/manual.py:177|guides|t.h2（表示部品）|'画面を見ながら操作する'|—|—|
|pages/manual.py:179|guides|t.details（表示部品）|—|classes='panel'、open=role == state.get('guide_role')|— / (role, steps) in visible.items()|
|pages/manual.py:180|guides|t.summary（表示部品）|role|—|— / (role, steps) in visible.items()|
|pages/manual.py:181|guides|t.ol（表示部品）|—|—|— / (role, steps) in visible.items()|
|pages/manual.py:183|guides|t.li（表示部品）|—|data_step=key|— / (role, steps) in visible.items() / (page, key, text) in steps|
|pages/manual.py:184|guides|t.p（表示部品）|text|—|— / (role, steps) in visible.items() / (page, key, text) in steps|
|pages/manual.py:186|guides|link|page + 'を開く'|arguments=address(page)|— / (role, steps) in visible.items() / (page, key, text) in steps|
|pages/office_ui.py:68|document_controls.control|edit_button|label|on_click=lambda e: asyncio.ensure_future(download(e.currentTarget, action))|—|
|pages/office_ui.py:69|document_controls.control|t.span（表示部品）|—|role='status'|—|
|pages/office_ui.py:342|suggestions|add(li)|f"{item['name']}\u3000{item['group']}\u3000{note}"|—|— / item in matches[:30]|
|pages/office_ui.py:442|update|add(optgroup)|—|—|'commands' in result and not preserve and label not in groups / (kind, op) in self.commands.items()|
|pages/office_ui.py:465|public|add(p)|preview['loss']|—|—|
|pages/office_ui.py:467|public|add(p)|f"本文全体で未解決の指摘 {review['unresolved']}件、未処理の変更 {review['pending']}件。履歴は配布しません。"|—|(review := preview.get('review'))|
|pages/office_ui.py:472|public|add(small)|f"対象 {preview['selected']:,}件\u3000原本 {preview['total']:,}件"|—|—|
|pages/office_ui.py:474|public|add(p)|'除外する部品\u3000' + '、'.join(preview['excluded_parts'])|—|preview['excluded_parts']|
|pages/office_ui.py:476|public|add(h4)|section['heading']|—|— / section in preview['sections']|
|pages/office_ui.py:477|public|add(pre)|section['text']|—|— / section in preview['sections']|
|pages/office_ui.py:543|result|add(img)|—|—|not (action in {'original', 'editable'}) and not (action == 'preview') and action == 'analyze' and 'image' in data and payload['change']['kind'] == 'mathPicture'|
|pages/office_ui.py:549|result|add(canvas)|—|—|not (action in {'original', 'editable'}) and not (action == 'preview') and action == 'analyze' and 'chart' in data and payload['change']['kind'] == 'chartData'|
|pages/office_ui.py:715|controls|t.details（表示部品）|—|id='office-panel'、classes='office-panel'、on_toggle=self.toggle、on_keydown=self.shortcut、data_context=self.token、data_active='false'、data_pending='false'、data_saving='false'、data_receipt=''|—|
|pages/office_ui.py:726|controls|t.summary（表示部品）|'Excel ブック・Word 文書を編集'|—|—|
|pages/office_ui.py:727|controls|t.p（表示部品）|—|id='office-status'、role='status'、aria_live='polite'|—|
|pages/office_ui.py:728|controls|edit_button|'未送信の操作を再試行'|id='office-retry'、on_click=self.action('retry')、hidden=True|—|
|pages/office_ui.py:730|controls|t.div（表示部品）|—|id='office-editor'、hidden=True|—|
|pages/reader.py:39|cover_image|t.figure（表示部品）|—|classes='reader-cover'、aria_label='文書のカバー'|(cover := doc.get('cover'))|
|pages/reader.py:40|cover_image|t.p（表示部品）|'カバー画像を読み込んでいます…'|role='status'、classes='muted'|(cover := doc.get('cover'))|
|pages/reader.py:41|cover_image|t.img（表示部品）|—|id='reader-cover-' + doc['id']、alt=''、width=cover['width']、height=cover['height']、hidden=True|(cover := doc.get('cover'))|
|pages/reader.py:195|drawer_controls|t.div（表示部品）|—|classes='reader-drawer-launchers'|—|
|pages/reader.py:197|drawer_controls|view_button|label|id='reader-open-' + kind、aria_label=label + 'を開く'、aria_haspopup='dialog'、aria_expanded='false'、aria_controls='reader-drawer'、on_click=lambda _, name=kind: open_drawer(state, doc, name)|— / (kind, label) in (('toc', '目次'), ('ai', 'AI'))|
|pages/reader.py:208|drawer_controls|view_button|'添付'|id='reader-open-files'、aria_label='添付ファイルへ移動'、aria_controls='reader-side'、on_click=lambda _: reveal_attachments()|doc.get('attachments')|
|pages/reader.py:219|reader|t.div（表示部品）|—|classes='reading-layout'|—|
|pages/reader.py:220|reader|t.div（表示部品）|—|classes='reading reader-card'|—|
|pages/reader.py:222|reader|t.h1（表示部品）|doc['title']|—|—|
|pages/reader.py:223|reader|t.div（表示部品）|—|classes='row reader-metadata'|—|
|pages/reader.py:224|reader|t.span（表示部品）|doc['status']|classes='badge reader-status'|—|
|pages/reader.py:227|reader|t.small（表示部品）|f"第{doc['number']}版 · 現行 · {publication}"|—|—|
|pages/reader.py:228|reader|t.small（表示部品）|'作成者：' + doc['author']|—|—|
|pages/reader.py:229|reader|t.div（表示部品）|—|classes='row view-modes'、aria_label='本文の表示形式'、role='group'|—|
|pages/reader.py:230|reader|view_button|'プレビュー'|id='view-preview'、aria_pressed='true'、aria_controls='reading-preview'、on_click=lambda _: switch_mode(False)|—|
|pages/reader.py:238|reader|view_button|'原文'|id='view-source'、aria_pressed='false'、aria_controls='reading-source'、on_click=lambda _: switch_mode(True)|—|
|pages/reader.py:247|reader|t.div（表示部品）|—|id='reading-preview'|—|
|pages/reader.py:249|reader|t.div（表示部品）|—|id='reading-source'、hidden=True|—|
|pages/reader.py:251|reader|t.pre（表示部品）|—|classes='source-section'、data_source_section=index|— / (index, section) in enumerate(doc['sections'])|
|pages/reader.py:252|reader|t.code（表示部品）|'## ' + section['heading'] + '\n' + section['text']|—|— / (index, section) in enumerate(doc['sections'])|
|pages/reader.py:253|reader|t.aside（表示部品）|—|id='reader-side'、classes='reading-side'、aria_label='文書の補助情報'|—|
|pages/reader.py:257|reader|t.details（表示部品）|—|id='reader-panel-toc'、classes='reading-toc panel'、open=not narrow|—|
|pages/reader.py:258|reader|t.summary（表示部品）|'目次'|—|—|
|pages/reader.py:259|reader|t.nav（表示部品）|—|aria_label='文書の目次'|—|
|pages/reader.py:261|reader|view_button|section['heading']|on_click=lambda _, n=index: choose_heading(state, n)|— / (index, section) in enumerate(doc['sections'])|
|pages/reader.py:269|reader|t.dialog（表示部品）|—|id='reader-drawer'、aria_labelledby='reader-drawer-title'、on_cancel=lambda e: close_reader_key(e, state)|—|
|pages/reader.py:272|reader|t.div（表示部品）|—|classes='row reader-drawer-heading'|—|
|pages/reader.py:273|reader|t.h2（表示部品）|—|id='reader-drawer-title'|—|
|pages/reader.py:274|reader|view_button|'本文に戻る'|id='reader-drawer-close'、on_click=lambda _: close_drawer(state)|—|
|pages/reader.py:275|reader|t.p（表示部品）|—|id='reader-drawer-status'、role='status'、data_operation_status=True、hidden=True|—|
|pages/review_ui.py:50|clear_denied_candidates|document.createElement|'option'|結果=empty、value=''、textContent='根拠の候補を再取得してください'|— / (i, _check) in enumerate(rule['checks'])|
|pages/review_ui.py:97|verdict|t.div（表示部品）|—|classes='panel'、id='review-result'|—|
|pages/review_ui.py:98|verdict|t.h2（表示部品）|result['verdict']|—|—|
|pages/review_ui.py:99|verdict|t.p（表示部品）|'レビューID\u3000' + result['id']|—|—|
|pages/review_ui.py:101|verdict|t.strong（表示部品）|row['check']|—|— / row in result['trace']|
|pages/review_ui.py:102|verdict|t.small（表示部品）|'\u3000観点ID ' + row['criterion_id']|—|— / row in result['trace']|
|pages/review_ui.py:104|verdict|t.p（表示部品）|('適合' if fact['holds'] else '不適合') + f" · §{fact['section']} {fact['heading']}\n" + fact['quote']|classes='quote'|(fact := row['evidence']) / row in result['trace']|
|pages/review_ui.py:110|verdict|t.small（表示部品）|f"文書 {fact['document']} ／ 版 {fact['revision']}"|—|(fact := row['evidence']) / row in result['trace']|
|pages/review_ui.py:112|verdict|t.p（表示部品）|'確認済みの根拠がありません。'|—|not ((fact := row['evidence'])) / row in result['trace']|
|pages/review_ui.py:131|fact_requirement|document.createElement|'span'|結果=marker、className='required'、title='必須'、marker.setAttribute('aria-hidden', 'true')、textContent='* '|required and (not marker) / (key, control) in (('source', source), ('quote', quote))|
|pages/review_ui.py:147|reviews|t.h2（表示部品）|rule['title']|—|(rule := state['view'])|
|pages/review_ui.py:150|reviews|t.div（表示部品）|—|data_edit='true'、**dirty|(rule := state['view'])|
|pages/review_ui.py:151|reviews|button|'根拠の候補を再取得'|arguments=refresh_candidates, rule|(rule := state['view'])|
|pages/review_ui.py:155|reviews|t.div（表示部品）|—|classes='panel'、on_change=lambda e, n=i: fact_requirement(e, n)|(rule := state['view']) / (i, check) in enumerate(rule['checks'])|
|pages/review_ui.py:156|reviews|t.h3（表示部品）|check|—|(rule := state['view']) / (i, check) in enumerate(rule['checks'])|
|pages/review_ui.py:158|reviews|choices|f'source-{i}'|arguments='参照する節', [(str(j), f"{h['title']} · 第{h['number']}版 §{h['section']}") for j, h in enumerate(hits)]、required=required|(rule := state['view']) / (i, check) in enumerate(rule['checks'])|
|pages/review_ui.py:169|reviews|t.details（表示部品）|—|data_review_candidate='true'|(rule := state['view']) / (i, check) in enumerate(rule['checks']) / (j, h) in enumerate(hits)|
|pages/review_ui.py:170|reviews|t.summary（表示部品）|f"{h['title']} · {h['heading']}"|—|(rule := state['view']) / (i, check) in enumerate(rule['checks']) / (j, h) in enumerate(hits)|
|pages/review_ui.py:171|reviews|t.p（表示部品）|h['text']|—|(rule := state['view']) / (i, check) in enumerate(rule['checks']) / (j, h) in enumerate(hits)|
|pages/review_ui.py:172|reviews|field|f'quote-{i}'|arguments='判断に使う原文の引用', entered['quote']、required=required|(rule := state['view']) / (i, check) in enumerate(rule['checks'])|
|pages/review_ui.py:181|reviews|choices|f'truth-{i}'|arguments='レビュー担当者の確認', [('?', '根拠不足'), ('yes', '適合'), ('no', '不適合')]|(rule := state['view']) / (i, check) in enumerate(rule['checks'])|
|pages/review_ui.py:187|reviews|button|'判定を確定'|arguments=evaluate, rule|(rule := state['view'])|
|pages/review_ui.py:191|reviews|t.details（表示部品）|—|classes='panel'、data_edit='true'、data_collapse_on_cancel='true'|—|
|pages/review_ui.py:192|reviews|t.summary（表示部品）|'レビュー規程を提案'|—|—|
|pages/review_ui.py:193|reviews|field|'rule-title'|arguments='規程名'、required=True|—|
|pages/review_ui.py:194|reviews|choices|'rule-project'|arguments='担当プロジェクト', [(g['id'], g['name']) for g in state['projects']]、required=True|—|
|pages/review_ui.py:197|reviews|field|'checks'|arguments='満たすべき観点（1行に1件）'、required=True|—|
|pages/review_ui.py:198|reviews|button|'承認を依頼'|arguments=propose|—|
|pages/review_ui.py:199|reviews|t.details（表示部品）|—|classes='panel'|—|
|pages/review_ui.py:200|reviews|t.summary（表示部品）|'過去の判定を再現'|—|—|
|pages/review_ui.py:201|reviews|field|'review-id'|arguments='レビューID'、required=True|—|
|pages/review_ui.py:202|reviews|button|'再現する'|arguments=replay|—|
|pages/review_ui.py:204|reviews|t.div（表示部品）|—|classes='entry'|— / rule in state['rules']|
|pages/review_ui.py:205|reviews|t.strong（表示部品）|rule['title']|—|— / rule in state['rules']|
|pages/review_ui.py:210|reviews|button|'観点を確認'|arguments=prepare, rule|rule['approved_by'] / rule in state['rules']|
|pages/review_ui.py:212|reviews|button|'規程を承認'|arguments=approve, rule['id']|not (rule['approved_by']) and rule['author'] != state['me']['subject'] / rule in state['rules']|
|pages/workspace.py:180|preview.append|document.createElement|tag|結果=node、textContent=text|—|
|pages/workspace.py:192|preview.append_piece|document.createElement|'mark' if kind == 'strong_mark' else kind|結果=child|—|
|pages/workspace.py:195|preview.append_piece|document.createElement|'strong'|結果=strong|kind == 'strong_mark'|
|pages/workspace.py:224|preview.draw_text|document.createElement|'div'|結果=wrapper、className='table-scroll'、tabIndex=0|tag == 'table' / (tag, entries) in blocks(source)|
|pages/workspace.py:227|preview.draw_text|document.createElement|'table'|結果=table|tag == 'table' / (tag, entries) in blocks(source)|
|pages/workspace.py:231|preview.draw_text|document.createElement|'tr'|結果=tr|tag == 'table' / (tag, entries) in blocks(source) / (i, row) in enumerate(entries)|
|pages/workspace.py:234|preview.draw_text|document.createElement|'td' if i else 'th'|結果=td|tag == 'table' / (tag, entries) in blocks(source) / (i, row) in enumerate(entries) / cell in row|
|pages/workspace.py:241|preview.draw_text|document.createElement|tag|結果=node|— / (tag, entries) in blocks(source)|
|pages/workspace.py:244|preview.draw_text|document.createElement|'li'|結果=parent|tag in ('ul', 'ol') / (tag, entries) in blocks(source) / pieces in entries if tag in ('ul', 'ol') else [entries]|
|pages/workspace.py:258|preview|document.createElement|'div'|結果=block、className='native-preview'|— / section in draft / (start, end, identifier, is_chart) in all_locations(section['text']) if tables or charts else []|
|pages/workspace.py:285|refresh_cover|document.createElement|'option'|結果=option、value=name、textContent=name if name in items else name + '（添付を引き継いでください）' if name else '指定なし'|— / name in ['', *items, *([chosen] if chosen and chosen not in items else [])]|
|pages/workspace.py:299|cover_picker|t.p（表示部品）|'この版のPNG添付をカバーにできます（250 KB以内）。'|id='cover-guidance'、classes='muted'|—|
|pages/workspace.py:300|cover_picker|t.label（表示部品）|'カバー画像'|for_='cover-attachment'|—|
|pages/workspace.py:301|cover_picker|t.select|'cover-attachment'|id='cover-attachment'、on_focus=refresh_cover|—|
|pages/workspace.py:303|cover_picker|t.option（表示部品）|name or '指定なし'|value=name、selected=name == chosen|— / name in ['', *names]|
|pages/workspace.py:577|submission_controls|view_button|'公開申請へ' if plan else '公開へ'|classes='primary'、on_click=open_submission|—|
|pages/workspace.py:578|submission_controls|t.dialog（表示部品）|—|id='publication-submit'、aria_label='公開内容を確認'、on_cancel=block_submission_cancel|—|
|pages/workspace.py:579|submission_controls|t.h2（表示部品）|'公開承認の申請' if plan else '即時公開の確認'|—|—|
|pages/workspace.py:580|submission_controls|t.p（表示部品）|—|id='submission-title'|—|
|pages/workspace.py:581|submission_controls|t.p（表示部品）|f"対象：第{doc['settings']['sequence'] + 1}版"|—|—|
|pages/workspace.py:583|submission_controls|t.h3（表示部品）|'承認経路'|—|plan|
|pages/workspace.py:584|submission_controls|t.ol（表示部品）|—|—|plan|
|pages/workspace.py:586|submission_controls|t.li（表示部品）|stage|—|plan / stage in plan|
|pages/workspace.py:588|submission_controls|t.p（表示部品）|'この文書は承認なしで公開し、閲覧できる人にすぐ反映します。'|—|not (plan)|
|pages/workspace.py:589|submission_controls|t.p（表示部品）|—|id='submission-status'、role='status'、tabindex=-1、data_operation_status=True、hidden=True|—|
|pages/workspace.py:590|submission_controls|t.div（表示部品）|—|classes='row'|—|
|pages/workspace.py:591|submission_controls|view_button|'キャンセル'|id='submission-cancel'、on_click=close_submission|—|
|pages/workspace.py:592|submission_controls|button|'申請する' if plan else '即時公開する'|arguments=confirm_submission|—|
|pages/workspace.py:715|draw_inline_links.render|t.a|—|—|link_kind == 'external' / (label, link_kind, target, (first, last)) in parts|
|pages/workspace.py:723|draw_inline_links.render|button|display|arguments=download, doc['document']|not (link_kind == 'external') and work / (label, link_kind, target, (first, last)) in parts|
|pages/workspace.py:739|draw_inline_links|t.strong（表示部品）|—|—|kind == 'strong_mark'|
|pages/workspace.py:739|draw_inline_links|t.mark（表示部品）|—|—|kind == 'strong_mark'|
|pages/workspace.py:742|draw_inline_links|getattr(t, kind)（表示部品）|—|—|not (kind == 'strong_mark') and kind != 'span'|
|pages/workspace.py:758|draw_body_section|t.div（表示部品）|—|classes='table-scroll'、tabindex='0'|tag == 'table' / (tag, entries, source) in source_blocks(section['text'])|
|pages/workspace.py:758|draw_body_section|t.table（表示部品）|—|—|tag == 'table' / (tag, entries, source) in source_blocks(section['text'])|
|pages/workspace.py:760|draw_body_section|t.tr（表示部品）|—|—|tag == 'table' / (tag, entries, source) in source_blocks(section['text']) / (j, (row, raw)) in enumerate(zip(entries, source, strict=True))|
|pages/workspace.py:762|draw_body_section|t.td（表示部品）|—|—|tag == 'table' and j / (tag, entries, source) in source_blocks(section['text']) / (j, (row, raw)) in enumerate(zip(entries, source, strict=True)) / (cell, bounds) in zip(row, table_quotes(raw, excerpt), strict=True)|
|pages/workspace.py:762|draw_body_section|t.th（表示部品）|—|scope='col'|tag == 'table' and not (j) / (tag, entries, source) in source_blocks(section['text']) / (j, (row, raw)) in enumerate(zip(entries, source, strict=True)) / (cell, bounds) in zip(row, table_quotes(raw, excerpt), strict=True)|
|pages/workspace.py:765|draw_body_section|getattr(t, tag)（表示部品）|—|—|— / (tag, entries, source) in source_blocks(section['text'])|
|pages/workspace.py:768|draw_body_section|t.li（表示部品）|—|—|tag in ('ol', 'ul') / (tag, entries, source) in source_blocks(section['text']) / (pieces, raw) in zip(entries, source, strict=True)|
|pages/workspace.py:778|content|t.h2（表示部品）|doc['title']|—|work and doc['title']|
|pages/workspace.py:780|content|t.p（表示部品）|' · '.join(doc['metadata'].values())|—|doc.get('metadata')|
|pages/workspace.py:782|content|t.small（表示部品）|f"第{doc['number']}版 · {doc['created'][:10]}"|—|show_revision and doc.get('id')|
|pages/workspace.py:786|content|t.section（表示部品）|—|classes='reader-section citation-selected' if targeted else 'reader-section'、**attrs|— / (i, section) in enumerate(doc['sections'], 1)|
|pages/workspace.py:787|content|t.h3（表示部品）|f"§{i} {section['heading']}"|—|— / (i, section) in enumerate(doc['sections'], 1)|
|pages/workspace.py:789|content|t.p（表示部品）|'引用した節'|classes='badge'|targeted / (i, section) in enumerate(doc['sections'], 1)|
|pages/workspace.py:793|content|t.pre（表示部品）|section['text']|classes='office-excerpt'|doc.get('office') and i > len(doc['sections']) - doc['office']['count'] / (i, section) in enumerate(doc['sections'], 1)|
|pages/workspace.py:869|reader_attachment_button|edit_button|inline_label or '添付 · ' + name|render_label=render_label、**attrs|—|
|pages/workspace.py:870|reader_attachment_button|t.small（表示部品）|—|classes='reader-file-status'、data_reader_attachment=name、data_file_transfer='idle'、hidden=True、aria_hidden='true'|—|
|pages/workspace.py:881|attachment_list|t.h3（表示部品）|'添付ファイル'|—|doc['attachments']|
|pages/workspace.py:884|attachment_list|t.div（表示部品）|—|classes='reader-file'|— / name in doc['attachments']|
|pages/workspace.py:886|attachment_list|t.p（表示部品）|f"{item['media_type']} · {item['size']:,} バイト"|classes='reader-file-meta muted'|(item := details.get(name)) / name in doc['attachments']|
|pages/workspace.py:888|attachment_list|button|'添付 · ' + name|arguments=download, doc['document']|work / name in doc['attachments']|
|pages/workspace.py:942|try_approval_route.line|document.createElement|'p'|結果=node、textContent=label + '：'|steps and steps[0].startswith('plan:')|
|pages/workspace.py:945|try_approval_route.line|document.createElement|'div'|結果=diagram、className='approval-graph'|steps and steps[0].startswith('plan:')|
|pages/workspace.py:950|try_approval_route.line|document.createElement|'p'|結果=node、textContent=label + '：' + (' → '.join((labels.get(step, step.removeprefix('person/')) for step in steps)) if steps else '承認段階なし')|—|
|pages/workspace.py:968|try_approval_route|document.createElement|'p'|結果=block、className='error'、textContent='承認できる担当者がいない段階：' + '、'.join(route[name])|route.get(name) / (key, label) in (('saved', '現在の設定'), ('candidate', '次回申請（未保存の条件）')) / name in ('publication_blocked', 'access_blocked')|
|pages/workspace.py:972|try_approval_route|document.createElement|'p'|結果=node、textContent=label + '・申請者の範囲：' + ('対象外' if not route['audience'] else '編集者' if route['editor'] else '閲覧対象者')|— / (key, label) in (('saved', '現在の設定'), ('candidate', '次回申請（未保存の条件）'))|
|pages/workspace.py:979|try_approval_route|document.createElement|'p'|結果=node、textContent=label + '・閲覧方式：' + ('申請制' if route['requires_access'] else '直接閲覧')|— / (key, label) in (('saved', '現在の設定'), ('candidate', '次回申請（未保存の条件）'))|
|pages/workspace.py:986|try_approval_route|document.createElement|'p'|結果=node、textContent=label + '：なし'|not ((pending := result[key])) / (key, label) in (('pending_publication', '進行中の公開申請'), ('pending_access', '進行中の閲覧申請'))|
|pages/workspace.py:1000|approval_preview_controls|t.details（表示部品）|—|on_input=clear_approval_preview|—|
|pages/workspace.py:1001|approval_preview_controls|t.summary（表示部品）|'承認経路の試行'|—|—|
|pages/workspace.py:1002|approval_preview_controls|field|'approval-preview-applicant'|arguments='試行する申請者ID', state['me']['subject']、disabled=not state['me']['admin']|—|
|pages/workspace.py:1009|approval_preview_controls|t.p（表示部品）|'現在の設定と未保存の条件を比べます。申請者本人または管理者が試行できます。'|—|—|
|pages/workspace.py:1010|approval_preview_controls|view_button|'保存せず承認経路を試行'|on_click=try_route|—|
|pages/workspace.py:1011|approval_preview_controls|t.div（表示部品）|—|id='approval-preview-result'、role='status'|—|
|pages/workspace.py:1018|restrictions|choices|'viewers'|arguments='閲覧できる部署・プロジェクト（未選択は上位設定を継承）', options|—|
|pages/workspace.py:1025|restrictions|route_input|'step-order'|arguments='公開承認順', doc.get('steps', [])|—|
|pages/workspace.py:1026|restrictions|route_input|'access-order'|arguments='閲覧承認順', doc.get('access_steps', [])|—|
|pages/workspace.py:1029|restrictions|choices|'read-mode'|arguments='閲覧方法（上位の承認経路は常に適用）', [('直接閲覧', '直接閲覧'), ('申請制', '申請制')]|document_settings|
|pages/workspace.py:1043|edit_page|t.div（表示部品）|—|classes='publication-workspace'|doc and doc.get('id')|
|pages/workspace.py:1044|edit_page|t.section（表示部品）|—|classes='panel'、aria_label='申請版の内容'|doc and doc.get('id')|
|pages/workspace.py:1047|edit_page|t.aside（表示部品）|—|classes='panel'、aria_label='承認状況'|doc and doc.get('id')|
|pages/workspace.py:1048|edit_page|t.h2（表示部品）|'承認状況'|—|doc and doc.get('id')|
|pages/workspace.py:1053|edit_page|button|'公開承認の件名とリンクをコピー'|arguments=copy_link, doc['title']|doc and doc.get('id') and (progress := doc.get('progress'))|
|pages/workspace.py:1062|edit_page|t.p（表示部品）|'差戻し理由\u3000' + doc['decision']['reason']|—|doc and doc.get('id') and doc.get('decision')|
|pages/workspace.py:1069|edit_page|button|'公開申請を取り下げる'|arguments=withdraw_submission, doc|doc and doc.get('id') and doc['author'] == state['me']['subject'] and doc['status'] == '承認待ち' and doc.get('editable') and (not doc.get('actions_stale'))|
|pages/workspace.py:1074|edit_page|field|'vote-reason'|arguments='差戻し理由'|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|pages/workspace.py:1075|edit_page|t.small（表示部品）|'差し戻す場合だけ入力してください。'|—|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|pages/workspace.py:1076|edit_page|t.p（表示部品）|'差し戻し理由を入力してください。'|id='validation-for-vote-reason'、classes='required'、hidden=True、data_inline_validation='true'、data_required_hint='差し戻し理由を入力してください。'|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|pages/workspace.py:1084|edit_page|t.div（表示部品）|—|classes='row'|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|pages/workspace.py:1085|edit_page|button|'この版を承認'|arguments=vote, True|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|pages/workspace.py:1086|edit_page|button|'差し戻す'|arguments=vote, False|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|pages/workspace.py:1090|edit_page|button|'公開履歴を確認'|arguments=show_versions, settings_doc['id']|doc and settings_doc['published']|
|pages/workspace.py:1095|edit_page|t.p（表示部品）|f"第{version['number']}版\u3000" + label + '\u3000' + version['title'] + '\u3000' + (version['reason'] or '改訂理由なし')|—|doc and settings_doc['published'] / version in state.get('versions') or []|
|pages/workspace.py:1103|edit_page|button|'この公開版の内容を確認'|arguments=show_archived_version, settings_doc['id']|doc and settings_doc['published'] / version in state.get('versions') or []|
|pages/workspace.py:1106|edit_page|t.section（表示部品）|—|aria_label='公開履歴の固定版'、data_archive_revision=archived['id']|doc and settings_doc['published'] and archived and archived['document'] == settings_doc['id']|
|pages/workspace.py:1107|edit_page|t.h3（表示部品）|'公開履歴の固定版（編集・再計算なし）'|—|doc and settings_doc['published'] and archived and archived['document'] == settings_doc['id']|
|pages/workspace.py:1110|edit_page|t.p（表示部品）|'通常の改訂では閲覧権を維持します。掲載停止や閲覧範囲変更後は再承認が必要です。'|—|doc and settings_doc['published'] and doc.get('can_configure')|
|pages/workspace.py:1115|edit_page|button|action|arguments=change_publication, settings_doc|doc and settings_doc['published'] and doc.get('can_configure') / action in ('再公開' if settings_doc.get('paused') else '掲載停止', '受付再開' if settings_doc.get('closed') else '受付停止')|
|pages/workspace.py:1123|edit_page|t.p（表示部品）|'公開版の更新後は差分を確認してから提出してください。'|—|doc and state.get('personal')|
|pages/workspace.py:1124|edit_page|button|'自分の作業を読み込む'|arguments=load_personal|doc and state.get('personal')|
|pages/workspace.py:1129|edit_page|t.div（表示部品）|—|classes='panel'、on_input=preview、on_change=refresh_cover、data_edit='true'、**editor_attrs|doc|
|pages/workspace.py:1130|edit_page|field|'title'|arguments='文書名', saved.get('title') or intake.get('title', doc['title'])、required=TITLE_REQUIRED|doc|
|pages/workspace.py:1138|edit_page|field|'body'|arguments='本文（各節を「## 見出し」で開始）', saved.get('text') or intake.get('body') or source_with_markers(office_ui.editable_sections(doc), native) or '## 概要\n'、required=BODY_REQUIRED|doc|
|pages/workspace.py:1161|edit_page|choices|'doc-metadata'|arguments='文書のメタデータ', tags|doc|
|pages/workspace.py:1163|edit_page|edit_button|'本文から分類候補を選択'|on_click=suggest_metadata|doc and tags|
|pages/workspace.py:1164|edit_page|t.p（表示部品）|—|id='suggestion-result'、role='status'|doc and tags|
|pages/workspace.py:1165|edit_page|t.details（表示部品）|—|on_toggle=preview|doc|
|pages/workspace.py:1166|edit_page|t.summary（表示部品）|'保存前のプレビュー'|id='preview'|doc|
|pages/workspace.py:1167|edit_page|t.div（表示部品）|—|id='preview-content'|doc|
|pages/workspace.py:1169|edit_page|t.h4（表示部品）|'公開申請の承認経路' if plan else '公開方法'|—|doc and (plan := doc.get('publication_plan')) is not None|
|pages/workspace.py:1171|edit_page|t.ol（表示部品）|—|—|doc and (plan := doc.get('publication_plan')) is not None and plan|
|pages/workspace.py:1173|edit_page|t.li（表示部品）|stage|—|doc and (plan := doc.get('publication_plan')) is not None and plan / stage in plan|
|pages/workspace.py:1175|edit_page|t.p（表示部品）|'「公開へ」から確定すると、承認なしですぐに公開されます。下書き保存では公開されません。'|—|doc and (plan := doc.get('publication_plan')) is not None and not (plan)|
|pages/workspace.py:1181|edit_page|choices|'keep-files'|arguments='引き継ぐ添付', [(name, name) for name in names]|doc|
|pages/workspace.py:1183|edit_page|t.label（表示部品）|'追加する添付'|for_='files'|doc|
|pages/workspace.py:1184|edit_page|t.input|'files'|id='files'、type='file'|doc|
|pages/workspace.py:1186|edit_page|field|'revision-reason'|arguments='改訂理由', saved.get('reason') or ''|doc|
|pages/workspace.py:1187|edit_page|t.p（表示部品）|'下書きは自分だけに保存され、公開版や承認中の版は変わりません。'|—|doc|
|pages/workspace.py:1188|edit_page|button|'下書きを保存'|arguments=keep_personal|doc|
|pages/workspace.py:1192|edit_page|t.details（表示部品）|—|id='document-settings'、data_edit='true'、on_input=update_summary|doc|
|pages/workspace.py:1193|edit_page|t.summary（表示部品）|condition_summary(settings_doc)|—|doc|
|pages/workspace.py:1195|edit_page|button|'条件を更新'|arguments=settings|doc|
|pages/workspace.py:1200|edit_page|t.details（表示部品）|—|classes='panel create'、data_edit='true'、on_change=update_destination|state['projects']|
|pages/workspace.py:1201|edit_page|t.summary（表示部品）|'文書を作成'|—|state['projects']|
|pages/workspace.py:1202|edit_page|choices|'project'|arguments='プロジェクト', [(g['id'], g['name']) for g in state['projects']]、required=True|state['projects']|
|pages/workspace.py:1203|edit_page|t.details（表示部品）|—|on_input=update_summary|state['projects']|
|pages/workspace.py:1204|edit_page|t.summary（表示部品）|condition_summary({})|—|state['projects']|
|pages/workspace.py:1206|edit_page|button|'執筆を始める'|arguments=create_doc, pending_create|state['projects']|
|pages/workspace.py:1220|edit_page|t.h2（表示部品）|f'{heading}（{count}件）'|—|rows / (heading, rows, count) in (('自分が担当する公開承認', pending, pending_count), ('作業版と公開承認の履歴', others, other_count))|
|pages/workspace.py:1222|edit_page|t.div（表示部品）|—|classes='entry'|— / (heading, rows, count) in (('自分が担当する公開承認', pending, pending_count), ('作業版と公開承認の履歴', others, other_count)) / row in rows|
|pages/workspace.py:1223|edit_page|link|row['title']|arguments=address('編集・承認', row['id'])|— / (heading, rows, count) in (('自分が担当する公開承認', pending, pending_count), ('作業版と公開承認の履歴', others, other_count)) / row in rows|
|pages/workspace.py:1224|edit_page|t.small（表示部品）|progress_summary(row.get('progress'))|classes='badge'|— / (heading, rows, count) in (('自分が担当する公開承認', pending, pending_count), ('作業版と公開承認の履歴', others, other_count)) / row in rows|
|pages/workspace.py:1226|edit_page|t.p（表示部品）|'担当する作業版はまだありません。'|—|not state['docs']|
|pages/workspace.py:1227|edit_page|link|'執筆の手順を確認'|arguments=address('操作ガイド', role='執筆する人')|not state['docs']|
|pages/workspace.py:1257|group_kind_changed|document.createElement|'option'|結果=option、value=key、textContent=label|— / (key, label) in choices|
|pages/workspace.py:1366|change_controls|t.div（表示部品）|—|classes='panel organization-change-confirmation'|(item := state.get('change_preview'))|
|pages/workspace.py:1367|change_controls|t.h2（表示部品）|'管理変更の確認'|—|(item := state.get('change_preview'))|
|pages/workspace.py:1368|change_controls|t.p（表示部品）|f"{command['action']}の対象\u3000{command['target']}"|—|(item := state.get('change_preview'))|
|pages/workspace.py:1370|change_controls|t.p（表示部品）|'移管先\u3000' + command['parent']|—|(item := state.get('change_preview')) and command.get('parent')|
|pages/workspace.py:1373|change_controls|t.p（表示部品）|f'{label} {len(values)}件\u3000' + '、'.join(values)|—|(item := state.get('change_preview')) / (field_name, label) in (('groups', '配下組織'), ('documents', '文書'))|
|pages/workspace.py:1375|change_controls|t.p（表示部品）|'既存セッションも次の照会から停止します。再招待だけでは解除されません。'|—|(item := state.get('change_preview')) and command['action'] == '利用停止'|
|pages/workspace.py:1376|change_controls|t.p（表示部品）|f"引継ぎが必要な単独リーダーの組織 {len(impact['sole'])}件\u3000" + '、'.join(impact['sole'])|—|(item := state.get('change_preview')) and command['action'] == '利用停止'|
|pages/workspace.py:1377|change_controls|t.p（表示部品）|f"担当中の問い合わせ {len(impact['tickets'])}件\u3000関連する閲覧申請 {len(impact['pending'])}件"|—|(item := state.get('change_preview')) and command['action'] == '利用停止'|
|pages/workspace.py:1385|change_controls|t.p（表示部品）|f'{label} 未確認' if rows is None else f'{label} {len(rows)}件\u3000' + '、'.join(rows)|—|(item := state.get('change_preview')) and command['action'] == '利用停止' / (key, label) in (('reviews', '担当する公開審査'), ('pending', '関連する閲覧申請のID'), ('grants', '再評価する承認済み閲覧権'), ('admin_possible', 'Cognito管理者属性が未確認の審査候補'))|
|pages/workspace.py:1386|change_controls|t.p（表示部品）|'操作中の管理者：' + (impact.get('admin_retained') or '未確認') + ' は利用を継続します。'|—|(item := state.get('change_preview')) and command['action'] == '利用停止'|
|pages/workspace.py:1388|change_controls|t.p（表示部品）|f"設定・規程からの参照 {impact['references']}件"|—|(item := state.get('change_preview')) and not (command['action'] == '利用停止')|
|pages/workspace.py:1390|change_controls|button|'変更を確定'|arguments=commit_admin_change|(item := state.get('change_preview'))|
|pages/workspace.py:1391|change_controls|button|'変更を取り消す'|arguments=navigate, '組織'|(item := state.get('change_preview'))|
|pages/workspace.py:1393|change_controls|t.details（表示部品）|—|classes='panel'、data_edit='true'、on_change=change_destination|—|
|pages/workspace.py:1394|change_controls|t.summary（表示部品）|'組織と管理権限の変更'|—|—|
|pages/workspace.py:1395|change_controls|choices|'change-action'|arguments='変更内容', [(v, v) for v in ('移管', '削除', '付与', '剥奪', '利用停止')]|—|
|pages/workspace.py:1398|change_controls|field|'change-target'|arguments='対象の組織IDまたは利用者ID', ''、required=True|—|
|pages/workspace.py:1400|change_controls|t.div（表示部品）|—|—|—|
|pages/workspace.py:1401|change_controls|choices|'change-parent'|arguments='移管先部署', [('', '移管先を選択'), *destinations]、required=True|—|
|pages/workspace.py:1402|change_controls|button|'影響範囲を確認'|arguments=preview_admin_change|—|
|pages/workspace.py:1406|membership_table|t.div（表示部品）|—|classes='table-scroll'|—|
|pages/workspace.py:1406|membership_table|t.table（表示部品）|—|—|—|
|pages/workspace.py:1407|membership_table|t.caption（表示部品）|'所属一覧'|—|—|
|pages/workspace.py:1408|membership_table|t.thead（表示部品）|—|—|—|
|pages/workspace.py:1408|membership_table|t.tr（表示部品）|—|—|—|
|pages/workspace.py:1410|membership_table|t.th（表示部品）|label|scope='col'|— / label in ('所属区分', '所属先', '氏名', '表示名', '利用者ID', '役割', '利用状態')|
|pages/workspace.py:1411|membership_table|t.tbody（表示部品）|—|—|—|
|pages/workspace.py:1413|membership_table|t.tr（表示部品）|—|—|— / row in rows|
|pages/workspace.py:1423|membership_table|t.td（表示部品）|row.get(field_name) or '未登録'|—|— / row in rows / field_name in ('membership', 'source', 'name', 'display_name', 'subject', 'role', 'status')|
|pages/workspace.py:1459|organizations|button|'自分のプロフィールを確認'|arguments=load_profile|group is None|
|pages/workspace.py:1461|organizations|button|'確認済みの連絡先を確認'|arguments=load_profile_contact|group is None and (profile := state.get('profile'))|
|pages/workspace.py:1463|organizations|t.p（表示部品）|'連絡先：' + (profile.get('verified_contact') or '未確認')|classes='muted'、id='profile-contact-value'|group is None and (profile := state.get('profile')) and 'contact_status' in profile|
|pages/workspace.py:1468|organizations|t.div（表示部品）|—|classes='panel'、data_edit='true'、id='profile-editor'|group is None and (profile := state.get('profile'))|
|pages/workspace.py:1469|organizations|field|'my-name'|arguments='自分の氏名', profile['name']|group is None and (profile := state.get('profile'))|
|pages/workspace.py:1470|organizations|field|'my-display'|arguments='自分の表示名', profile['display_name']|group is None and (profile := state.get('profile'))|
|pages/workspace.py:1471|organizations|button|'プロフィールを保存'|arguments=save_profile, profile|group is None and (profile := state.get('profile'))|
|pages/workspace.py:1473|organizations|t.div（表示部品）|—|classes='entry'|group is None|
|pages/workspace.py:1474|organizations|t.strong（表示部品）|f"表示できる部署・プロジェクト・属性値\u3000{len(state['groups'])}件"|—|group is None|
|pages/workspace.py:1475|organizations|button|create_label|arguments=choose_group, {}|group is None|
|pages/workspace.py:1478|organizations|t.details（表示部品）|—|classes='panel'、data_edit='true'、data_collapse_on_cancel='true'|group is None and state['me']['admin']|
|pages/workspace.py:1479|organizations|t.summary（表示部品）|'利用者を招待'|—|group is None and state['me']['admin']|
|pages/workspace.py:1480|organizations|field|'invite-email'|arguments='メールアドレス', ''、required=True|group is None and state['me']['admin']|
|pages/workspace.py:1483|organizations|field|'invite-name'|arguments='氏名', ''、required=True|group is None and state['me']['admin']|
|pages/workspace.py:1484|organizations|field|'invite-display_name'|arguments='表示名', ''、required=True|group is None and state['me']['admin']|
|pages/workspace.py:1485|organizations|button|'招待を送る'|arguments=invite_person|group is None and state['me']['admin']|
|pages/workspace.py:1488|organizations|t.div（表示部品）|—|classes='entry'|group is None / g in state['groups']|
|pages/workspace.py:1489|organizations|t.div（表示部品）|—|—|group is None / g in state['groups']|
|pages/workspace.py:1490|organizations|t.strong（表示部品）|g['name']|—|group is None / g in state['groups']|
|pages/workspace.py:1491|organizations|t.p（表示部品）|labels[g['kind']] + ' · ' + g['id']|classes='muted'|group is None / g in state['groups']|
|pages/workspace.py:1493|organizations|button|'所属一覧'|arguments=show_roster, g['id']|group is None and g.get('can_list_members') / g in state['groups']|
|pages/workspace.py:1498|organizations|button|'名簿の前へ'|arguments=show_roster, g['id']|group is None and g.get('can_list_members') and state.get('roster') and state['roster'][0] == g['id'] and offset / g in state['groups']|
|pages/workspace.py:1500|organizations|button|'名簿の次へ'|arguments=show_roster, g['id']|group is None and g.get('can_list_members') and state.get('roster') and state['roster'][0] == g['id'] and len(people) > 20 / g in state['groups']|
|pages/workspace.py:1503|organizations|button|'設定'|arguments=choose_group, g|group is None and state['me']['admin'] or (leads and g['kind'] in ('部署', 'プロジェクト')) / g in state['groups']|
|pages/workspace.py:1505|organizations|t.details（表示部品）|—|—|group is None and not (state['me']['admin'] or (leads and g['kind'] in ('部署', 'プロジェクト'))) and 'members' in g / g in state['groups']|
|pages/workspace.py:1506|organizations|t.summary（表示部品）|'所属を確認'|—|group is None and not (state['me']['admin'] or (leads and g['kind'] in ('部署', 'プロジェクト'))) and 'members' in g / g in state['groups']|
|pages/workspace.py:1507|organizations|t.p（表示部品）|'リーダー\u3000' + '、'.join(g['leaders'])|—|group is None and not (state['me']['admin'] or (leads and g['kind'] in ('部署', 'プロジェクト'))) and 'members' in g / g in state['groups']|
|pages/workspace.py:1508|organizations|t.p（表示部品）|'メンバー\u3000' + ('、'.join(g['members']) or 'なし')|—|group is None and not (state['me']['admin'] or (leads and g['kind'] in ('部署', 'プロジェクト'))) and 'members' in g / g in state['groups']|
|pages/workspace.py:1510|organizations|t.div（表示部品）|—|classes='panel'、data_edit='true'、id='group-settings'|—|
|pages/workspace.py:1518|organizations|t.div（表示部品）|—|on_change=group_kind_changed|—|
|pages/workspace.py:1519|organizations|choices|'kind'|arguments='組織の種別', kinds、disabled=existing、required=True|—|
|pages/workspace.py:1520|organizations|field|'name'|arguments='名称', group.get('name', '')、required=True|—|
|pages/workspace.py:1523|organizations|t.details（表示部品）|—|id='group-dictionary'、hidden=not allowed|state['me']['admin']|
|pages/workspace.py:1524|organizations|t.summary（表示部品）|'分類候補の辞書（部署・プロジェクトを除く）'|—|state['me']['admin']|
|pages/workspace.py:1526|organizations|field|key|arguments=label + '（1行に1語）', '\n'.join(group.get(key, []))、disabled=not allowed|state['me']['admin'] / (key, label) in GROUP_DICTIONARY_FIELDS|
|pages/workspace.py:1538|organizations|choices|'parent'|arguments='上位の部署・属性値', parents、disabled=existing|—|
|pages/workspace.py:1539|organizations|t.p（表示部品）|'種別と上位組織は作成時に確定します。組織の移管は管理変更から行います。' if existing else '選択できる上位組織だけを表示します。'|id='parent-hint'、classes='muted'|—|
|pages/workspace.py:1546|organizations|field|'leaders'|arguments='リーダーの利用者ID（1行に1人）', '\n'.join(group.get('leaders', [state['me']['subject']]))、required=True|—|
|pages/workspace.py:1554|organizations|field|'members'|arguments='メンバーの利用者ID（1行に1人）', '\n'.join(group.get('members', []))|—|
|pages/workspace.py:1561|organizations|t.details（表示部品）|—|on_input=update_summary|—|
|pages/workspace.py:1562|organizations|t.summary（表示部品）|condition_summary(group)|—|—|
|pages/workspace.py:1564|organizations|button|'保存'|arguments=save_group, group|—|
|rich_editor.py:49|add|document.createElement|tag|結果=node|—|
|rich_editor.py:62|append_rich_text|add(strong)|content|—|not (kind == 'span') and kind == 'strong_mark'|
|rich_editor.py:62|append_rich_text|add(mark)|—|—|not (kind == 'span') and kind == 'strong_mark'|
|rich_editor.py:70|render_inline|add(span)|—|data_rich_link=target、title=target|kind == 'link' or kind.startswith('link_') / (kind, content, target) in visual_inline(text)|
|rich_editor.py:133|editable|node.setAttribute（編集可能領域）|'contenteditable'|'true'|—|
|rich_editor.py:198|mount|add(div)|—|data_native_marker=raw、data_rich_block='raw'、tabindex=0|kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1])) / (kind, raw, content) in visual_blocks(source)|
|rich_editor.py:207|mount|add(div)|—|data_chart_editor=chart['id']、data_native_marker=raw、data_rich_block='raw'、tabindex=0|not (kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1]))) and kind == 'raw' and (match := CHART_MARKER.fullmatch(raw)) and (book := form_book()) and (chart := next((item for item in book.get('chart_views', []) if item['id'] == match[1]), None)) / (kind, raw, content) in visual_blocks(source)|
|rich_editor.py:217|mount|add(pre)|raw|aria_label='原文の記法を保持'、data_rich_block=kind、tabindex=0|not (kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1]))) and not (kind == 'raw' and (match := CHART_MARKER.fullmatch(raw)) and (book := form_book()) and (chart := next((item for item in book.get('chart_views', []) if item['id'] == match[1]), None))) and kind == 'raw' / (kind, raw, content) in visual_blocks(source)|
|rich_editor.py:221|mount|add(p)|—|data_rich_blank='true'、data_rich_block='p'|not (kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1]))) and not (kind == 'raw' and (match := CHART_MARKER.fullmatch(raw)) and (book := form_book()) and (chart := next((item for item in book.get('chart_views', []) if item['id'] == match[1]), None))) and not (kind == 'raw') and kind == 'blank' / (kind, raw, content) in visual_blocks(source)|
|rich_editor.py:224|mount|add(div)|—|data_alignment='&#124;'.join(content[0])、data_rich_block=kind|not (kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1]))) and not (kind == 'raw' and (match := CHART_MARKER.fullmatch(raw)) and (book := form_book()) and (chart := next((item for item in book.get('chart_views', []) if item['id'] == match[1]), None))) and not (kind == 'raw') and not (kind == 'blank') and kind == 'table' / (kind, raw, content) in visual_blocks(source)|
|rich_editor.py:225|mount|add(table)|—|—|not (kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1]))) and not (kind == 'raw' and (match := CHART_MARKER.fullmatch(raw)) and (book := form_book()) and (chart := next((item for item in book.get('chart_views', []) if item['id'] == match[1]), None))) and not (kind == 'raw') and not (kind == 'blank') and kind == 'table' / (kind, raw, content) in visual_blocks(source)|
|rich_editor.py:227|mount|add(tr)|—|—|not (kind == 'raw' and (match := MARKER.fullmatch(raw)) and (table := lookup(match[1]))) and not (kind == 'raw' and (match := CHART_MARKER.fullmatch(raw)) and (book := form_book()) and (chart := next((item for item in book.get('chart_views', []) if item['id'] == match[1]), None))) and not (kind == 'raw') and not (kind == 'blank') and kind == 'table' / (kind, raw, content) in visual_blocks(source) / (i, values) in enumerate(content[1])|
|rich_editor.py:419|make_link|window.prompt（入力ダイアログ）|'リンク先の https://、http:// または ./添付ファイル名を入力'|str(link.getAttribute('data-rich-link')) if link else ''|—|
|rich_editor.py:428|make_link|document.createElement|'span'|結果=node|—|
|rich_editor.py:442|structure|add(tr)|—|—|kind == 'table' and action == 'new-row'|
|rich_editor.py:562|rich_controls|t.button|'整形編集'|on_click=editor.toggle、type='button'|—|
|rich_editor.py:563|rich_controls|t.div（表示部品）|—|id='rich-tools'、classes='row rich-tools'、aria_label='本文の書式'、role='group'、hidden=True|—|
|rich_editor.py:574|rich_controls|t.button|label|on_click=editor.format(action)、on_pointerdown=editor.keep_selection、type='button'|— / (label, action) in (('標準', 'p'), ('節見出し', 'h2'), ('小見出し', 'h3'), ('箇条書き', 'list'), ('番号付きリスト', 'number'), ('表を挿入', 'table'), ('表の行を追加', 'new-row'), ('リンク', 'link'))|
|rich_editor.py:575|rich_controls|t.button|'元に戻す'|on_click=editor.history_action(-1)、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:578|rich_controls|t.button|'やり直す'|on_click=editor.history_action(1)、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:581|rich_controls|t.div（表示部品）|—|id='rich-selection'、classes='row rich-tools'、aria_label='選択した文字の書式'、role='group'、hidden=True、on_keydown=editor.selection_toolbar_keydown|—|
|rich_editor.py:589|rich_controls|t.button|'太字'|on_click=editor.format('bold')、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:590|rich_controls|t.button|'マーカー'|on_click=editor.format('hiliteColor')、on_pointerdown=editor.keep_selection、type='button'|—|
|rich_editor.py:593|rich_controls|t.small（表示部品）|'Alt+F10：文字の書式へ。Esc：本文へ戻る。'|—|—|
|rich_editor.py:594|rich_controls|t.p（表示部品）|—|id='rich-status'、role='status'|—|
|rich_editor.py:595|rich_controls|t.div（表示部品）|—|id='rich-body'、classes='rich-body'、hidden=True、aria_keyshortcuts='Alt+F10'、on_input=editor.sync、on_click=editor.native_inline.click、on_beforeinput=editor.before_input、on_keydown=editor.keydown、on_keyup=editor.track_selection、on_pointerup=editor.track_selection、on_paste=editor.plaintext、on_drop=editor.keep_selection、on_compositionstart=editor.composition_start、on_compositionend=editor.composition_end|—|

### API呼出し式と応答の使用先

APIの入出力型は [入出力スキーマ](schemas.md)、権限と実測保存先は上の表で確認する。
| ソース | 関数 | メソッド | パス式 | 入力式 | 応答の代入・返却 | 分岐 |
| --- | --- | --- | --- | --- | --- | --- |
|actions/attachment_download.py:13|fetch_attachment|'GET'|path|—|return|—|
|actions/reader_ai.py:50|recheck_reader_citations|'GET'|'catalog?' + urlencode([('references', key) for key in references])|—|rows|supported|
|actions/reader_ai.py:55|recheck_reader_citations|'GET'|'documents'|—|rows|not (supported)|
|actions/reader_ai.py:76|ask_reader|'POST'|'answers'|data|result|—|
|app.py:81|ask|'POST'|'answers'|{'query': query}|state['result']|—|
|app.py:91|show_event|'GET'|'activity/' + trace + '?scope=' + state['history_scope']|—|state['history_detail']|—|
|app.py:95|contact_operations|'POST'|'activity/' + trace + '/inquiries?scope=' + (scope or state['history_scope'])|—|式／戻り値不使用|—|
|app.py:123|update_ticket|'POST'|'inquiry-threads/' + key|command|accepted|—|
|app.py:126|update_ticket|'GET'|'inquiry-threads'|—|state['inquiries']|—|
|app.py:153|update_ticket|'GET'|'inquiry-threads'|—|state['inquiries']|—|
|app.py:301|stats|'GET'|path + ('/audit' if detail else '/metrics') + '?' + urlencode(query)|—|data|—|
|app.py:333|summarize|'GET'|'usage?' + urlencode(params)|—|state['usage']|—|
|app.py:362|audit_search|'GET'|'audit-records?' + urlencode(params &#124; {'page': page or 1, 'limit': 20})|—|state['audit_view']|—|
|app.py:381|audit_download|'POST'|'audit-export?' + urlencode(previous_audit())|—|rows|—|
|app.py:558|shelf_change|'PUT'|'shelf/' + key|{'revision': revision, 'action': action}|式／戻り値不使用|—|
|app.py:605|open_messages|'GET'|'messages'|—|feed|—|
|app.py:609|read_notice|'PUT'|'messages/' + key + '/read'|—|state['feed']|—|
|app.py:614|preview_message|'POST'|'bulletins'|body|preview|—|
|app.py:619|publish_message|'POST'|'bulletins'|{**body, 'receipt': preview['receipt']}|式／戻り値不使用|—|
|app.py:842|start|'GET'|'me'|—|state['me']|bind_session()|
|components/ui.py:686|document_hits|'POST'|'search'|{'query': query}|hits|—|
|components/ui.py:698|public_document|'GET'|'documents/' + key + suffix|—|view|—|
|components/ui.py:747|visit|'GET'|'me?catalog=true'|—|(me, groups)|—|
|components/ui.py:747|visit|'GET'|'groups'|—|(me, groups)|—|
|components/ui.py:752|visit|'GET'|'catalog?' + urlencode(options)|—|catalog|supported|
|components/ui.py:755|visit|'GET'|'catalog?' + urlencode({'view': 'workspace' if page == '編集・承認' else 'metrics', 'number': requested})|—|section_page|supported and paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))|
|components/ui.py:762|visit|'GET'|'documents?workspace=true' + ('&document=' + key if key and valid_detail(page, key, params) else '')|—|work|supported and not (paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))) and page == '編集・承認'|
|components/ui.py:767|visit|'GET'|'documents?workspace=true'|—|work|supported and not (paged_view and (not key) and (page in ('編集・承認', '閲覧状況'))) and not (page == '編集・承認') and page == '操作履歴' and params.get('board')|
|components/ui.py:769|visit|'GET'|'documents'|—|(public, work)|not (supported)|
|components/ui.py:769|visit|'GET'|'documents?workspace=true'|—|(public, work)|not (supported)|
|components/ui.py:796|visit|'GET'|'catalog?number=1'|—|catalog|citation and supported|
|components/ui.py:798|visit|'GET'|'documents'|—|(public, work)|citation and not (supported)|
|components/ui.py:798|visit|'GET'|'documents?workspace=true'|—|(public, work)|citation and not (supported)|
|components/ui.py:855|visit|'GET'|'shelf?kind=' + shelf|—|candidates|not (page not in [p for pages in sections.values() for p in pages]) and page == '文書' and (not key) and not (plain) and shelf in ('お気に入り', '最近')|
|components/ui.py:882|visit|'GET'|'notices?' + urlencode(dict(after=next_page['cursor'], limit=11))|—|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|components/ui.py:884|visit|'GET'|'messages'|—|next_page['feed']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and page == '公開通知'|
|components/ui.py:888|visit|'GET'|'documents'|—|next_page['docs']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and page == '閲覧状況'|
|components/ui.py:890|visit|'GET'|'rules'|—|next_page['rules']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and page == 'レビュー'|
|components/ui.py:897|visit|'GET'|'activity?scope=' + scope|—|history_rows|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and not (scope not in ('self', 'organization') or (scope == 'organization' and (not (me['admin'] or me['auditor']))))|
|components/ui.py:906|visit|'GET'|'inquiry-threads'|—|inquiries|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|components/ui.py:907|visit|'GET'|'access-requests'|—|access_work|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and page == '操作履歴' and params.get('board') and (not next_page['denied'])|
|components/ui.py:927|visit|'GET'|'access-requests'|—|next_page['requests']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and page == '閲覧申請'|
|components/ui.py:929|visit|'GET'|'metadata'|—|next_page['fields']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定')|
|components/ui.py:931|visit|'GET'|'approval-policy'|—|next_page['policy']|not (page not in [p for pages in sections.values() for p in pages]) and not (page == '文書' and (not key)) and not (page == '編集・承認') and not (page == '公開通知') and not (page == '閲覧状況') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧申請') and page in ('組織', 'メタデータ・承認設定') and page == 'メタデータ・承認設定'|
|components/ui.py:991|visit.load_detail|'GET'|'documents/' + key + '?workspace=true' + revision_arg|—|view|key and (not destination['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and not (not row['revision'])|
|components/ui.py:996|visit.load_detail|'GET'|'documents/' + key + '/personal-draft'|—|destination['personal']|key and (not destination['denied']) and not (not valid_detail(page, key, params)) and not (page == '閲覧申請') and page == '編集・承認' and destination['view'].get('editable', True)|
|native_export_ui.py:327|fresh|'GET'|'documents/' + quote(self.document, safe='') + '?revision=' + quote(self.revision, safe='')|—|view|—|
|pages/governance_ui.py:24|apply_access|'POST'|'documents/' + key + '/access-requests'|{}|式／戻り値不使用|—|
|pages/governance_ui.py:41|withdraw_access|'POST'|'access-requests/' + row['id'] + '/withdrawal'|{'expected': row['generation']}|式／戻り値不使用|—|
|pages/governance_ui.py:51|vote_access|'POST'|'access-requests/' + row['id'] + '/votes'|{'expected': row['generation'], 'accept': accept, 'reason': None if accept else value('reason-' + row['id']).strip() or None, **selected_stage(row, 'access-stage-' + row['id'])}|式／戻り値不使用|—|
|pages/governance_ui.py:79|revoke|'POST'|'access-requests/' + row['id'] + '/revocation'|{'expected': row['generation']}|式／戻り値不使用|—|
|pages/governance_ui.py:161|save_field|'PUT'|'metadata/' + key|{'label': value('field-label'), 'visibility': value('field-scope'), 'expected': item.get('generation', 0)}|式／戻り値不使用|—|
|pages/governance_ui.py:170|save_policy|'PUT'|'approval-policy'|{'steps': route_value('publish-order'), 'access_steps': route_value('read-order'), 'auto_values': selected('auto-values'), 'expected': state['policy']['generation']}|式／戻り値不使用|—|
|pages/office_ui.py:37|call|'POST'|'documents/' + key + '/office'|payload|return|—|
|pages/reader.py:24|fill_cover|'GET'|f'documents/{key}/attachments/{name}?revision={revision}&purpose=cover'|—|raw|—|
|pages/review_ui.py:9|propose|'POST'|'rules'|{'title': value('rule-title'), 'project': value('rule-project'), 'checks': words('checks')}|式／戻り値不使用|—|
|pages/review_ui.py:18|approve|'POST'|'rules/' + key + '/approve'|{}|式／戻り値不使用|—|
|pages/review_ui.py:25|load_candidates|'POST'|'search'|{'query': check}|candidates[check]|—|
|pages/review_ui.py:77|evaluate|'POST'|'rules/' + rule['id'] + '/reviews'|{'facts': facts}|state['result']|—|
|pages/review_ui.py:91|replay|'GET'|'reviews/' + value('review-id')|—|state['result']|—|
|pages/workspace.py:95|created_document|'POST'|'documents'|proposed|obj|—|
|pages/workspace.py:139|settings|'POST'|'documents/' + doc['id'] + '/approval-preview'|{'applicant': state['me']['subject'], 'settings': settings_body}|式／戻り値不使用|any((isinstance(stage, dict) for name in ('steps', 'access_steps') for stage in proposed[name]))|
|pages/workspace.py:146|settings|'PUT'|'documents/' + doc['id'] + '/settings'|settings_body|式／戻り値不使用|—|
|pages/workspace.py:404|save|'POST'|'documents/' + doc['id'] + '/revisions'|{'expected': doc['sequence'], 'title': validate_title(value('title'), TITLE_MAX), 'reason': value('revision-reason') or None, 'sections': draft, **office_ui.publication(view), **({'spreadsheet': nativ…|式／戻り値不使用|—|
|pages/workspace.py:454|personal_request|'PUT'|'documents/' + key + '/personal-draft'|body|saved|—|
|pages/workspace.py:604|show_versions|'GET'|'documents/' + key + '/versions'|—|state['versions']|—|
|pages/workspace.py:609|show_archived_version|'GET'|'documents/' + key + '/versions/' + revision|—|state['history_detail']|—|
|pages/workspace.py:623|change_publication|'POST'|'documents/' + settings['id'] + '/publication'|dict(action=action, expected=settings['sequence'])|式／戻り値不使用|—|
|pages/workspace.py:632|withdraw_submission|'POST'|'documents/' + doc['document'] + '/withdrawal'|{'expected': doc['settings']['sequence']}|式／戻り値不使用|—|
|pages/workspace.py:655|vote|'POST'|'documents/' + doc['document'] + '/votes'|{'revision': doc['id'], 'accept': accept, 'expected': doc['settings']['sequence'], 'reason': reason, **selected_stage(doc['progress'], 'publication-stage')}|式／戻り値不使用|—|
|pages/workspace.py:923|try_approval_route|'POST'|'documents/' + doc['id'] + '/approval-preview'|{'applicant': applicant, 'settings': {'project': doc['project'], 'expected': doc['sequence'], **proposed}}|result|—|
|pages/workspace.py:1296|save_group|'PUT' if key else 'POST'|'groups' + ('/' + key if key else '')|payload|式／戻り値不使用|—|
|pages/workspace.py:1306|show_roster|'GET'|'groups/' + key + f'/members?offset={offset}&limit=21'|—|state['roster']|—|
|pages/workspace.py:1311|invite_person|'POST'|'invitations'|body|式／戻り値不使用|—|
|pages/workspace.py:1321|preview_admin_change|'POST'|'organization-changes/preview'|command|impact|—|
|pages/workspace.py:1328|commit_admin_change|'POST'|'organization-changes'|{'change': command, 'receipt': impact['receipt']}|式／戻り値不使用|—|
|pages/workspace.py:1332|commit_admin_change|'POST'|'organization-changes/preview'|command|state['change_preview']|—|
|pages/workspace.py:1427|load_profile|'GET'|'profile'|—|state['profile']|—|
|pages/workspace.py:1438|load_profile_contact|'GET'|'profile?contact=true'|—|state['profile']|—|
|pages/workspace.py:1447|save_profile|'PUT'|'profile'|dict(expected=profile['generation'], name=value('my-name'), display_name=value('my-display'))|式／戻り値不使用|—|

### 画面状態の読込・更新のソース

stateへのアクセス式と条件をコードから列挙する。式が動的な場合はそのまま表示し、固定の状態値や読み出した情報を推定しない。

|ソース|操作関数|操作|状態キー／式|分岐|
|---|---|---|---|---|
|actions/reader_ai.py:42|recheck_reader_citations|state.get|'reader_turns'|—|
|actions/reader_ai.py:48|recheck_reader_citations|読込|'me'|—|
|actions/reader_ai.py:68|ask_reader|state.get|'reader_question'|—|
|actions/reader_ai.py:70|ask_reader|state.get|'reader_scope'|—|
|actions/reader_ai.py:81|ask_reader|state.get|'reader_request'|—|
|actions/reader_ai.py:108|ask_reader|state.pop|key|doc['document'] in references and (doc['document'], doc['id']) not in allowed and key in state|
|actions/reader_ai.py:127|ask_reader|state.setdefault|'reader_turns'|—|
|actions/reader_ai.py:132|ask_reader|state.get|'reader_question'|—|
|actions/reader_ai.py:133|ask_reader|更新|'reader_question'|state.get('reader_question', '').strip() == question|
|actions/reader_ai.py:134|ask_reader|更新|'reader_latest'|—|
|actions/reader_ai.py:147|select_citation|state.get|'reader_turns'|not await visit(target, citation=True)|
|actions/reader_ai.py:150|select_citation|state.update|message|not await visit(target, citation=True)|
|actions/reader_ai.py:150|select_citation|state.update|error|not await visit(target, citation=True)|
|actions/reader_ai.py:152|select_citation|state.pop|'reader_drawer'|—|
|actions/reader_ai.py:153|select_citation|state.get|'reader_turns'|—|
|actions/reader_ai.py:155|select_citation|更新|'reader_selected_turn'|result and turn.get('result') is result|
|actions/reader_ai.py:157|select_citation|読込|'view'|—|
|actions/reader_ai.py:159|select_citation|更新|'reader_native'|(ref := hit.get('native'))|
|actions/reader_ai.py:163|select_citation|更新|'reader_excerpt'|not ((ref := hit.get('native'))) and result and unique_quote(section['text'], result['answer'])|
|actions/reader_ai.py:168|panel_toggle|更新|'reader_panel_open'|not event.target.closest('#reader-drawer')|
|actions/reader_ai.py:172|keep_question|更新|'reader_question'|—|
|actions/reader_ai.py:176|select_scope|更新|'reader_scope'|—|
|actions/reader_ai.py:183|reader_panel|state.get|'reader_panel_open'|—|
|actions/reader_ai.py:188|reader_panel|state.get|'reader_turns'|—|
|actions/reader_ai.py:221|reader_panel|state.get|'reader_scope'|—|
|actions/reader_ai.py:228|reader_panel|state.get|'reader_question'|—|
|app.py:60|authenticate|読込|'config'|—|
|app.py:64|signout|読込|'config'|—|
|app.py:69|filter_documents|state.get|'shelf'|—|
|app.py:69|filter_documents|state.get|'space'|—|
|app.py:73|example_question|state.update|query|—|
|app.py:73|example_question|state.update|result|—|
|app.py:78|ask|更新|'query'|—|
|app.py:79|ask|更新|'result'|—|
|app.py:81|ask|更新|'result'|—|
|app.py:90|show_event|更新|'history_detail'|—|
|app.py:91|show_event|更新|'history_detail'|—|
|app.py:91|show_event|読込|'history_scope'|—|
|app.py:96|contact_operations|読込|'history_scope'|—|
|app.py:98|contact_operations|更新|'message'|—|
|app.py:126|update_ticket|更新|'inquiries'|—|
|app.py:130|update_ticket|更新|'inquiries'|isinstance(failure, ResourceUnavailable)|
|app.py:130|update_ticket|読込|'inquiries'|isinstance(failure, ResourceUnavailable)|
|app.py:133|update_ticket|更新|'inquiries'|not (isinstance(failure, ResourceUnavailable)) and isinstance(failure, StaleDecision)|
|app.py:134|update_ticket|読込|'inquiries'|not (isinstance(failure, ResourceUnavailable)) and isinstance(failure, StaleDecision)|
|app.py:138|update_ticket|読込|'inquiries'|—|
|app.py:144|update_ticket|読込|'me'|—|
|app.py:147|update_ticket|state.update|message|draft and fresh and (fresh['generation'] == row['generation'] + 1) and (fresh['status'] == '回答済み') and (fresh['assignee'] == state['me']['subject']) and (fresh['answer'] == command['answer'])|
|app.py:147|update_ticket|state.update|inquiry_result_focus|draft and fresh and (fresh['generation'] == row['generation'] + 1) and (fresh['status'] == '回答済み') and (fresh['assignee'] == state['me']['subject']) and (fresh['answer'] == command['answer'])|
|app.py:153|update_ticket|更新|'inquiries'|—|
|app.py:156|update_ticket|更新|'inquiries'|—|
|app.py:156|update_ticket|読込|'inquiries'|—|
|app.py:157|update_ticket|更新|'message'|—|
|app.py:160|update_ticket|更新|'message'|draft|
|app.py:161|update_ticket|更新|'inquiry_result_focus'|—|
|app.py:169|task_board|読込|'inquiries'|—|
|app.py:172|task_board|読込|'board'|—|
|app.py:173|task_board|読込|'board_pending'|—|
|app.py:175|task_board|読込|'review_work'|—|
|app.py:175|task_board|読込|'access_work'|—|
|app.py:175|task_board|読込|'number'|—|
|app.py:246|activity_page|読込|'me'|—|
|app.py:246|activity_page|読込|'me'|—|
|app.py:248|activity_page|state.get|'history_scope'|state['me']['auditor'] or state['me']['admin']|
|app.py:250|activity_page|state.get|'history_detail'|—|
|app.py:258|activity_page|読込|'history_rows'|—|
|app.py:264|activity_page|読込|'history_rows'|—|
|app.py:266|activity_page|読込|'me'|—|
|app.py:281|preserve_audit_input|更新|'audit_input'|document.getElementById('audit-trace')|
|app.py:282|preserve_audit_input|更新|'audit_open'|document.getElementById('audit-trace')|
|app.py:287|preserve_usage_input|更新|'period'|document.getElementById('period-start')|
|app.py:295|stats|更新|'period'|—|
|app.py:303|stats|更新|'result'|—|
|app.py:305|stats|更新|'result'|—|
|app.py:307|stats|更新|'audit_result_focus'|detail|
|app.py:328|summarize|更新|'period'|—|
|app.py:331|summarize|更新|'usage'|—|
|app.py:333|summarize|更新|'usage'|—|
|app.py:346|previous_audit|state.get|'audit_view'|—|
|app.py:347|previous_audit|state.get|'audit_filters'|—|
|app.py:349|previous_audit|読込|'audit_filters'|—|
|app.py:356|audit_search|state.update|audit_input|—|
|app.py:356|audit_search|state.update|audit_open|—|
|app.py:361|audit_search|更新|'audit_filters'|page is None|
|app.py:362|audit_search|更新|'audit_view'|—|
|app.py:365|audit_search|更新|'audit_search_focus'|—|
|app.py:367|audit_search|更新|'audit_view'|—|
|app.py:378|audit_download|state.update|audit_input|—|
|app.py:378|audit_download|state.update|audit_open|—|
|app.py:383|audit_download|更新|'audit_view'|—|
|app.py:392|audit_download|更新|'message'|—|
|app.py:396|audit_panel|state.get|'audit_view'|—|
|app.py:397|audit_panel|state.get|'audit_input'|—|
|app.py:398|audit_panel|state.get|'audit_open'|—|
|app.py:476|dashboard|state.get|'period'|—|
|app.py:478|dashboard|読込|'me'|—|
|app.py:478|dashboard|読込|'me'|—|
|app.py:480|dashboard|state.get|'usage'|—|
|app.py:483|dashboard|読込|'usage'|state.get('usage') is not None|
|app.py:491|dashboard|読込|'usage'|state.get('usage') is not None and not (not state['usage'])|
|app.py:495|dashboard|読込|'result'|—|
|app.py:543|dashboard|読込|'docs'|—|
|app.py:543|dashboard|読込|'me'|—|
|app.py:544|dashboard|state.get|'section_page'|—|
|app.py:553|dashboard|読込|'me'|—|
|app.py:560|shelf_change|読込|'url'|action != '追加'|
|app.py:561|shelf_change|更新|'message'|—|
|app.py:569|list_page|state.get|'catalog_page'|—|
|app.py:574|list_page|読込|'number'|not ((catalog := state.get('catalog_page')))|
|app.py:587|list_page|読込|'metadata_filter'|last > 1 and 1 <= target <= last|
|app.py:588|list_page|読込|'query'|last > 1 and 1 <= target <= last|
|app.py:590|list_page|state.get|'shelf'|last > 1 and 1 <= target <= last|
|app.py:591|list_page|state.get|'space'|last > 1 and 1 <= target <= last|
|app.py:605|open_messages|state.update|feed|—|
|app.py:605|open_messages|state.update|feed_load_failed|—|
|app.py:609|read_notice|更新|'feed'|—|
|app.py:615|preview_message|state.update|bulletin|—|
|app.py:615|preview_message|state.update|dirty|—|
|app.py:620|publish_message|更新|'bulletin'|—|
|app.py:621|publish_message|更新|'message'|—|
|app.py:627|notifications|state.get|'feed_load_failed'|—|
|app.py:629|notifications|state.get|'feed'|—|
|app.py:642|notifications|読込|'me'|—|
|app.py:644|notifications|state.get|'bulletin'|—|
|app.py:659|notifications|読込|'groups'|not ((proposal := state.get('bulletin')))|
|app.py:668|documents|読込|'view'|—|
|app.py:670|documents|state.get|'list_url'|(view := state['view'])|
|app.py:682|documents|state.get|'space'|page == '文書'|
|app.py:683|documents|読込|'spaces'|page == '文書' and (key := state.get('space'))|
|app.py:687|documents|state.get|'space'|page == '文書'|
|app.py:688|documents|state.get|'filters_open'|page == '文書'|
|app.py:690|documents|読込|'groups'|page == '文書'|
|app.py:691|documents|読込|'query'|page == '文書'|
|app.py:693|documents|state.get|'metadata_filter'|page == '文書' and tags|
|app.py:695|documents|読込|'result'|page == '文書'|
|app.py:695|documents|読込|'result'|page == '文書'|
|app.py:695|documents|読込|'docs'|page == '文書'|
|app.py:697|documents|読込|'query'|page == '文書' and not rows|
|app.py:697|documents|読込|'metadata_filter'|page == '文書' and not rows|
|app.py:698|documents|state.get|'space'|page == '文書' and not rows|
|app.py:701|documents|state.get|'shelf'|page == '文書' and not rows and has_filters or state.get('space') and has_filters|
|app.py:701|documents|state.get|'space'|page == '文書' and not rows and has_filters or state.get('space') and has_filters|
|app.py:703|documents|state.get|'shelf'|page == '文書' and not rows and not (has_filters or state.get('space'))|
|app.py:705|documents|読込|'result'|page == '文書'|
|app.py:715|documents|読込|'docs'|not (page == '文書')|
|app.py:716|documents|読込|'cursor'|not (page == '文書')|
|app.py:718|documents|読込|'docs'|not (page == '文書')|
|app.py:730|documents|state.get|'shelf'|not (row.get('requires_request'))|
|app.py:731|documents|読込|'shelf'|not (row.get('requires_request')) and page == '文書' and state.get('shelf')|
|app.py:746|populate|読込|'me'|—|
|app.py:747|populate|読込|'sections'|—|
|app.py:748|populate|読込|'me'|—|
|app.py:758|populate|読込|'config'|not signed|
|app.py:768|populate|読込|'page'|—|
|app.py:769|populate|読込|'view'|—|
|app.py:772|populate|state.get|'board_return'|—|
|app.py:773|populate|読込|'board_return'|state.get('board_return')|
|app.py:774|populate|state.get|'work_return'|not (state.get('board_return'))|
|app.py:775|populate|読込|'work_return'|not (state.get('board_return')) and state.get('work_return')|
|app.py:776|populate|state.get|'denied'|—|
|app.py:777|populate|読込|'message'|state.get('denied')|
|app.py:803|populate|読込|'query'|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:810|populate|読込|'result'|not (state.get('denied')) and not (page in ('文書', '公開通知')) and not (page == 'メタデータ・承認設定') and not (page == '閲覧申請') and not (page == '編集・承認') and not (page == '操作ガイド') and not (page == '組織') and not (page == 'レビュー') and not (page == '操作履歴') and not (page == '閲覧状況') and page == '質問'|
|app.py:839|start|更新|'config'|—|
|app.py:840|start|読込|'config'|—|
|app.py:842|start|更新|'me'|bind_session()|
|app.py:843|start|更新|'index'|bind_session()|
|app.py:848|restore|読込|'busy'|—|
|app.py:855|back|読込|'me'|—|
|app.py:855|back|state.get|'url'|—|
|app.py:861|back|state.get|'index'|not (allow_leave())|
|app.py:865|back|state.get|'index'|not (allow_leave()) and not (offset)|
|app.py:865|back|読込|'url'|not (allow_leave()) and not (offset)|
|app.py:869|unload|state.get|'dirty'|—|
|app.py:887|visibility_changed|state.get|'reader_turns'|document.hidden|
|app.py:887|visibility_changed|state.get|'reader_question'|document.hidden|
|app.py:887|visibility_changed|state.get|'reader_request'|document.hidden|
|app.py:890|visibility_changed|state.get|'feed'|document.hidden|
|app.py:891|visibility_changed|state.update|feed|document.hidden and state.get('feed')|
|app.py:891|visibility_changed|state.update|refresh_feed|document.hidden and state.get('feed')|
|app.py:893|visibility_changed|state.get|'page'|document.hidden|
|app.py:895|visibility_changed|更新|'refresh_results'|document.hidden and keep|
|app.py:895|visibility_changed|state.get|'url'|document.hidden and keep|
|app.py:897|visibility_changed|state.get|'result'|document.hidden|
|app.py:898|visibility_changed|更新|'result'|document.hidden and page in ('文書', '質問') and state.get('result')|
|app.py:899|visibility_changed|更新|'refresh_results'|document.hidden and page in ('文書', '質問') and state.get('result')|
|app.py:899|visibility_changed|state.get|'url'|document.hidden and page in ('文書', '質問') and state.get('result')|
|app.py:901|visibility_changed|state.pop|'refresh_feed'|not (document.hidden)|
|app.py:901|visibility_changed|state.get|'page'|not (document.hidden)|
|app.py:903|visibility_changed|state.get|'refresh_results'|not (document.hidden) and not (state.pop('refresh_feed', False) and state.get('page') == '公開通知')|
|components/approval_ui.py:205|editor|読込|'me'|—|
|components/approval_ui.py:265|editor.changed|更新|'dirty'|—|
|components/shell.py:36|close_search|state.update|options|—|
|components/shell.py:36|close_search|state.update|active|—|
|components/shell.py:44|show_options|state.get|'active'|—|
|components/shell.py:45|show_options|state.get|'options'|—|
|components/shell.py:48|show_options|state.update|options|—|
|components/shell.py:48|show_options|state.update|active|—|
|components/shell.py:67|choose|state.get|'options'|—|
|components/shell.py:97|search_keys|state.get|'active'|not (key == 'Escape') and key == 'Enter'|
|components/shell.py:98|search_keys|state.get|'options'|not (key == 'Escape') and not (key == 'Enter')|
|components/shell.py:100|search_keys|読込|'active'|not (key == 'Escape') and not (key == 'Enter') and key in ('ArrowDown', 'ArrowUp') and (items := state.get('options'))|
|components/shell.py:103|search_keys|更新|'active'|not (key == 'Escape') and not (key == 'Enter') and key in ('ArrowDown', 'ArrowUp') and (items := state.get('options'))|
|components/shell.py:123|search_input|読込|'sections'|—|
|components/shell.py:128|search_input|読込|'me'|—|
|components/shell.py:221|header|読込|'me'|—|
|components/shell.py:221|header|読込|'me'|—|
|components/shell.py:224|header|読込|'me'|—|
|components/shell.py:225|header|state.get|'groups'|—|
|components/shell.py:241|sidebar|state.get|'url'|—|
|components/shell.py:242|sidebar|読込|'sections'|—|
|components/shell.py:260|sidebar|state.get|'spaces'|—|
|components/shell.py:269|sidebar|読込|'sections'|—|
|components/shell.py:274|location|読込|'page'|—|
|components/shell.py:275|location|読込|'sections'|—|
|components/shell.py:279|location|読込|'sections'|group|
|components/shell.py:281|location|state.get|'view'|group|
|components/shell.py:282|location|state.get|'view'|group|
|components/shell.py:284|location|読込|'view'|group and state.get('view') and page in ('文書', '編集・承認')|
|components/shell.py:287|location|読込|'sections'|group|
|components/shell.py:298|banner|読込|'error'|—|
|components/shell.py:298|banner|読込|'message'|—|
|components/shell.py:299|banner|読込|'message'|—|
|components/shell.py:299|banner|読込|'error'|—|
|components/ui.py:65|notify|state.update|message|—|
|components/ui.py:65|notify|state.update|error|—|
|components/ui.py:80|allow_leave|state.get|'dirty'|—|
|components/ui.py:186|mark_dirty|更新|'dirty'|target.closest('[data-edit]') and target.matches('input,textarea,select')|
|components/ui.py:191|perform|読込|'busy'|—|
|components/ui.py:193|perform|state.get|'url'|—|
|components/ui.py:197|perform|state.get|'page'|—|
|components/ui.py:197|perform|state.get|'view'|—|
|components/ui.py:204|perform|state.update|busy|—|
|components/ui.py:204|perform|state.update|error|—|
|components/ui.py:204|perform|state.update|scroll_before_notice|—|
|components/ui.py:225|perform|state.update|error|—|
|components/ui.py:225|perform|state.update|message|—|
|components/ui.py:227|perform|更新|'busy'|—|
|components/ui.py:228|perform|state.pop|'scroll_before_notice'|—|
|components/ui.py:236|perform|state.pop|'preserve_editor_after_save'|—|
|components/ui.py:237|perform|state.get|'url'|—|
|components/ui.py:239|perform|読込|'message'|—|
|components/ui.py:240|perform|更新|'message'|state['message'] == '処理中…'|
|components/ui.py:241|perform|state.pop|'inquiry_result_focus'|—|
|components/ui.py:242|perform|state.get|'url'|—|
|components/ui.py:245|perform|state.pop|'audit_result_focus'|—|
|components/ui.py:247|perform|state.get|'url'|—|
|components/ui.py:251|perform|state.get|'profile'|—|
|components/ui.py:255|perform|state.pop|'reader_latest'|(conversation := document.querySelector('.reader-conversation'))|
|components/ui.py:257|perform|state.pop|'reader_selected_turn'|(conversation := document.querySelector('.reader-conversation')) and not (state.pop('reader_latest', None))|
|components/ui.py:260|perform|state.get|'url'|—|
|components/ui.py:263|perform|state.pop|'reader_focus'|—|
|components/ui.py:279|perform|state.pop|'restore_scroll'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}')))|
|components/ui.py:281|perform|state.pop|'restore_list_link'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and (restore := state.pop('restore_scroll', None)) is not None|
|components/ui.py:289|perform|読込|'page'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and (restore := state.pop('restore_scroll', None)) is not None and (href := state.pop('restore_list_link', None))|
|components/ui.py:291|perform|state.pop|'audit_search_focus'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and not ((restore := state.pop('restore_scroll', None)) is not None)|
|components/ui.py:303|perform|state.get|'url'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and not ((restore := state.pop('restore_scroll', None)) is not None) and not (state.pop('audit_search_focus', False) and (heading := document.getElementById('audit-search-result'))) and not (focus_audit and (heading := document.getElementById('audit-result-heading'))) and not (focus_outcome and (outcome := (document.getElementById('inquiry-outcome-' + inquiry) or document.getElementById('task-board-heading')))) and not (keep_focus_id and (target := document.getElementById(keep_focus_id)) and (not target.matches(':disabled')))|
|components/ui.py:305|perform|state.get|'inquiries'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and not ((restore := state.pop('restore_scroll', None)) is not None) and not (state.pop('audit_search_focus', False) and (heading := document.getElementById('audit-search-result'))) and not (focus_audit and (heading := document.getElementById('audit-result-heading'))) and not (focus_outcome and (outcome := (document.getElementById('inquiry-outcome-' + inquiry) or document.getElementById('task-board-heading')))) and not (keep_focus_id and (target := document.getElementById(keep_focus_id)) and (not target.matches(':disabled')))|
|components/ui.py:306|perform|state.get|'page'|not ((section := state.pop('reader_focus', None)) and (target := document.getElementById(f'read-section-{section}'))) and not ((restore := state.pop('restore_scroll', None)) is not None) and not (state.pop('audit_search_focus', False) and (heading := document.getElementById('audit-search-result'))) and not (focus_audit and (heading := document.getElementById('audit-result-heading'))) and not (focus_outcome and (outcome := (document.getElementById('inquiry-outcome-' + inquiry) or document.getElementById('task-board-heading')))) and not (keep_focus_id and (target := document.getElementById(keep_focus_id)) and (not target.matches(':disabled')))|
|components/ui.py:407|button|state.get|'board_return'|cancel|
|components/ui.py:407|button|読込|'page'|cancel|
|components/ui.py:428|link.follow|state.get|'url'|—|
|components/ui.py:429|link.follow|読込|'busy'|style == 'cancel' and state.get('url') == href and event.currentTarget.closest('#profile-editor')|
|components/ui.py:430|link.follow|state.update|profile|style == 'cancel' and state.get('url') == href and event.currentTarget.closest('#profile-editor') and not state['busy'] and allow_leave()|
|components/ui.py:430|link.follow|state.update|dirty|style == 'cancel' and state.get('url') == href and event.currentTarget.closest('#profile-editor') and not state['busy'] and allow_leave()|
|components/ui.py:434|link.follow|state.get|'url'|—|
|components/ui.py:434|link.follow|state.get|'view'|—|
|components/ui.py:434|link.follow|state.get|'dirty'|—|
|components/ui.py:534|route_input|読込|'groups'|—|
|components/ui.py:546|route_options|読込|'groups'|—|
|components/ui.py:551|route_options|読込|'groups'|title == '閲覧承認順'|
|components/ui.py:563|sequential_input.append|更新|'dirty'|—|
|components/ui.py:610|draw_progress|読込|'groups'|item['stages'] and any(('id' in stage for stage in item['stages']))|
|components/ui.py:663|group_options|読込|'groups'|—|
|components/ui.py:677|record|state.get|'index'|href != current_url() or window.history.state is None|
|components/ui.py:678|record|state.get|'board_return'|href != current_url() or window.history.state is None|
|components/ui.py:678|record|state.get|'list_url'|href != current_url() or window.history.state is None|
|components/ui.py:681|record|更新|'index'|href != current_url() or window.history.state is None|
|components/ui.py:682|record|更新|'url'|—|
|components/ui.py:720|visit|state.get|'url'|—|
|components/ui.py:721|visit|state.setdefault|'positions'|—|
|components/ui.py:722|visit|state.get|'url'|—|
|components/ui.py:726|visit|state.get|'scroll_before_notice'|not old_key and (old_page in ('文書', '編集・承認') or old_params.get('board')) and state.get('url')|
|components/ui.py:727|visit|読込|'url'|not old_key and (old_page in ('文書', '編集・承認') or old_params.get('board')) and state.get('url')|
|components/ui.py:739|visit|state.get|'reader_turns'|—|
|components/ui.py:742|visit|state.get|'view'|—|
|components/ui.py:773|visit|state.get|'me'|—|
|components/ui.py:784|visit|state.get|'view'|citation|
|components/ui.py:800|visit|更新|'me'|—|
|components/ui.py:808|visit|state.get|'url'|—|
|components/ui.py:1012|visit|state.update|next_page|—|
|components/ui.py:1014|visit|更新|'list_url'|params.get('board') and page == '操作履歴'|
|components/ui.py:1016|visit|更新|'list_url'|page in ('文書', '編集・承認') and (not key)|
|components/ui.py:1020|visit|更新|'list_url'|not (page in ('文書', '編集・承認') and (not key)) and key|
|components/ui.py:1026|visit|state.update|url|history|
|components/ui.py:1026|visit|state.update|index|history|
|components/ui.py:1031|visit|読込|'denied'|—|
|components/ui.py:1038|copy_link|更新|'message'|—|
|components/ui.py:1044|navigate|state.get|'page'|—|
|components/ui.py:1044|navigate|state.get|'board_return'|—|
|components/ui.py:1044|navigate|state.get|'work_return'|—|
|pages/governance_ui.py:36|refresh_stale_access|更新|'message'|—|
|pages/governance_ui.py:46|withdraw_access|更新|'message'|—|
|pages/governance_ui.py:68|vote_access|更新|'message'|—|
|pages/governance_ui.py:84|revoke|更新|'message'|—|
|pages/governance_ui.py:88|access_page|読込|'requests'|—|
|pages/governance_ui.py:90|access_page|読込|'requests'|—|
|pages/governance_ui.py:91|access_page|読込|'requests'|—|
|pages/governance_ui.py:130|access_card|読込|'me'|—|
|pages/governance_ui.py:135|access_card|読込|'groups'|row['can_vote']|
|pages/governance_ui.py:150|access_card|読込|'me'|not (row['can_vote'])|
|pages/governance_ui.py:156|choose_field|更新|'view'|—|
|pages/governance_ui.py:177|save_policy|読込|'policy'|—|
|pages/governance_ui.py:181|save_policy|更新|'message'|—|
|pages/governance_ui.py:185|configuration|読込|'view'|—|
|pages/governance_ui.py:207|configuration|読込|'fields'|—|
|pages/governance_ui.py:213|configuration|読込|'policy'|—|
|pages/governance_ui.py:214|configuration|読込|'policy'|—|
|pages/governance_ui.py:215|configuration|読込|'policy'|—|
|pages/intake_ui.py:133|import_form.refresh|更新|'dirty'|files|
|pages/intake_ui.py:138|import_form.choose|読込|'busy'|—|
|pages/intake_ui.py:144|import_form.remove|読込|'busy'|—|
|pages/intake_ui.py:160|import_form.drop|読込|'busy'|—|
|pages/intake_ui.py:210|import_form|読込|'projects'|—|
|pages/manual.py:145|guides|読込|'url'|—|
|pages/manual.py:179|guides|state.get|'guide_role'|—|
|pages/reader.py:114|remember_reader_position|state.get|'reader_drawer'|—|
|pages/reader.py:114|remember_reader_position|state.get|'view'|—|
|pages/reader.py:118|remember_reader_position|更新|'reader_resume'|—|
|pages/reader.py:123|resume_reader|state.pop|'reader_resume'|—|
|pages/reader.py:124|resume_reader|state.get|'reader_drawer'|—|
|pages/reader.py:126|resume_reader|state.get|'view'|not data|
|pages/reader.py:132|resume_reader|state.get|'view'|—|
|pages/reader.py:133|resume_reader|state.pop|'reader_drawer'|not dialog or (state.get('view') or {}).get('id') != data['revision']|
|pages/reader.py:144|resume_reader|読込|'message'|—|
|pages/reader.py:144|resume_reader|読込|'error'|—|
|pages/reader.py:148|open_drawer|state.get|'reader_drawer'|—|
|pages/reader.py:151|open_drawer|更新|'reader_drawer'|—|
|pages/reader.py:158|close_drawer|state.pop|'reader_drawer'|—|
|pages/review_ui.py:30|prepare|state.update|view|—|
|pages/review_ui.py:30|prepare|state.update|result|—|
|pages/review_ui.py:30|prepare|state.update|candidates|—|
|pages/review_ui.py:30|prepare|state.update|fact_draft|—|
|pages/review_ui.py:36|refresh_candidates|更新|'candidates'|—|
|pages/review_ui.py:41|clear_denied_candidates|更新|'fact_draft'|—|
|pages/review_ui.py:44|clear_denied_candidates|更新|'candidates'|—|
|pages/review_ui.py:65|evaluate|読込|'candidates'|—|
|pages/review_ui.py:77|evaluate|更新|'result'|—|
|pages/review_ui.py:81|evaluate|更新|'view'|—|
|pages/review_ui.py:82|evaluate|更新|'dirty'|—|
|pages/review_ui.py:83|evaluate|更新|'fact_draft'|—|
|pages/review_ui.py:88|replay|更新|'result'|—|
|pages/review_ui.py:91|replay|更新|'result'|—|
|pages/review_ui.py:92|replay|更新|'view'|—|
|pages/review_ui.py:93|replay|更新|'dirty'|—|
|pages/review_ui.py:144|reviews|読込|'result'|—|
|pages/review_ui.py:146|reviews|読込|'view'|—|
|pages/review_ui.py:148|reviews|読込|'dirty'|(rule := state['view'])|
|pages/review_ui.py:149|reviews|state.get|'fact_draft'|(rule := state['view'])|
|pages/review_ui.py:157|reviews|読込|'candidates'|(rule := state['view'])|
|pages/review_ui.py:195|reviews|読込|'projects'|—|
|pages/review_ui.py:203|reviews|読込|'rules'|—|
|pages/review_ui.py:206|reviews|読込|'projects'|—|
|pages/review_ui.py:207|reviews|読込|'me'|—|
|pages/review_ui.py:211|reviews|読込|'me'|not (rule['approved_by'])|
|pages/workspace.py:116|open_created_document|state.get|'view'|—|
|pages/workspace.py:117|open_created_document|state.get|'denied'|—|
|pages/workspace.py:129|prepare_import|更新|'dirty'|—|
|pages/workspace.py:130|prepare_import|更新|'message'|—|
|pages/workspace.py:134|settings|読込|'view'|—|
|pages/workspace.py:142|settings|読込|'me'|any((isinstance(stage, dict) for name in ('steps', 'access_steps') for stage in proposed[name]))|
|pages/workspace.py:153|suggest_metadata|読込|'groups'|—|
|pages/workspace.py:160|suggest_metadata|更新|'dirty'|found|
|pages/workspace.py:173|preview|state.get|'view'|—|
|pages/workspace.py:184|preview|state.get|'view'|—|
|pages/workspace.py:279|refresh_cover|読込|'view'|—|
|pages/workspace.py:311|editor_attachment_inventory|読込|'view'|—|
|pages/workspace.py:312|editor_attachment_inventory|state.get|'use_personal'|—|
|pages/workspace.py:312|editor_attachment_inventory|state.get|'personal'|—|
|pages/workspace.py:360|collect_attachments|読込|'view'|—|
|pages/workspace.py:372|collect_attachments|state.get|'use_personal'|—|
|pages/workspace.py:375|collect_attachments|state.get|'use_personal'|—|
|pages/workspace.py:375|collect_attachments|state.get|'personal'|—|
|pages/workspace.py:398|save|読込|'view'|—|
|pages/workspace.py:421|save|更新|'message'|—|
|pages/workspace.py:444|personal_finished|更新|'personal'|—|
|pages/workspace.py:445|personal_finished|読込|'view'|—|
|pages/workspace.py:446|personal_finished|state.update|use_personal|—|
|pages/workspace.py:446|personal_finished|state.update|dirty|—|
|pages/workspace.py:446|personal_finished|state.update|message|—|
|pages/workspace.py:448|personal_finished|更新|'preserve_editor_after_save'|latest|
|pages/workspace.py:464|personal_request|state.pop|'personal_retry'|—|
|pages/workspace.py:479|keep_personal|読込|'view'|—|
|pages/workspace.py:495|keep_personal|state.get|'personal_retry'|—|
|pages/workspace.py:499|keep_personal|state.pop|'personal_retry'|pending and pending['document'] == settings['id'] and prior['expected'] != settings['sequence']|
|pages/workspace.py:505|keep_personal|更新|'personal'|pending and pending['document'] == settings['id']|
|pages/workspace.py:506|keep_personal|state.pop|'personal_retry'|pending and pending['document'] == settings['id']|
|pages/workspace.py:511|keep_personal|state.update|use_personal|pending and pending['document'] == settings['id'] and personal_signature() != signature|
|pages/workspace.py:511|keep_personal|state.update|dirty|pending and pending['document'] == settings['id'] and personal_signature() != signature|
|pages/workspace.py:511|keep_personal|state.update|preserve_editor_after_save|pending and pending['document'] == settings['id'] and personal_signature() != signature|
|pages/workspace.py:516|keep_personal|state.get|'personal'|—|
|pages/workspace.py:519|keep_personal|更新|'personal_retry'|—|
|pages/workspace.py:521|keep_personal|state.pop|'personal_retry'|—|
|pages/workspace.py:524|keep_personal|state.pop|'personal_retry'|—|
|pages/workspace.py:538|open_submission|読込|'busy'|—|
|pages/workspace.py:544|close_submission|読込|'busy'|—|
|pages/workspace.py:549|block_submission_cancel|読込|'busy'|—|
|pages/workspace.py:558|confirm_submission|読込|'view'|—|
|pages/workspace.py:599|load_personal|state.update|use_personal|allow_leave()|
|pages/workspace.py:599|load_personal|state.update|dirty|allow_leave()|
|pages/workspace.py:603|show_versions|更新|'history_detail'|—|
|pages/workspace.py:604|show_versions|更新|'versions'|—|
|pages/workspace.py:608|show_archived_version|更新|'history_detail'|—|
|pages/workspace.py:609|show_archived_version|更新|'history_detail'|—|
|pages/workspace.py:627|change_publication|更新|'message'|—|
|pages/workspace.py:642|withdraw_submission|更新|'message'|—|
|pages/workspace.py:645|withdraw_submission|更新|'message'|—|
|pages/workspace.py:649|vote|読込|'view'|—|
|pages/workspace.py:673|vote|更新|'message'|—|
|pages/workspace.py:790|content|state.get|'reader_excerpt'|—|
|pages/workspace.py:791|content|state.get|'reader_native'|—|
|pages/workspace.py:919|try_approval_route|読込|'view'|—|
|pages/workspace.py:937|try_approval_route|読込|'groups'|—|
|pages/workspace.py:1005|approval_preview_controls|読込|'me'|—|
|pages/workspace.py:1007|approval_preview_controls|読込|'me'|—|
|pages/workspace.py:1038|edit_page|読込|'view'|—|
|pages/workspace.py:1064|edit_page|読込|'me'|doc and doc.get('id')|
|pages/workspace.py:1072|edit_page|読込|'groups'|doc and doc.get('id') and doc.get('progress', {}).get('can_vote') and (not doc.get('actions_stale'))|
|pages/workspace.py:1091|edit_page|state.get|'versions'|doc and settings_doc['published']|
|pages/workspace.py:1104|edit_page|state.get|'history_detail'|doc and settings_doc['published']|
|pages/workspace.py:1122|edit_page|state.get|'personal'|doc|
|pages/workspace.py:1125|edit_page|state.get|'use_personal'|doc|
|pages/workspace.py:1125|edit_page|state.get|'personal'|doc|
|pages/workspace.py:1149|edit_page|state.get|'history_detail'|doc|
|pages/workspace.py:1155|edit_page|読込|'me'|doc|
|pages/workspace.py:1157|edit_page|読込|'groups'|doc|
|pages/workspace.py:1198|edit_page|読込|'projects'|—|
|pages/workspace.py:1202|edit_page|読込|'projects'|state['projects']|
|pages/workspace.py:1208|edit_page|読込|'docs'|—|
|pages/workspace.py:1209|edit_page|読込|'docs'|—|
|pages/workspace.py:1210|edit_page|state.get|'section_page'|—|
|pages/workspace.py:1225|edit_page|読込|'docs'|—|
|pages/workspace.py:1234|group_dictionary_allowed|読込|'me'|—|
|pages/workspace.py:1247|new_parent_options|読込|'groups'|—|
|pages/workspace.py:1247|new_parent_options|読込|'me'|—|
|pages/workspace.py:1272|group_input_validation|読込|'me'|—|
|pages/workspace.py:1298|save_group|更新|'message'|—|
|pages/workspace.py:1302|choose_group|更新|'view'|—|
|pages/workspace.py:1306|show_roster|更新|'roster'|—|
|pages/workspace.py:1313|invite_person|更新|'message'|—|
|pages/workspace.py:1322|preview_admin_change|state.update|change_preview|—|
|pages/workspace.py:1322|preview_admin_change|state.update|dirty|—|
|pages/workspace.py:1326|commit_admin_change|読込|'change_preview'|—|
|pages/workspace.py:1330|commit_admin_change|更新|'change_preview'|—|
|pages/workspace.py:1332|commit_admin_change|更新|'change_preview'|—|
|pages/workspace.py:1336|commit_admin_change|更新|'message'|—|
|pages/workspace.py:1339|commit_admin_change|更新|'change_preview'|—|
|pages/workspace.py:1345|commit_admin_change|更新|'message'|—|
|pages/workspace.py:1348|commit_admin_change|更新|'message'|—|
|pages/workspace.py:1364|change_controls|state.get|'change_preview'|—|
|pages/workspace.py:1399|change_controls|読込|'groups'|—|
|pages/workspace.py:1427|load_profile|更新|'profile'|—|
|pages/workspace.py:1431|load_profile_contact|読込|'profile'|—|
|pages/workspace.py:1438|load_profile_contact|更新|'profile'|—|
|pages/workspace.py:1443|load_profile_contact|更新|'dirty'|—|
|pages/workspace.py:1453|save_profile|更新|'message'|—|
|pages/workspace.py:1457|organizations|読込|'view'|—|
|pages/workspace.py:1460|organizations|state.get|'profile'|group is None|
|pages/workspace.py:1472|organizations|読込|'me'|group is None|
|pages/workspace.py:1474|organizations|読込|'groups'|group is None|
|pages/workspace.py:1476|organizations|読込|'me'|group is None|
|pages/workspace.py:1486|organizations|読込|'fields'|group is None|
|pages/workspace.py:1487|organizations|読込|'groups'|group is None|
|pages/workspace.py:1494|organizations|state.get|'roster'|group is None and g.get('can_list_members')|
|pages/workspace.py:1494|organizations|読込|'roster'|group is None and g.get('can_list_members')|
|pages/workspace.py:1495|organizations|読込|'roster'|group is None and g.get('can_list_members') and state.get('roster') and state['roster'][0] == g['id']|
|pages/workspace.py:1501|organizations|読込|'me'|group is None|
|pages/workspace.py:1502|organizations|読込|'me'|group is None|
|pages/workspace.py:1513|organizations|読込|'fields'|—|
|pages/workspace.py:1514|organizations|読込|'me'|—|
|pages/workspace.py:1521|organizations|読込|'me'|—|
|pages/workspace.py:1549|organizations|読込|'me'|—|
|runtime/reader_state.py:17|clear_reader_chat|state.pop|key|—|
|runtime/reader_state.py:27|prune_reader_chat|state.get|'reader_turns'|—|
|runtime/reader_state.py:38|hide_unconfirmed_reader_chat|state.get|'reader_turns'|—|
|runtime/reader_state.py:45|hide_unconfirmed_reader_chat|state.pop|key|key in state|
|runtime/reader_state.py:52|begin_reader_request|更新|'reader_request'|—|
|runtime/reader_state.py:57|finish_reader_request|state.get|'reader_request'|—|
|runtime/reader_state.py:59|finish_reader_request|state.pop|'reader_request'|—|
|runtime/reader_state.py:65|refresh_visible_results|state.get|'refresh_results'|—|
|runtime/reader_state.py:65|refresh_visible_results|読込|'busy'|—|
|runtime/reader_state.py:67|refresh_visible_results|state.get|'refresh_results'|—|
|runtime/reader_state.py:68|refresh_visible_results|state.pop|'refresh_results'|not hidden() and state.get('refresh_results') == href|
|runtime/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|
