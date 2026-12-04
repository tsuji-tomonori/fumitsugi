# レコード種別ごとの読み書き

バックエンドがレコード種別を指定する呼び出し箇所を示す。

| 種別 | 操作 | 呼び出し元 |
| --- | --- | --- |
| `access` | 一覧 | `governance.access_requests` |
| `access` | 削除 | `verification_cleanup.cleanup` |
| `access` | 取得 | `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `wiki.visible` |
| `access` | 登録・更新 | `governance.access_vote`, `governance.request_access`, `governance.revoke_access` |
| `audit` | 削除 | `verification_cleanup.cleanup` |
| `audit` | 文書別の索引照会 | `verification_cleanup.cleanup`, `wiki.metrics` |
| `audit` | 登録・更新 | `wiki.event` |
| `doc` | 一覧 | `verification_cleanup.cleanup`, `wiki.evidence_sections`, `wiki.listing` |
| `doc` | 削除 | `verification_cleanup.cleanup` |
| `doc` | 取得 | `governance.access_requests`, `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `reviews.evaluate`, `reviews.replay`, `wiki.document`, `wiki.metrics`, `wiki.read`, `wiki.revise`, `wiki.vote`, `worker.process` |
| `doc` | 登録・更新 | `governance.access_vote`, `governance.request_access`, `governance.revoke_access`, `reviews.evaluate`, `wiki.document`, `wiki.revise`, `wiki.vote` |
| `field` | 一覧 | `governance.fields` |
| `group` | 一覧 | `directory.roster`, `governance.groups`, `governance.validate_routes`, `verification_cleanup.cleanup` |
| `group` | 削除 | `verification_cleanup.cleanup` |
| `group` | 取得 | `governance.assigned`, `governance.belongs`, `governance.validate_routes`, `reviews.approve`, `reviews.evaluate`, `reviews.replay`, `reviews.rule`, `reviews.rules`, `wiki.audience`, `wiki.document`, `wiki.editor`, `wiki.fence`, `wiki.group`, `wiki.manages_document`, `wiki.scopes`, `wiki.validate_groups`, `wiki.visible` |
| `group` | 登録・更新 | `reviews.approve`, `reviews.evaluate`, `wiki.fence`, `wiki.group` |
| `index` | 取得 | `wiki.evidence_sections` |
| `index` | 登録・更新 | `worker.process` |
| `notice` | 一覧 | `api.notices` |
| `notice` | 登録・更新 | `worker.process` |
| `outbox` | 削除 | `worker.process` |
| `outbox` | 取得 | `worker.process` |
| `outbox` | 登録・更新 | `wiki.publish` |
| `policy` | 取得 | `governance.policy` |
| `policy` | 登録・更新 | `wiki.fence` |
| `profile` | 取得 | `directory.invite`, `directory.roster` |
| `profile` | 登録・更新 | `directory.invite` |
| `rev` | 取得 | `governance.access_requests`, `verification_cleanup.cleanup`, `wiki.evidence_sections`, `wiki.listing`, `wiki.read`, `wiki.revise`, `wiki.vote`, `wiki.work_revision` |
| `rev` | 登録・更新 | `wiki.revise`, `wiki.vote` |
| `review` | 取得 | `reviews.replay` |
| `review` | 登録・更新 | `reviews.evaluate` |
| `rule` | 一覧 | `reviews.rules` |
| `rule` | 取得 | `reviews.approve`, `reviews.evaluate`, `reviews.replay` |
| `rule` | 登録・更新 | `reviews.approve`, `reviews.rule` |
