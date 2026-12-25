# レコード種別ごとの読み書き

バックエンドがレコード種別を指定する呼び出し箇所を示す。

| 種別 | 操作 | 呼び出し元 |
| --- | --- | --- |
| `access` | 一覧 | `governance.access_requests`, `organization_changes.impact` |
| `access` | 削除 | `verification_cleanup.cleanup` |
| `access` | 取得 | `governance.access_vote`, `governance.approval_preview`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `wiki.visible` |
| `access` | 登録・更新 | `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access` |
| `access-history` | 登録・更新 | `governance.request_access` |
| `audit` | 一覧 | `activity.history`, `activity.shelf`, `insights.audit_rows`, `insights.report` |
| `audit` | 削除 | `verification_cleanup.cleanup` |
| `audit` | 文書別の索引照会 | `insights.audit_rows`, `verification_cleanup.cleanup`, `wiki.metrics`, `wiki.published_versions` |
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
| `doc` | 一覧 | `activity.history`, `insights.audit_rows`, `insights.report`, `organization_changes.impact`, `verification_cleanup.cleanup`, `wiki.evidence_sections`, `wiki.listing` |
| `doc` | 削除 | `verification_cleanup.cleanup` |
| `doc` | 取得 | `api.current_hits`, `api.documents`, `governance.access_requests`, `governance.access_vote`, `governance.approval_preview`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `reviews.evaluate`, `reviews.replay`, `wiki.control`, `wiki.document`, `wiki.evidence_sections`, `wiki.metrics`, `wiki.personal_draft`, `wiki.published_versions`, `wiki.readable_revision`, `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication`, `worker.process` |
| `doc` | 登録・更新 | `activity.bookmark`, `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `organization_changes.apply`, `reviews.evaluate`, `wiki.control`, `wiki.document`, `wiki.personal_draft`, `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication` |
| `favorite` | 一覧 | `activity.shelf` |
| `favorite` | 取得 | `activity.bookmark` |
| `field` | 一覧 | `governance.fields` |
| `governance` | 取得 | `organization_changes.administrators` |
| `governance` | 登録・更新 | `organization_changes.apply`, `wiki.fence` |
| `group` | 一覧 | `directory.roster`, `governance.approval_preview`, `governance.blocked_stages`, `governance.groups`, `governance.route_assigned`, `governance.validate_routes`, `governance.voted_by_current`, `insights.report`, `organization_changes.impact`, `verification_cleanup.cleanup`, `wiki.fence` |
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
| `rev` | 取得 | `governance.access_requests`, `governance.approval_preview`, `organization_changes.impact`, `verification_cleanup.cleanup`, `wiki.evidence_sections`, `wiki.listing`, `wiki.personal_draft`, `wiki.published_versions`, `wiki.readable_revision`, `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication`, `wiki.work_revision` |
| `rev` | 登録・更新 | `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication` |
| `review` | 取得 | `reviews.replay` |
| `review` | 登録・更新 | `reviews.evaluate` |
| `rule` | 一覧 | `organization_changes.impact`, `reviews.rules` |
| `rule` | 取得 | `reviews.approve`, `reviews.evaluate`, `reviews.replay` |
| `rule` | 登録・更新 | `reviews.approve`, `reviews.rule` |

## 物理表・論理レコードの登録と検査範囲

SQLiteのDDLから物理表・列・主キーを照合。version は物理的な排他制御、payload内の世代・文書更新番号は業務上の状態。
kindごとの不変条件は業務の検査対象で、DDLだけで保証する条件や全操作の形式証明ではない。

| 論理種別 | 検査対象の不変条件 | 操作 | 形式仕様の関連範囲 |
|---|---|---|---|
|`access`|申請の世代と現在の閲覧承認経路を照合する|C/U・D・R|access.qnt:safe/staleRevokeTest · test_revoke_document_access|
|`access-history`|同じ申請の再申請前の履歴を残す|C/U・R|個別形式対応は未登録|
|`audit`|文書・版・操作主体の対応を失わない|C/U・D・R|個別形式対応は未登録|
|`audit-export`|監査を許された取得の記録を残す|C/U・R|個別形式対応は未登録|
|`audit-trace`|同一トランザクションに監査本体への要求ID索引を保存し、本体削除時に索引を除去する。認可は本体を再照合する|C/U・D・R|個別形式対応は未登録|
|`bulletin`|対象組織に向けた通知の内容と世代を管理する|C/U・R|個別形式対応は未登録|
|`decision`|承認判断の対象と理由を対応させる|C/U・R|個別形式対応は未登録|
|`doc`|公開済み版または申請版への参照と更新番号を維持する|C/U・D・R|publication.qnt:safe/interruptionTest · test_publication_interruptions|
|`favorite`|利用者本人と文書の組で保存する|C/U・D・R|個別形式対応は未登録|
|`field`|項目の可視性と変更世代を維持する|C/U・R|個別形式対応は未登録|
|`governance`|失効した利用者の操作と最後の管理者の削除を拒否する|C/U・R|admin.qnt:safe/staleTest · test_admin_role_change|
|`group`|所属・公開範囲と承認経路の変更を競合から保護する|C/U・D・R|個別形式対応は未登録|
|`hidden-view`|本人の履歴を非表示にして他人の履歴は変えない|C/U・D・R|個別形式対応は未登録|
|`index`|確定した版の本文と索引の版が一致する|C/U・D・R|publication.qnt:safe/interruptionTest · test_publication_interruptions|
|`inquiry`|追跡対象と本人、回答の世代を対応させる|C/U・R|個別形式対応は未登録|
|`inquiry-audit`|問い合わせの遷移を対象に結び付ける|C/U・R|個別形式対応は未登録|
|`inquiry-notice`|回答通知を問い合わせの利用者に届ける|C/U・R|個別形式対応は未登録|
|`notice`|確定公開した版にだけ通知を作る|C/U・D・R|個別形式対応は未登録|
|`org-audit`|組織変更の実行結果を対応する操作に結び付ける|C/U・R|個別形式対応は未登録|
|`outbox`|未確定版を索引処理へ渡さず確定版の再配送を可能にする|C/U・D・R|publication.qnt:safe/interruptionTest · test_committed_outbox|
|`personal-draft`|文書・執筆者ごとに個人の世代を管理し公開版を変えない|C/U・R|個別形式対応は未登録|
|`personal-draft-file`|個人下書きの添付枠を同じ執筆者と文書に結び付ける|C/U・R|個別形式対応は未登録|
|`policy`|変更した承認経路の世代を照合する|C/U・R|個別形式対応は未登録|
|`profile`|本人情報と利用者の識別を対応させる|C/U・R|個別形式対応は未登録|
|`read-receipt`|通知の既読状態を利用者本人に限定する|C/U・R|個別形式対応は未登録|
|`rev`|文書・版・承認状態・本文オブジェクトの対応を保つ|C/U・D・R|publication.qnt:safe/twoStagesTest · test_model_publication_replay|
|`review`|規程評価を対象の文書版と規程に結び付ける|C/U・R|個別形式対応は未登録|
|`rule`|規程と所有プロジェクト、承認状態を対応させる|C/U・R|個別形式対応は未登録|

### 共通Store経由の呼出し

| 種別 | 操作 | 実装 | Store入口 |
|---|---|---|---|
|`access`|C/U|`governance.py:574 access_vote`|`put`|
|`access`|C/U|`governance.py:473 request_access`|`put`|
|`access`|C/U|`governance.py:491 revoke_access`|`put`|
|`access`|C/U|`governance.py:543 withdraw_access`|`put`|
|`access`|D|`verification_cleanup.py:46 cleanup`|`remove`|
|`access`|R|`catalog.py:53 page`|`prefetch`|
|`access`|R|`governance.py:496 access_requests`|`rows`|
|`access`|R|`governance.py:546 access_vote`|`row`|
|`access`|R|`governance.py:175 approval_preview`|`get`|
|`access`|R|`governance.py:450 request_access`|`get`|
|`access`|R|`governance.py:483 revoke_access`|`row`|
|`access`|R|`governance.py:531 withdraw_access`|`row`|
|`access`|R|`insights.py:40 report`|`prefetch`|
|`access`|R|`organization_changes.py:88 impact`|`rows`|
|`access`|R|`wiki.py:613 evidence_sections`|`prefetch`|
|`access`|R|`wiki.py:475 listing`|`prefetch`|
|`access`|R|`wiki.py:24 row`|`get`|
|`access`|R|`wiki.py:97 visible`|`get`|
|`access-history`|C/U|`governance.py:471 request_access`|`put`|
|`access-history`|R|`wiki.py:24 row`|`get`|
|`audit`|C/U|`store.py:137 record_audit`|`put`|
|`audit`|C/U|`wiki.py:182 event`|`record_audit`|
|`audit`|D|`verification_cleanup.py:45 cleanup`|`remove`|
|`audit`|R|`activity.py:22 history`|`indexed_audit`|
|`audit`|R|`activity.py:22 history`|`rows`|
|`audit`|R|`activity.py:130 shelf`|`rows`|
|`audit`|R|`insights.py:76 audit_rows`|`indexed_audit`|
|`audit`|R|`insights.py:78 audit_rows`|`document_audit`|
|`audit`|R|`insights.py:80 audit_rows`|`rows`|
|`audit`|R|`insights.py:54 report`|`rows`|
|`audit`|R|`store.py:188 remove`|`get`|
|`audit`|R|`verification_cleanup.py:44 cleanup`|`document_audit`|
|`audit`|R|`wiki.py:641 metrics`|`document_audit`|
|`audit`|R|`wiki.py:236 published_versions`|`document_audit`|
|`audit`|R|`wiki.py:24 row`|`get`|
|`audit-export`|C/U|`insights.py:158 export`|`put`|
|`audit-export`|R|`wiki.py:24 row`|`get`|
|`audit-trace`|C/U|`store.py:138 record_audit`|`put`|
|`audit-trace`|C/U|`wiki.py:182 event`|`record_audit`|
|`audit-trace`|D|`store.py:190 remove`|`remove`|
|`audit-trace`|R|`activity.py:22 history`|`indexed_audit`|
|`audit-trace`|R|`insights.py:76 audit_rows`|`indexed_audit`|
|`audit-trace`|R|`wiki.py:24 row`|`get`|
|`bulletin`|C/U|`messages.py:26 bulletin`|`put`|
|`bulletin`|R|`messages.py:25 bulletin`|`get`|
|`bulletin`|R|`messages.py:36 items`|`rows`|
|`bulletin`|R|`wiki.py:24 row`|`get`|
|`decision`|C/U|`governance.py:519 decision`|`put`|
|`decision`|R|`governance.py:506 access_requests`|`get`|
|`decision`|R|`insights.py:96 audit_rows`|`get`|
|`decision`|R|`wiki.py:595 read`|`get`|
|`decision`|R|`wiki.py:24 row`|`get`|
|`doc`|C/U|`activity.py:148 bookmark`|`put`|
|`doc`|C/U|`governance.py:557 access_vote`|`put`|
|`doc`|C/U|`governance.py:448 request_access`|`put`|
|`doc`|C/U|`governance.py:488 revoke_access`|`put`|
|`doc`|C/U|`governance.py:540 withdraw_access`|`put`|
|`doc`|C/U|`organization_changes.py:214 apply`|`put`|
|`doc`|C/U|`reviews.py:55 evaluate`|`put`|
|`doc`|C/U|`wiki.py:231 control`|`put`|
|`doc`|C/U|`wiki.py:169 document`|`put`|
|`doc`|C/U|`wiki.py:284 personal_draft`|`put`|
|`doc`|C/U|`wiki.py:380 revise`|`put`|
|`doc`|C/U|`wiki.py:425 vote`|`put`|
|`doc`|C/U|`wiki.py:394 withdraw_publication`|`put`|
|`doc`|D|`verification_cleanup.py:47 cleanup`|`remove`|
|`doc`|R|`activity.py:20 history`|`rows`|
|`doc`|R|`api.py:450 current_hits`|`get`|
|`doc`|R|`api.py:315 documents`|`get`|
|`doc`|R|`catalog.py:26 page`|`window`|
|`doc`|R|`governance.py:497 access_requests`|`row`|
|`doc`|R|`governance.py:547 access_vote`|`row`|
|`doc`|R|`governance.py:124 approval_preview`|`row`|
|`doc`|R|`governance.py:441 request_access`|`row`|
|`doc`|R|`governance.py:484 revoke_access`|`row`|
|`doc`|R|`governance.py:532 withdraw_access`|`row`|
|`doc`|R|`insights.py:72 audit_rows`|`rows`|
|`doc`|R|`insights.py:22 report`|`rows`|
|`doc`|R|`organization_changes.py:212 apply`|`row`|
|`doc`|R|`organization_changes.py:38 impact`|`rows`|
|`doc`|R|`organization_changes.py:140 impact`|`rows`|
|`doc`|R|`reviews.py:42 evaluate`|`row`|
|`doc`|R|`reviews.py:81 replay`|`row`|
|`doc`|R|`verification_cleanup.py:32 cleanup`|`rows`|
|`doc`|R|`wiki.py:214 control`|`row`|
|`doc`|R|`wiki.py:142 document`|`row`|
|`doc`|R|`wiki.py:611 evidence_sections`|`get`|
|`doc`|R|`wiki.py:611 evidence_sections`|`rows`|
|`doc`|R|`wiki.py:467 listing`|`rows`|
|`doc`|R|`wiki.py:639 metrics`|`row`|
|`doc`|R|`wiki.py:441 page`|`window`|
|`doc`|R|`wiki.py:257 personal_draft`|`row`|
|`doc`|R|`wiki.py:234 published_versions`|`row`|
|`doc`|R|`wiki.py:516 readable_revision`|`get`|
|`doc`|R|`wiki.py:324 revise`|`row`|
|`doc`|R|`wiki.py:24 row`|`get`|
|`doc`|R|`wiki.py:397 vote`|`row`|
|`doc`|R|`wiki.py:383 withdraw_publication`|`row`|
|`doc`|R|`worker.py:19 process`|`get`|
|`favorite`|C/U|`activity.py:156 bookmark`|`put`|
|`favorite`|D|`activity.py:154 bookmark`|`remove`|
|`favorite`|R|`activity.py:151 bookmark`|`get`|
|`favorite`|R|`activity.py:157 bookmark`|`get`|
|`favorite`|R|`activity.py:127 shelf`|`rows`|
|`favorite`|R|`wiki.py:24 row`|`get`|
|`field`|C/U|`governance.py:40 configure`|`put`|
|`field`|R|`governance.py:34 configure`|`get`|
|`field`|R|`governance.py:21 fields`|`rows`|
|`field`|R|`wiki.py:24 row`|`get`|
|`governance`|C/U|`organization_changes.py:176 apply`|`put`|
|`governance`|C/U|`organization_changes.py:187 apply`|`put`|
|`governance`|C/U|`organization_changes.py:195 apply`|`put`|
|`governance`|C/U|`wiki.py:122 fence`|`put`|
|`governance`|R|`organization_changes.py:11 administrators`|`get`|
|`governance`|R|`wiki.py:24 row`|`get`|
|`group`|C/U|`governance.py:91 validate_routes`|`put`|
|`group`|C/U|`governance.py:98 validate_routes`|`put`|
|`group`|C/U|`governance.py:107 validate_routes`|`put`|
|`group`|C/U|`governance.py:121 validate_routes`|`put`|
|`group`|C/U|`organization_changes.py:208 apply`|`put`|
|`group`|C/U|`organization_changes.py:210 apply`|`put`|
|`group`|C/U|`reviews.py:22 approve`|`put`|
|`group`|C/U|`reviews.py:33 evaluate`|`put`|
|`group`|C/U|`reviews.py:14 rule`|`put`|
|`group`|C/U|`wiki.py:129 fence`|`put`|
|`group`|C/U|`wiki.py:59 group`|`put`|
|`group`|C/U|`wiki.py:78 group`|`put`|
|`group`|C/U|`wiki.py:33 validate_groups`|`put`|
|`group`|D|`organization_changes.py:204 apply`|`remove`|
|`group`|D|`verification_cleanup.py:49 cleanup`|`remove`|
|`group`|R|`directory.py:80 roster`|`rows`|
|`group`|R|`governance.py:129 approval_preview`|`rows`|
|`group`|R|`governance.py:142 approval_preview`|`row`|
|`group`|R|`governance.py:254 assignee_candidates`|`row`|
|`group`|R|`governance.py:256 assignee_candidates`|`row`|
|`group`|R|`governance.py:187 belongs`|`row`|
|`group`|R|`governance.py:200 blocked_stages`|`row`|
|`group`|R|`governance.py:202 blocked_stages`|`rows`|
|`group`|R|`governance.py:217 blocked_stages`|`row`|
|`group`|R|`governance.py:43 groups`|`rows`|
|`group`|R|`governance.py:288 route_assigned`|`rows`|
|`group`|R|`governance.py:89 validate_routes`|`row`|
|`group`|R|`governance.py:96 validate_routes`|`row`|
|`group`|R|`governance.py:102 validate_routes`|`rows`|
|`group`|R|`governance.py:105 validate_routes`|`row`|
|`group`|R|`governance.py:114 validate_routes`|`row`|
|`group`|R|`governance.py:305 voted_by_current`|`rows`|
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
|`group`|R|`verification_cleanup.py:16 cleanup`|`rows`|
|`group`|R|`wiki.py:90 audience`|`row`|
|`group`|R|`wiki.py:137 document`|`row`|
|`group`|R|`wiki.py:101 editor`|`row`|
|`group`|R|`wiki.py:124 fence`|`rows`|
|`group`|R|`wiki.py:129 fence`|`row`|
|`group`|R|`wiki.py:40 group`|`row`|
|`group`|R|`wiki.py:52 group`|`row`|
|`group`|R|`wiki.py:133 manages_document`|`row`|
|`group`|R|`wiki.py:24 row`|`get`|
|`group`|R|`wiki.py:81 scopes`|`row`|
|`group`|R|`wiki.py:84 scopes`|`row`|
|`group`|R|`wiki.py:33 validate_groups`|`row`|
|`group`|R|`wiki.py:95 visible`|`row`|
|`hidden-view`|C/U|`activity.py:156 bookmark`|`put`|
|`hidden-view`|D|`activity.py:154 bookmark`|`remove`|
|`hidden-view`|R|`activity.py:151 bookmark`|`get`|
|`hidden-view`|R|`activity.py:134 shelf`|`rows`|
|`hidden-view`|R|`wiki.py:24 row`|`get`|
|`index`|C/U|`worker.py:23 process`|`put`|
|`index`|D|`verification_cleanup.py:43 cleanup`|`remove`|
|`index`|R|`wiki.py:616 evidence_sections`|`prefetch`|
|`index`|R|`wiki.py:619 evidence_sections`|`get`|
|`index`|R|`wiki.py:24 row`|`get`|
|`inquiry`|C/U|`activity.py:58 inquire`|`put`|
|`inquiry`|C/U|`activity.py:118 transition`|`put`|
|`inquiry`|R|`activity.py:69 inbox`|`rows`|
|`inquiry`|R|`activity.py:55 inquire`|`get`|
|`inquiry`|R|`activity.py:96 threads`|`rows`|
|`inquiry`|R|`activity.py:101 transition`|`row`|
|`inquiry`|R|`organization_changes.py:85 impact`|`rows`|
|`inquiry`|R|`wiki.py:24 row`|`get`|
|`inquiry-audit`|C/U|`activity.py:61 inquire`|`put`|
|`inquiry-audit`|C/U|`activity.py:117 transition`|`put`|
|`inquiry-audit`|R|`wiki.py:24 row`|`get`|
|`inquiry-notice`|C/U|`activity.py:111 transition`|`put`|
|`inquiry-notice`|R|`wiki.py:24 row`|`get`|
|`notice`|C/U|`worker.py:27 process`|`put`|
|`notice`|D|`verification_cleanup.py:43 cleanup`|`remove`|
|`notice`|R|`messages.py:39 items`|`rows`|
|`notice`|R|`wiki.py:448 page`|`prefetch`|
|`notice`|R|`wiki.py:449 page`|`get`|
|`notice`|R|`wiki.py:24 row`|`get`|
|`org-audit`|C/U|`organization_changes.py:215 apply`|`put`|
|`org-audit`|R|`organization_changes.py:168 apply`|`get`|
|`org-audit`|R|`wiki.py:24 row`|`get`|
|`outbox`|C/U|`outbox.py:41 recover`|`put`|
|`outbox`|C/U|`wiki.py:207 publish`|`put`|
|`outbox`|D|`verification_cleanup.py:43 cleanup`|`remove`|
|`outbox`|D|`worker.py:28 process`|`remove`|
|`outbox`|R|`outbox.py:37 recover`|`rows`|
|`outbox`|R|`wiki.py:24 row`|`get`|
|`outbox`|R|`worker.py:16 process`|`get`|
|`personal-draft`|C/U|`wiki.py:298 personal_draft`|`put`|
|`personal-draft`|R|`wiki.py:260 personal_draft`|`get`|
|`personal-draft`|R|`wiki.py:24 row`|`get`|
|`personal-draft-file`|C/U|`wiki.py:318 store_personal_attachments`|`put`|
|`personal-draft-file`|C/U|`wiki.py:320 store_personal_attachments`|`put`|
|`personal-draft-file`|R|`wiki.py:291 personal_draft`|`row`|
|`personal-draft-file`|R|`wiki.py:304 personal_draft`|`row`|
|`personal-draft-file`|R|`wiki.py:24 row`|`get`|
|`personal-draft-file`|R|`wiki.py:316 store_personal_attachments`|`get`|
|`policy`|C/U|`governance.py:40 configure`|`put`|
|`policy`|C/U|`organization_changes.py:181 apply`|`put`|
|`policy`|C/U|`wiki.py:104 fence`|`put`|
|`policy`|R|`governance.py:34 configure`|`get`|
|`policy`|R|`governance.py:25 policy`|`get`|
|`policy`|R|`wiki.py:24 row`|`get`|
|`profile`|C/U|`directory.py:76 invite`|`put`|
|`profile`|C/U|`directory.py:146 own_profile`|`put`|
|`profile`|C/U|`organization_changes.py:190 apply`|`put`|
|`profile`|R|`directory.py:69 invite`|`get`|
|`profile`|R|`directory.py:138 own_profile`|`get`|
|`profile`|R|`directory.py:128 roster`|`prefetch`|
|`profile`|R|`directory.py:132 roster`|`get`|
|`profile`|R|`governance.py:128 approval_preview`|`get`|
|`profile`|R|`insights.py:31 report`|`rows`|
|`profile`|R|`organization_changes.py:188 apply`|`row`|
|`profile`|R|`organization_changes.py:28 impact`|`row`|
|`profile`|R|`organization_changes.py:124 impact`|`get`|
|`profile`|R|`wiki.py:24 row`|`get`|
|`read-receipt`|C/U|`messages.py:64 feed`|`put`|
|`read-receipt`|R|`messages.py:60 feed`|`rows`|
|`read-receipt`|R|`wiki.py:24 row`|`get`|
|`rev`|C/U|`wiki.py:375 revise`|`put`|
|`rev`|C/U|`wiki.py:423 vote`|`put`|
|`rev`|C/U|`wiki.py:391 withdraw_publication`|`put`|
|`rev`|D|`verification_cleanup.py:43 cleanup`|`remove`|
|`rev`|R|`catalog.py:31 page`|`prefetch`|
|`rev`|R|`catalog.py:40 page`|`row`|
|`rev`|R|`catalog.py:52 page`|`prefetch`|
|`rev`|R|`catalog.py:59 page`|`row`|
|`rev`|R|`governance.py:502 access_requests`|`row`|
|`rev`|R|`governance.py:174 approval_preview`|`row`|
|`rev`|R|`insights.py:37 report`|`prefetch`|
|`rev`|R|`insights.py:47 report`|`row`|
|`rev`|R|`organization_changes.py:78 impact`|`get`|
|`rev`|R|`publication_review_data.py:14 comparison`|`row`|
|`rev`|R|`verification_cleanup.py:38 cleanup`|`get`|
|`rev`|R|`wiki.py:616 evidence_sections`|`prefetch`|
|`rev`|R|`wiki.py:618 evidence_sections`|`row`|
|`rev`|R|`wiki.py:468 listing`|`prefetch`|
|`rev`|R|`wiki.py:484 listing`|`row`|
|`rev`|R|`wiki.py:268 personal_draft`|`row`|
|`rev`|R|`wiki.py:237 published_versions`|`prefetch`|
|`rev`|R|`wiki.py:240 published_versions`|`row`|
|`rev`|R|`wiki.py:525 readable_revision`|`row`|
|`rev`|R|`wiki.py:339 revise`|`row`|
|`rev`|R|`wiki.py:24 row`|`get`|
|`rev`|R|`wiki.py:402 vote`|`row`|
|`rev`|R|`wiki.py:386 withdraw_publication`|`row`|
|`rev`|R|`wiki.py:430 work_revision`|`row`|
|`review`|C/U|`reviews.py:61 evaluate`|`put`|
|`review`|R|`reviews.py:75 replay`|`row`|
|`review`|R|`wiki.py:24 row`|`get`|
|`rule`|C/U|`reviews.py:24 approve`|`put`|
|`rule`|C/U|`reviews.py:15 rule`|`put`|
|`rule`|R|`organization_changes.py:152 impact`|`rows`|
|`rule`|R|`reviews.py:18 approve`|`row`|
|`rule`|R|`reviews.py:30 evaluate`|`row`|
|`rule`|R|`reviews.py:84 replay`|`row`|
|`rule`|R|`reviews.py:27 rules`|`rows`|
|`rule`|R|`wiki.py:24 row`|`get`|

### 直接SQL

| 実装 | SQL式 |
|---|---|
|`store.py:connect`|`SCHEMA`|
|`store.py:renew_read`|`'BEGIN IMMEDIATE'`|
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
|`Store.window`|`SELECT id,version,payload FROM entries WHERE kind=? AND id>? ORDER BY id LIMIT ?`|

移行は同一DDLの再適用と実行ロールの権限付与。既存SQLiteデータの保持とエラー時の再試行は OPS-006 を参照。
Quintのモデル検査はCIのquintジョブで実施する。DDL・実HTTP・SQL照合は PUB-035、OPS-006、QA-006 の実行証跡を参照。
実DSQLの移行実績と全レコードのCRUD実行網羅率はこの資料からは確定しない。
