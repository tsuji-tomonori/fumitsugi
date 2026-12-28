"""手動操作の案内と、画面・通信・保存結果を一緒に観測する区間の対応。"""

from collections import defaultdict
from pathlib import Path

from packages.frontend.src.web_app.routing.navigation import PATHS

# 呼出し元とHTTP、実操作区間、案内、ブラウザー試験、操作名。
BINDINGS = {
    "app.contact_operations POST /api/activity/{trace}/inquiries": (
        "inquiry-create332",
        "inquiry",
        "inquiry_trace99.cjs",
        "この要求IDで運営に問い合わせる",
    ),
    "app.open_messages GET /api/messages": (
        "notice-refresh334",
        "100-notice-retry",
        "dashboard_trace99.cjs",
        "未読と要対応を確認",
    ),
    "app.preview_message POST /api/bulletins": (
        "bulletin-preview",
        "100-bulletin-limit",
        "admin_trace99.cjs",
        "対象と内容を確認",
    ),
    "app.publish_message POST /api/bulletins": (
        "bulletin-send",
        "100-bulletin-limit",
        "admin_trace99.cjs",
        "この対象へ送信",
    ),
    "app.shelf_change PUT /api/shelf/{key}": (
        "reader-favorite-add",
        "94-favorites",
        "reader_journey99.cjs",
        "お気に入りに追加",
    ),
    "app.show_event GET /api/activity/{trace}": (
        "history-detail332",
        "inquiry",
        "inquiry_trace99.cjs",
        "操作の詳細",
    ),
    "app.stats GET /api/documents/{key}/audit": (
        "audit-view334",
        "100-audit-snapshot",
        "dashboard_trace99.cjs",
        "閲覧明細",
    ),
    "app.stats GET /api/documents/{key}/metrics": (
        "metrics-view334",
        "100-metrics-page-bounded",
        "dashboard_trace99.cjs",
        "集計",
    ),
    "app.summarize GET /api/usage": (
        "usage-view334",
        "100-usage-after-move",
        "dashboard_trace99.cjs",
        "文書横断で集計",
    ),
    "pages.governance_ui.apply_access POST /api/documents/{key}/access-requests": (
        "access-apply",
        "100-catalog-page-bounded",
        "access_trace99.cjs",
        "閲覧を申請",
    ),
    "pages.governance_ui.revoke POST /api/access-requests/{key}/revocation": (
        "access-revoke",
        "100-access-revoked",
        "access_trace99.cjs",
        "取消を確定",
    ),
    "pages.governance_ui.save_field PUT /api/metadata/{key}": (
        "field-create",
        "metadata",
        "settings_trace99.cjs",
        "項目を保存",
    ),
    "pages.governance_ui.save_policy PUT /api/approval-policy": (
        "policy-save",
        "100-policy-order-limit",
        "settings_trace99.cjs",
        "全体の経路を保存",
    ),
    "pages.governance_ui.vote_access POST /api/access-requests/{key}/votes": (
        "access-approve",
        "access-vote",
        "access_trace99.cjs",
        "閲覧を承認",
    ),
    "pages.governance_ui.withdraw_access POST /api/access-requests/{key}/withdrawal": (
        "access-withdraw",
        "94-access-withdrawn",
        "access_trace99.cjs",
        "閲覧申請を取り下げる",
    ),
    "pages.review_ui.approve POST /api/rules/{key}/approve": (
        "review-approve318",
        "94-rule-approved",
        "review_trace99.cjs",
        "規程を承認",
    ),
    "pages.review_ui.evaluate POST /api/rules/{key}/reviews": (
        "review-evaluate318",
        "100-three-valued",
        "review_trace99.cjs",
        "判定を確定",
    ),
    "pages.review_ui.load_candidates POST /api/search": (
        "review-source318",
        "100-replayed-grounding",
        "review_trace99.cjs",
        "観点を確認",
    ),
    "pages.review_ui.propose POST /api/rules": (
        "review-propose318",
        "115-rule-title-invalid",
        "review_trace99.cjs",
        "承認を依頼",
    ),
    "pages.review_ui.replay GET /api/reviews/{key}": (
        "review-replay318",
        "100-replayed-grounding",
        "review_trace99.cjs",
        "再現する",
    ),
    "pages.workspace.change_publication POST /api/documents/{key}/publication": (
        "publication-stop",
        "110-publication-paused",
        "admin_trace99.cjs",
        "掲載停止",
    ),
    "pages.workspace.commit_admin_change POST /api/organization-changes": (
        "org-confirm",
        "org-transfer",
        "settings_trace99.cjs",
        "変更を確定",
    ),
    "pages.workspace.created_document POST /api/documents": (
        "create",
        "title",
        "operation_trace99.cjs",
        "執筆を始める",
    ),
    "pages.workspace.invite_person POST /api/invitations": (
        "invitation",
        "94-invite-accepted",
        "admin_trace99.cjs",
        "招待を送る",
    ),
    "pages.workspace.load_profile GET /api/profile": (
        "profile-open-first",
        "94-profile-saved",
        "profile_conflict111.cjs",
        "自分のプロフィールを確認",
    ),
    "pages.workspace.personal_request PUT /api/documents/{key}/personal-draft": (
        "draft",
        "94-personal-files",
        "operation_trace99.cjs",
        "下書きを保存",
    ),
    "pages.workspace.preview_admin_change POST /api/organization-changes/preview": (
        "org-preview",
        "org-transfer",
        "settings_trace99.cjs",
        "影響範囲を確認",
    ),
    "pages.workspace.save POST /api/documents/{key}/revisions": (
        "submit",
        "100-publish-confirm",
        "operation_trace99.cjs",
        "申請する",
    ),
    "pages.workspace.save_group POST /api/groups": ("group-create334", "group", "dashboard_trace99.cjs", "保存"),
    "pages.workspace.save_group PUT /api/groups/{key}": ("group-settings", "group", "admin_trace99.cjs", "保存"),
    "pages.workspace.save_profile PUT /api/profile": (
        "profile-update",
        "94-profile-saved",
        "profile_conflict111.cjs",
        "プロフィールを保存",
    ),
    "pages.workspace.settings PUT /api/documents/{key}/settings": (
        "document-settings",
        "100-conditional-approval",
        "admin_trace99.cjs",
        "条件を更新",
    ),
    "pages.workspace.show_archived_version GET /api/documents/{key}/versions/{revision}": (
        "archive-view",
        "100-legacy-revision",
        "admin_trace99.cjs",
        "この公開版の内容を確認",
    ),
    "pages.workspace.show_roster GET /api/groups/{key}/members": (
        "roster-first",
        "100-roster-identity",
        "settings_trace99.cjs",
        "所属一覧",
    ),
    "pages.workspace.show_versions GET /api/documents/{key}/versions": (
        "versions-view",
        "100-legacy-revision",
        "admin_trace99.cjs",
        "公開履歴を確認",
    ),
    "pages.workspace.try_approval_route POST /api/documents/{key}/approval-preview": (
        "approval-preview",
        "105-route-trial-1280",
        "admin_trace99.cjs",
        "保存せず承認経路を試行",
    ),
    "pages.workspace.vote POST /api/documents/{key}/votes": (
        "writer-publication-approve",
        "approval",
        "writer_journey99.cjs",
        "この版を承認",
    ),
    "pages.workspace.withdraw_submission POST /api/documents/{key}/withdrawal": (
        "writer-publication-withdraw",
        "94-first-withdrawn",
        "writer_journey99.cjs",
        "公開申請を取り下げる",
    ),
}
PRECHECK = "pages.workspace.settings POST /api/documents/{key}/approval-preview"
ISOLATED = "native_export_ui.fresh GET /api/documents/{key}"


