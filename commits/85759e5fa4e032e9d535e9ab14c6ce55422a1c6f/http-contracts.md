# HTTP契約の検証結果

必須の応答はOpenAPIの成功応答、全操作の401、リクエスト本文を受け付ける操作の422。
表には受入テストで実際に観測したその他の応答も掲載する。

| API仕様 | HTTP応答 | 必須 | 観測したテストの証跡 |
| --- | --- | --- | --- |
| [GET `/api/access-requests`](apis/requests_api_access_requests_get.md) | 200 | ○ | [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [GET `/api/access-requests`](apis/requests_api_access_requests_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-access-requests--19362282fd.md) |
| [POST `/api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md) | 200 | ○ | [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [POST `/api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-access-requests--key--votes--8f0e1ddb22.md) |
| [POST `/api/access-requests/{key}/votes`](apis/access_vote_api_access_requests__key__votes_post.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-access-requests--key--votes--b8da8ed281.md) |
| [POST `/api/answers`](apis/answer_api_answers_post.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [POST `/api/answers`](apis/answer_api_answers_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-answers--98d2bd7cd6.md) |
| [POST `/api/answers`](apis/answer_api_answers_post.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-answers--9cbf4e79a2.md) |
| [GET `/api/approval-policy`](apis/approval_policy_api_approval_policy_get.md) | 200 | ○ | [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [GET `/api/approval-policy`](apis/approval_policy_api_approval_policy_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-approval-policy--c4c077dfee.md) |
| [GET `/api/approval-policy`](apis/approval_policy_api_approval_policy_get.md) | 403 |  | [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [PUT `/api/approval-policy`](apis/set_policy_api_approval_policy_put.md) | 200 | ○ | [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [PUT `/api/approval-policy`](apis/set_policy_api_approval_policy_put.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-PUT--api-approval-policy--9538d5542a.md) |
| [PUT `/api/approval-policy`](apis/set_policy_api_approval_policy_put.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-approval-policy--c0dccb5fe7.md) |
| [GET `/api/documents`](apis/documents_api_documents_get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md), [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [GET `/api/documents`](apis/documents_api_documents_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--d3cf346fc5.md) |
| [POST `/api/documents`](apis/doc_new_api_documents_post.md) | 201 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md), [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md), [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [POST `/api/documents`](apis/doc_new_api_documents_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--b153c23373.md) |
| [POST `/api/documents`](apis/doc_new_api_documents_post.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--754ae35268.md) |
| [GET `/api/documents/{key}`](apis/doc_read_api_documents__key__get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md), [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [GET `/api/documents/{key}`](apis/doc_read_api_documents__key__get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key---13c2905c89.md) |
| [GET `/api/documents/{key}`](apis/doc_read_api_documents__key__get.md) | 404 |  | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [POST `/api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md) | 201 | ○ | [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [POST `/api/documents/{key}/access-requests`](apis/request_access_api_documents__key__access_requests_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--access-requests--64e4a83879.md) |
| [GET `/api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [GET `/api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--attachments--name---c721322a44.md) |
| [GET `/api/documents/{key}/attachments/{name}`](apis/download_api_documents__key__attachments__name__get.md) | 404 |  | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [GET `/api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [GET `/api/documents/{key}/audit`](apis/audit_api_documents__key__audit_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--audit--38e855209f.md) |
| [GET `/api/documents/{key}/metrics`](apis/metrics_api_documents__key__metrics_get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [GET `/api/documents/{key}/metrics`](apis/metrics_api_documents__key__metrics_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-documents--key--metrics--800809bff5.md) |
| [POST `/api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md) | 201 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md), [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md), [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [POST `/api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--revisions--f225a9e123.md) |
| [POST `/api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md) | 409 |  | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [POST `/api/documents/{key}/revisions`](apis/revision_api_documents__key__revisions_post.md) | 422 | ○ | [test_validation](items/tests-test_api-py--test_validation-4436555e95.md), [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md), [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--key--revisions--bc60b25dba.md) |
| [PUT `/api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md) | 200 | ○ | [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [PUT `/api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-PUT--api-documents--key--settings--9fa9923d3f.md) |
| [PUT `/api/documents/{key}/settings`](apis/doc_settings_api_documents__key__settings_put.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-documents--key--settings--cc7da5b748.md) |
| [POST `/api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md) | 200 | ○ | [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [POST `/api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-documents--key--votes--c3413a6873.md) |
| [POST `/api/documents/{key}/votes`](apis/vote_api_documents__key__votes_post.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-documents--key--votes--321a65146b.md) |
| [GET `/api/groups`](apis/groups_api_groups_get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [GET `/api/groups`](apis/groups_api_groups_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-groups--d7b31ebbbe.md) |
| [POST `/api/groups`](apis/group_new_api_groups_post.md) | 201 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md), [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md), [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [POST `/api/groups`](apis/group_new_api_groups_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-groups--cc3c5d09b8.md) |
| [POST `/api/groups`](apis/group_new_api_groups_post.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-groups--4a75606c90.md) |
| [PUT `/api/groups/{key}`](apis/group_edit_api_groups__key__put.md) | 200 | ○ | [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [PUT `/api/groups/{key}`](apis/group_edit_api_groups__key__put.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-PUT--api-groups--key---9e95b8fb8a.md) |
| [PUT `/api/groups/{key}`](apis/group_edit_api_groups__key__put.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-groups--key---1277de6f4a.md) |
| [GET `/api/me`](apis/me_api_me_get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [GET `/api/me`](apis/me_api_me_get.md) | 401 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md), [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-me--c56ae51781.md) |
| [GET `/api/metadata`](apis/metadata_api_metadata_get.md) | 200 | ○ | [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [GET `/api/metadata`](apis/metadata_api_metadata_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-metadata--83ae15b4fc.md) |
| [PUT `/api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md) | 200 | ○ | [test_governance_http](items/tests-test_governance-py--test_governance_http-ec2621405f.md) |
| [PUT `/api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-PUT--api-metadata--key---ca0e91e5e3.md) |
| [PUT `/api/metadata/{key}`](apis/configure_metadata_api_metadata__key__put.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-PUT--api-metadata--key---b9092ccb86.md) |
| [GET `/api/notices`](apis/notices_api_notices_get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [GET `/api/notices`](apis/notices_api_notices_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-notices--a2863ad563.md) |
| [GET `/api/reviews/{key}`](apis/replay_api_reviews__key__get.md) | 200 | ○ | [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [GET `/api/reviews/{key}`](apis/replay_api_reviews__key__get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-reviews--key---1f8edafbe5.md) |
| [GET `/api/rules`](apis/rules_api_rules_get.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [GET `/api/rules`](apis/rules_api_rules_get.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-GET--api-rules--cd4d0ad040.md) |
| [POST `/api/rules`](apis/new_rule_api_rules_post.md) | 201 | ○ | [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [POST `/api/rules`](apis/new_rule_api_rules_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--d2f9c7d526.md) |
| [POST `/api/rules`](apis/new_rule_api_rules_post.md) | 422 | ○ | [test_validation](items/tests-test_api-py--test_validation-4436555e95.md), [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-rules--7a89688742.md) |
| [POST `/api/rules/{key}/approve`](apis/approve_rule_api_rules__key__approve_post.md) | 200 | ○ | [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [POST `/api/rules/{key}/approve`](apis/approve_rule_api_rules__key__approve_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--key--approve--2430953079.md) |
| [POST `/api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md) | 201 | ○ | [test_approval_and_review_contract](items/tests-test_http_contracts-py--test_approval_and_review_contract-9c3413c6f1.md) |
| [POST `/api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-rules--key--reviews--82e5dad647.md) |
| [POST `/api/rules/{key}/reviews`](apis/evaluate_api_rules__key__reviews_post.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-rules--key--reviews--cc51bc8147.md) |
| [POST `/api/search`](apis/search_api_search_post.md) | 200 | ○ | [test_portal_journey](items/tests-test_api-py--test_portal_journey-3a81329485.md) |
| [POST `/api/search`](apis/search_api_search_post.md) | 401 | ○ | [test_login_required](items/tests-test_http_contracts-py--test_login_required-POST--api-search--b4b593c828.md) |
| [POST `/api/search`](apis/search_api_search_post.md) | 422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-search--14a0e41d4f.md) |
