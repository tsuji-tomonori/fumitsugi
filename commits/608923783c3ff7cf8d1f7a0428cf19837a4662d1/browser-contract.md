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
|初期表示・再読込|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/access-requests`](apis/requests_api_access_requests_get.md)|申請者または対象の承認担当|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込|[`GET /api/activity`](apis/activity_list_api_activity_get.md)|本人または所属内の監査担当・管理者|200|SELECT audit、SELECT governance|
|初期表示・再読込|[`GET /api/approval-policy`](apis/approval_policy_api_approval_policy_get.md)|管理者|200|SELECT governance、SELECT policy|
|初期表示・再読込|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込|[`GET /api/documents`](apis/documents_api_documents_get.md)|本人が閲覧できる公開版または作業版|200|SELECT doc、SELECT field、SELECT governance、SELECT group|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|200|INSERT audit、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|403|SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance|
|初期表示・再読込|[`GET /api/documents/{key}`](apis/doc_read_api_documents__key__get.md)|本人が閲覧できる公開版または作業版、節を含む|404|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT doc、SELECT governance|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md)|添付を含む版の閲覧権限|404|SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|200|SELECT audit、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込|[`GET /api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md)|所属内の監査担当・管理者|403|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込|[`GET /api/documents/{key}/personal-draft`](apis/draft_read_api_documents__key__personal_draft_get.md)|現在編集できる本人のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft|
|初期表示・再読込|[`GET /api/documents/{key}/versions`](apis/public_history_api_documents__key__versions_get.md)|編集担当、確定した公開版のみ|200|SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev|
|初期表示・再読込|[`GET /api/documents/{key}/versions`](apis/public_history_api_documents__key__versions_get.md)|編集担当、確定した公開版のみ|403|SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込|[`GET /api/groups`](apis/groups_api_groups_get.md)|本人に表示可能な所属先|200|SELECT field、SELECT governance、SELECT group|
|初期表示・再読込|[`GET /api/inquiry-threads`](apis/inquiry_threads_api_inquiry_threads_get.md)|本人・運営担当者。回答と経緯は本人または現在の担当者のみ|200|SELECT governance、SELECT inquiry|
|初期表示・再読込|[`GET /api/me`](apis/me_api_me_get.md)|認証した本人|200|SELECT governance|
|初期表示・再読込|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT decision、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込|[`GET /api/messages`](apis/messages_list_api_messages_get.md)|現在の所属と要対応状況に応じた本人の通知|200|SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込|[`GET /api/metadata`](apis/metadata_api_metadata_get.md)|認証済み利用者|200|SELECT field、SELECT governance|
|初期表示・再読込|[`GET /api/notices`](apis/notices_api_notices_get.md)|本人が閲覧できる公開版|200|SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/profile`](apis/my_profile_api_profile_get.md)|本人の氏名と表示名|200|SELECT governance、SELECT profile|
|初期表示・再読込|[`GET /api/shelf`](apis/personal_shelf_api_shelf_get.md)|本人の履歴・お気に入りのうち現在も閲覧可能な文書|200|SELECT access、SELECT doc、SELECT favorite、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev|
|初期表示・再読込|[`GET /api/usage`](apis/usage_summary_api_usage_get.md)|閲覧できる公開文書の所有者または所属の監査担当|200|SELECT access、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile|
|初期表示・再読込|[`POST /api/access-requests/{key}/revocation`](apis/revoke_access_api_access_requests__key__revocation_post.md)|公開対象内の承認管理者|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT decision、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/activity/{trace}/inquiries`](apis/submit_inquiry_api_activity__trace__inquiries_post.md)|現在も参照できる要求IDの問い合わせ|200|INSERT inquiry、INSERT inquiry-audit、SELECT governance、SELECT inquiry|
|初期表示・再読込|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込|[`POST /api/answers`](apis/answer_api_answers_post.md)|本人が閲覧できる公開版の節からの引用|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|INSERT bulletin、SELECT bulletin、SELECT governance、SELECT group|
|初期表示・再読込|[`POST /api/bulletins`](apis/send_bulletin_api_bulletins_post.md)|管理者、送信時に宛先の再照合が必要|200|SELECT governance、SELECT group|
|初期表示・再読込|[`POST /api/documents`](apis/doc_new_api_documents_post.md)|プロジェクト所属者|201|INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access-history、INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|201|INSERT access、INSERT audit、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md)|公開対象に含まれる閲覧申請者|409|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/publication`](apis/publication_control_api_documents__key__publication_post.md)|文書の管理担当|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT outbox、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT rev、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md)|文書の編集担当|201|INSERT audit、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT decision、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、INSERT outbox、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込|[`POST /api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md)|現在段の担当者、自己承認不可|200|INSERT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev|
|初期表示・再読込|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance|
|初期表示・再読込|[`POST /api/groups`](apis/group_new_api_groups_post.md)|設定種別・親所属の作成条件を満たす利用者|201|INSERT group、SELECT field、SELECT governance、SELECT group、UPDATE group|
|初期表示・再読込|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、INSERT inquiry-notice、SELECT governance、SELECT inquiry、UPDATE inquiry|
|初期表示・再読込|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|200|INSERT inquiry-audit、SELECT governance、SELECT inquiry、UPDATE inquiry|
|初期表示・再読込|[`POST /api/inquiry-threads/{key}`](apis/inquiry_action_api_inquiry_threads__key__post.md)|本人の完了確認と、運営管理者の引受・引継・担当中の回答|409|SELECT governance、SELECT inquiry|
|初期表示・再読込|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group|
|初期表示・再読込|[`POST /api/search`](apis/search_api_search_post.md)|本人が閲覧できる公開版の節|200|SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev|
|初期表示・再読込|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|INSERT personal-draft、SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`PUT /api/documents/{key}/personal-draft`](apis/draft_store_api_documents__key__personal_draft_put.md)|現在編集できる本人、同一世代のみ|200|SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT policy、UPDATE doc、UPDATE group、UPDATE personal-draft、UPDATE policy|
|初期表示・再読込|[`PUT /api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md)|文書の管理担当|200|SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`PUT /api/groups/{key}`](apis/group_edit_api_groups__key__put.md)|管理者または所属先のリーダー|200|SELECT field、SELECT governance、SELECT group、UPDATE group|
|初期表示・再読込|[`PUT /api/messages/{key}/read`](apis/read_message_api_messages__key__read_put.md)|本人に現在表示できる通知だけ|200|INSERT read-receipt、SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev|
|初期表示・再読込|[`PUT /api/profile`](apis/save_profile_api_profile_put.md)|利用中の本人、読込時と同じ世代のみ|200|INSERT profile、SELECT governance、SELECT profile|
|初期表示・再読込|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|DELETE favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
|初期表示・再読込|[`PUT /api/shelf/{key}`](apis/change_shelf_api_shelf__key__put.md)|本人、現在の公開版を閲覧可能な場合のみ|200|INSERT favorite、SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy|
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
|画面での成功未観測|[`POST /api/audit-export`](apis/audit_export_api_audit_export_post.md)|当該組織に現在所属する管理者・監査担当のみ|未観測|HTTP受入を参照|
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

- `GET /api/access-requests`　初期表示・再読込、操作ガイド、操作履歴、文書、編集・承認、質問、閲覧申請
- `GET /api/activity`　初期表示・再読込、操作ガイド、操作履歴、閲覧申請
- `GET /api/activity/{trace}`　操作履歴
- `GET /api/approval-policy`　メタデータ・承認設定、初期表示・再読込、操作ガイド、文書、組織、閲覧状況
- `GET /api/documents`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/documents/{key}`　初期表示・再読込、文書、編集・承認
- `GET /api/documents/{key}/attachments/{name}`　初期表示・再読込、文書、編集・承認
- `GET /api/documents/{key}/audit`　初期表示・再読込、閲覧状況
- `GET /api/documents/{key}/metrics`　閲覧状況
- `GET /api/documents/{key}/personal-draft`　初期表示・再読込、編集・承認
- `GET /api/documents/{key}/versions`　初期表示・再読込
- `GET /api/groups`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/groups/{key}/members`　組織
- `GET /api/inquiries`　画面での成功未観測
- `GET /api/inquiry-threads`　初期表示・再読込、操作履歴
- `GET /api/me`　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- `GET /api/messages`　公開通知、初期表示・再読込、操作ガイド、閲覧申請
- `GET /api/metadata`　メタデータ・承認設定、公開通知、初期表示・再読込、操作ガイド、操作履歴、文書、組織、質問、閲覧状況
- `GET /api/notices`　公開通知、初期表示・再読込、操作ガイド、閲覧申請
- `GET /api/profile`　初期表示・再読込、組織
- `GET /api/reviews/{key}`　レビュー
- `GET /api/rules`　レビュー、編集・承認
- `GET /api/shelf`　初期表示・再読込、文書
- `GET /api/usage`　初期表示・再読込、閲覧状況
- `POST /api/access-requests/{key}/revocation`　初期表示・再読込、閲覧申請
- `POST /api/access-requests/{key}/votes`　初期表示・再読込、閲覧申請
- `POST /api/access-requests/{key}/withdrawal`　閲覧申請
- `POST /api/activity/{trace}/inquiries`　初期表示・再読込、操作履歴、質問
- `POST /api/answers`　初期表示・再読込、文書、質問
- `POST /api/audit-export`　画面での成功未観測
- `POST /api/bulletins`　初期表示・再読込
- `POST /api/documents`　初期表示・再読込、文書、編集・承認
- `POST /api/documents/{key}/access-requests`　初期表示・再読込、文書、閲覧申請
- `POST /api/documents/{key}/publication`　初期表示・再読込
- `POST /api/documents/{key}/revisions`　初期表示・再読込、文書、編集・承認
- `POST /api/documents/{key}/votes`　初期表示・再読込、編集・承認
- `POST /api/documents/{key}/withdrawal`　編集・承認
- `POST /api/groups`　初期表示・再読込、文書、組織
- `POST /api/inquiry-threads/{key}`　初期表示・再読込、操作履歴
- `POST /api/invitations`　画面での成功未観測
- `POST /api/organization-changes`　組織
- `POST /api/organization-changes/preview`　組織
- `POST /api/rules`　レビュー
- `POST /api/rules/{key}/approve`　レビュー
- `POST /api/rules/{key}/reviews`　レビュー
- `POST /api/search`　レビュー、初期表示・再読込、操作履歴、文書
- `PUT /api/approval-policy`　メタデータ・承認設定、文書
- `PUT /api/documents/{key}/personal-draft`　初期表示・再読込、編集・承認
- `PUT /api/documents/{key}/settings`　初期表示・再読込
- `PUT /api/groups/{key}`　初期表示・再読込
- `PUT /api/messages/{key}/read`　初期表示・再読込
- `PUT /api/metadata/{key}`　メタデータ・承認設定
- `PUT /api/profile`　初期表示・再読込、組織
- `PUT /api/shelf/{key}`　初期表示・再読込、文書

## 権限条件から画面を探す

- プロジェクトリーダー、承認済みの規程　レビュー
- プロジェクト所属者　レビュー、初期表示・再読込、文書、編集・承認
- プロジェクト所属者、根拠の閲覧権限　レビュー
- 公開対象に含まれる閲覧申請者　初期表示・再読込、文書、閲覧申請
- 公開対象内の承認管理者　初期表示・再読込、閲覧申請
- 利用中の本人、読込時と同じ世代のみ　初期表示・再読込、組織
- 当該組織に現在所属する管理者・監査担当のみ　画面での成功未観測
- 所属内の監査担当・管理者　初期表示・再読込、閲覧状況
- 所属内の監査担当・管理者または文書の所有者　閲覧状況
- 文書の管理担当　初期表示・再読込
- 文書の編集担当　初期表示・再読込、文書、編集・承認
- 本人、現在の公開版を閲覧可能な場合のみ　初期表示・再読込、文書
- 本人が閲覧できる公開版　公開通知、初期表示・再読込、操作ガイド、閲覧申請
- 本人が閲覧できる公開版の節　レビュー、初期表示・再読込、操作履歴、文書
- 本人が閲覧できる公開版の節からの引用　初期表示・再読込、文書、質問
- 本人が閲覧できる公開版または作業版　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 本人が閲覧できる公開版または作業版、節を含む　初期表示・再読込、文書、編集・承認
- 本人に現在表示できる通知だけ　初期表示・再読込
- 本人に表示可能な所属先　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 本人の完了確認と、運営管理者の引受・引継・担当中の回答　初期表示・再読込、操作履歴
- 本人の履歴・お気に入りのうち現在も閲覧可能な文書　初期表示・再読込、文書
- 本人の氏名と表示名　初期表示・再読込、組織
- 本人または所属内の監査担当・管理者　初期表示・再読込、操作ガイド、操作履歴、閲覧申請
- 本人・運営担当者。回答と経緯は本人または現在の担当者のみ　初期表示・再読込、操作履歴
- 添付を含む版の閲覧権限　初期表示・再読込、文書、編集・承認
- 現在の所属と要対応状況に応じた本人の通知　公開通知、初期表示・再読込、操作ガイド、閲覧申請
- 現在も参照できる本人または組織の履歴　操作履歴
- 現在も参照できる要求IDの問い合わせ　初期表示・再読込、操作履歴、質問
- 現在も編集権を持つ提出者本人、承認待ちの版のみ　編集・承認
- 現在も閲覧対象である申請者本人、承認待ちの世代のみ　閲覧申請
- 現在段の担当者、自己承認不可　初期表示・再読込、編集・承認、閲覧申請
- 現在編集できる本人、同一世代のみ　初期表示・再読込、編集・承認
- 現在編集できる本人のみ　初期表示・再読込、編集・承認
- 申請者または対象の承認担当　初期表示・再読込、操作ガイド、操作履歴、文書、編集・承認、質問、閲覧申請
- 管理者　メタデータ・承認設定、初期表示・再読込、操作ガイド、文書、画面での成功未観測、組織、閲覧状況
- 管理者、影響確認の受領票が必要　組織
- 管理者、所属者または所属先の管理担当　組織
- 管理者、送信時に宛先の再照合が必要　初期表示・再読込
- 管理者または所属先のリーダー　初期表示・再読込
- 編集担当、確定した公開版のみ　初期表示・再読込
- 規程のプロジェクト所属者　レビュー、編集・承認
- 規程作成者以外のプロジェクトリーダー　レビュー
- 設定種別・親所属の作成条件を満たす利用者　初期表示・再読込、文書、組織
- 認証した本人　メタデータ・承認設定、レビュー、公開通知、初期表示・再読込、操作ガイド、操作履歴、文書、組織、編集・承認、質問、閲覧状況、閲覧申請
- 認証済み利用者　メタデータ・承認設定、公開通知、初期表示・再読込、操作ガイド、操作履歴、文書、組織、質問、閲覧状況
- 運営管理者、本文を含まない受付一覧　画面での成功未観測
- 閲覧できる公開文書の所有者または所属の監査担当　初期表示・再読込、閲覧状況

## 役割ごとの入口

- 一般　文書、質問、操作ガイド、閲覧申請、公開通知、操作履歴、組織
- 執筆者　文書、質問、操作ガイド、編集・承認、レビュー、閲覧申請、公開通知、操作履歴、組織
- 監査　文書、質問、操作ガイド、閲覧申請、公開通知、操作履歴、組織、閲覧状況
- 管理者　文書、質問、操作ガイド、閲覧申請、公開通知、操作履歴、組織、メタデータ・承認設定