def procedures(entries, trials):
    grouped = defaultdict(list)
    if len(BINDINGS) != len(entries) or {binding[0] for binding in BINDINGS.values()} != entries.keys():
        raise ValueError("手動の通信区間に対応する案内が欠落・重複しています。")
    for case, guide, _, label in BINDINGS.values():
        row = entries[case]
        if (
            set(row) != {"guide", "control", "step", "result"}
            or row["guide"] != guide
            or guide not in trials
            or row["control"] != label
            or f"「{label}」" not in row["step"]
            or not row["result"].strip()
        ):
            raise ValueError(f"手動操作の案内・操作名・結果が一致しません。{case}")
        grouped[guide].append([label, row["step"], row["result"]])
    return dict(grouped)


def sources(operations, mapping, trials, files, native, tokenize):
    procedures(mapping["operations"], trials)
    tokens = {}
    for key, (case, guide, filename, label) in BINDINGS.items():
        path = Path("tests/e2e/flows") / filename
        if path not in tokens:
            tokens[path] = {value for kind, value in tokenize(files.get(path, "")) if kind == "string"}
        _, page, _, cid = trials[guide]
        if (
            not {case, label} <= tokens[path]
            or not any(page == call[0] or page in call[0].split("・") for call in operations.get(key, ()))
            or guide not in mapping["user"][cid]["guide"]
            or guide not in mapping["user"][cid]["screens"]
        ):
            raise ValueError(f"通信起点・案内・実操作区間の不一致です。{key}")
    graph = Path("tests/e2e/flows/approval_graph105.cjs")
    if (
        PRECHECK not in operations
        or "105-graph-edit-1280" not in mapping["user"]["PUB-051"]["guide"]
        or ("string", "[approval-preflight-settings]") not in tokenize(files.get(graph, ""))
    ):
        raise ValueError("承認条件の保存前確認と試行が区別されていません。")
    if (
        ISOLATED not in operations
        or "native-export-stale" not in native["UI-259"]["images"]
        or "native-export-revoked" not in native["UI-259"]["images"]
        or not mapping["user"]["UI-259"]["scope"]
    ):
        raise ValueError("出力前の再認可は隔離した表計算の追試が必要です。")


def measured_rows(events, checks, trials):
    """全契約の検証後、同じAPIの別操作や自動読込を成功区間に含めず逆引きする。"""
    rows = [
        "",
        "## 手動操作の案内と通信区間",
        "",
        "案内の役割は表示対象です。試験では各区間の操作権限を持つ合成利用者で確認しました。",
        "操作前後の状態・確定行と拒否の詳細は同じ区間の検証結果を参照してください。",
        "",
        "| 画面・案内の役割 | 操作名 | 関連手順 | 起点 | 区間 | 実通信 |",
        "|---|---|---|---|---|---|",
    ]
    for key, (case, guide, _, label) in BINDINGS.items():
        role, page, _, cid = trials[guide]
        function, verb, route = key.split()
        matches = [
            event
            for event in events
            if len(event) == 7 and event[5] == case and tuple(event[:3]) == (PATHS[page], verb, route)
        ]
        proof = [row for row in checks if row["action"] == case]
        if (
            len(matches) != 1
            or not 200 <= matches[0][3] < 300
            or len(proof) != 1
            or proof[0].get("storage_checked") is not True
            or [verb, route, matches[0][3], matches[0][6]] not in proof[0]["requests"]
        ):
            raise ValueError(f"手動操作と成功した通信区間の対応が不正です。{key} {case}")
        rows.append(
            f"|{page}・{role}|{label}|[{cid}](screenshots/{guide}.png)|"
            f"`{function}`|`{case}`|`{verb} {route}` {matches[0][3]}|"
        )
    return rows
