# レコード種別ごとの読み書き

バックエンドがレコード種別を指定する呼び出し箇所を示す。

| 種別 | 操作 | 呼び出し元 |
| --- | --- | --- |
| `access` | 一覧 | `governance.access_requests`, `organization_changes.impact` |
| `access` | 削除 | `verification_cleanup.cleanup` |
| `access` | 取得 | `governance.access_vote`, `governance.approval_preview`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `verification_cleanup.native_receipt`, `wiki.visible` |
| `access` | 登録・更新 | `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access` |
| `access-history` | 登録・更新 | `governance.request_access` |
| `audit` | 一覧 | `activity.history`, `activity.shelf`, `insights.audit_rows`, `insights.report` |
| `audit` | 削除 | `verification_cleanup.cleanup` |
| `audit` | 文書別の索引照会 | `activity.metrics`, `insights.audit_rows`, `office_versions.released`, `verification_cleanup.cleanup`, `wiki.allowed`, `wiki.archive`, `wiki.published_versions` |
| `audit` | 登録 | `wiki.event` |
| `audit` | 要求IDの監査照会 | `activity.history`, `insights.audit_rows` |
| `audit-export` | 登録・更新 | `insights.export` |
| `audit-trace` | 登録 | `wiki.event` |
| `audit-trace` | 要求IDの索引照会 | `activity.history`, `insights.audit_rows` |
| `bulletin` | 一覧 | `messages.items` |
| `bulletin` | 取得 | `messages.bulletin` |
| `bulletin` | 登録・更新 | `messages.bulletin` |
| `decision` | 取得 | `governance.access_requests`, `insights.audit_rows`, `wiki.read` |
| `decision` | 登録・更新 | `governance.decision` |
| `doc` | 一覧 | `activity.audit_documents`, `insights.report`, `messages.items`, `organization_changes.impact`, `verification_cleanup.cleanup`, `wiki.listing` |
| `doc` | 削除 | `verification_cleanup.cleanup` |
| `doc` | 取得 | `activity.audit_documents`, `catalog.full_documents`, `citations.current_hits`, `citations.verified_index_hits`, `documents.documents`, `documents.fetch`, `governance.access_requests`, `governance.access_vote`, `governance.approval_preview`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `insights.audit_rows`, `reviews.evaluate`, `reviews.replay`, `wiki.allowed`, `wiki.archive`, `wiki.control`, `wiki.document`, `wiki.evidence_sections`, `wiki.personal_draft`, `wiki.published_versions`, `wiki.readable_revision`, `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication`, `worker.process` |
| `doc` | 登録・更新 | `activity.bookmark`, `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `organization_changes.apply`, `reviews.evaluate`, `wiki.control`, `wiki.document`, `wiki.personal_draft`, `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication` |
| `favorite` | 一覧 | `activity.shelf` |
| `favorite` | 取得 | `activity.bookmark` |
| `field` | 一覧 | `governance.fields` |
| `governance` | 取得 | `organization_changes.administrators` |
| `governance` | 登録・更新 | `organization_changes.apply`, `wiki.fence` |
| `group` | 一覧 | `catalog.aggregate_page`, `directory.roster`, `governance.approval_preview`, `governance.blocked_stages`, `governance.groups`, `governance.route_assigned`, `governance.validate_routes`, `governance.voted_by_current`, `insights.report`, `organization_changes.impact`, `verification_cleanup.cleanup`, `wiki.fence`, `wiki.search_documents` |
| `group` | 削除 | `organization_changes.apply`, `verification_cleanup.cleanup` |
| `group` | 取得 | `governance.approval_preview`, `governance.assignee_candidates`, `governance.belongs`, `governance.blocked_stages`, `governance.validate_routes`, `reviews.approve`, `reviews.evaluate`, `reviews.replay`, `reviews.rule`, `reviews.rules`, `wiki.audience`, `wiki.document`, `wiki.editor`, `wiki.fence`, `wiki.group`, `wiki.manages_document`, `wiki.scopes`, `wiki.validate_groups`, `wiki.visible` |
| `group` | 登録・更新 | `governance.validate_routes`, `organization_changes.apply`, `reviews.approve`, `reviews.evaluate`, `reviews.rule`, `wiki.fence`, `wiki.group`, `wiki.validate_groups` |
| `hidden-view` | 一覧 | `activity.shelf` |
| `index` | 取得 | `wiki.evidence_sections` |
| `index` | 登録・更新 | `worker.process` |
| `inquiry` | 一覧 | `activity.inbox`, `activity.threads`, `organization_changes.impact` |
| `inquiry` | 取得 | `activity.inquire` |
| `inquiry` | 登録・更新 | `activity.inquire`, `activity.transition` |
| `inquiry-audit` | 登録・更新 | `activity.inquire`, `activity.transition` |
| `inquiry-notice` | 登録・更新 | `activity.transition` |
| `notice` | 一覧 | `messages.items` |
| `notice` | 取得 | `wiki.page` |
| `notice` | 登録・更新 | `worker.process` |
| `office-draft` | 取得 | `office_versions.draft` |
| `office-draft` | 登録・更新 | `office.save`, `office_versions.bind` |
| `office-operation` | 取得 | `office.retry` |
| `office-operation` | 登録・更新 | `office.save` |
| `office-presence` | 取得 | `office.presence` |
| `office-presence` | 登録・更新 | `office.presence` |
| `org-audit` | 取得 | `organization_changes.apply` |
| `org-audit` | 登録・更新 | `organization_changes.apply` |
| `outbox` | 一覧 | `outbox.recover` |
| `outbox` | 削除 | `worker.process` |
| `outbox` | 取得 | `worker.process` |
| `outbox` | 登録・更新 | `outbox.recover`, `wiki.publish` |
| `personal-draft` | 取得 | `wiki.personal_draft` |
| `personal-draft` | 登録・更新 | `wiki.personal_draft` |
| `personal-draft-file` | 取得 | `wiki.personal_draft`, `wiki.store_personal_attachments` |
| `personal-draft-file` | 登録・更新 | `wiki.store_personal_attachments` |
| `policy` | 取得 | `governance.policy` |
| `policy` | 登録・更新 | `organization_changes.apply`, `wiki.fence` |
| `profile` | 一覧 | `insights.report` |
| `profile` | 取得 | `directory.invite`, `directory.own_profile`, `directory.roster`, `governance.approval_preview`, `organization_changes.impact` |
| `profile` | 登録・更新 | `directory.invite`, `directory.own_profile`, `organization_changes.apply` |
| `read-receipt` | 一覧 | `messages.feed` |
| `read-receipt` | 登録・更新 | `messages.feed` |
| `rev` | 取得 | `citations.current_hits`, `citations.verified_index_hits`, `governance.approval_preview`, `governance.publication_record`, `organization_changes.impact`, `verification_cleanup.cleanup`, `verification_cleanup.native_receipt`, `wiki.allowed`, `wiki.archive`, `wiki.evidence_sections`, `wiki.previous_edition`, `wiki.published_versions`, `wiki.vote`, `wiki.withdraw_publication`, `wiki.work_revision`, `worker.process` |
| `rev` | 登録・更新 | `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication` |
| `review` | 取得 | `reviews.replay` |
| `review` | 登録・更新 | `reviews.evaluate` |
| `rule` | 一覧 | `organization_changes.impact`, `reviews.rules` |
| `rule` | 取得 | `reviews.approve`, `reviews.evaluate`, `reviews.replay` |
| `rule` | 登録・更新 | `reviews.approve`, `reviews.rule` |

## 物理表・論理レコードの登録と検査範囲

SQLiteのDDLから物理表・列・主キーを照合。version は物理的な排他制御、payload内の世代・文書更新番号は業務上の状態。
kindごとの不変条件は業務の検査対象で、DDLだけで保証する条件や全操作の形式証明ではない。
形式対応は記載した有限の状態・操作・観測に限る。任意のユーザー数、全SQL経路、組織階層、承認図、実DSQL並行性・移行・障害復元の一般証明ではない。

| 論理種別 | 検査対象の不変条件 | 操作 | 形式仕様の関連範囲 |
|---|---|---|---|
|`office-draft`|共同下書きの保存世代と申請済みのOffice版を分離する|C/U・R|publication.qnt:safe/officeSnapshotTest · test_office_457_3_publication（一文書の保存世代と申請時点の固定、差し戻し後の旧版表示）|
|`office-operation`|同一操作の再送で新しい保存世代を作らない|C/U・R|publication.qnt:safe/officeRetryTest · test_office_460_2_resend（同じ基準世代・同じ位置の再送と申請後編集の独立）|
|`office-presence`|現在の世代の作業位置を編集者にだけ共有する|C/U・R|publication.qnt:safe/officePresenceTest · test_office_460_3_revoked（共同編集者一人の世代変更・失効後の位置共有と再送停止）|
|`access`|申請の世代と現在の閲覧承認経路を照合する|C/U・D・R|access.qnt:safe/staleRevokeTest · test_revoke_document_access（単一申請の失効・古い世代）|
|`access-history`|同じ申請の再申請前の履歴を残す|C/U・R|storage_records.qnt:safe/historyReapplyTest · test_storage_record_model_replay（一申請の再申請前の取下げ・差戻し世代の保持）|
|`audit`|文書・版・操作主体の対応を失わない|C/U・D・R|storage_records.qnt:safe/linkedDecisionTest · test_storage_record_model_replay（一申請の理由付き判断の主体・対象・イベント対応）|
|`audit-export`|監査を許された取得の記録を残す|C/U・R|storage_governance.qnt:safe/auditExportTest · test_storage_governance_model_replay（二要求の取得認可・空の出力と成功時の取得記録）|
|`audit-trace`|同一トランザクションに監査本体への要求ID索引を保存し、本体削除時に索引を除去する。認可は本体を再照合する|C/U・D・R|storage_records.qnt:safe/auditAtomicTest · test_audit_trace_lookup（有限イベント二件、本体と索引の原子的登録・削除・衝突）|
|`bulletin`|対象組織に向けた通知の内容と世代を管理する|C/U・R|storage_governance.qnt:safe/bulletinTest · test_storage_governance_model_replay（一組織・一受取人群の確認、送信再試行と所属失効）|
|`decision`|承認判断の対象と理由を対応させる|C/U・R|storage_records.qnt:safe/linkedDecisionTest · test_storage_record_model_replay（一申請の拒否又は理由付き承認の判断・監査対応）|
|`doc`|公開済み版または申請版への参照と更新番号を維持する|C/U・D・R|publication.qnt:safe/interruptionTest · test_publication_interruptions（有限の公開・中断と公開済み版の保持）|
|`favorite`|利用者本人と文書の組で保存する|C/U・D・R|storage_records.qnt:safe/favoriteIsolationTest · test_storage_record_model_replay（二人・一文書・本人のお気に入り解除）|
|`field`|項目の可視性と変更世代を維持する|C/U・R|storage_governance.qnt:safe/settingsTest · test_storage_governance_model_replay（一項目の管理者設定・業務世代競合）|
|`governance`|失効した利用者の操作と最後の管理者の削除を拒否する|C/U・R|admin.qnt:safe/staleTest · test_admin_role_change（管理者変更時の最後の管理者保護）|
|`group`|所属・公開範囲と承認経路の変更を競合から保護する|C/U・D・R|storage_governance.qnt:safe/groupOrgTest · test_storage_governance_model_replay（一組織の親固定・権限と世代競合、削除票）|
|`hidden-view`|本人の履歴を非表示にして他人の履歴は変えない|C/U・D・R|storage_records.qnt:safe/hiddenIsolationTest · test_storage_record_model_replay（二人・一文書・本人だけの履歴非表示）|
|`index`|確定した版の本文と索引の版が一致する|C/U・D・R|publication.qnt:safe/interruptionTest · test_publication_interruptions（公開中断と索引追従）|
|`inquiry`|追跡対象と本人、回答の世代を対応させる|C/U・R|storage_governance.qnt:safe/inquiryTest · test_storage_governance_model_replay（一受付の本人、二担当者の交代・回答・確認）|
|`inquiry-audit`|問い合わせの遷移を対象に結び付ける|C/U・R|storage_governance.qnt:safe/inquiryTest · test_storage_governance_model_replay（一受付の世代と各担当者の監査遷移の対応）|
|`inquiry-notice`|回答通知を問い合わせの利用者に届ける|C/U・R|storage_governance.qnt:safe/inquiryTest · test_storage_governance_model_replay（一受付の回答だけが本人通知を生成し、確認で非表示）|
|`notice`|確定公開した版にだけ通知を作る|C/U・D・R|storage_governance.qnt:safe/noticeTest · test_committed_outbox（一文書の確定公開に対するworker通知・再配送）|
|`org-audit`|組織変更の実行結果を対応する操作に結び付ける|C/U・R|storage_governance.qnt:safe/groupOrgTest · test_storage_governance_model_replay（一組織の古い削除票の拒否・確定票再送）|
|`outbox`|未確定版を索引処理へ渡さず確定版の再配送を可能にする|C/U・D・R|publication.qnt:safe/interruptionTest · test_committed_outbox（公開確定と再配送）|
|`personal-draft`|文書・執筆者ごとに個人の世代を管理し公開版を変えない|C/U・R|storage_records.qnt:safe/draftIsolationTest · test_storage_record_model_replay（二人・一文書・世代競合と公開原本の独立）|
|`personal-draft-file`|個人下書きの添付枠を同じ執筆者と文書に結び付ける|C/U・R|storage_records.qnt:safe/draftIsolationTest · test_storage_record_model_replay（二人・一文書・添付枠の独立と消去）|
|`policy`|変更した承認経路の世代を照合する|C/U・R|storage_governance.qnt:safe/settingsTest · test_storage_governance_model_replay（一全体方針の管理者設定・業務世代競合）|
|`profile`|本人情報と利用者の識別を対応させる|C/U・R|storage_governance.qnt:safe/profileTest · test_storage_governance_model_replay（二人の本人設定・世代競合と別人の保全）|
|`read-receipt`|通知の既読状態を利用者本人に限定する|C/U・R|storage_records.qnt:safe/receiptIsolationTest · test_storage_record_model_replay（二人・一通知・既読状態の独立）|
|`rev`|文書・版・承認状態・本文オブジェクトの対応を保つ|C/U・D・R|publication.qnt:safe/twoStagesTest · test_model_publication_replay（有限の二段承認と版公開）|
|`review`|規程評価を対象の文書版と規程に結び付ける|C/U・R|storage_governance.qnt:safe/reviewTest · test_storage_governance_model_replay（一規程・一文書二版の公開版引用・評価・旧版の保持）|
|`rule`|規程と所有プロジェクト、承認状態を対応させる|C/U・R|storage_governance.qnt:safe/reviewTest · test_storage_governance_model_replay（一規程・一組織の提案者と承認者の分離、評価条件）|

### 共通Store経由の呼出し

| 種別 | 操作 | 実装 | Store入口 |
|---|---|---|---|
|`access`|C/U|`governance.py:591 access_vote`|`put`|
|`access`|C/U|`governance.py:481 request_access`|`put`|
|`access`|C/U|`governance.py:499 revoke_access`|`put`|
|`access`|C/U|`governance.py:556 withdraw_access`|`put`|
|`access`|D|`verification_cleanup.py:152 cleanup`|`remove`|
|`access`|R|`catalog.py:114 window_page`|`prefetch`|
|`access`|R|`governance.py:504 access_requests`|`rows`|
|`access`|R|`governance.py:559 access_vote`|`row`|
|`access`|R|`governance.py:183 approval_preview`|`get`|
|`access`|R|`governance.py:458 request_access`|`get`|
|`access`|R|`governance.py:491 revoke_access`|`row`|
|`access`|R|`governance.py:544 withdraw_access`|`row`|
|`access`|R|`insights.py:40 report`|`prefetch`|
|`access`|R|`organization_changes.py:88 impact`|`rows`|
|`access`|R|`verification_cleanup.py:16 native_receipt`|`get`|
|`access`|R|`wiki.py:774 evidence_sections`|`prefetch`|
|`access`|R|`wiki.py:608 listing`|`prefetch`|
|`access`|R|`wiki.py:31 row`|`get`|
|`access`|R|`wiki.py:104 visible`|`get`|
|`access-history`|C/U|`governance.py:479 request_access`|`put`|
|`access-history`|R|`wiki.py:31 row`|`get`|
|`audit`|C/U|`store.py:491 record_audit`|`put`|
|`audit`|C/U|`wiki.py:182 event`|`record_audit`|
|`audit`|D|`verification_cleanup.py:151 cleanup`|`remove`|
|`audit`|R|`activity.py:33 history`|`indexed_audit`|
|`audit`|R|`activity.py:33 history`|`rows`|
|`audit`|R|`activity.py:178 metrics`|`document_audit`|
|`audit`|R|`activity.py:145 shelf`|`rows`|
|`audit`|R|`insights.py:114 audit_rows`|`document_audit`|
|`audit`|R|`insights.py:114 audit_rows`|`indexed_audit`|
|`audit`|R|`insights.py:116 audit_rows`|`indexed_audit`|
|`audit`|R|`insights.py:120 audit_rows`|`rows`|
|`audit`|R|`insights.py:54 report`|`rows`|
|`audit`|R|`office_versions.py:186 released`|`document_audit`|
|`audit`|R|`store.py:560 remove`|`get`|
|`audit`|R|`verification_cleanup.py:108 cleanup`|`document_audit`|
|`audit`|R|`wiki.py:298 archive.allowed`|`document_audit`|
|`audit`|R|`wiki.py:267 published_versions`|`document_audit`|
|`audit`|R|`wiki.py:31 row`|`get`|
|`audit-export`|C/U|`insights.py:187 export`|`put`|
|`audit-export`|R|`wiki.py:31 row`|`get`|
|`audit-trace`|C/U|`store.py:492 record_audit`|`put`|
|`audit-trace`|C/U|`wiki.py:182 event`|`record_audit`|
|`audit-trace`|D|`store.py:562 remove`|`remove`|
|`audit-trace`|R|`activity.py:33 history`|`indexed_audit`|
|`audit-trace`|R|`insights.py:114 audit_rows`|`indexed_audit`|
|`audit-trace`|R|`insights.py:116 audit_rows`|`indexed_audit`|
|`audit-trace`|R|`wiki.py:31 row`|`get`|
|`bulletin`|C/U|`messages.py:26 bulletin`|`put`|
|`bulletin`|R|`messages.py:25 bulletin`|`get`|
|`bulletin`|R|`messages.py:36 items`|`rows`|
|`bulletin`|R|`wiki.py:31 row`|`get`|
|`decision`|C/U|`governance.py:527 decision`|`put`|
|`decision`|R|`governance.py:514 access_requests`|`get`|
|`decision`|R|`insights.py:130 audit_rows`|`prefetch`|
|`decision`|R|`insights.py:136 audit_rows`|`get`|
|`decision`|R|`wiki.py:746 read`|`get`|
|`decision`|R|`wiki.py:31 row`|`get`|
|`doc`|C/U|`activity.py:163 bookmark`|`put`|
|`doc`|C/U|`governance.py:570 access_vote`|`put`|
|`doc`|C/U|`governance.py:456 request_access`|`put`|
|`doc`|C/U|`governance.py:496 revoke_access`|`put`|
|`doc`|C/U|`governance.py:553 withdraw_access`|`put`|
|`doc`|C/U|`organization_changes.py:214 apply`|`put`|
|`doc`|C/U|`reviews.py:55 evaluate`|`put`|
|`doc`|C/U|`wiki.py:262 control`|`put`|
|`doc`|C/U|`wiki.py:176 document`|`put`|
|`doc`|C/U|`wiki.py:402 personal_draft`|`put`|
|`doc`|C/U|`wiki.py:492 revise`|`put`|
|`doc`|C/U|`wiki.py:549 vote`|`put`|
|`doc`|C/U|`wiki.py:506 withdraw_publication`|`put`|
|`doc`|D|`verification_cleanup.py:153 cleanup`|`remove`|
|`doc`|R|`activity.py:19 audit_documents`|`rows`|
|`doc`|R|`activity.py:22 audit_documents`|`prefetch`|
|`doc`|R|`activity.py:25 audit_documents`|`get`|
|`doc`|R|`activity.py:176 metrics`|`row`|
|`doc`|R|`catalog.py:182 aggregate_page`|`catalog_counts`|
|`doc`|R|`catalog.py:217 aggregate_page`|`catalog_keys`|
|`doc`|R|`catalog.py:246 aggregate_page`|`catalog_reference_keys`|
|`doc`|R|`catalog.py:33 full_documents`|`prefetch`|
|`doc`|R|`catalog.py:36 full_documents`|`get`|
|`doc`|R|`catalog.py:73 window_page`|`window`|
|`doc`|R|`citations.py:50 current_hits`|`get`|
|`doc`|R|`citations.py:28 verified_index_hits`|`get`|
|`doc`|R|`documents.py:62 documents.fetch`|`get`|
|`doc`|R|`governance.py:505 access_requests`|`row`|
|`doc`|R|`governance.py:560 access_vote`|`row`|
|`doc`|R|`governance.py:132 approval_preview`|`row`|
|`doc`|R|`governance.py:449 request_access`|`row`|
|`doc`|R|`governance.py:492 revoke_access`|`row`|
|`doc`|R|`governance.py:545 withdraw_access`|`row`|
|`doc`|R|`insights.py:112 audit_rows`|`get`|
|`doc`|R|`insights.py:22 report`|`rows`|
|`doc`|R|`messages.py:41 items`|`rows`|
|`doc`|R|`office.py:98 editor`|`row`|
|`doc`|R|`organization_changes.py:212 apply`|`row`|
|`doc`|R|`organization_changes.py:38 impact`|`rows`|
|`doc`|R|`organization_changes.py:140 impact`|`rows`|
|`doc`|R|`reviews.py:42 evaluate`|`row`|
|`doc`|R|`reviews.py:81 replay`|`row`|
|`doc`|R|`store.py:311 same_read_stamp`|`catalog_counts`|
|`doc`|R|`store.py:315 same_read_stamp`|`catalog_keys`|
|`doc`|R|`store.py:319 same_read_stamp`|`catalog_reference_keys`|
|`doc`|R|`verification_cleanup.py:79 cleanup`|`rows`|
|`doc`|R|`wiki.py:294 archive.allowed`|`get`|
|`doc`|R|`wiki.py:245 control`|`row`|
|`doc`|R|`wiki.py:149 document`|`row`|
|`doc`|R|`wiki.py:772 evidence_sections`|`get`|
|`doc`|R|`wiki.py:603 listing`|`rows`|
|`doc`|R|`wiki.py:570 page`|`window`|
|`doc`|R|`wiki.py:336 personal_draft`|`row`|
|`doc`|R|`wiki.py:265 published_versions`|`row`|
|`doc`|R|`wiki.py:660 readable_revision`|`get`|
|`doc`|R|`wiki.py:442 revise`|`row`|
|`doc`|R|`wiki.py:31 row`|`get`|
|`doc`|R|`wiki.py:765 search_documents`|`window`|
|`doc`|R|`wiki.py:509 vote`|`row`|
|`doc`|R|`wiki.py:495 withdraw_publication`|`row`|
|`doc`|R|`worker.py:22 process`|`get`|
|`favorite`|C/U|`activity.py:171 bookmark`|`put`|
|`favorite`|D|`activity.py:169 bookmark`|`remove`|
|`favorite`|R|`activity.py:166 bookmark`|`get`|
|`favorite`|R|`activity.py:172 bookmark`|`get`|
|`favorite`|R|`activity.py:142 shelf`|`rows`|
|`favorite`|R|`wiki.py:31 row`|`get`|
|`field`|C/U|`governance.py:48 configure`|`put`|
|`field`|R|`governance.py:42 configure`|`get`|
|`field`|R|`governance.py:29 fields`|`rows`|
|`field`|R|`wiki.py:31 row`|`get`|
|`governance`|C/U|`organization_changes.py:176 apply`|`put`|
|`governance`|C/U|`organization_changes.py:187 apply`|`put`|
|`governance`|C/U|`organization_changes.py:195 apply`|`put`|
|`governance`|C/U|`wiki.py:129 fence`|`put`|
|`governance`|R|`organization_changes.py:11 administrators`|`get`|
|`governance`|R|`wiki.py:31 row`|`get`|
|`group`|C/U|`governance.py:99 validate_routes`|`put`|
|`group`|C/U|`governance.py:106 validate_routes`|`put`|
|`group`|C/U|`governance.py:115 validate_routes`|`put`|
|`group`|C/U|`governance.py:129 validate_routes`|`put`|
|`group`|C/U|`organization_changes.py:208 apply`|`put`|
|`group`|C/U|`organization_changes.py:210 apply`|`put`|
|`group`|C/U|`reviews.py:22 approve`|`put`|
|`group`|C/U|`reviews.py:33 evaluate`|`put`|
|`group`|C/U|`reviews.py:14 rule`|`put`|
|`group`|C/U|`wiki.py:136 fence`|`put`|
|`group`|C/U|`wiki.py:66 group`|`put`|
|`group`|C/U|`wiki.py:85 group`|`put`|
|`group`|C/U|`wiki.py:40 validate_groups`|`put`|
|`group`|D|`organization_changes.py:204 apply`|`remove`|
|`group`|D|`verification_cleanup.py:155 cleanup`|`remove`|
|`group`|R|`catalog.py:175 aggregate_page`|`rows`|
|`group`|R|`directory.py:128 roster`|`rows`|
|`group`|R|`governance.py:137 approval_preview`|`rows`|
|`group`|R|`governance.py:150 approval_preview`|`row`|
|`group`|R|`governance.py:262 assignee_candidates`|`row`|
|`group`|R|`governance.py:264 assignee_candidates`|`row`|
|`group`|R|`governance.py:195 belongs`|`row`|
|`group`|R|`governance.py:208 blocked_stages`|`row`|
|`group`|R|`governance.py:210 blocked_stages`|`rows`|
|`group`|R|`governance.py:225 blocked_stages`|`row`|
|`group`|R|`governance.py:51 groups`|`rows`|
|`group`|R|`governance.py:296 route_assigned`|`rows`|
|`group`|R|`governance.py:97 validate_routes`|`row`|
|`group`|R|`governance.py:104 validate_routes`|`row`|
|`group`|R|`governance.py:110 validate_routes`|`rows`|
|`group`|R|`governance.py:113 validate_routes`|`row`|
|`group`|R|`governance.py:122 validate_routes`|`row`|
|`group`|R|`governance.py:313 voted_by_current`|`rows`|
|`group`|R|`insights.py:27 report`|`rows`|
|`group`|R|`messages.py:16 bulletin`|`row`|
|`group`|R|`organization_changes.py:197 apply`|`row`|
|`group`|R|`organization_changes.py:31 impact`|`rows`|
|`group`|R|`organization_changes.py:127 impact`|`row`|
|`group`|R|`organization_changes.py:129 impact`|`rows`|
|`group`|R|`organization_changes.py:137 impact`|`row`|
|`group`|R|`reviews.py:19 approve`|`row`|
|`group`|R|`reviews.py:31 evaluate`|`row`|
|`group`|R|`reviews.py:76 replay`|`row`|
|`group`|R|`reviews.py:12 rule`|`row`|
|`group`|R|`reviews.py:27 rules`|`row`|
|`group`|R|`verification_cleanup.py:56 cleanup`|`rows`|
|`group`|R|`wiki.py:97 audience`|`row`|
|`group`|R|`wiki.py:144 document`|`row`|
|`group`|R|`wiki.py:108 editor`|`row`|
|`group`|R|`wiki.py:131 fence`|`rows`|
|`group`|R|`wiki.py:136 fence`|`row`|
|`group`|R|`wiki.py:47 group`|`row`|
|`group`|R|`wiki.py:59 group`|`row`|
|`group`|R|`wiki.py:140 manages_document`|`row`|
|`group`|R|`wiki.py:31 row`|`get`|
|`group`|R|`wiki.py:88 scopes`|`row`|
|`group`|R|`wiki.py:91 scopes`|`row`|
|`group`|R|`wiki.py:762 search_documents`|`rows`|
|`group`|R|`wiki.py:40 validate_groups`|`row`|
|`group`|R|`wiki.py:102 visible`|`row`|
|`hidden-view`|C/U|`activity.py:171 bookmark`|`put`|
|`hidden-view`|D|`activity.py:169 bookmark`|`remove`|
|`hidden-view`|R|`activity.py:166 bookmark`|`get`|
|`hidden-view`|R|`activity.py:149 shelf`|`rows`|
|`hidden-view`|R|`wiki.py:31 row`|`get`|
|`index`|C/U|`worker.py:35 process`|`put`|
|`index`|D|`verification_cleanup.py:149 cleanup`|`remove`|
|`index`|R|`wiki.py:777 evidence_sections`|`prefetch`|
|`index`|R|`wiki.py:782 evidence_sections`|`get`|
|`index`|R|`wiki.py:31 row`|`get`|
|`inquiry`|C/U|`activity.py:73 inquire`|`put`|
|`inquiry`|C/U|`activity.py:133 transition`|`put`|
|`inquiry`|R|`activity.py:84 inbox`|`rows`|
|`inquiry`|R|`activity.py:70 inquire`|`get`|
|`inquiry`|R|`activity.py:111 threads`|`rows`|
|`inquiry`|R|`activity.py:116 transition`|`row`|
|`inquiry`|R|`organization_changes.py:85 impact`|`rows`|
|`inquiry`|R|`wiki.py:31 row`|`get`|
|`inquiry-audit`|C/U|`activity.py:76 inquire`|`put`|
|`inquiry-audit`|C/U|`activity.py:132 transition`|`put`|
|`inquiry-audit`|R|`wiki.py:31 row`|`get`|
|`inquiry-notice`|C/U|`activity.py:126 transition`|`put`|
|`inquiry-notice`|R|`wiki.py:31 row`|`get`|
|`notice`|C/U|`worker.py:45 process`|`put`|
|`notice`|D|`verification_cleanup.py:149 cleanup`|`remove`|
|`notice`|R|`messages.py:39 items`|`rows`|
|`notice`|R|`wiki.py:577 page`|`prefetch`|
|`notice`|R|`wiki.py:578 page`|`get`|
|`notice`|R|`wiki.py:31 row`|`get`|
|`office-draft`|C/U|`office.py:344 save`|`put`|
|`office-draft`|C/U|`office_versions.py:143 bind`|`put`|
|`office-draft`|R|`office_versions.py:86 draft`|`get`|
|`office-draft`|R|`wiki.py:31 row`|`get`|
|`office-operation`|C/U|`office.py:345 save`|`put`|
|`office-operation`|R|`office.py:303 retry`|`get`|
|`office-operation`|R|`wiki.py:31 row`|`get`|
|`office-presence`|C/U|`office.py:414 presence`|`put`|
|`office-presence`|R|`office.py:393 presence`|`get`|
|`office-presence`|R|`wiki.py:31 row`|`get`|
|`org-audit`|C/U|`organization_changes.py:215 apply`|`put`|
|`org-audit`|R|`organization_changes.py:168 apply`|`get`|
|`org-audit`|R|`wiki.py:31 row`|`get`|
|`outbox`|C/U|`outbox.py:41 recover`|`put`|
|`outbox`|C/U|`wiki.py:238 publish`|`put`|
|`outbox`|D|`verification_cleanup.py:149 cleanup`|`remove`|
|`outbox`|D|`worker.py:46 process`|`remove`|
|`outbox`|R|`outbox.py:37 recover`|`rows`|
|`outbox`|R|`wiki.py:31 row`|`get`|
|`outbox`|R|`worker.py:19 process`|`get`|
|`personal-draft`|C/U|`wiki.py:416 personal_draft`|`put`|
|`personal-draft`|R|`wiki.py:339 personal_draft`|`get`|
|`personal-draft`|R|`wiki.py:31 row`|`get`|
|`personal-draft-file`|C/U|`wiki.py:436 store_personal_attachments`|`put`|
|`personal-draft-file`|C/U|`wiki.py:438 store_personal_attachments`|`put`|
|`personal-draft-file`|R|`wiki.py:409 personal_draft`|`row`|
|`personal-draft-file`|R|`wiki.py:422 personal_draft`|`row`|
|`personal-draft-file`|R|`wiki.py:31 row`|`get`|
|`personal-draft-file`|R|`wiki.py:434 store_personal_attachments`|`get`|
|`policy`|C/U|`governance.py:48 configure`|`put`|
|`policy`|C/U|`organization_changes.py:181 apply`|`put`|
|`policy`|C/U|`wiki.py:111 fence`|`put`|
|`policy`|R|`governance.py:42 configure`|`get`|
|`policy`|R|`governance.py:33 policy`|`get`|
|`policy`|R|`wiki.py:31 row`|`get`|
|`profile`|C/U|`directory.py:124 invite`|`put`|
|`profile`|C/U|`directory.py:192 own_profile`|`put`|
|`profile`|C/U|`organization_changes.py:190 apply`|`put`|
|`profile`|R|`directory.py:117 invite`|`get`|
|`profile`|R|`directory.py:184 own_profile`|`get`|
|`profile`|R|`directory.py:174 roster`|`prefetch`|
|`profile`|R|`directory.py:178 roster`|`get`|
|`profile`|R|`governance.py:136 approval_preview`|`get`|
|`profile`|R|`insights.py:31 report`|`rows`|
|`profile`|R|`organization_changes.py:188 apply`|`row`|
|`profile`|R|`organization_changes.py:28 impact`|`row`|
|`profile`|R|`organization_changes.py:124 impact`|`get`|
|`profile`|R|`wiki.py:31 row`|`get`|
|`read-receipt`|C/U|`messages.py:66 feed`|`put`|
|`read-receipt`|R|`messages.py:62 feed`|`rows`|
|`read-receipt`|R|`wiki.py:31 row`|`get`|
|`rev`|C/U|`wiki.py:485 revise`|`put`|
|`rev`|C/U|`wiki.py:547 vote`|`put`|
|`rev`|C/U|`wiki.py:503 withdraw_publication`|`put`|
|`rev`|D|`verification_cleanup.py:149 cleanup`|`remove`|
|`rev`|R|`catalog.py:49 metadata_candidates`|`catalog_metadata`|
|`rev`|R|`catalog.py:80 window_page`|`prefetch`|
|`rev`|R|`catalog.py:113 window_page`|`prefetch`|
|`rev`|R|`citations.py:53 current_hits`|`prefetch`|
|`rev`|R|`citations.py:59 current_hits`|`get`|
|`rev`|R|`citations.py:29 verified_index_hits`|`get`|
|`rev`|R|`governance.py:182 approval_preview`|`row`|
|`rev`|R|`governance.py:23 publication_record`|`get`|
|`rev`|R|`insights.py:37 report`|`prefetch`|
|`rev`|R|`office_versions.py:191 released`|`row`|
|`rev`|R|`organization_changes.py:78 impact`|`get`|
|`rev`|R|`publication_review_data.py:18 comparison`|`row`|
|`rev`|R|`verification_cleanup.py:91 cleanup`|`get`|
|`rev`|R|`verification_cleanup.py:99 cleanup`|`get`|
|`rev`|R|`verification_cleanup.py:30 native_receipt`|`get`|
|`rev`|R|`wiki.py:302 archive.allowed`|`get`|
|`rev`|R|`wiki.py:777 evidence_sections`|`prefetch`|
|`rev`|R|`wiki.py:779 evidence_sections`|`get`|
|`rev`|R|`wiki.py:613 listing`|`prefetch`|
|`rev`|R|`wiki.py:204 previous_edition`|`row`|
|`rev`|R|`wiki.py:268 published_versions`|`prefetch`|
|`rev`|R|`wiki.py:271 published_versions`|`row`|
|`rev`|R|`wiki.py:31 row`|`get`|
|`rev`|R|`wiki.py:514 vote`|`row`|
|`rev`|R|`wiki.py:498 withdraw_publication`|`row`|
|`rev`|R|`wiki.py:554 work_revision`|`row`|
|`rev`|R|`worker.py:24 process`|`get`|
|`review`|C/U|`reviews.py:61 evaluate`|`put`|
|`review`|R|`reviews.py:75 replay`|`row`|
|`review`|R|`wiki.py:31 row`|`get`|
|`rule`|C/U|`reviews.py:24 approve`|`put`|
|`rule`|C/U|`reviews.py:15 rule`|`put`|
|`rule`|R|`organization_changes.py:152 impact`|`rows`|
|`rule`|R|`reviews.py:18 approve`|`row`|
|`rule`|R|`reviews.py:30 evaluate`|`row`|
|`rule`|R|`reviews.py:84 replay`|`row`|
|`rule`|R|`reviews.py:27 rules`|`rows`|
|`rule`|R|`wiki.py:31 row`|`get`|

### 直接SQL

| 実装 | SQL式 |
|---|---|
|`store.py:connect`|`SCHEMA`|
|`store.py:renew_read`|`'BEGIN IMMEDIATE' if write else 'BEGIN'`|
|`store.py:sql`|`query if self.sqlite else query.replace('?', '%s')`|
|`store.py:transaction`|`'BEGIN IMMEDIATE' if write else 'BEGIN'`|
|`worker.py:migrate`|`"SELECT 1 FROM pg_roles WHERE rolname='fumitsugi_app'"`|
|`worker.py:migrate`|`'CREATE ROLE fumitsugi_app WITH LOGIN'`|
|`worker.py:migrate`|`'GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app'`|
|`worker.py:migrate`|`SCHEMA`|
|`worker.py:migrate`|`f"AWS IAM GRANT fumitsugi_app TO '{role}'"`|

### 共通Storeの実行SQL

| 実装 | SQL式 |
|---|---|
|`Store.catalog_counts`|`CATALOG_COUNTS_SQLITE if self.sqlite else CATALOG_COUNTS_DSQL`|
|`Store.catalog_keys`|`CATALOG_KEYS_SQLITE if self.sqlite else CATALOG_KEYS_DSQL`|
|`Store.catalog_keys`|`CATALOG_REVERSE_KEYS_SQLITE if self.sqlite else CATALOG_REVERSE_KEYS_DSQL`|
|`Store.catalog_metadata`|`CATALOG_METADATA_SQLITE if self.sqlite else CATALOG_METADATA_DSQL`|
|`Store.catalog_reference_keys`|`CATALOG_REFERENCE_KEYS_SQLITE if self.sqlite else CATALOG_REFERENCE_KEYS_DSQL`|
|`Store.document_audit`|`AUDIT_BETWEEN`|
|`Store.document_audit`|`AUDIT_RANGE`|
|`Store.document_audit`|`LEGACY_AUDIT`|
|`Store.get`|`SELECT id,version,payload FROM entries WHERE kind=? AND id=?`|
|`Store.indexed_audit`|`AUDIT_AFTER`|
|`Store.indexed_audit`|`LEGACY_AUDIT`|
|`Store.indexed_audit`|`SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})`|
|`Store.indexed_audit`|`TRACE_RANGE`|
|`Store.prefetch`|`SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})`|
|`Store.put`|`INSERT INTO entries(kind,id,version,payload) VALUES(?,?,1,?)`|
|`Store.put`|`UPDATE entries SET version=version+1,payload=? WHERE kind=? AND id=? AND version=?`|
|`Store.remove`|`DELETE FROM entries WHERE kind=? AND id=?`|
|`Store.rows`|`SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id`|
|`Store.same_read_stamp`|`SELECT id,version FROM entries WHERE kind='group' ORDER BY id`|
|`Store.same_read_stamp`|`SELECT id,version FROM entries WHERE kind=? AND id IN ({params})`|
|`Store.window`|`CATALOG_SQLITE if self.sqlite else CATALOG_DSQL`|
|`Store.window`|`CATALOG_SUMMARY_SQLITE if self.sqlite else CATALOG_SUMMARY_DSQL`|
|`Store.window`|`SELECT id,version,payload FROM entries WHERE kind=? AND id>? ORDER BY id LIMIT ?`|

移行は同一DDLの再適用と実行ロールの権限付与。既存SQLiteデータの保持とエラー時の再試行は OPS-006 を参照。
Quintのモデル検査はCIのquintジョブで実施する。DDL・実HTTP・SQL照合は PUB-035、OPS-006、QA-006 の実行証跡を参照。
実DSQLの移行実績と全レコードのCRUD実行網羅率はこの資料からは確定しない。
