"""要求から固定の受入条件IDと検査先を導く。"""

import ast
import json
from typing import NamedTuple


class Requirement(NamedTuple):
    key: str
    goal: str
    actor: str
    term: str
    meaning: str
    prerequisite: str
    operations: list[str]
    conditions: list[list[str | None]]
    retirements: tuple[tuple[str, str, str], ...] = ()


REGISTRY = (
    Requirement(
        "PUB",
        "執筆者が改訂版を安全に公開できる",
        "執筆者・承認者",
        "公開",
        "承認を終えた版を読者に示す",
        "文書と公開範囲が設定済み",
        [
            "POST /api/documents",
            "PUT /api/documents/{key}/settings",
            "GET /api/documents",
            "GET /api/shelf",
            "PUT /api/shelf/{key}",
            "GET /api/documents/{key}",
            "POST /api/documents/{key}/revisions",
            "POST /api/documents/{key}/withdrawal",
            "POST /api/documents/{key}/votes",
            "GET /api/notices",
            "GET /api/documents/{key}/personal-draft",
            "PUT /api/documents/{key}/personal-draft",
            "GET /api/documents/{key}/versions",
            "POST /api/documents/{key}/publication",
            "GET /api/profile",
            "PUT /api/profile",
            "GET /api/usage",
            "POST /api/audit-export",
            "GET /api/messages",
            "PUT /api/messages/{key}/read",
            "POST /api/bulletins",
        ],
        [
            ["PUB-042", "test_publication_control"],
            ["PUB-048", "test_publication_control_explains_each_effect"],
            ["PUB-049", "test_reader_current_publication"],
            ["PUB-041", "test_document_windows"],
            ["PUB-040", "test_personal_notices"],
            ["PUB-033", "test_editor_preview_contract"],
            ["PUB-034", "test_editor_old_revision"],
            ["PUB-001", "test_publication"],
            ["PUB-002", "test_revision_conflict"],
            ["PUB-003", "test_publication_roles_and_history"],
            ["PUB-004", "test_revision_limits"],
            ["PUB-005", "test_queue_publication"],
            ["PUB-006", "test_model_publication_replay"],
            ["PUB-032", "test_legacy_vote_replay"],
            ["PUB-031", "test_decision_replay"],
            ["PUB-007", "test_revoked_publication_approver"],
            ["PUB-035", "test_committed_outbox"],
            ["PUB-036", "test_rejected_vote_state"],
            ["PUB-037", "test_publication_interruptions"],
            ["PUB-038", "test_publication_withdrawal"],
            ["PUB-039", "test_personal_shelf"],
            ["PUB-045", "test_review_comparison"],
            ["PUB-046", "test_personal_draft_attachments"],
            ["PUB-047", "test_revision_cover_roundtrip"],
        ],
    ),
    Requirement(
        "ACCESS",
        "許可された人だけが文書・添付・組織情報を読める",
        "申請者・承認担当者",
        "閲覧権",
        "現在の所属と承認状態に応じた利用資格",
        "本人と参照先の組織を識別できる",
        [
            "GET /api/me",
            "GET /api/metadata",
            "PUT /api/metadata/{key}",
            "GET /api/approval-policy",
            "PUT /api/approval-policy",
            "GET /api/access-requests",
            "POST /api/documents/{key}/access-requests",
            "POST /api/access-requests/{key}/withdrawal",
            "POST /api/access-requests/{key}/votes",
            "POST /api/access-requests/{key}/revocation",
            "POST /api/organization-changes",
            "POST /api/organization-changes/preview",
            "POST /api/invitations",
            "GET /api/groups/{key}/members",
            "GET /api/groups",
            "POST /api/groups",
            "PUT /api/groups/{key}",
            "GET /api/documents/{key}/attachments/{name}",
        ],
        [
            ["ACCESS-043", "test_profile_suspension"],
            ["ACCESS-001", "test_browser_session_exchange"],
            ["ACCESS-002", "test_validation"],
            ["ACCESS-003", "test_visibility"],
            ["ACCESS-004", "test_policy_changes"],
            ["ACCESS-005", "test_claims"],
            ["ACCESS-006", "test_group_controls"],
            ["ACCESS-007", "test_field_visibility"],
            ["ACCESS-008", "test_access_route"],
            ["ACCESS-009", "test_governance_http"],
            ["ACCESS-010", "test_reassigned_reviewer"],
            ["ACCESS-011", "test_inherited_access_policy"],
            ["ACCESS-012", "test_conditional_approval"],
            ["ACCESS-013", "test_metadata_descendants"],
            ["ACCESS-014", "test_revoke_document_access"],
            ["ACCESS-015", "test_login_required"],
            ["ACCESS-016", "test_invalid_body"],
            ["ACCESS-017", "test_api_routes"],
            ["ACCESS-018", "test_http_routes_require_jwt"],
            ["ACCESS-019", "test_portal_origins"],
            ["ACCESS-020", "test_smoke_identities"],
            ["ACCESS-021", "test_smoke_authentication_wait"],
            ["ACCESS-022", "test_smoke_cleanup"],
            ["ACCESS-023", "test_tab_session_binding"],
            ["ACCESS-024", "test_directory_membership"],
            ["ACCESS-025", "test_directory_invitation"],
            ["ACCESS-026", "test_cognito_invitation_retry"],
            ["ACCESS-027", "test_move_and_remove_group"],
            ["ACCESS-028", "test_admin_role_change"],
            ["ACCESS-029", "test_notification_organizations"],
            ["ACCESS-030", "test_authorization_decisions"],
            ["ACCESS-031", "test_authorization_http_replay"],
            ["ACCESS-032", "test_model_case_coverage"],
            ["ACCESS-033", "test_openapi_permission_inventory"],
            ["ACCESS-040", "test_attachment_revocation_window"],
            ["ACCESS-035", "test_task_share_routes"],
            ["ACCESS-041", "test_revocation_during_read"],
            ["ACCESS-042", "test_access_withdrawal"],
        ],
    ),
    Requirement(
        "KNOW",
        "利用者が公開文書を探し、引用をもとに判断を再現できる",
        "利用者",
        "根拠",
        "回答を裏付ける公開版の節",
        "対象の文書または規程が存在する",
        [
            "POST /api/search",
            "POST /api/answers",
            "GET /api/rules",
            "POST /api/rules",
            "POST /api/rules/{key}/approve",
            "POST /api/rules/{key}/reviews",
            "GET /api/reviews/{key}",
        ],
        [
            ["KNOW-037", "test_model_failure_falls_back"],
            ["KNOW-038", "test_answer_candidate_boundary"],
            ["KNOW-001", "test_encoder"],
            ["KNOW-002", "test_semantic_retrieval"],
            ["KNOW-003", "test_answer"],
            ["KNOW-004", "test_grounded_review"],
            ["KNOW-005", "test_approval_and_review_contract"],
            ["KNOW-006", "test_portal_journey"],
            ["KNOW-007", "test_decision_table"],
            ["KNOW-035", "test_search_revocation_projection"],
            ["KNOW-036", "test_answer_handoff_requires_owner"],
            ["KNOW-039", "test_dictionary_scope"],
            ["KNOW-040", "test_deadline_evidence"],
        ],
    ),
    Requirement(
        "UI",
        "利用者が自分の仕事に必要な画面と操作を見つけられる",
        "利用者",
        "画面操作",
        "入力から画面の応答までの操作",
        "画面または表示部品を読み込める",
        [],
        [
            ["UI-001", "test_required_fields_match_models"],
            ["UI-002", "test_guide_steps_have_browser_evidence"],
            ["UI-003", "test_purpose_menu_matches_permissions_and_addresses"],
            ["UI-034", "test_guide_assets_reject_missing_or_duplicate_images"],
            ["UI-035", "test_editor_table_contract"],
            ["UI-036", "test_task_board"],
            ["UI-037", "test_space_navigation_preserves_visible_scope"],
            ["UI-052", "test_markdown_intake"],
            ["UI-053", "test_rich_editor_roundtrip_contract"],
            ["UI-054", "test_reader_citation_scope_and_revision"],
            ["UI-055", "test_attachment_failure_then_retry_uses_same_revision"],
            ["UI-056", "test_header_search_uses_committed_text"],
            ["UI-057", "test_field_validation_accessible_description"],
            ["UI-058", "test_guide_followups_match_registered_steps_and_conditions"],
            ["UI-059", "test_admin_move_destination_follows_action"],
            ["UI-060", "test_organization_move_guide_matches_preview"],
            ["UI-061", "test_notice_feed_is_visible_on_entry"],
            ["UI-062", "test_notice_tabs_share_receipts_only_for_same_reader"],
            ["UI-063", "test_invitation_input_contract"],
            ["UI-064", "test_intake_missing_attachment_recovery"],
            ["UI-065", "test_intake_preview_attachment_names"],
            ["UI-066", "test_reader_deadline_feedback"],
            ["UI-067", "test_drawer_deadline_feedback"],
        ],
    ),
    Requirement(
        "OPS",
        "運用担当者が障害を追跡し、データを維持して配備・復旧できる",
        "運用担当者",
        "要求ID",
        "操作を追跡する識別子",
        "対象環境または合成した検証環境がある",
        [
            "GET /api/activity",
            "GET /api/activity/{trace}",
            "POST /api/activity/{trace}/inquiries",
            "GET /api/inquiry-threads",
            "POST /api/inquiry-threads/{key}",
            "GET /api/inquiries",
            "GET /api/documents/{key}/metrics",
            "GET /api/documents/{key}/audit",
        ],
        [
            ["OPS-051", "test_usage_and_audit_export"],
            ["OPS-053", "test_usage_after_membership_move"],
            ["OPS-050", "test_isolated_recovery"],
            ["OPS-049", "test_stack_capacity"],
            ["OPS-054", "test_capacity_substitution_dependencies"],
            ["OPS-055", "test_failure_batch_resume"],
            ["OPS-056", "test_log_inventory_routes"],
            ["OPS-057", "test_deployed_output_requires_stack_result"],
            ["OPS-048", "test_monthly_results"],
            ["OPS-047", "test_inference_budget"],
            ["OPS-046", "test_incident_tracking"],
            ["OPS-052", "test_lifecycle_http_receipt"],
            ["OPS-020", "test_failure_categories"],
            ["OPS-001", "test_individual_rollback"],
            ["OPS-016", "test_lifecycle_cleanup"],
            ["OPS-017", "test_lifecycle_verdict"],
            ["OPS-018", "test_publication_log_chain"],
            ["OPS-019", "test_log_dictionary_and_writers"],
            ["OPS-044", "test_crypto_inventory"],
            ["OPS-040", "test_bucket_protection"],
            ["OPS-041", "test_production_receipt"],
            ["OPS-042", "test_wiki_scale_distribution_and_budget"],
            ["OPS-002", "test_api_trace"],
            ["OPS-003", "test_error_notification"],
            ["OPS-004", "test_store_concurrency"],
            ["OPS-005", "test_aws_adapters"],
            ["OPS-006", "test_migration"],
            ["OPS-007", "test_worker_retries"],
            ["OPS-008", "test_document_audit_scale"],
            ["OPS-009", "test_document_listing_query_budget"],
            ["OPS-010", "test_releases_and_errors"],
            ["OPS-011", "test_durable_storage"],
            ["OPS-012", "test_lambda_sources"],
            ["OPS-013", "test_encoder_assets"],
            ["OPS-014", "test_store_records"],
            ["OPS-015", "test_dsql_layer"],
            ["OPS-039", "test_alias_source_history"],
            ["OPS-030", "test_activity_inquiry_access"],
            ["OPS-045", "test_inquiry_thread"],
        ],
    ),
    Requirement(
        "QA",
        "レビュー担当者が要求と設計の根拠を同じコミットの実測結果から確認できる",
        "レビュー担当者",
        "受入条件",
        "テストで観測する業務上の結果",
        "対象のコミットと検査方法を特定できる",
        [],
        [
            ["QA-052", "test_reader_panel_distribution_provenance"],
            ["QA-053", "test_published_image_privacy"],
            ["QA-049", "test_packaged_references"],
            ["QA-048", "test_openapi_error_shapes"],
            ["QA-047", "test_openapi_boundaries"],
            ["QA-072", "test_openapi_conditional_inputs"],
            ["QA-046", "test_browser_contract"],
            ["QA-045", "test_requirement_history"],
            ["QA-044", "test_replay_order"],
            ["QA-043", "test_rule_inventory"],
            ["QA-042", "test_requirement_catalog"],
            ["QA-001", "test_all_packages_have_dependency_rules"],
            ["QA-002", "test_package_dependencies"],
            ["QA-003", "test_dependency_rule_examples"],
            ["QA-004", "test_item_evidence"],
            ["QA-005", "test_sanitized_observations"],
            ["QA-006", "test_generated_design"],
            ["QA-007", "test_formal_docs"],
            ["QA-008", "test_required_verification_jobs"],
            ["QA-009", "test_generated_contracts"],
            ["QA-010", "test_evidence_fan_in"],
            ["QA-073", "test_deploy_browser_preflight"],
            ["QA-074", "test_provenance_coverage_gate"],
            ["QA-075", "test_provenance_coverage_archive_rechecks_receipt"],
            ["QA-076", "test_independent_unit_coverage_cannot_be_offset"],
            ["QA-011", "test_contract_evidence"],
            ["QA-068", "test_boundary_receipt_requires_same_response"],
            ["QA-069", "test_demo_distribution_requires_viewport_and_image"],
            ["QA-070", "test_conflict_receipts_require_each_operation"],
            ["QA-012", "test_package_coverage_gate"],
            ["QA-029", "test_concurrent_update_contract"],
            ["QA-030", "test_response_schema_contract"],
            ["QA-013", "test_objective_mapping"],
            ["QA-014", "test_gate_results"],
            ["QA-015", "test_evidence_identity"],
            ["QA-016", "test_reproducible_outputs"],
            ["QA-017", "test_requirement_changes"],
            ["QA-018", "test_source_placement"],
            ["QA-019", "test_release_selection"],
            ["QA-020", "test_gate_layout"],
            ["QA-021", "test_archive_lineage"],
            ["QA-026", "test_archive_recovery"],
            ["QA-027", "test_evidence_write_permissions"],
            ["QA-025", "test_acceptance_verdict"],
            ["QA-022", "test_condition_results"],
            ["QA-058", "test_assertion_execution"],
            ["QA-059", "test_browser_coverage_union_across_reload"],
            ["QA-060", "test_browser_coverage_union_rejects_inconsistent_records"],
            ["QA-061", "test_browser_coverage_union_refuses_empty_measurements"],
            ["QA-062", "test_browser_coverage_report_cli_keeps_existing_result"],
            ["QA-063", "test_browser_coverage_report_checks_committed_inventory"],
            ["QA-064", "test_browser_coverage_rule_review_counts_distinct_stages"],
            ["QA-065", "test_browser_coverage_archive_binds_workflows_to_distribution"],
            ["QA-067", "test_browser_coverage_usage_has_independent_fixtures"],
            ["QA-066", "test_browser_coverage_wheels_are_pinned"],
            ["QA-023", "test_policy_provenance"],
            ["QA-024", "test_public_module_descriptions"],
            ["QA-031", "test_dependency_artifacts"],
            ["QA-032", "test_quint_shard_plan"],
            ["QA-054", "test_browser_run_inventory"],
            ["QA-055", "test_browser_python_trace_rejects_stale_or_incomplete_measurements"],
            ["QA-071", "test_browser_python_sources_keep_distinct_relative_paths"],
            ["QA-056", "test_browser_python_trace_keeps_source_and_runtime_separate"],
            ["QA-057", "test_lambda_build_coverage_keeps_runtime_and_unit_separate"],
            ["QA-028", "test_sdk_type_detection"],
            ["QA-033", "test_mutation_judgement"],
            ["QA-034", "test_source_safety"],
            ["QA-035", "test_repository_hooks"],
            ["QA-036", "test_retry_selection"],
            ["QA-037", "test_offline_inventory"],
            ["QA-038", "test_regression_control"],
            ["QA-039", "test_audit_outcomes"],
            ["QA-040", "test_coverage_inventory"],
            ["QA-050", "test_infra_in_process"],
            ["QA-051", "test_encoder_unit_guard"],
            ["QA-041", "test_masked_http_trace"],
        ],
    ),
)


