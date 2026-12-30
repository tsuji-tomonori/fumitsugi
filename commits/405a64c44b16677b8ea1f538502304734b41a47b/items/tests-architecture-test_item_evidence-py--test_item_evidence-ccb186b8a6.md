# レビュー担当者はHTTP検査と関連画面を往復でき、結果・画像・対応の欠落を検出できる。

検査項目 `tests/architecture/test_item_evidence.py::test_item_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L58 "cover-bytes" in case_operations(cover) → 'cover-bytes' in {'writer-project': Operation(purpose='作成したプロジェクトの名称・責任者・初期世代と空の構成員一覧を照合する', route=('POST', '/api/groups', 201), predic...ne, empty_list=False, cleared_sequence=None, audit_period=None, readout=None, post_fact=None, postcondition=None), ...}
L59 links[cover] == ["145-cover-desktop", "145-cover-mobile"] → ['145-cover-d...cover-mobile'] == ['145-cover-d...cover-mobile']
L61 {"invite", "repeat-invite"} <= case_operations(invitation).keys() → {'invite', 'repeat-invite'} <= dict_keys(['invite-without-email', 'invite-without-name', 'invite-without-display_name', 'invite-not-admin', 'invite', 'repeat-invite', 'invite-conflict', 'invite-unavailable', 'invite-department', 'invited-member', 'invite-unrelated'])
L62 links[invitation] == ["115-invite-invalid", "94-invite-accepted"] → ['115-invite-...ite-accepted'] == ['115-invite-...ite-accepted']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['role-after-revoke']) <= dict_keys(['role-grant-preview', 'role-grant', 'role-repeat', 'role-after-grant', 'role-previous-preview', 'role-self'...role-first', 'role-second', 'role-source', 'role-preview-first', 'role-preview-second', 'role-moved', 'role-conflict'])
L65 list(pairs.values()) == links.get(case) → ['94-role-revoked'] == ['94-role-revoked']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['handoff-owner']) <= dict_keys(['handoff-question', 'handoff-other', 'handoff-no-proof', 'handoff-empty-proof', 'handoff-wrong-proof', 'handoff-other-scope', 'handoff-body', 'handoff-owner', 'handoff-repeat'])
L65 list(pairs.values()) == links.get(case) → ['94-answer-ticket'] == ['94-answer-ticket']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['notice-for-member', 'notice-for-outsider']) <= dict_keys(['notice-unit', 'notice-team', 'notice-document', 'notice-publication', 'notice-for-member', 'notice-for-outsider'])
L65 list(pairs.values()) == links.get(case) → ['94-notice-m...ice-outsider'] == ['94-notice-m...ice-outsider']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['read-files']) <= dict_keys(['setup-audience', 'setup-editors', 'setup-document', 'setup-draft', 'setup-publish', 'setup-request', 'setu...stale-own-draft', 'keep-files', 'approver-draft', 'reader-draft', 'public-files', 'clear-files', 'read-cleared-files'])
L65 list(pairs.values()) == links.get(case) → ['94-personal-files'] == ['94-personal-files']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['after']) <= dict_keys(['setup-audience', 'setup-editors', 'setup-document', 'setup-draft', 'setup-publish', 'setup-request', 'setu...tside-1', 'window-revoke', 'after', 'after-1', 'hide-document', 'hide-attachment', 'hide-metrics', 'remaining-answer'])
L65 list(pairs.values()) == links.get(case) → ['94-after-revocation'] == ['94-after-revocation']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['after-download']) <= dict_keys(['setup-audience', 'setup-editors', 'setup-document', 'setup-draft', 'setup-publish', 'setup-request', 'setup-grant', 'before-download', 'window-revoke', 'after-download'])
L65 list(pairs.values()) == links.get(case) → ['94-reader-revoked'] == ['94-reader-revoked']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['current-answer']) <= dict_keys(['writer-project', 'guide-document', 'guide-first', 'other-document', 'other-first', 'guide-answer', 'unknow... 'obsolete-download', 'obsolete-document', 'current-download', 'current-answer', 'outside-answer', 'outside-download'])
L65 list(pairs.values()) == links.get(case) → ['94-current-citation'] == ['94-current-citation']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['reader-current']) <= dict_keys(['before-publication', 'review-reason', 'reader-current', 'reader-versions', 'owner-versions', 'reader-pending', 'reader-old', 'reader-new', 'reader-resumed'])
L65 list(pairs.values()) == links.get(case) → ['110-reader-current'] == ['110-reader-current']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['vote-conflict']) <= dict_keys(['empty-rules', 'revision-team', 'revision-document', 'new-unapproved-rule', 'revision-submission', 'metadata-conflict', 'policy-conflict', 'group-conflict', 'document-conflict', 'rule-approve', 'rule-conflict', 'vote-conflict'])
L65 list(pairs.values()) == links.get(case) → ['94-leader-conflict'] == ['94-leader-conflict']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['publish-valid-revision', 'download-original-attachment']) <= dict_keys(['revision-group', 'revision-document', 'title-empty', 'title-long', 'sections-empty', 'duplicate-name', 'encoding', 'text-limit', 'publish-valid-revision', 'download-original-attachment'])
L65 list(pairs.values()) == links.get(case) → ['94-owner-pu...r-downloaded'] == ['94-owner-pu...r-downloaded']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['approve-review-rule', 'create-grounded-review', 'read-grounded-review']) <= dict_keys(['review-team', 'update-leaders', 'review-document', 'set-approval-steps', 'review-submission', 'create-rule', 'publish-vote', 'approve-review-rule', 'create-grounded-review', 'read-grounded-review'])
L65 list(pairs.values()) == links.get(case) → ['94-rule-app...ule-replayed'] == ['94-rule-app...ule-replayed']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['withdraw-publication']) <= dict_keys(['setup-audience', 'setup-editors', 'setup-document', 'setup-draft', 'reviewer-withdraw', 'withdraw-publicat... 'notice-resubmit-publication', 'notice-accept-publication', 'published-document-feed', 'published-document-outsider'])
L65 list(pairs.values()) == links.get(case) → ['94-first-withdrawn'] == ['94-first-withdrawn']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['move-project']) <= dict_keys(['destination-group', 'transfer-group', 'preview-transfer', 'missing-parent-preview', 'missing-parent-commit...-thread', 'premature-answer', 'contract-take', 'missing-answer', 'null-answer', 'contract-answer', 'contract-confirm'])
L65 list(pairs.values()) == links.get(case) → ['94-transfer-saved'] == ['94-transfer-saved']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['withdraw-access']) <= dict_keys(['setup-audience', 'setup-editors', 'setup-document', 'setup-draft', 'setup-publish', 'setup-request', 'acce...am-before', 'reassigned-team-change', 'reassigned-former-feed', 'reassigned-active-request', 'reassigned-active-feed'])
L65 list(pairs.values()) == links.get(case) → ['94-access-withdrawn'] == ['94-access-withdrawn']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['favorites']) <= dict_keys(['setup-audience', 'setup-editors', 'setup-document', 'setup-draft', 'shelf-publish', 'shelf-request', 'shel...re-favorite', 'another-favorites', 'shelf-revoke', 'recent-after-revoke', 'favorites-after-revoke', 'refuse-favorite'])
L65 list(pairs.values()) == links.get(case) → ['94-favorites'] == ['94-favorites']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['update-first-profile']) <= dict_keys(['first-profile', 'extra-first-profile', 'update-first-profile', 'stale-first-profile', 'restricted-first-pr...rofile-admin-remains', 'profile-stopped-account', 'profile-stopped-view', 'profile-namesake', 'profile-namesake-role'])
L65 list(pairs.values()) == links.get(case) → ['94-profile-saved'] == ['94-profile-saved']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['create-project', 'cited-answer', 'document-metrics']) <= dict_keys(['anonymous', 'auditor', 'create-project', 'my-groups', 'create-blank', 'not-published', 'publish', 'stale-s...rics', 'future-audit', 'past-metrics', 'reverse-period', 'published-notices', 'no-portal-rules', 'search-after-retry'])
L65 list(pairs.values()) == links.get(case) → ['group', 'answer', 'metrics'] == ['group', 'answer', 'metrics']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['set-category', 'pending-access']) <= dict_keys(['set-category', 'list-metadata', 'metadata-tag', 'metadata-project', 'initial-policy', 'save-access-route',...fore-permit', 'apply-tag', 'pending-access', 'grant-tag', 'visible-tag', 'hide-tag', 'hidden-filter', 'hidden-detail'])
L65 list(pairs.values()) == links.get(case) → ['metadata', 'access-pending'] == ['metadata', 'access-pending']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['activity-detail']) <= dict_keys(['activity-project', 'activity-document', 'activity-publish', 'activity-read', 'personal-activity', 'activit...ivity-member', 'activity-roster', 'activity-former', 'activity-former-submit', 'activity-unknown', 'received-inquiry'])
L65 list(pairs.values()) == links.get(case) → ['inquiry'] == ['inquiry']
L64 pairs.keys() <= case_operations(case).keys() → dict_keys(['answer-inquiry']) <= dict_keys(['thread-question', 'thread-submit', 'unrelated-inquiries', 'thread-unrelated', 'take-inquiry', 'handover-in...tsider', 'thread-answer-feed', 'thread-reporter', 'close-inquiry', 'thread-answer-after-close', 'thread-repeat-close'])
L65 list(pairs.values()) == links.get(case) → ['108-inquiry-acknowledged'] == ['108-inquiry-acknowledged']
期待した例外 ValueError → コマンドまたは観測結果がありません。tests/test_api.py::test_portal_journey
期待した例外 ValueError → コマンドまたは観測結果がありません。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 画面と結び付けたケースのHTTP実測がありません。tests/test_demo.py::test_screen_link
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
L116 evidence.validate_cases(tmp_path) == 1 → 1 == 1
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_item_evidence0/screenshots/document.png'
期待した例外 ValueError → 収集したケースと実行結果が一致しません。['tests/test_api.py::test_portal_journey[別の入力]']
L139 f"[公開文書]({shot})" in body and "別の合成データ" in body → ('[公開文書](browser-document-62d4ea540f.md)' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [...onse.status_code == 401 → 401 == 401\n```\n\n#### 関連する実ブラウザーの画面（別の合成データ）\n\n- [公開文書](browser-document-62d4ea540f.md)\n' and '別の合成データ' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧]
L140 f"]({page.name})" in shot_body → '](tests-test_api-py--test_portal_journey-3a81329485.md)' in '# 公開文書\n\n![公開文書](../screenshots/document.png)\n\n#### 関連するHTTP検査（別の合成データ）\n\n- [API呼出：`test_portal_journey`](tests-test_api-py--test_portal_journey-3a81329485.md)\n'
L141 "GET /api/me → HTTP 401" in body and "件数：期待 5 ／ 実測 5" in body → ('GET /api/me → HTTP 401' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [...onse.status_code == 401 → 401 == 401\n```\n\n#### 関連する実ブラウザーの画面（別の合成データ）\n\n- [公開文書](browser-document-62d4ea540f.md)\n' and '件数：期待 5 ／ 実測 5' in '# API呼出\n\n検査項目 `tests/test_api.py::test_portal_journey`\n\n[要求と受入条件](../objectives.md) ・ [追試一覧](../assur
期待した例外 ValueError → 項目の本文と実行証跡が一致しません。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/items/tests-test_api-py--test_portal_journey-3a81329485.md
期待した例外 ValueError → 項目の本文と実行証跡が一致しません。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/items/tests-test_api-py--test_portal_journey-3a81329485.md
期待した例外 ValueError → 項目の本文と実行証跡が一致しません。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/items/browser-document-62d4ea540f.md
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 操作と画面の対応に未登録か重複があります。tests/test_api.py::test_portal_journey
期待した例外 ValueError → 操作と画面の対応に受入テストの重複があります。
期待した例外 ValueError → 操作後のPNG画像が不正です。/tmp/pytest-of-runner/pytest-0/test_item_evidence0/screenshots/document.png
````
