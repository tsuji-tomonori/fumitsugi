# 全HTTP登録を実入口・依存・履歴と突合し、未追跡の登録や受付内のファイル同期操作を見逃さない。

検査項目 `tests/architecture/layout/test_boundaries.py::test_layout_routes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 operations and not set(found).intersection(operations) → ({'GET /api/messages': 'packages.backend.src.apis.announcements.messages_list', 'PUT /api/messages/{key}/read': 'packag...s.backend.src.apis.announcements.send_bulletin', 'GET /api/notices': 'packages.backend.src.apis.announcements.notices'} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.announcements.messages_list', 'packages.backend.src.apis.announcements.notices', 'packages.backend.src.apis.announcements.read_message', 'packages.backend.src.apis.announcements.send_bulletin'} <= dict_keys(['packages.backend.src.apis.announcements.messages_list', 'packages.backend.src.apis.announcements.read_mess...send_bulletin', 'packages.backend.src.apis.announcemen
L101 operations and not set(found).intersection(operations) → ({'GET /api/approval-policy': 'packages.backend.src.apis.approvals.approval_policy', 'PUT /api/approval-policy': 'packa...vals.requests', 'POST /api/documents/{key}/access-requests': 'packages.backend.src.apis.approvals.request_access', ...} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.approvals.access_vote', 'packages.backend.src.apis.approvals.approval_policy', 'packages.b....requests', 'packages.backend.src.apis.approvals.revoke_access', 'packages.backend.src.apis.approvals.set_policy', ...} <= dict_keys(['packages.backend.src.apis.approvals.approval_policy', 'packages.backend.src.apis.approvals.set_policy', 'p...raw_publication', 'packages.backend
L101 operations and not set(found).intersection(operations) → ({'POST /api/documents': 'packages.backend.src.apis.documents.doc_new', 'PUT /api/documents/{key}/settings': 'packages....ckend.src.apis.documents.approval_preview', 'GET /api/documents': 'packages.backend.src.apis.documents.documents', ...} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.documents.approval_preview', 'packages.backend.src.apis.documents.audit', 'packages.backen...ents.change_shelf', 'packages.backend.src.apis.documents.doc_new', 'packages.backend.src.apis.documents.doc_read', ...} <= dict_keys(['packages.backend.src.apis.documents.doc_new', 'packages.backend.src.apis.documents.document_settings_value....apis.documents.metrics', 'packages
L101 operations and not set(found).intersection(operations) → ({'GET /api/activity': 'packages.backend.src.apis.inquiries.activity_list', 'GET /api/activity/{trace}': 'packages.back...nd.src.apis.inquiries.submit_inquiry', 'GET /api/inquiries': 'packages.backend.src.apis.inquiries.operator_inbox', ...} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.inquiries.activity_detail', 'packages.backend.src.apis.inquiries.activity_list', 'packages...y_threads', 'packages.backend.src.apis.inquiries.operator_inbox', 'packages.backend.src.apis.inquiries.submit_inquiry'} <= dict_keys(['packages.backend.src.apis.inquiries.activity_list', 'packages.backend.src.apis.inquiries.activity_detail',...nquiry_threads', 'packages.backend.
L101 operations and not set(found).intersection(operations) → ({'POST /api/search': 'packages.backend.src.apis.knowledge.search', 'POST /api/answers': 'packages.backend.src.apis.knowledge.answer'} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.knowledge.answer', 'packages.backend.src.apis.knowledge.search'} <= dict_keys(['packages.backend.src.apis.knowledge.search', 'packages.backend.src.apis.knowledge.answer', 'packages.backend.src.apis.knowledge.register'])
L101 operations and not set(found).intersection(operations) → ({'GET /api/groups': 'packages.backend.src.apis.organizations.groups', 'POST /api/organization-changes/preview': 'packa...is.organizations.commit_change', 'POST /api/invitations': 'packages.backend.src.apis.organizations.invite_member', ...} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.organizations.commit_change', 'packages.backend.src.apis.organizations.group_edit', 'packa...p_new', 'packages.backend.src.apis.organizations.groups', 'packages.backend.src.apis.organizations.invite_member', ...} <= dict_keys(['packages.backend.src.apis.organizations.groups', 'packages.backend.src.apis.organizations.preview_change',....group_new', 'packages.backend.src.
L101 operations and not set(found).intersection(operations) → ({'GET /api/me': 'packages.backend.src.apis.profiles.me', 'GET /api/profile': 'packages.backend.src.apis.profiles.my_pr...kages.backend.src.apis.profiles.save_profile', 'GET /api/metadata': 'packages.backend.src.apis.profiles.metadata', ...} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.profiles.configure_metadata', 'packages.backend.src.apis.profiles.me', 'packages.backend.s...profiles.metadata', 'packages.backend.src.apis.profiles.my_profile', 'packages.backend.src.apis.profiles.save_profile'} <= dict_keys(['packages.backend.src.apis.profiles.me', 'packages.backend.src.apis.profiles.my_profile', 'packages.backend...les.metadata', 'packages.backend.sr
L101 operations and not set(found).intersection(operations) → ({'GET /api/documents/{key}/personal-draft': 'packages.backend.src.apis.publication.draft_read', 'PUT /api/documents/{k...istory', 'GET /api/documents/{key}/versions/{revision}': 'packages.backend.src.apis.publication.archived_version', ...} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.publication.archived_version', 'packages.backend.src.apis.publication.draft_read', 'packag...', 'packages.backend.src.apis.publication.public_history', 'packages.backend.src.apis.publication.publication_control'} <= dict_keys(['packages.backend.src.apis.publication.draft_read', 'packages.backend.src.apis.publication.draft_store', 'p...rsion', 'packages.backend.src.apis.
L101 operations and not set(found).intersection(operations) → ({'GET /api/rules': 'packages.backend.src.apis.regulations.rules', 'POST /api/rules': 'packages.backend.src.apis.regula...apis.regulations.approve_rule', 'POST /api/rules/{key}/reviews': 'packages.backend.src.apis.regulations.evaluate', ...} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.regulations.approve_rule', 'packages.backend.src.apis.regulations.evaluate', 'packages.bac...s.regulations.new_rule', 'packages.backend.src.apis.regulations.replay', 'packages.backend.src.apis.regulations.rules'} <= dict_keys(['packages.backend.src.apis.regulations.rules', 'packages.backend.src.apis.regulations.new_rule', 'packages....gulations.evaluate', 'packages.back
L101 operations and not set(found).intersection(operations) → ({'GET /api/usage': 'packages.backend.src.apis.reports.usage_summary', 'GET /api/audit-records': 'packages.backend.src.apis.reports.audit_records', 'POST /api/audit-export': 'packages.backend.src.apis.reports.audit_export'} and not set())
L102 set(operations.values()) <= symbols.keys() → {'packages.backend.src.apis.reports.audit_export', 'packages.backend.src.apis.reports.audit_records', 'packages.backend.src.apis.reports.usage_summary'} <= dict_keys(['packages.backend.src.apis.reports.usage_summary', 'packages.backend.src.apis.reports.audit_records', 'packages.backend.src.apis.reports.audit_export', 'packages.backend.src.apis.reports.register'])
L104 found == routes → {'GET /api/me...notices', ...} == {'GET /api/me...etadata', ...}
L105 len({fn.rsplit(".", 1)[0] for fn in found.values()}) == 10 → 10 == 10
L109 history_impact.scan(name, source)[2] == {"GET /api/x": key} → {'GET /api/x'....sample.read'} == {'GET /api/x'....sample.read'}
L116 history_impact.scan(name, source.split("    app.add_api_route")[0] + "    " + bad)[2] == {} → {} == {}
L116 history_impact.scan(name, source.split("    app.add_api_route")[0] + "    " + bad)[2] == {} → {} == {}
L116 history_impact.scan(name, source.split("    app.add_api_route")[0] + "    " + bad)[2] == {} → {} == {}
L116 history_impact.scan(name, source.split("    app.add_api_route")[0] + "    " + bad)[2] == {} → {} == {}
L117 list(python_policy.inspect_source(name, source)) == [] → [] == []
L118 list(python_policy.inspect_source(name, source.replace('"ok"', 'open("file")'))) == [
        (2, "同期ファイル操作")
    ] → [(2, '同期ファイル操作')] == [(2, '同期ファイル操作')]
期待した例外 RuntimeError → 連絡先を再照合できません。
```
