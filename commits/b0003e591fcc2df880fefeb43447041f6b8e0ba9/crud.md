# レコード種別ごとの読み書き

バックエンドがレコード種別を指定する呼び出し箇所を示す。

| 種別 | 操作 | 呼び出し元 |
| --- | --- | --- |
| `access` | 一覧 | `governance.access_requests`, `organization_changes.impact` |
| `access` | 削除 | `verification_cleanup.cleanup` |
| `access` | 取得 | `governance.access_vote`, `governance.approval_preview`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `wiki.visible` |
| `access` | 登録・更新 | `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access` |
| `access-history` | 登録・更新 | `governance.request_access` |
| `audit` | 一覧 | `activity.history`, `activity.shelf`, `insights.export`, `insights.report` |
| `audit` | 削除 | `verification_cleanup.cleanup` |
| `audit` | 文書別の索引照会 | `insights.export`, `verification_cleanup.cleanup`, `wiki.metrics`, `wiki.published_versions` |
| `audit` | 登録・更新 | `wiki.event` |
| `audit-export` | 登録・更新 | `insights.export` |
| `bulletin` | 一覧 | `messages.items` |
| `bulletin` | 取得 | `messages.bulletin` |
| `bulletin` | 登録・更新 | `messages.bulletin` |
| `decision` | 取得 | `governance.access_requests`, `insights.export`, `wiki.read` |
| `decision` | 登録・更新 | `governance.decision` |
| `doc` | 一覧 | `insights.export`, `insights.report`, `organization_changes.impact`, `outbox.unreferenced`, `verification_cleanup.cleanup`, `wiki.evidence_sections`, `wiki.listing` |
| `doc` | 削除 | `verification_cleanup.cleanup` |
| `doc` | 取得 | `activity.history`, `api.current_hits`, `governance.access_requests`, `governance.access_vote`, `governance.approval_preview`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `reviews.evaluate`, `reviews.replay`, `wiki.control`, `wiki.document`, `wiki.evidence_sections`, `wiki.metrics`, `wiki.personal_draft`, `wiki.published_versions`, `wiki.readable_revision`, `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication`, `worker.process` |
| `doc` | 登録・更新 | `activity.bookmark`, `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `governance.withdraw_access`, `organization_changes.apply`, `reviews.evaluate`, `wiki.control`, `wiki.document`, `wiki.personal_draft`, `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication` |
| `favorite` | 一覧 | `activity.shelf` |
| `favorite` | 取得 | `activity.bookmark` |
| `field` | 一覧 | `governance.fields` |
| `governance` | 取得 | `organization_changes.administrators` |
| `governance` | 登録・更新 | `organization_changes.apply` |
| `group` | 一覧 | `directory.roster`, `governance.approval_preview`, `governance.groups`, `governance.validate_routes`, `insights.report`, `organization_changes.impact`, `verification_cleanup.cleanup` |
| `group` | 削除 | `organization_changes.apply`, `verification_cleanup.cleanup` |
| `group` | 取得 | `governance.approval_preview`, `governance.assigned`, `governance.belongs`, `governance.validate_routes`, `reviews.approve`, `reviews.evaluate`, `reviews.replay`, `reviews.rule`, `reviews.rules`, `wiki.audience`, `wiki.document`, `wiki.editor`, `wiki.fence`, `wiki.group`, `wiki.manages_document`, `wiki.scopes`, `wiki.validate_groups`, `wiki.visible` |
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
| `policy` | 登録・更新 | `wiki.fence` |
| `profile` | 一覧 | `insights.report` |
| `profile` | 取得 | `directory.invite`, `directory.own_profile`, `directory.roster`, `governance.approval_preview`, `organization_changes.impact` |
| `profile` | 登録・更新 | `directory.invite`, `directory.own_profile`, `organization_changes.apply` |
| `read-receipt` | 一覧 | `messages.feed` |
| `read-receipt` | 登録・更新 | `messages.feed` |
| `rev` | 取得 | `governance.access_requests`, `governance.approval_preview`, `verification_cleanup.cleanup`, `wiki.evidence_sections`, `wiki.listing`, `wiki.published_versions`, `wiki.readable_revision`, `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication`, `wiki.work_revision` |
| `rev` | 登録・更新 | `wiki.revise`, `wiki.vote`, `wiki.withdraw_publication` |
| `review` | 取得 | `reviews.replay` |
| `review` | 登録・更新 | `reviews.evaluate` |
| `rule` | 一覧 | `organization_changes.impact`, `reviews.rules` |
| `rule` | 取得 | `reviews.approve`, `reviews.evaluate`, `reviews.replay` |
| `rule` | 登録・更新 | `reviews.approve`, `reviews.rule` |
