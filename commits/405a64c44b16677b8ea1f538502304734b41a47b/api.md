# API一覧

| 操作 | 入出力仕様 |
| --- | --- |
| `GET /api/access-requests` | [Requests](apis/requests_api_access_requests_get.md) |
| `POST /api/access-requests/{key}/revocation` | [Revoke Access](apis/revoke_access_api_access_requests__key__revocation_post.md) |
| `POST /api/access-requests/{key}/votes` | [Access Vote](apis/access_vote_api_access_requests__key__votes_post.md) |
| `POST /api/access-requests/{key}/withdrawal` | [Withdraw Access](apis/withdraw_access_api_access_requests__key__withdrawal_post.md) |
| `GET /api/activity` | [Activity List](apis/activity_list_api_activity_get.md) |
| `GET /api/activity/{trace}` | [Activity Detail](apis/activity_detail_api_activity__trace__get.md) |
| `POST /api/activity/{trace}/inquiries` | [Submit Inquiry](apis/submit_inquiry_api_activity__trace__inquiries_post.md) |
| `POST /api/answers` | [Answer](apis/answer_api_answers_post.md) |
| `GET /api/approval-policy` | [Approval Policy](apis/approval_policy_api_approval_policy_get.md) |
| `PUT /api/approval-policy` | [Set Policy](apis/set_policy_api_approval_policy_put.md) |
| `POST /api/audit-export` | [Audit Export](apis/audit_export_api_audit_export_post.md) |
| `GET /api/audit-records` | [Audit Records](apis/audit_records_api_audit_records_get.md) |
| `POST /api/bulletins` | [Send Bulletin](apis/send_bulletin_api_bulletins_post.md) |
| `GET /api/catalog` | [Catalog Page](apis/catalog_page_api_catalog_get.md) |
| `GET /api/documents` | [Documents](apis/documents_api_documents_get.md) |
| `POST /api/documents` | [Doc New](apis/doc_new_api_documents_post.md) |
| `GET /api/documents/{key}` | [Doc Read](apis/doc_read_api_documents__key__get.md) |
| `POST /api/documents/{key}/access-requests` | [Request Access](apis/request_access_api_documents__key__access_requests_post.md) |
| `POST /api/documents/{key}/approval-preview` | [Approval Preview](apis/approval_preview_api_documents__key__approval_preview_post.md) |
| `GET /api/documents/{key}/attachments/{name}` | [Download](apis/download_api_documents__key__attachments__name__get.md) |
| `GET /api/documents/{key}/audit` | [Audit](apis/audit_api_documents__key__audit_get.md) |
| `GET /api/documents/{key}/metrics` | [Metrics](apis/metrics_api_documents__key__metrics_get.md) |
| `POST /api/documents/{key}/office` | [Office File](apis/office_file_api_documents__key__office_post.md) |
| `GET /api/documents/{key}/personal-draft` | [Draft Read](apis/draft_read_api_documents__key__personal_draft_get.md) |
| `PUT /api/documents/{key}/personal-draft` | [Draft Store](apis/draft_store_api_documents__key__personal_draft_put.md) |
| `POST /api/documents/{key}/publication` | [Publication Control](apis/publication_control_api_documents__key__publication_post.md) |
| `POST /api/documents/{key}/revisions` | [Revision](apis/revision_api_documents__key__revisions_post.md) |
| `PUT /api/documents/{key}/settings` | [Doc Settings](apis/doc_settings_api_documents__key__settings_put.md) |
| `GET /api/documents/{key}/versions` | [Public History](apis/public_history_api_documents__key__versions_get.md) |
| `GET /api/documents/{key}/versions/{revision}` | [Archived Version](apis/archived_version_api_documents__key__versions__revision__get.md) |
| `POST /api/documents/{key}/votes` | [Vote](apis/vote_api_documents__key__votes_post.md) |
| `POST /api/documents/{key}/withdrawal` | [Withdraw Publication](apis/withdraw_publication_api_documents__key__withdrawal_post.md) |
| `GET /api/groups` | [Groups](apis/groups_api_groups_get.md) |
| `POST /api/groups` | [Group New](apis/group_new_api_groups_post.md) |
| `PUT /api/groups/{key}` | [Group Edit](apis/group_edit_api_groups__key__put.md) |
| `GET /api/groups/{key}/members` | [Group Members](apis/group_members_api_groups__key__members_get.md) |
| `GET /api/inquiries` | [Operator Inbox](apis/operator_inbox_api_inquiries_get.md) |
| `GET /api/inquiry-threads` | [Inquiry Threads](apis/inquiry_threads_api_inquiry_threads_get.md) |
| `POST /api/inquiry-threads/{key}` | [Inquiry Action](apis/inquiry_action_api_inquiry_threads__key__post.md) |
| `POST /api/invitations` | [Invite Member](apis/invite_member_api_invitations_post.md) |
| `GET /api/me` | [Me](apis/me_api_me_get.md) |
| `GET /api/messages` | [Messages List](apis/messages_list_api_messages_get.md) |
| `PUT /api/messages/{key}/read` | [Read Message](apis/read_message_api_messages__key__read_put.md) |
| `GET /api/metadata` | [Metadata](apis/metadata_api_metadata_get.md) |
| `PUT /api/metadata/{key}` | [Configure Metadata](apis/configure_metadata_api_metadata__key__put.md) |
| `GET /api/notices` | [Notices](apis/notices_api_notices_get.md) |
| `POST /api/organization-changes` | [Commit Change](apis/commit_change_api_organization_changes_post.md) |
| `POST /api/organization-changes/preview` | [Preview Change](apis/preview_change_api_organization_changes_preview_post.md) |
| `GET /api/profile` | [My Profile](apis/my_profile_api_profile_get.md) |
| `PUT /api/profile` | [Save Profile](apis/save_profile_api_profile_put.md) |
| `GET /api/reviews/{key}` | [Replay](apis/replay_api_reviews__key__get.md) |
| `GET /api/rules` | [Rules](apis/rules_api_rules_get.md) |
| `POST /api/rules` | [New Rule](apis/new_rule_api_rules_post.md) |
| `POST /api/rules/{key}/approve` | [Approve Rule](apis/approve_rule_api_rules__key__approve_post.md) |
| `POST /api/rules/{key}/reviews` | [Evaluate](apis/evaluate_api_rules__key__reviews_post.md) |
| `POST /api/search` | [Search](apis/search_api_search_post.md) |
| `GET /api/shelf` | [Personal Shelf](apis/personal_shelf_api_shelf_get.md) |
| `PUT /api/shelf/{key}` | [Change Shelf](apis/change_shelf_api_shelf__key__put.md) |
| `GET /api/usage` | [Usage Summary](apis/usage_summary_api_usage_get.md) |
