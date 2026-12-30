# 操作別の読取・書込・返却

対象版 `405a64c44b16677b8ea1f538502304734b41a47b`　実行 52724018785　試行 1

HTTP 59 操作、非同期を含む 152 工程、31 種別。

合成SQLiteで操作前の別接続から作った複製と照合する。実DSQL・外部配送の結果は範囲外。IDは準備・生成工程の名前で示す。
必須は各成功工程で共通、許可は成功工程により異なる操作。その他は禁止。拒否時は別に読書きと巻戻しを照合し、工程ごとの列・対象行・返却・同値更新の件数を固定する。

[工程別の義務・読取列・禁止一覧](operation-contract.json) ・ [QA-114](obligations.md#qa-114)

## GET /api/access-requests

- 必須　SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT rev
- 条件付き　SELECT decision、SELECT policy
- 成功工程　access-list、access-list-rejected
- 拒否工程　なし

## GET /api/activity

- 必須　SELECT audit、SELECT governance
- 条件付き　SELECT doc、SELECT group
- 成功工程　activity、activity-organization
- 拒否工程　なし

## GET /api/activity/{trace}

- 必須　SELECT audit、SELECT audit-trace、SELECT governance
- 条件付き　なし
- 成功工程　activity-detail
- 拒否工程　なし

## GET /api/approval-policy

- 必須　SELECT governance、SELECT policy
- 条件付き　なし
- 成功工程　policy-read
- 拒否工程　なし

## GET /api/audit-records

- 必須　SELECT audit、SELECT doc、SELECT governance、SELECT group
- 条件付き　SELECT audit-trace、SELECT decision
- 成功工程　audit-access-rejected、audit-document-trace、audit-global、audit-reasoned-publication、audit-records、audit-trace
- 拒否工程　なし

## GET /api/catalog

- 必須　SELECT access、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev
- 条件付き　なし
- 成功工程　catalog、catalog-draft-preview、catalog-filtered
- 拒否工程　なし

## GET /api/documents

- 必須　SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy
- 条件付き　SELECT rev
- 成功工程　document-list、document-single-list
- 拒否工程　なし

## GET /api/documents/{key}

- 必須　INSERT audit、INSERT audit-trace、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev
- 条件付き　SELECT decision
- 成功工程　compare-workspace、doc-read、leader-workspace、native-new-read、native-old-read、publication-rejected-workspace
- 拒否工程　archive-ordinary-old-denied、revoked-read

## GET /api/documents/{key}/attachments/{name}

- 必須　INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev
- 条件付き　なし
- 成功工程　download
- 拒否工程　archive-attachment-old-denied

## GET /api/documents/{key}/audit

- 必須　SELECT audit、SELECT doc、SELECT governance、SELECT group
- 条件付き　なし
- 成功工程　audit
- 拒否工程　なし

## GET /api/documents/{key}/metrics

- 必須　SELECT audit、SELECT doc、SELECT governance、SELECT group
- 条件付き　なし
- 成功工程　metrics
- 拒否工程　なし

## GET /api/documents/{key}/personal-draft

- 必須　SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file
- 条件付き　なし
- 成功工程　draft-read
- 拒否工程　なし

## GET /api/documents/{key}/versions

- 必須　SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev
- 条件付き　なし
- 成功工程　versions
- 拒否工程　なし

## GET /api/documents/{key}/versions/{revision}

- 必須　INSERT audit、INSERT audit-trace、SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT rev
- 条件付き　なし
- 成功工程　archive-current、archive-old
- 拒否工程　archive-other-document、archive-reader-denied、archive-unpublished

## GET /api/groups

- 必須　SELECT field、SELECT governance、SELECT group
- 条件付き　なし
- 成功工程　groups
- 拒否工程　なし

## GET /api/groups/{key}/members

- 必須　SELECT governance、SELECT group、SELECT profile
- 条件付き　なし
- 成功工程　members
- 拒否工程　なし

## GET /api/inquiries

- 必須　SELECT governance、SELECT inquiry
- 条件付き　なし
- 成功工程　inquiry-list
- 拒否工程　なし

## GET /api/inquiry-threads

- 必須　SELECT governance、SELECT inquiry
- 条件付き　なし
- 成功工程　inquiry-threads
- 拒否工程　なし

## GET /api/me

- 必須　SELECT governance
- 条件付き　SELECT outbox、UPDATE outbox
- 成功工程　me、recover
- 拒否工程　なし

## GET /api/messages

- 必須　SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev
- 条件付き　なし
- 成功工程　messages
- 拒否工程　なし

## GET /api/metadata

- 必須　SELECT field、SELECT governance
- 条件付き　なし
- 成功工程　metadata
- 拒否工程　なし

## GET /api/notices

- 必須　SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT notice
- 条件付き　SELECT policy、SELECT rev
- 成功工程　notices、notices-page
- 拒否工程　なし

## GET /api/profile

- 必須　SELECT governance、SELECT profile
- 条件付き　なし
- 成功工程　profile-contact、profile-read
- 拒否工程　profile-contact-mismatch

## GET /api/reviews/{key}

- 必須　SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT review、SELECT rule
- 条件付き　なし
- 成功工程　review-read
- 拒否工程　なし

## GET /api/rules

- 必須　SELECT governance、SELECT group、SELECT rule
- 条件付き　なし
- 成功工程　rules
- 拒否工程　なし

## GET /api/shelf

- 必須　SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、SELECT rev
- 条件付き　SELECT audit、SELECT favorite、SELECT hidden-view
- 成功工程　shelf、shelf-recent
- 拒否工程　なし

## GET /api/usage

- 必須　SELECT audit、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT profile、SELECT rev
- 条件付き　SELECT access
- 成功工程　usage、usage-restricted
- 拒否工程　なし

## POST /api/access-requests/{key}/revocation

- 必須　INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　なし
- 成功工程　access-revoke、access-revoke-reasoned
- 拒否工程　なし

## POST /api/access-requests/{key}/votes

- 必須　INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　INSERT decision
- 成功工程　access-approve、access-approve-reason、access-reject
- 拒否工程　access-self-denial-reason、access-stale-reason

## POST /api/access-requests/{key}/withdrawal

- 必須　INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE access、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　なし
- 成功工程　access-withdraw
- 拒否工程　なし

## POST /api/activity/{trace}/inquiries

- 必須　INSERT inquiry、INSERT inquiry-audit、SELECT audit、SELECT audit-trace、SELECT governance、SELECT inquiry
- 条件付き　なし
- 成功工程　inquire
- 拒否工程　なし

## POST /api/answers

- 必須　INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev
- 条件付き　なし
- 成功工程　answer
- 拒否工程　なし

## POST /api/audit-export

- 必須　INSERT audit-export、SELECT audit、SELECT doc、SELECT governance、SELECT group
- 条件付き　なし
- 成功工程　audit-export
- 拒否工程　なし

## POST /api/bulletins

- 必須　SELECT governance、SELECT group
- 条件付き　INSERT bulletin、SELECT bulletin
- 成功工程　bulletin-preview、bulletin-send
- 拒否工程　なし

## POST /api/documents

- 必須　INSERT doc、SELECT field、SELECT governance、SELECT group、SELECT policy、UPDATE group
- 条件付き　INSERT policy、UPDATE policy
- 成功工程　office-document、approval-doc、doc-new、graph-doc、other-doc、restricted-doc
- 拒否工程　なし

## POST /api/documents/{key}/access-requests

- 必須　INSERT audit、INSERT audit-trace、SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　INSERT access、INSERT access-history、UPDATE access
- 成功工程　access-apply、access-apply-again、access-reapply、access-reapply-reason
- 拒否工程　なし

## POST /api/documents/{key}/approval-preview

- 必須　SELECT access、SELECT doc、SELECT governance、SELECT group、SELECT policy
- 条件付き　SELECT profile、SELECT rev
- 成功工程　graph-preview、preview、preview-draft、preview-known-group
- 拒否工程　なし

## POST /api/documents/{key}/office

- 必須　SELECT doc、SELECT governance、SELECT group
- 条件付き　INSERT audit、INSERT audit-trace、INSERT office-draft、INSERT office-operation、INSERT office-presence、SELECT audit、SELECT office-draft、SELECT office-operation、SELECT office-presence、SELECT policy、SELECT rev、UPDATE group、UPDATE policy
- 成功工程　office-distribution、office-import、office-location、office-original、office-preview
- 拒否工程　なし

## POST /api/documents/{key}/publication

- 必須　INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　なし
- 成功工程　resume、stop
- 拒否工程　なし

## POST /api/documents/{key}/revisions

- 必須　INSERT audit、INSERT audit-trace、INSERT rev、SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　INSERT outbox、SELECT office-draft、SELECT rev、UPDATE governance、UPDATE office-draft
- 成功工程　office-release、native-graph-new、native-old、publish、restricted-publish、resubmit、resubmit-after-rejection、submit
- 拒否工程　native-old-client-denied

## POST /api/documents/{key}/votes

- 必須　INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev
- 条件付き　INSERT decision、INSERT outbox、UPDATE governance
- 成功工程　approve、graph-first、graph-last、graph-person、publication-reject
- 拒否工程　self-denial

## POST /api/documents/{key}/withdrawal

- 必須　INSERT audit、INSERT audit-trace、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy、UPDATE rev
- 条件付き　なし
- 成功工程　withdraw
- 拒否工程　なし

## POST /api/groups

- 必須　INSERT group、SELECT field、SELECT governance
- 条件付き　SELECT group、UPDATE group
- 成功工程　department、graph-project、other-project、project、scoped-project、unused-group
- 拒否工程　なし

## POST /api/inquiry-threads/{key}

- 必須　INSERT inquiry-audit、SELECT governance、SELECT inquiry、UPDATE inquiry
- 条件付き　INSERT inquiry-notice
- 成功工程　inquiry-answer、inquiry-assign、inquiry-confirm
- 拒否工程　なし

## POST /api/invitations

- 必須　INSERT profile、SELECT governance、SELECT profile
- 条件付き　なし
- 成功工程　invite
- 拒否工程　なし

## POST /api/organization-changes

- 必須　INSERT org-audit、SELECT governance、SELECT org-audit、SELECT policy
- 条件付き　DELETE group、INSERT governance、SELECT access、SELECT doc、SELECT group、SELECT inquiry、SELECT profile、SELECT rule、UPDATE doc、UPDATE governance、UPDATE group、UPDATE policy、UPDATE profile
- 成功工程　organization-change、transfer、付与、利用停止、剥奪
- 拒否工程　なし

## POST /api/organization-changes/preview

- 必須　SELECT governance
- 条件付き　SELECT access、SELECT doc、SELECT group、SELECT inquiry、SELECT policy、SELECT profile、SELECT rev、SELECT rule
- 成功工程　graph-stop-impact、organization-preview、transfer-preview、付与-preview、利用停止-preview、剥奪-preview
- 拒否工程　なし

## POST /api/rules

- 必須　INSERT rule、SELECT governance、SELECT group、UPDATE group
- 条件付き　なし
- 成功工程　rule-new
- 拒否工程　なし

## POST /api/rules/{key}/approve

- 必須　SELECT governance、SELECT group、SELECT rule、UPDATE group、UPDATE rule
- 条件付き　なし
- 成功工程　rule-approve
- 拒否工程　なし

## POST /api/rules/{key}/reviews

- 必須　INSERT review、SELECT doc、SELECT governance、SELECT group、SELECT policy、SELECT rule、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　なし
- 成功工程　rule-review
- 拒否工程　なし

## POST /api/search

- 必須　SELECT doc、SELECT governance、SELECT group、SELECT index、SELECT policy、SELECT rev
- 条件付き　SELECT access
- 成功工程　indexed-search-source-binding、native-search、search
- 拒否工程　なし

## PUT /api/approval-policy

- 必須　SELECT governance、SELECT policy、UPDATE policy
- 条件付き　なし
- 成功工程　policy
- 拒否工程　なし

## PUT /api/documents/{key}/personal-draft

- 必須　SELECT doc、SELECT governance、SELECT group、SELECT personal-draft、SELECT personal-draft-file、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　INSERT personal-draft、INSERT personal-draft-file、UPDATE personal-draft、UPDATE personal-draft-file
- 成功工程　draft-cover、draft-cover-retain、draft-remove-file、draft-save
- 拒否工程　なし

## PUT /api/documents/{key}/settings

- 必須　SELECT doc、SELECT governance、SELECT group、SELECT policy、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　UPDATE governance
- 成功工程　doc-settings、graph-settings
- 拒否工程　なし

## PUT /api/groups/{key}

- 必須　SELECT field、SELECT governance、SELECT group、UPDATE group
- 条件付き　なし
- 成功工程　group-update
- 拒否工程　なし

## PUT /api/messages/{key}/read

- 必須　INSERT read-receipt、SELECT access、SELECT bulletin、SELECT doc、SELECT field、SELECT governance、SELECT group、SELECT inquiry、SELECT notice、SELECT policy、SELECT read-receipt、SELECT rev
- 条件付き　なし
- 成功工程　message-read
- 拒否工程　なし

## PUT /api/metadata/{key}

- 必須　INSERT field、SELECT field、SELECT governance
- 条件付き　なし
- 成功工程　field
- 拒否工程　なし

## PUT /api/profile

- 必須　INSERT profile、SELECT governance、SELECT profile
- 条件付き　なし
- 成功工程　graph-actor-profile、profile
- 拒否工程　なし

## PUT /api/shelf/{key}

- 必須　SELECT doc、SELECT favorite、SELECT governance、SELECT group、SELECT policy、SELECT rev、UPDATE doc、UPDATE group、UPDATE policy
- 条件付き　DELETE favorite、INSERT favorite、INSERT hidden-view、SELECT hidden-view
- 成功工程　favorite-add、favorite-remove、hide-history
- 拒否工程　なし

## WORKER cleanup

- 必須　DELETE access、DELETE audit、DELETE audit-trace、DELETE doc、DELETE group、DELETE index、DELETE notice、DELETE outbox、DELETE rev、SELECT access、SELECT audit、SELECT doc、SELECT group、SELECT rev
- 条件付き　なし
- 成功工程　cleanup
- 拒否工程　なし

## WORKER consume

- 必須　SELECT outbox
- 条件付き　DELETE outbox、INSERT index、INSERT notice、SELECT doc、SELECT rev
- 成功工程　native-worker、native-worker-duplicate、worker、worker-duplicate
- 拒否工程　なし

- `handler.handler` KNOW-001　分離した配布物での埋め込み推論
- `index.handler` ACCESS-020　検証用の認証利用者の作成と削除
- `packages.backend.src.api.handler` OPS-002　HTTP操作へ委譲
- `packages.backend.src.browser_session.handler` ACCESS-001　本人確認とセッションの発行
- `packages.backend.src.directory.provision` ACCESS-026　認証ディレクトリへの招待と確認
- `packages.backend.src.operations.notify` OPS-055　障害通知の外部配送
- `packages.backend.src.outbox.dispatch` PUB-035　外部キューへの送信
- `packages.backend.src.outbox.recover` PUB-035　SELECT outbox、UPDATE outbox
- `packages.backend.src.verification_cleanup.handler` QA-416　DELETE access、DELETE audit、DELETE audit-trace、DELETE doc、DELETE group、DELETE index、DELETE notice、DELETE outbox、DELETE rev、SELECT access、SELECT audit、SELECT doc、SELECT group、SELECT rev
- `packages.backend.src.worker.consume` OPS-007　DELETE outbox、INSERT index、INSERT notice、SELECT doc、SELECT outbox、SELECT rev
- `packages.backend.src.worker.migrate` OPS-006　DDLと権限設定。業務行へのCRUDは許可しない
- `packages.backend.src.worker.process` OPS-007　DELETE outbox、INSERT index、INSERT notice、SELECT doc、SELECT outbox、SELECT rev
