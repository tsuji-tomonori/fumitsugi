"""利用者の要求を受入テストの検査項目と結び付ける。"""

from collections import defaultdict
from pathlib import Path

from packages.tools.design_docs import save
from packages.tools.testing.evidence import item_name

OBJECTIVES = {
    "PUB": (
        "執筆者が改訂版を安全に公開できる",
        "test_publication test_revision_conflict test_publication_roles_and_history test_revision_limits test_queue_publication",
    ),
    "ACCESS": (
        "許可された人だけが文書・添付・組織情報を読める",
        "test_browser_session_exchange test_validation test_visibility test_policy_changes test_claims test_group_controls test_field_visibility test_access_route test_governance_http test_reassigned_reviewer test_inherited_access_policy test_conditional_approval test_metadata_descendants test_revoke_document_access test_login_required test_invalid_body test_api_routes test_http_routes_require_jwt test_portal_origins",
    ),
    "KNOW": (
        "利用者が公開文書を探し、引用をもとに判断を再現できる",
        "test_encoder test_semantic_retrieval test_answer test_grounded_review test_approval_and_review_contract test_portal_journey",
    ),
    "UI": (
        "利用者が自分の仕事に必要な画面と操作を見つけられる",
        "test_required_fields_match_models test_guide_steps_have_browser_evidence",
    ),
    "OPS": (
        "運用担当者が障害を追跡し、データを維持して配備・復旧できる",
        "test_individual_rollback test_api_trace test_error_notification test_store_concurrency test_aws_adapters test_migration test_worker_retries test_document_audit_scale test_document_listing_query_budget test_releases_and_errors test_durable_storage test_lambda_sources test_encoder_assets",
    ),
    "QA": (
        "レビュー担当者が要求と設計の根拠を同じコミットの実測結果から確認できる",
        "test_all_packages_have_dependency_rules test_package_dependencies test_dependency_rule_examples test_item_evidence test_sanitized_observations test_generated_design test_formal_docs test_required_verification_jobs test_generated_contracts test_evidence_fan_in test_contract_evidence test_package_coverage_gate test_objective_mapping",
    ),
}


def trace(out, requirements, nodes=(), *, verify=False):
    by_test = {name: key for key, (_, tests) in OBJECTIVES.items() for name in tests.split()}
    counts = sum(len(tests.split()) for _, tests in OBJECTIVES.values())
    if len(by_test) != counts:
        raise ValueError("受入テストの要求が重複しています。")
    grouped = defaultdict(list)
    seen = set()
    for path, condition in requirements.items():
        name = path.split("::")[-1]
        key = by_test.get(name)
        if key:
            grouped[key].append((path, condition))
            seen.add(name)
        elif verify:
            raise ValueError(f"要求の対応先がありません。{path}")
    if verify and seen != set(by_test):
        raise ValueError(f"受入テストが存在しません。{sorted(set(by_test) - seen)}")
    cases = defaultdict(list)
    for node in nodes:
        cases[node.partition("[")[0]].append(node)
    lines = ["# 要求と受入条件"]
    for key, (goal, _) in OBJECTIVES.items():
        lines.extend(["", f"## {key}　{goal}"])
        for path, condition in grouped[key]:
            lines.extend(["", f"- {condition}", f"  - 検査：`{path}`"])
            for node in cases[path]:
                lines.append(f"  - [実行結果 `{node.split('::')[-1]}`](items/{item_name(node)})")
    save(Path(out) / "objectives.md", lines)