def catalog(items=REGISTRY):
    result = {}
    for item in items:
        if item.key in result or not all(text.strip() for text in item[:6]):
            raise ValueError("重複または空の業務目的です。")
        conditions = dict(item.conditions)
        retired = {key: dict(reason=why, alternative=alt) for key, why, alt in item.retirements}
        if len(conditions) != len(item.conditions) or any(
            not cid or not test and cid not in retired for cid, test in item.conditions
        ):
            raise ValueError("条件IDの重複または観測点の不足です。")
        if any(
            conditions.get(k, "") is not None or not v["reason"].strip() or not v["alternative"].strip()
            for k, v in retired.items()
        ):
            raise ValueError("廃止理由と代替条件が必要です。")
        record = dict(
            goal=item.goal,
            actor=item.actor,
            term=item.term,
            meaning=item.meaning,
            prerequisite=item.prerequisite,
            operations=item.operations,
            conditions=conditions,
        )
        if retired:
            record["retired"] = retired
        result[item.key] = record
    return result


def read_catalog(source):
    if source.lstrip().startswith("{"):
        return json.loads(source)
    [entries] = [
        x.value
        for x in ast.parse(source).body
        if isinstance(x, ast.Assign) and isinstance(x.targets[0], ast.Name) and x.targets[0].id == "REGISTRY"
    ]
    return catalog(Requirement(*(ast.literal_eval(arg) for arg in row.args)) for row in entries.elts)


def distinct(statements):
    seen = set()
    for text in statements:
        simple = "".join(text.split()).rstrip("。")
        if not simple or simple in seen or "。また、" in simple or "。さらに、" in simple:
            raise ValueError("空・重複・複合の受入条件です。")
        seen.add(simple)
