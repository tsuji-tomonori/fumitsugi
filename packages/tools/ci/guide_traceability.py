"""全受入条件と役割・画面・案内・ブラウザー証跡を相互に照合する。"""

import json
import re
from collections import defaultdict
from pathlib import Path

from packages.frontend.src.web_app.routing.navigation import PATHS, address, menu
from packages.frontend.src.web_app.runtime.guide import GUIDES, PUBLIC_GUIDES
from packages.tools.ci.browser_runs import COMMANDS, RUN_RECEIPT, check_receipt
from packages.tools.ci.registry import catalog
from packages.tools.design_docs import save

MAP = Path("tests/e2e/condition_guide_map.json")
ROLES = {
    "guest": "未ログイン",
    "reader": "閲覧する人",
    "writer": "執筆する人",
    "approver": "承認する人",
    "admin": "管理者",
    "auditor": "監査担当",
}
CID = re.compile(r"\b(?:PUB|ACCESS|KNOW|UI|OPS|QA)-\d{3}\b")


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"案内の登録が重複しています。{key}")
        result[key] = value
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)


def role_screens():
    """ナビゲーションの認可判定から代表的な役割別の全入口を導く。"""
    result = {"guest": {"login": "ログイン"}}
    for role in ROLES.keys() - {"guest"}:
        flags = {"admin": role == "admin", "auditor": role == "auditor"}
        projects = ["project"] if role in ("writer", "approver") else []
        documents = [{"can_view_metrics": True}] if role in ("writer", "approver") else []
        result[role] = {
            PATHS[page]: page for pages in menu(flags, projects, [], documents).values() for page in pages
        }
    return result


LOCAL_REQUIRE = re.compile(r"""require\(["'](\./[^"'\n]+\.cjs)["']\)""")


def imports(file, source):
    return [file.parent / name for name in LOCAL_REQUIRE.findall(source)]


def browser_sources(checkout=Path(".")):
    """実際のブラウザー工程が読み込む静的なローカル試験モジュール。"""
    result = {}
    for stage, (entry, *_) in COMMANDS.items():
        files = {}
        pending = [Path(entry)]
        while pending:
            file = pending.pop()
            if file in files:
                continue
            source = (checkout / file).read_bytes().decode("utf-8")
            files[file] = source
            pending.extend(imports(file, source))
        result[stage] = files
    return result


def capture_sources(stage_sources, shot):
    """撮影のちょうど一つの起点と、その実際のローカル依存を取得する。"""
    pattern = r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(shot) + r'"\s*,'
    captures = [file for file, text in stage_sources.items() for _ in re.finditer(pattern, text)]
    if len(captures) != 1:
        raise ValueError(f"操作ガイドの撮影箇所に欠落または重複があります。{shot}")
    result = {}
    pending = captures
    while pending:
        file = pending.pop()
        if file in result:
            continue
        if file not in stage_sources:
            raise ValueError(f"操作ガイドの撮影元の依存が不明です。{shot}: {file}")
        text = result[file] = stage_sources[file]
        pending.extend(imports(file, text))
    return result


def validate_capture_labels(stage_sources, shot, instruction):
    # 同じ工程の無関係な画面にだけ存在する操作名は、撮影元の確認とみなさない。
    related = capture_sources(stage_sources, shot)
    for label in re.findall(r"「([^」]+)」", instruction):
        if not any(f'"{label}"' in source or f"/^{label}$/" in source for source in related.values()):
            raise ValueError(f"操作案内の操作名を撮影元のブラウザー試験で確認できません。{shot}: {label}")


def associations(active, manifest, screens, followups, links):
    linked = defaultdict(set)
    for shot, title in screens.items():
        for condition in CID.findall(title.split("：")[0]):
            linked[condition].add(shot)
    for shot, (_, _, _, condition) in followups.items():
        linked[condition].add(shot)
    by_test = {node: cid for cid, (node, _) in active.items()}
    for node, shots in links.items():
        if node not in by_test:
            raise ValueError(f"画像に対応する受入条件がありません。{node}")
        linked[by_test[node]].update(shots)
    for shot, conditions in manifest["legacy_screens"].items():
        if not conditions or len(set(conditions)) != len(conditions):
            raise ValueError(f"従来の画像に条件の欠落または重複があります。{shot}")
        for condition in conditions:
            linked[condition].add(shot)
    if set(linked) - set(manifest["user"]) or set().union(*linked.values()) != set(screens):
        raise ValueError("実画面の登録に不明な受入条件、未対応画像、または存在しない画像があります。")
    return linked


# 新しい利用者操作は、関連する案内を同時に消しても検査分母から漏らさない。
RECENT_PRODUCT_STEPS = (
    (
        "100-share-publication-task",
        "ACCESS-035",
        "approver",
        "workspace",
        "share_task100.cjs",
        "[share-publication-pinned-revision]",
        ("公開承認の件名とリンクをコピー", "指定された申請版", "承認資格"),
    ),
    (
        "100-share-access-task",
        "ACCESS-035",
        "approver",
        "requests",
        "share_task100.cjs",
        "[share-access-task-pinned-id]",
        ("閲覧承認の件名とリンクをコピー", "指定された閲覧申請", "申請者", "許可されていない人"),
    ),
    (
        "100-workspace-page-bounded",
        "QA-141",
        "writer",
        "workspace",
        "catalog_views141.cjs",
        "[workspace-paged-count]",
        ("10件", "次へ"),
    ),
    (
        "100-workspace-page-return",
        "QA-141",
        "writer",
        "workspace",
        "catalog_views141.cjs",
        "[workspace-paged-return]",
        ("作業版一覧へ戻る", "同じページ"),
    ),
    (
        "100-workspace-pending-first",
        "QA-141",
        "approver",
        "workspace",
        "catalog_views141.cjs",
        "[workspace-paged-pending-first]",
        ("自分が判断できる公開承認", "合計"),
    ),
    (
        "100-metrics-page-bounded",
        "QA-141",
        "auditor",
        "activity",
        "catalog_views141.cjs",
        "[metrics-paged-count]",
        ("現在の権限", "次へ"),
    ),
    (
        "100-create-uncertain",
        "QA-134",
        "writer",
        "workspace",
        "document_guard115.cjs",
        "[create-uncertain-retry-cancel-no-post]",
        ("結果を確認できない", "作業版一覧", "中止"),
    ),
    (
        "100-create-known-retry",
        "QA-134",
        "writer",
        "workspace",
        "document_guard115.cjs",
        "[create-known-commit-retry-no-post]",
        ("作成済み", "同じ文書", "新しい文書は作成しません"),
    ),
    (
        "100-create-recovery-denied",
        "QA-134",
        "writer",
        "workspace",
        "document_guard115.cjs",
        "[create-access-lost-no-repeat]",
        ("開けない", "別の文書として再作成しません"),
    ),
    (
        "100-rich-ime-cancel",
        "QA-133",
        "writer",
        "workspace",
        "editor_structure145.cjs",
        "[rich-ime-cancel-preserves]",
        ("変換前の文字", "選択範囲", "元に戻す", "やり直す"),
    ),
    (
        "100-rich-structure-tools",
        "QA-133",
        "writer",
        "workspace",
        "editor_structure145.cjs",
        "[rich-structure-controls]",
        ("小見出し", "箇条書き", "番号付きリスト", "標準"),
    ),
    (
        "100-rich-table-row",
        "QA-133",
        "writer",
        "workspace",
        "editor_structure145.cjs",
        "[rich-table-row]",
        ("表を挿入", "表の行を追加", "元の値"),
    ),
    (
        "100-rich-raw-preserved",
        "QA-133",
        "writer",
        "workspace",
        "editor_structure145.cjs",
        "[rich-fence-save]",
        ("原文のまま", "Markdown原文", "下書きを保存", "自分の作業を読み込む"),
    ),
    (
        "157-quote-list-pc",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-list-pc]",
        ("箇条書き", "同じ版・節"),
    ),
    (
        "157-quote-list-mobile",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-list-mobile]",
        ("箇条書き", "同じ版・節"),
    ),
    (
        "157-quote-table-pc",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-table-pc]",
        ("引用した版と節を開く", "対応する行とセル"),
    ),
    (
        "157-quote-table-mobile",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-table-mobile]",
        ("引用した版と節を開く", "対応する行とセル"),
    ),
    (
        "157-quote-ambiguous-pc",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-ambiguous-pc]",
        ("一意", "推測して強調することはありません"),
    ),
    (
        "157-quote-ambiguous-mobile",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-ambiguous-mobile]",
        ("一意", "推測して強調することはありません"),
    ),
    (
        "157-quote-code-pc",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-code-pc]",
        ("コードブロック", "記号"),
    ),
    (
        "157-quote-code-mobile",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-code-mobile]",
        ("コードブロック", "記号"),
    ),
    (
        "157-quote-blockquote-pc",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-blockquote-pc]",
        ("公開された節", "元の表示"),
    ),
    (
        "157-quote-blockquote-mobile",
        "UI-054",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-blockquote-mobile]",
        ("公開された節", "元の表示"),
    ),
    (
        "157-quote-attachment-pc",
        "UI-055",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-attachment-pc]",
        ("同じ公開版", "別版の添付は取得しません"),
    ),
    (
        "157-quote-attachment-mobile",
        "UI-055",
        "reader",
        "documents",
        "reader_structured_quote157.cjs",
        "[guide-157-quote-attachment-mobile]",
        ("同じ公開版", "別版の添付は取得しません"),
    ),
    (
        "160-external-citation-pc",
        "UI-054",
        "reader",
        "documents",
        "reader_external_link160.cjs",
        "[guide-160-external-citation-pc]",
        ("HTTP・HTTPS", "明示的に", "別タブ", "画像の自動読込"),
    ),
    (
        "160-external-citation-mobile",
        "UI-054",
        "reader",
        "documents",
        "reader_external_link160.cjs",
        "[guide-160-external-citation-mobile]",
        ("HTTP・HTTPS", "明示的に", "別タブ", "画像の自動読込"),
    ),
    (
        "166-writer-link-reloaded-pc",
        "UI-053",
        "writer",
        "workspace",
        "editor_external_link166.cjs",
        "[guide-166-writer-link-reloaded-pc]",
        ("リンク", "既存リンクの中で", "別のリンクや本文をまたぐ", "下書きを保存", "自分の作業を読み込む"),
    ),
    (
        "166-writer-link-reloaded-mobile",
        "UI-053",
        "writer",
        "workspace",
        "editor_external_link166.cjs",
        "[guide-166-writer-link-reloaded-mobile]",
        ("リンク", "既存リンクの中で", "別のリンクや本文をまたぐ", "下書きを保存", "自分の作業を読み込む"),
    ),
)


def validate_recent_guides(manifest, guides, followups, sources):
    for shot, cid, role, slug, file, marker, cues in RECENT_PRODUCT_STEPS:
        guide = guides.get(shot)
        row = manifest["user"].get(cid, {})
        path = Path("tests/e2e/flows") / file
        source = sources["portal"].get(path, "")
        expected_ref = ["portal", path.as_posix(), marker]
        if (
            not guide
            or guide[0] != ROLES[role]
            or PATHS.get(guide[1]) != slug
            or followups.get(shot) != [ROLES[role], guide[1], address(guide[1]), cid]
            or shot not in row.get("screens", ())
            or shot not in row.get("guide", ())
            or manifest["manual_steps"].get(shot) != guide[2]
            or not all(cue in guide[2] for cue in cues)
            or not any(location[:2] == [role, slug] for location in row.get("locations", ()))
            or expected_ref not in row.get("followups", ())
            or marker not in source
            or not re.search(r'guideCapture\([^,]+,\s*"' + re.escape(shot) + r'"\s*,', source)
        ):
            raise ValueError(f"利用者操作の案内・画面・条件別追試が不足または不一致です。{shot}")


# 組織移管・再申請・問い合わせ・再現・監査などは、案内と観測点を同時に消しても対象から外さない。
WORKFLOW_CHECKPOINTS = {
    "ACCESS-008": (
        ("portal", "tests/e2e/portal.cjs", 'await capture("access-intermediate")'),
        ("portal", "tests/e2e/portal.cjs", "assert.equal(await page.getByText(/承認待ち（/).count(),0)"),
        (
            "portal",
            "tests/e2e/portal.cjs",
            'await page.getByText("復旧には手順書を使います。",{exact:true}).waitFor()',
        ),
    ),
    "ACCESS-014": (
        ("portal", "tests/e2e/portal.cjs", 'await capture("100-access-revoked"'),
        ("portal", "tests/e2e/portal.cjs", 'await taskPage.getByText("この承認タスクを開けません。"'),
        ("portal", "tests/e2e/flows/board_expired_access108.cjs", "[board-expired-link]"),
    ),
    "ACCESS-027": (
        ("portal", "tests/e2e/portal.cjs", "[org-transfer-no-mutation]"),
        (
            "portal",
            "tests/e2e/flows/operation_evidence94.cjs",
            "assert.deepEqual([audit.command,audit.actor,audit.id,audit.impact.receipt]",
        ),
        (
            "portal",
            "tests/e2e/flows/operation_evidence94.cjs",
            "assert.equal(await parent.inputValue(),department.id)",
        ),
    ),
    "ACCESS-042": (
        ("portal", "tests/e2e/portal.cjs", 'await capture("94-access-withdrawn"'),
        ("portal", "tests/e2e/portal.cjs", 'await button("再申請").click()'),
        ("portal", "tests/e2e/portal.cjs", 'await page.getByText("承認待ち（1/2段階・管理者）"'),
    ),
    "KNOW-004": (
        ("portal", "tests/e2e/flows/rule_review.cjs", "[fact-corrected-write-once]"),
        ("portal", "tests/e2e/flows/rule_review.cjs", "[replay-corrected-once]"),
        ("portal", "tests/e2e/flows/rule_review.cjs", "assert.equal(await proof.innerText(),initialProof)"),
    ),
    "KNOW-005": (
        ("portal", "tests/e2e/flows/rule_review.cjs", "[fact-corrected-write-once]"),
        (
            "portal",
            "tests/e2e/flows/rule_review.cjs",
            "assert.ok(writesForFact[1].facts[0].document && writesForFact[1].facts[0].revision)",
        ),
        ("portal", "tests/e2e/flows/rule_review.cjs", "[replay-backend-rejected]"),
        ("portal", "tests/e2e/flows/rule_review.cjs", "assert.equal(await proof.innerText(),initialProof)"),
    ),
    "KNOW-007": (
        ("portal", "tests/e2e/flows/rule_review.cjs", "assert.equal(persisted.verdict,expected)"),
        (
            "portal",
            "tests/e2e/flows/rule_review.cjs",
            "assert.equal(response.request().postDataJSON().facts[0].holds,false)",
        ),
        (
            "portal",
            "tests/e2e/flows/rule_review.cjs",
            "assert.deepEqual(response.request().postDataJSON().facts,[])",
        ),
    ),
    "KNOW-036": (
        (
            "portal",
            "tests/e2e/flows/operation_reader94.cjs",
            'assert.deepEqual([missing.status,missing.citations],["根拠不足",[]])',
        ),
        ("portal", "tests/e2e/flows/operation_reader94.cjs", "assert.equal(handoffs,0)"),
        (
            "portal",
            "tests/e2e/flows/operation_reader94.cjs",
            'assert.ok(inquiry.reporter==="reader"&&inquiry.trace===missing.request_id&&inquiry.status==="受付")',
        ),
        ("portal", "tests/e2e/flows/operation_reader94.cjs", "assert.equal(handoffs,1)"),
    ),
    "OPS-030": (
        ("portal", "tests/e2e/portal.cjs", 'assert.equal(await docLink("所属組織の監査").count(),0)'),
        ("portal", "tests/e2e/portal.cjs", 'await capture("inquiry"'),
    ),
    "OPS-045": (
        ("portal", "tests/e2e/flows/inquiry_reply108.cjs", "[inquiry-answer-length-no-write]"),
        ("portal", "tests/e2e/flows/inquiry_reply108.cjs", "[inquiry-answer-single-post]"),
        ("portal", "tests/e2e/flows/inquiry_reply108.cjs", "[inquiry-answer-single-notice]"),
        ("portal", "tests/e2e/flows/inquiry_race108.cjs", "[inquiry-race-single-commit]"),
        ("portal", "tests/e2e/flows/inquiry_trace99.cjs", "[inquiry-notice-readonly]"),
        ("portal", "tests/e2e/flows/inquiry_trace99.cjs", "[inquiry-notice-other-actor-denied]"),
        ("portal", "tests/e2e/flows/inquiry_trace99.cjs", "[inquiry-notice-read-still-pending]"),
        ("portal", "tests/e2e/flows/inquiry_trace99.cjs", "[inquiry-notice-complete-removes-task]"),
    ),
    "OPS-051": (
        ("portal", "tests/e2e/flows/usage126.cjs", "[usage-audit-search-required]"),
        ("portal", "tests/e2e/flows/usage126.cjs", "[usage-audit-export-snapshot]"),
        ("portal", "tests/e2e/flows/usage126.cjs", "[usage-audit-export-all-pages]"),
        ("portal", "tests/e2e/flows/usage126.cjs", "[usage-audit-export-file]"),
    ),
    "OPS-053": (
        ("portal", "tests/e2e/flows/usage126.cjs", "[usage-single-affiliation]"),
        ("portal", "tests/e2e/flows/usage126.cjs", "[usage-membership-move]"),
        ("portal", "tests/e2e/flows/usage126.cjs", "[usage-membership-history]"),
        ("portal", "tests/e2e/flows/usage126.cjs", "[usage-membership-history-screen]"),
    ),
    "OPS-059": (
        (
            "portal",
            "tests/e2e/flows/audit114.cjs",
            "assert.deepEqual(cells.map(row=>row[1]),data.rows.map(row=>row.trace))",
        ),
        ("portal", "tests/e2e/flows/audit114.cjs", "assert.deepEqual(exported,[...first.rows,...second.rows])"),
        ("portal", "tests/e2e/flows/audit114.cjs", "assert.equal(downloads,0)"),
        ("portal", "tests/e2e/flows/audit114.cjs", "assert.deepEqual(current.rows,[])"),
    ),
    "OPS-063": (
        ("portal", "tests/e2e/flows/activity119.cjs", "assert.deepEqual(await response.json(),detail)"),
        (
            "portal",
            "tests/e2e/flows/activity119.cjs",
            'assert.equal(await page.locator("#activity-count").textContent()',
        ),
        (
            "portal",
            "tests/e2e/flows/activity119.cjs",
            'assert.equal(await page.locator("#activity-window").textContent()',
        ),
        (
            "portal",
            "tests/e2e/flows/activity119.cjs",
            'assert.equal(await revoked.page.locator("#activity-window").count(),0)',
        ),
    ),
    "UI-060": (
        ("portal", "tests/e2e/portal.cjs", "[org-transfer-no-mutation]"),
        (
            "portal",
            "tests/e2e/flows/operation_evidence94.cjs",
            "assert.equal(await parent.inputValue(),department.id)",
        ),
    ),
    "UI-088": (
        ("portal", "tests/e2e/flows/dashboard_inputs115.cjs", "[dashboard-audit-period-before-request]"),
        ("portal", "tests/e2e/flows/dashboard_inputs115.cjs", "[dashboard-trace-before-request]"),
        ("portal", "tests/e2e/flows/dashboard_inputs115.cjs", "[dashboard-corrected-requests]"),
    ),
    "UI-089": (
        ("portal", "tests/e2e/flows/organization_inputs115.cjs", "[org-parent-immutable]"),
        ("portal", "tests/e2e/flows/organization_inputs115.cjs", "[org-self-leader-before-request]"),
        ("portal", "tests/e2e/flows/organization_inputs115.cjs", "[org-existing-self-leader-corrected]"),
    ),
}


# 既存の実動作検査から、案内ごとの正常・負例・確定結果の具体的な観測点を保持する。
def workflow_refs(*groups):
    paths = {"portal": "portal.cjs", "cover_reader": "cover_reader.cjs", "guide_check": "guide_check.cjs"}
    return tuple(
        (
            {"guide_check": "guides", "same_document145": "intake"}.get(name, "portal"),
            "tests/e2e/" + paths.get(name, f"flows/{name}.cjs"),
            marker,
        )
        for name, *markers in groups
        for marker in markers
    )


WORKFLOW_CHECKPOINTS.update(
    {
        "ACCESS-035": workflow_refs(
            (
                "share_task100",
                "[share-publication-pinned-revision]",
                "[share-publication-other-actor-denied]",
                "[share-access-task-pinned-id]",
                "[share-access-other-actor-excluded]",
                "[share-links-no-write]",
                "[share-links-business-rows-unchanged]",
                "[share-links-originals-unchanged]",
                "[share-publication-denied-no-side-effects]",
                "[share-access-denied-no-side-effects]",
            ),
        ),
        "UI-053": workflow_refs(
            (
                "editor_external_link166",
                "[writer-existing-link-updated]",
                "[writer-existing-link-boundary]",
                "[writer-existing-link-two]",
                "[writer-existing-link-history]",
                "[writer-existing-link-no-write]",
            ),
        ),
        "ACCESS-004": workflow_refs(
            (
                "portal",
                "[policy-limit-no-write]",
                "[policy-single-write]",
                "assert.equal(actual.generation,oldPolicy.generation+1)",
            ),
            (
                "settings_trace99",
                'assert.equal(d[0].key,"policy/workflow")',
                'assert.deepEqual(await api("approval-policy"),saved)',
            ),
        ),
        "ACCESS-006": workflow_refs(
            (
                "portal",
                "assert.equal(groupCreates.length, 0)",
                'assert.deepEqual(groupCreates.map(payload => payload.members), [["writer"]])',
                'assert.deepEqual(groupCreates.map(payload => payload.leaders), [["browser-user", "reviewer"]])',
            ),
            (
                "admin_trace99",
                'assert.deepEqual(next,{...prev,generation:prev.generation+1,name:"照合99確定組織"})',
            ),
        ),
        "ACCESS-007": workflow_refs(
            (
                "authorization_gap100",
                "assert.ok(supervisor.some(g=>g.id===reportProject.id))",
                "assert.ok(!supervisor.some(g=>g.id===restricted.id))",
                "assert.equal(await row(managerPage,restricted.name).count(),0)",
            ),
        ),
        "ACCESS-009": workflow_refs(
            (
                "portal",
                "assert.equal((await changedMetadata).status(),200)",
                "await page.waitForURL(/tag=/)",
                'assert.equal(await page.locator("#metadata-filter option:checked").innerText(),"運用")',
            ),
            (
                "settings_trace99",
                "assert.deepEqual(b.rows[fieldKey],[(a.rows[fieldKey]?.[0]??0)+1,result])",
                "assert.deepEqual(readback,result)",
            ),
        ),
        "ACCESS-010": workflow_refs(
            (
                "authorization_gap100",
                "assert.equal(before.progress.can_vote,true)",
                'await call("lead",path(base)+"?workspace=true",403)',
                'assert.equal(await reviewPage.getByRole("heading",{name:title,exact:true}).count(),0)',
            ),
        ),
        "ACCESS-011": workflow_refs(
            (
                "authorization_gap100",
                'assert.deepEqual(inheritedRequest.steps,["project_leader"])',
                'assert.ok((await table.innerText()).includes("承認待ち"))',
                'assert.equal((await call("reader",path(inherited),200)).id,inherited.published)',
                'assert.ok(!(await call("reader","documents",200)).some(r=>r.id===inherited.id))',
            ),
        ),
        "ACCESS-012": workflow_refs(
            (
                "authorization_gap100",
                'assert.deepEqual(directorReq.steps,["admin"])',
                'assert.deepEqual(staffReq.steps,["admin",delegate.id])',
                'assert.deepEqual(selectedRoleIds,[director.id],"[conditional-auto-values-selected]")',
                'await call("lead",path(conditional),404)',
                "[conditional-settings-put]",
                "[conditional-settings-payload]",
                "[conditional-settings-once]",
                "[conditional-settings-readback]",
            ),
        ),
        "ACCESS-013": workflow_refs(
            (
                "authorization_gap100",
                'assert.ok(visible && !Object.hasOwn(visible,"members"))',
                'assert.equal(await childRow.getByRole("button",{name:"所属一覧",exact:true}).count(),0)',
                'assert.ok(!(await childRow.innerText()).includes("writer"))',
            ),
        ),
        "ACCESS-024": workflow_refs(
            (
                "portal",
                'assert.deepEqual([directCells[0],directCells[1],directCells[4],directCells[5],directCells[6]],["直接","開発","writer","メンバー","有効"])',
            ),
            (
                "suspension111",
                'assert.equal(roster.find(row=>row.subject===target).status,"利用停止")',
                'assert.equal(roster.find(row=>row.subject===peer).status,"有効")',
                'assert.deepEqual(await row.getByRole("cell").allTextContents(),["直接",delegated.name,names.name,names.display_name,subject,role,status])',
            ),
        ),
        "ACCESS-025": workflow_refs(
            (
                "invitation115",
                "[invite-boundary-once]",
                "assert.deepEqual(await result.json(),accepted)",
            ),
            (
                "admin_trace99",
                'assert.deepEqual(d[0].after[1],{id:"trace99-invite-subject",name:inviteBody.name,display_name:inviteBody.display_name})',
                'await api("invitations","POST",inviteBody,403,ordinary)',
            ),
        ),
        "ACCESS-028": workflow_refs(
            (
                "portal",
                'await rolePreview("付与")',
                'await rolePreview("剥奪")',
                "assert.equal(afterRevoke.status(),200)",
                'assert.equal(await roleTab.getByRole("button",{name:"メタデータ項目を追加"}).count(),0)',
            ),
        ),
        "ACCESS-029": workflow_refs(
            (
                "operation_reader94",
                "assert.deepEqual(row.organizations,names)",
                "if(!member)assert.ok(!JSON.stringify(row).includes(privateName))",
                'if(!member)assert.ok(!(await browserPage.locator("body").innerText()).includes(privateName))',
            ),
        ),
        "ACCESS-040": workflow_refs(
            (
                "operation_reader94",
                "assert.equal(file.status(),200)",
                "assert.equal(denied.status(),404)",
                'assert.ok(!(await denied.body()).includes(Buffer.from("abc")))',
                "assert.equal(downloads,0)",
            ),
        ),
        "ACCESS-043": workflow_refs(
            (
                "profile_conflict111",
                "[profile-conflict-no-overwrite]",
            ),
            (
                "suspension111",
                'assert.equal(denied.detail,"このアカウントの利用は停止されています。")',
                'assert.equal((await api(peerToken,"profile",200)).display_name,names.display_name)',
                'assert.equal(roster.find(row=>row.subject===target).status,"利用停止")',
            ),
        ),
        "ACCESS-044": workflow_refs(
            (
                "approval_preview105",
                "assert.deepEqual(shown.saved.publication,saved)",
                "assert.deepEqual(shown.candidate.publication,candidate)",
                "[approval-preview-invalidated-on-edit]",
                "assert.equal(persisted.settings.sequence,submitted.sequence)",
            ),
        ),
        "ACCESS-045": workflow_refs(
            (
                "approval_graph105",
                'assert.equal((await verified.json()).status,stage==="s1"?"承認済み":"承認待ち")',
                'assert.equal((await api(path,"GET",undefined,reader)).id,proposal.draft)',
            ),
            (
                "approval_graph_layers105",
                "assert.deepEqual(routeIds(access.steps.map(decoded)),routeIds(trial.candidate.access_graph))",
                'assert.equal(voted.status,stage===dept.id+"/s1"?"承認済み":"承認待ち")',
            ),
        ),
        "ACCESS-046": workflow_refs(
            (
                "suspension111",
                "[suspension-direct-impact]",
                "[suspension-delegated-impact]",
                "[suspension-grant-impact]",
                "assert.deepEqual(applied.impact,after)",
                "assert.equal((await staleDecision).status(),409)",
            ),
        ),
        "ACCESS-053": workflow_refs(
            (
                "profile_conflict111",
                "[profile-contact-keeps-dirty]",
                'assert.equal(contact.headers()["cache-control"],"private, no-store")',
                "[profile-contact-read-only]",
                'assert.equal(await second.getByText("連絡先：browser-contact@example.invalid",{exact:true}).count(),0)',
            ),
        ),
        "ACCESS-054": workflow_refs(
            (
                "suspension111",
                "[suspension-shared-token-removed]",
                "[suspension-token-not-restored]",
                'assert.equal(await second.page.getByRole("button",{name:"プロフィールを保存",exact:true}).count(),0)',
            ),
        ),
        "KNOW-002": workflow_refs(
            (
                "knowledge_gap100",
                "assert.ok(hits.some(h=>h.document===relevant.id&&h.revision===relevant.published&&h.section===1))",
                "assert.ok(!hits.some(h=>h.document===unrelated.id))",
                'assert.equal(await search.locator("article strong").filter({hasText:/^食事手順（合成）$/}).count(),0)',
            ),
        ),
        "KNOW-003": workflow_refs(
            (
                "operation_reader94",
                "assert.equal(reply.answer,answer)",
                "assert.deepEqual(reply.citations.map(c=>[c.document,c.revision,c.section]),[[guide.id,current.published,1]])",
                'assert.deepEqual([missing.status,missing.citations],["根拠不足",[]])',
            ),
            (
                "portal",
                "assert.match(grounded,/revision=[a-f0-9]{32}&section=1/)",
            ),
        ),
        "KNOW-006": workflow_refs(
            (
                "reader_journey99",
                "assert.deepEqual(rows.map(r=>[r.document,r.revision]),[[doc.id,old]])",
                "assert.deepEqual(result.citations.map(c=>[c.document,c.revision,c.section]),[[doc.id,revision,1]])",
                "assert.equal(published.published,newer)",
                "assert.equal(await page.getByText(oldText,{exact:true}).count(),0)",
            ),
        ),
        "KNOW-035": workflow_refs(
            (
                "operation_reader94",
                'assert.equal(revoked.status,"取消済み")',
                "assert.deepEqual(ids(await hits.json()),visible)",
                'assert.ok(!(await view.locator("article").innerText()).includes(limited))',
            ),
        ),
        "KNOW-037": workflow_refs(
            (
                "knowledge_gap100",
                "assert.deepEqual(rescued.citations.map(h=>[h.document,h.revision,h.section]),[[fallback.id,fallback.published,1]])",
                'assert.equal(missing.status,"根拠不足")',
                "assert.deepEqual(missing.citations,[])",
            ),
        ),
        "KNOW-038": workflow_refs(
            (
                "knowledge_gap100",
                "assert.deepEqual(answer.citations.map(h=>[h.document,h.revision,h.section]),[[boundary.id,boundary.published,1]])",
                "assert.ok(!JSON.stringify(answer).includes(hidden.id))",
                "assert.equal(await source.count(),1)",
            ),
        ),
        "KNOW-039": workflow_refs(
            (
                "knowledge_gap100",
                "assert.ok(visible.some(g=>g.id===first.id)&&!visible.some(g=>g.id===second.id))",
                'assert.deepEqual(excludedIds,[],"[dictionary-excluded-selection]")',
                'assert.deepEqual(suggestedIds,[first.id],"[dictionary-allowed-selection]")',
                'assert.equal(await picker.locator("option[value=\'"+second.id+"\']").count(),0)',
                "[dictionary-publish-status]",
                "[dictionary-publish-metadata]",
                "[dictionary-publish-once]",
                "[dictionary-publish-readback]",
                "[dictionary-filter-hidden-option]",
                "[dictionary-filter-result]",
                "[dictionary-filter-selection]",
                "[dictionary-filter-control-absent]",
            ),
            (
                "dictionary_edit115",
                "[dictionary-edit-corrected-once]",
                "[dictionary-edit-saved-readback]",
            ),
        ),
        "KNOW-040": workflow_refs(
            (
                "knowledge_gap100",
                'assert.equal(definite.answer,"5営業日以内。")',
                "assert.deepEqual(definite.citations.map(h=>[h.document,h.revision]),[[deadline.id,deadline.published]])",
                'assert.equal(ambiguous.status,"根拠不足")',
            ),
        ),
        "PUB-001": workflow_refs(
            (
                "portal",
                "[publish-once]",
            ),
            (
                "writer_journey99",
                "assert.equal(after.published,ready.draft)",
                'assert.equal(rev.status,"公開済み")',
                "assert.equal(outbox.id,ready.draft)",
            ),
        ),
        "PUB-002": workflow_refs(
            (
                "publication_integrity100",
                "assert.equal(result.status(),409)",
                "assert.equal(result.request().postDataJSON().revision,previous)",
                "assert.equal(after.id,replacement.draft)",
                "assert.equal(after.settings.sequence,replacement.sequence)",
                "[demo145-approval-link-race-denied]",
                "[demo145-approval-link-race-pinned]",
            ),
        ),
        "PUB-003": workflow_refs(
            (
                "writer_journey99",
                'assert.equal(await button("この版を承認",page).count(),0)',
                'assert.deepEqual(rev.votes,["reviewer"])',
                "assert.equal(before.published,old)",
            ),
            (
                "publication_control110",
                "assert.deepEqual(history.map(row=>[row.id,row.current]),[[versions[1],true],[versions[0],false]])",
            ),
            ("same_document145", "[demo145-owner-progress-api]", "[demo145-owner-stage-screen]"),
        ),
        "PUB-004": workflow_refs(
            (
                "publication_integrity100",
                'assert.deepEqual(writes,[],"公開前の上限違反は通信しない")',
                "assert.equal((await api(writer,resource(base),200)).id,published.published)",
                'assert.equal(current.sections[0].text,"新しい本文")',
                'assert.equal(hash("verify"),original',
            ),
        ),
        "PUB-007": workflow_refs(
            (
                "publication_integrity100",
                "assert.match((await result.json()).detail,/承認者が変更/)",
                "assert.equal(state.settings.published,null)",
                "assert.equal(state.settings.sequence,voted.sequence)",
            ),
        ),
        "PUB-033": workflow_refs(
            (
                "portal",
                'assert.deepEqual(await page.locator("#preview-content th").allTextContents(),["作業","担当"])',
                'await page.locator("#preview-content").getByText("復旧には手順書を使います。").waitFor()',
                'assert.equal(await page.locator("#body").inputValue(),authored)',
            ),
        ),
        "PUB-036": workflow_refs(
            (
                "writer_journey99",
                'assert.equal(selected(b,"rev",submitted.draft).status,"差戻し")',
                'assert.equal(selected(b,"rev",submitted.draft).rejected_by,"reviewer")',
                "assert.equal(outcome.published,old)",
            ),
            (
                "portal",
                'assert.equal(await button("この版を承認").count(),0)',
            ),
        ),
        "PUB-038": workflow_refs(
            (
                "operation_evidence94",
                "assert.deepEqual([saved.draft,saved.published,saved.sequence],[null,null,draft.sequence+1])",
            ),
            (
                "writer_journey99",
                'assert.equal(selected(b,"rev",resubmitted.draft).status,"取下げ")',
                "assert.deepEqual(reply.request().postDataJSON(),{expected:resubmitted.sequence})",
            ),
        ),
        "PUB-039": workflow_refs(
            (
                "reader_journey99",
                "assert.equal(Boolean(after.favorites[favoriteKey]),add)",
                'assert.deepEqual(reply.request().postDataJSON(),{revision:newer,action:"解除"})',
                'assert.equal(await page.getByRole("link",{name:newTitle,exact:true}).count(),0)',
            ),
        ),
        "PUB-040": workflow_refs(
            (
                "notice_tabs109",
                "[notice-tab-same-user]",
                "[notice-tab-other-user]",
                "[notice-tab-refetch]",
            ),
            (
                "admin_trace99",
                'assert.deepEqual(d[0].after[1],{id:row.id,owner:"reader"})',
            ),
        ),
        "PUB-041": workflow_refs(
            (
                "list_return112",
                "assert.deepEqual([first.total,first.rows.length,first.rows.every(row=>row.project===deepScope.id)],[111,10,true])",
                "assert.deepEqual([data.total,data.number,data.rows.length],[111,to,rows])",
                'assert.equal(await page.locator("article .entry").count(),rows)',
                'assert.deepEqual(legacyLoads,[],"ページ遷移で全件取得に戻らない")',
            ),
        ),
        "PUB-042": workflow_refs(
            (
                "publication_control110",
                "[publication-cancel]",
                "[publication-paused-badge]",
                'assert.deepEqual(writes,["受付停止","掲載停止","再公開","受付再開"])',
            ),
            (
                "writer_journey99",
                "assert.equal(document(b).access_epoch,document(a).access_epoch)",
                'assert.equal(selected(snapshot(),"access",grant.id).generation,grant.generation)',
            ),
        ),
        "PUB-046": workflow_refs(
            (
                "operation_reader94",
                "assert.deepEqual((await saved.json()).attachments,[attachment])",
                "assert.equal(personal.generation,1)",
                "assert.deepEqual(personal.attachments,[attachment])",
                'assert.equal(await editor.locator("#title").inputValue(),"非公開案")',
            ),
        ),
        "PUB-047": workflow_refs(
            (
                "cover_reader",
                "assert.equal(submitted.postDataJSON().cover_attachment,name)",
                'assert.equal(saved.status(),201,"[cover-publish-current-route]")',
                "assert.deepEqual(sentCover,{name,data:sample})",
                'assert.equal(publicationWrites.length,1,"[cover-publish-once]")',
                "assert.equal(pin,publishedRevision)",
                'assert.equal(await page.getByLabel("カバー画像",{exact:true}).inputValue(),name)',
                "assert.equal(pin,(await current.json()).id)",
                'assert.deepEqual(await response.body(),Buffer.from(sample,"base64"))',
                'assert.equal(await page.locator(".reader-cover").count(),0)',
                "[cover-reader-real-pin]",
                "[cover-reader-real-obsolete]",
                "[cover-reader-refusal-no-audit]",
                "[cover-reader-cleared-attachment]",
                "[cover-reader-nonmutating]",
            ),
        ),
        "PUB-048": workflow_refs(
            (
                "publication_control110",
                "[publication-stop-no-write]",
                "[publication-cancel]",
                "[publication-paused-badge]",
                'assert.ok(message.startsWith(action+"を確定しますか？")&&impacts[action].every(phrase=>message.includes(phrase))',
            ),
        ),
        "PUB-049": workflow_refs(
            (
                "reader_publication110",
                "[reader-public-fields]",
                'assert.equal(await badge.innerText(),"第"+result.number+"版 · 現行 · 公開日 "+result.published_on+"（日本時間）")',
                "assert.equal(file.status(),expected ? 200 : 404)",
                'assert.equal((await api(resource+"?workspace=true",reviewer,200)).reason,reason)',
            ),
        ),
        "PUB-050": workflow_refs(
            (
                "publication_control110",
                "assert.deepEqual(configured.viewers,[narrow.id])",
                "assert.equal(configured.published,current.published)",
                'assert.equal(again.status,"承認待ち"',
            ),
            (
                "reader_journey99",
                "assert.equal(body.id,newer);assert.equal(body.sections[0].text,newText)",
                "assert.deepEqual(after.objects,before.objects)",
            ),
        ),
        "PUB-051": workflow_refs(
            (
                "approval_graph105",
                "assert.deepEqual(readback.settings.steps,configured.steps)",
                "assert.equal((await verified.json()).published,index===2?proposal.draft:base.published)",
            ),
            (
                "approval_graph_layers105",
                "[graph-group-cycle-no-write]",
                'assert.equal(voted.published,stage===project.id+"/0"?next.draft:published.published)',
            ),
        ),
        "QA-029": workflow_refs(
            (
                "operation_edges94",
                "assert.equal(conflict.status(),409)",
                "assert.deepEqual([request.revision,request.expected,request.accept],[draft.draft,draft.sequence,true])",
                'assert.equal(fingerprint(),before,"競合した承認で保存行・監査が変化した")',
            ),
        ),
        "QA-047": workflow_refs(
            (
                "operation_edges94",
                "assert.equal(result.status(),201)",
                'assert.deepEqual(input.sections,[{heading:"題",text:"本文"}])',
                "assert.deepEqual(await downloaded.body(),bytes)",
                "assert.deepEqual(await fs.readFile(await file.path()),bytes)",
            ),
        ),
        "QA-072": workflow_refs(
            (
                "portal",
                "[org-transfer-required]",
                "assert.deepEqual(observedChanges,[])",
                "assert.equal(await destinationField.isDisabled(),true)",
            ),
            (
                "operation_evidence94",
                'assert.deepEqual([audit.command,audit.actor,audit.id,audit.impact.receipt],[command,"browser-user",receipt,receipt])',
                "assert.equal(await parent.inputValue(),department.id)",
            ),
        ),
        "UI-001": workflow_refs(
            (
                "portal",
                'assert.equal(titleRequired,true,"[title-required-dom]")',
                "assert.deepEqual(invalidWrites,[])",
                "[schema-pattern-normal-title]",
                "[publish-once]",
            ),
            (
                "group115",
                "[group-name-required]",
                "[group-name-empty-invalid]",
                "[group-name-empty-no-write]",
                "[group-name-corrected-once]",
            ),
            (
                "rule_review",
                "[rule-required]",
                "[rule-no-mutation]",
                "[fact-required-before-request]",
                "[fact-corrected-write-once]",
            ),
        ),
        "UI-002": workflow_refs(
            (
                "guide_check",
                "[guide-role-routes-all]",
                "[guide-role-images-all]",
                'assert.equal(await step.locator("p").innerText(),guideInstructions[id],id)',
            ),
        ),
        "UI-003": workflow_refs(
            (
                "navigation116",
                "assert.deepEqual(await sub.allTextContents(),[heading],label)",
                'assert.equal(await sub.getAttribute("href"),"#/"+path,label)',
                "[activity-current]",
                "[purpose-current-text-contrast]",
            ),
        ),
        "UI-036": workflow_refs(
            (
                "task_board_return108",
                "[board-return-focus]",
                'assert.equal(await sameTask.count(),0,"処理済みのカードを承認待ち一覧に残さない")',
                "[board-dirty-cancel-no-write]",
                "[board-dirty-cancel-stored]",
            ),
        ),
        "UI-037": workflow_refs(
            (
                "portal",
                'await page.getByText("スペース： 開発",{exact:true}).waitFor()',
                "assert.equal(page.url(),filteredUrl)",
                'assert.equal(await page.locator("#metadata-filter option:checked").innerText(),"運用")',
            ),
        ),
        "UI-054": workflow_refs(
            ("same_document145", "[demo145-citation-metadata-api]", "[demo145-trusted-touch]")
        ),
        "UI-055": workflow_refs(
            ("same_document145", "[demo145-file-metadata-api]", "[demo145-touch-after-download-version]")
        ),
        "UI-056": workflow_refs(
            (
                "header_search_ime145",
                'assert.deepEqual(queries,[final],"未確定の読みを送らず、確定後に一度だけ検索する")',
                'assert.deepEqual(nativeKeys,[true,true,true],"変換中のキー操作はIMEに渡す")',
                "assert.equal(acceptedLegacyKey,true",
            ),
        ),
        "UI-057": workflow_refs(
            (
                "portal",
                "[field-validation-a11y]",
                "[blank-title-remains-invalid]",
                'assert.equal(await titleField.getAttribute("aria-describedby"),"test-title-guide")',
            ),
        ),
        "UI-059": workflow_refs(
            (
                "portal",
                "[org-transfer-required]",
                'assert.equal(await destinationField.getAttribute("aria-describedby"),"validation-for-change-parent")',
                "assert.equal(await destinationField.isDisabled(),true)",
                'assert.equal(await destinationField.getAttribute("aria-describedby"),null)',
            ),
        ),
        "UI-061": workflow_refs(
            (
                "portal",
                "[notice-unavailable-count]",
                "[notice-count-status]",
                'await page.getByText(/^未読 [0-9]+件\u3000要対応 [0-9]+件$/).and(page.locator("#notice-count")).waitFor()',
            ),
        ),
        "UI-062": workflow_refs(
            (
                "notice_tabs109",
                "[notice-tab-hides-stale]",
                "[notice-tab-refetch]",
                "[notice-tab-same-user]",
                "[notice-tab-other-user]",
            ),
        ),
        "UI-063": workflow_refs(
            (
                "invitation115",
                "[invite-over-limit-before-request]",
                "[invite-boundary-once]",
                "assert.deepEqual(await result.json(),accepted)",
            ),
        ),
        "UI-065": (
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-preview-attachment]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-preview-link-unselected]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-preview-unselected]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-preview-body-retained]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-preview-no-submit]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-two-sources-import-no-write]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-two-sources-import-saved]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-two-sources-retained-no-write]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-two-sources-public-unchanged]"),
            ("intake", "tests/e2e/markdown-intake.cjs", "[intake-two-sources-retained-saved]"),
        ),
        "UI-071": workflow_refs(
            (
                "draft_feedback145",
                "[draft-reason-long-no-write]",
                "assert.equal(stored.reason,intended)",
                'assert.equal(await reason.inputValue(),intended||"")',
                'assert.deepEqual((await api(resource+"/personal-draft",200,{token})).draft,stored)',
            ),
        ),
        "UI-075": workflow_refs(
            (
                "rule_review",
                "[rule-limit-no-mutation]",
                "[rule-item-length-no-mutation]",
                "[rule-duplicate-no-mutation]",
                "await row().waitFor()",
            ),
        ),
        "UI-078": workflow_refs(
            (
                "review_diff145",
                "[review-return-reason-before-request]",
                "[return-reason-retained]",
                "[return-reason-retry-once]",
                "assert.deepEqual(stillPublished.sections,first)",
            ),
        ),
        "UI-087": workflow_refs(
            (
                "editor_limits115",
                "[editor-section-before-request]",
                "[editor-file-before-publication]",
                "[editor-file-before-draft]",
                "[editor-cover-before-request]",
                "assert.deepEqual(result.attachments,[attachment.name])",
            ),
        ),
        "UI-091": workflow_refs(
            (
                "rule_review",
                "[fact-backend-rejected]",
                "[fact-backend-input-retained]",
                "[replay-backend-input-retained]",
                "[replay-corrected-once]",
                "assert.equal(await proof.innerText(),initialProof)",
            ),
        ),
        "UI-092": workflow_refs(
            (
                "form_retry115",
                "[rule-proposal-retry-once]",
                "[metadata-error-input-retained]",
                "[metadata-cancel-no-write]",
                "[metadata-corrected-once]",
                "[metadata-conflict-current]",
            ),
        ),
        "UI-093": workflow_refs(
            (
                "review_authority115",
                "[review-old-source-denied]",
                "[review-denied-source-removed]",
                "[replay-rights-loss-denied]",
                "[replay-denied-proof-removed]",
                "[review-rights-loss-filtered]",
            ),
        ),
    }
)


def validate_workflow_checkpoints(manifest, sources):
    for cid, entries in WORKFLOW_CHECKPOINTS.items():
        row = manifest["user"].get(cid, {})
        refs = {tuple(ref) for ref in row.get("followups", [])}
        if not row.get("guide") or not row.get("screens") or not set(entries) <= refs:
            raise ValueError(f"条件固有の操作・観測点が不足しています。{cid}")
        for stage, file, marker in entries:
            if marker not in sources.get(stage, {}).get(Path(file), ""):
                raise ValueError(f"条件固有の操作・観測点が不足しています。{cid}: {file}")


def validate(requirements, manifest=None, *, followups=None):
    manifest = load(MAP) if manifest is None else manifest
    screens = load(Path("tests/e2e/screens.json"))
    followups = load(Path("tests/e2e/guide_followups.json")) if followups is None else followups
    links = load(Path("tests/e2e/evidence-links.json"))
    by_name = {node.split("::")[-1]: (node, claim) for node, claim in requirements.items()}
    registered = {cid: test for record in catalog().values() for cid, test in record["conditions"].items() if test}
    if set(registered.values()) != set(by_name) or len(by_name) != len(requirements):
        raise ValueError("登録されていない受入テスト、または受入テストの欠落・重複があります。")
    active = {cid: by_name[test] for cid, test in registered.items()}
    user, outside = manifest["user"], manifest["outside"]
    if set(user) & set(outside) or set(user) | set(outside) != set(active):
        raise ValueError(f"利用者向け分類の欠落・余剰・重複: {sorted(set(active) ^ (set(user) | set(outside)))}")
    if any(not reason.strip() for reason in outside.values()):
        raise ValueError("対象外の理由が必要です。")
    linked = associations(active, manifest, screens, followups, links)
    routes = role_screens()
    sources = browser_sources()
    guides = {key: (role, page, instruction) for role, steps in GUIDES.items() for page, key, instruction in steps}
    if guides.keys() != followups.keys() or manifest["manual_steps"] != {
        key: instructions for key, (_, _, instructions) in guides.items()
    }:
        raise ValueError("操作ガイドの登録に欠落または余剰があります。")
    validate_recent_guides(manifest, guides, followups, sources)
    validate_workflow_checkpoints(manifest, sources)
    stages = load(Path("tests/e2e/screen_stages.json"))
    if set(stages) - set(screens) or set(stages.values()) - {"lifecycle", "intake", "demo"}:
        raise ValueError("実画面の工程登録に欠落または余剰があります。")
    role_ids = {role: key for key, role in ROLES.items()}
    for shot, (role, page, route, cid) in followups.items():
        stage_sources = sources[stages.get(shot, "portal")]
        if (
            shot not in screens
            or guides[shot][:2] != (role, page)
            or address(page) != route
            or cid not in user
            or not any(location[:2] == [role_ids[role], PATHS[page]] for location in user[cid]["locations"])
        ):
            raise ValueError(f"操作ガイドの画面・役割・条件・実行箇所が一致しません。{shot}")
        validate_capture_labels(stage_sources, shot, guides[shot][2])
    aliases = manifest.get("guide_aliases", {})
    for shot, conditions in aliases.items():
        if shot not in followups or not conditions or len(conditions) != len(set(conditions)):
            raise ValueError(f"共通の操作案内の条件対応が不正です。{shot}")
        role, page, _, primary = followups[shot]
        for cid in conditions:
            if (
                cid == primary
                or cid not in user
                or shot not in linked[cid]
                or not any(location[:2] == [role_ids[role], PATHS[page]] for location in user[cid]["locations"])
            ):
                raise ValueError(f"共通の操作案内の条件・役割・実画面が一致しません。{shot}: {cid}")
    public_steps = manifest.get("public_steps", {})
    if (
        public_steps != {shot: list(step) for shot, step in PUBLIC_GUIDES.items()}
        or public_steps.keys() & guides.keys()
    ):
        raise ValueError("公開ログイン手順の登録が一致しません。")
    for shot, (cid, instructions) in public_steps.items():
        if (
            shot not in linked.get(cid, ())
            or not instructions.strip()
            or not any(location[:2] == ["guest", "login"] for location in user[cid]["locations"])
            or stages.get(shot, "portal") != "portal"
        ):
            raise ValueError(f"公開ログイン手順の画面・条件・実行箇所が一致しません。{shot}")
        validate_capture_labels(sources["portal"], shot, instructions)
    for cid, row in user.items():
        if set(row.get("public_guide", [])) != {shot for shot, values in public_steps.items() if values[0] == cid}:
            raise ValueError(f"公開ログイン手順の対応が不正です。{cid}")
        locations = row["locations"]
        if not locations or len({tuple(location[:2]) for location in locations}) != len(locations):
            raise ValueError(f"画面の入口が欠落または重複しています。{cid}")
        for role, slug, action in locations:
            if slug not in routes.get(role, {}) or not action.strip():
                raise ValueError(f"役割の入口または操作が不正です。{cid}: {role}/{slug}")
        expected_guides = {shot for shot, values in followups.items() if values[3] == cid}
        expected_guides.update(shot for shot, conditions in aliases.items() if cid in conditions)
        for key, expected in (("screens", linked[cid]), ("guide", expected_guides)):
            values = row[key]
            if len(values) != len(set(values)) or set(values) != expected:
                raise ValueError(f"対応する{key}に欠落・余剰・誤リンクがあります。{cid}")
            gap = row.get("screen_gap" if key == "screens" else "guide_gap", "")
            if bool(gap.strip()) == bool(values):
                raise ValueError(f"案内または画面追試の不足理由が一致しません。{cid}: {key}")
        refs = row.get("followups", [])
        if not row.get("scope") and not refs:
            raise ValueError(f"通常利用者向け条件のブラウザー観測点がありません。{cid}")
        if len({tuple(ref) for ref in refs}) != len(refs):
            raise ValueError(f"追試の重複があります。{cid}")
        for stage, file, marker in refs:
            if not marker.strip() or marker not in sources.get(stage, {}).get(Path(file), ""):
                raise ValueError(f"実行工程に到達できる追試の観測点がありません。{cid}: {file}")
    return active, manifest, screens, guides, linked, routes


def verify_browser(out, screens, source):
    """同じ版・実行の全工程成功と登録画像の存在を確認する。"""
    receipt = load(out / RUN_RECEIPT.name)
    check_receipt(receipt, source)
    from packages.tools.ci.guide_images import manifest as guide_image_manifest
    from packages.tools.ci.guide_images import png_dimensions

    directory = out / "screenshots"
    if not directory.is_dir() or directory.is_symlink():
        raise ValueError("操作の実画面がありません。")
    if {path.name for path in directory.iterdir()} != {f"{shot}.png" for shot in screens} | {"guide-images"}:
        raise ValueError("操作の実画面の欠落・余剰があります。")
    for shot in screens:
        png_dimensions(directory / f"{shot}.png")
    guide_image_manifest(directory / "guide-images")
    return receipt


def condition_items(out, active, source):
    """受入結果を同じ実行の検査ケースへ逆引きする。"""
    from xml.etree import ElementTree

    from packages.tools.testing.evidence import item_name

    report = load(out / "condition-results.json")
    rows = report["conditions"]
    retired = {cid for record in catalog().values() for cid in record.get("retired", {})}
    if report["source"] != source or set(active) | retired != rows.keys():
        raise ValueError("条件別の受入結果の版または登録が不一致です。")
    if any(
        rows[cid]["status"] != "対象外" or rows[cid]["test"] is not None or rows[cid]["cases"] for cid in retired
    ):
        raise ValueError("廃止した条件を実行済みと扱えません。")
    plan = load(out / "test-plan.json")
    if (
        not isinstance(plan, list)
        or not plan
        or any(not isinstance(node, str) for node in plan)
        or len(plan) != len(set(plan))
    ):
        raise ValueError("受入条件の全実行計画が不正です。")
    observed = set()
    for case in ElementTree.parse(out / "tests.xml").iter("testcase"):
        names = case.findall('./properties/property[@name="nodeid"]')
        if len(names) != 1 or any(case.find(tag) is not None for tag in ("error", "failure", "skipped")):
            raise ValueError("受入条件に未実行または不合格のケースがあります。")
        key = names[0].get("value")
        if key not in plan or key in observed:
            raise ValueError("受入条件の実行元ケースに欠落または重複があります。")
        observed.add(key)
    if observed != set(plan):
        raise ValueError("受入条件の実行元ケースに欠落があります。")
    result, used = {}, set()
    items = out / "items"
    if not items.is_dir() or items.is_symlink():
        raise ValueError("検査結果への対応先が不正です。")
    for cid, (node, claim) in active.items():
        row = rows[cid]
        cases = row["cases"]
        if row["status"] != "合格" or row["test"] != node.split("::")[-1] or not cases:
            raise ValueError(f"受入条件が未実行または不合格です。{cid}")
        paths = []
        seen = set()
        for case in cases:
            path = "items/" + item_name(case["node"])
            if (
                case["node"].partition("[")[0] != node
                or case["result"] != "合格"
                or case["item"] != path
                or case["node"] in seen
                or case["node"] in used
                or case["node"] not in observed
                or not (out / path).is_file()
                or (out / path).is_symlink()
                or not (out / path)
                .read_text(encoding="utf-8")
                .startswith(f"# {claim}\n\n検査項目 `{case['node']}`\n\n")
            ):
                raise ValueError(f"検査結果への対応が不正です。{cid}")
            seen.add(case["node"])
            used.add(case["node"])
            paths.append(path)
        result[cid] = paths
    if used != observed:
        raise ValueError("検査結果への対応に実行済みケースの欠落があります。")
    return result


def write(out, requirements, *, verify=False):
    active, manifest, screens, guides, linked, routes = validate(requirements)
    user, outside = manifest["user"], manifest["outside"]
    evidence = {}
    observation_summary = None
    if verify:
        from packages.tools.ci.provenance import identity

        source = identity()
        verify_browser(out, screens, source)
        from packages.tools.ci.guide_stage_ranges import REPORT as RANGE_REPORT
        from packages.tools.ci.guide_stage_ranges import check_report
        from packages.tools.ci.native_distribution import attempt

        observation_summary = check_report(
            load(out / RANGE_REPORT.name), source, Path("."), attempt(), (out / RUN_RECEIPT.name).read_bytes()
        )
        evidence = condition_items(out, active, source)
        status = f"検証元: `{source['sha']}`／実行ID: `{source['run']}`。全ブラウザー工程成功。"
    else:
        status = "設計の生成のみ。実行結果と画像は未確認。"
    from packages.tools.ci.native_guide_index import write as write_native_guide

    registered = write_native_guide(out, user, active=active, evidence=evidence, source=source if verify else None)
    normal = {cid: row for cid, row in user.items() if not row.get("scope")}
    isolated = user.keys() - normal.keys()
    missing_screens = sum(not row["screens"] for row in normal.values())
    missing_guides = sum(not (row["guide"] or row.get("public_guide")) for row in normal.values())
    public_guides = sum(bool(row.get("public_guide")) for row in normal.values())
    missing_checks = {cid for cid, row in normal.items() if not row.get("followups")}
    incomplete = missing_screens or missing_guides or missing_checks or isolated != registered
    completeness = "未完了" if incomplete else "登録完了（操作別の意味的な保証は別途確認）"
    lines = [
        "# 受入条件と役割別の操作ガイド・画面追試",
        "",
        f"全{len(active)}条件：利用者向け{len(user)}、画面操作対象外{len(outside)}。",
        f"通常画面の登録 {len(normal) - missing_screens}/{len(normal)}条件。"
        f"通常ガイド手順 {len(normal) - missing_guides - public_guides}条件、公開ログイン手順 {public_guides}条件。",
        f"隔離画面の登録 {len(registered)}/{len(isolated)}条件。手順と撮影結果は表計算の専用索引に掲載します。",
        "条件別の画面対応は全条件の操作・保存・権限境界の合格を意味しません。",
        "画像のない条件を合格扱いせず、実行工程の成功と個別の画面・検査結果を区別します。",
        f"通常画面の個別ブラウザー観測点：{len(normal) - len(missing_checks)}/{len(normal)}条件。",
        f"個別ブラウザー観測点未登録：{len(missing_checks)}条件。画像・受入試験だけでは条件ごとの表示・保存・権限境界の全実測を保証しません。",
        "[表計算の操作と受入条件・証跡（#186）](native-guide-traceability.md)（通常案内の件数に含めない）。",
        f"案内・画面の登録網羅：{completeness}。",
        status,
        "",
    ]
    if observation_summary is not None:
        from packages.tools.ci.guide_stage_ranges import markdown

        lines.extend(["", "## 同一実行の条件別案内観測点", "", *markdown(observation_summary), ""])
        pending = sum(value != "全実行範囲あり" for value in observation_summary["conditions"].values())
        lines.append(f"実行範囲に未確認を含む通常条件：{pending}件（実行範囲だけで合否・業務保証を判定しない）。")
    lines.extend(["", "## 役割別の全画面索引"])
    for role, name in ROLES.items():
        lines.extend(["", f"### {name}", "", "| 入口 | 受入条件 |", "| --- | --- |"])
        for slug, page in sorted(routes[role].items()):
            ids = sorted(
                cid for cid, row in user.items() if any(loc[:2] == [role, slug] for loc in row["locations"])
            )
            links = "、".join(f"[{cid}](#{cid.lower()})" for cid in ids) or "対象条件の個別登録なし"
            lines.append(f"| {page}（`{'/' if slug == 'login' else '#/' + slug}`） | {links} |")
    lines.extend(["", "## 条件別の操作案内と期待結果"])
    for cid, row in sorted(user.items()):
        node, claim = active[cid]
        lines.extend(
            [
                "",
                f"### {cid}",
                claim,
                "",
                f"受入テスト：`{node}`",
                "",
                "| 役割 | 入口 | 操作 |",
                "| --- | --- | --- |",
            ]
        )
        lines.extend(
            f"| {ROLES[role]} | {routes[role][slug]} | {action} |" for role, slug, action in row["locations"]
        )
        if cid in evidence:
            lines.append(
                "- 受入テスト結果：合格（"
                + "、".join(f"[実測{i}]({item})" for i, item in enumerate(evidence[cid], 1))
                + "）"
            )
        for key in row["guide"]:
            role, page, instruction = guides[key]
            lines.append(f"- ガイド：{role}／{page}：{instruction}（{key}）")
            if verify:
                for mode in ("light", "dark"):
                    prefix = f"screenshots/guide-images/{key}-{mode}"
                    lines.append(f"  - {mode}：[実画面]({prefix}-original.png)・[操作箇所]({prefix}-marked.png)")
        for key in row.get("public_guide", []):
            _, instruction = PUBLIC_GUIDES[key]
            lines.append(f"- 公開ログイン手順：{instruction}")
            if verify:
                for mode in ("light", "dark"):
                    prefix = f"screenshots/guide-images/{key}-{mode}"
                    lines.append(f"  - {mode}：[実画面]({prefix}-original.png)・[操作箇所]({prefix}-marked.png)")
        for shot in row["screens"]:
            picture = f"screenshots/{shot}.png"
            detail = f"[{screens[shot]}]({picture})" if verify else f"{screens[shot]}（`{picture}`、未確認）"
            lines.append(f"- 画面：{detail}")
        if cid in missing_checks:
            lines.append("- 未完了：条件固有の表示・保存結果のブラウザー観測点は未登録。")
        for stage, file, marker in row.get("followups", []):
            if observation_summary is not None and not row.get("scope"):
                measured = next(
                    entry
                    for entry in observation_summary["rows"]
                    if (entry["condition"], entry["stage"], entry["file"], entry["marker"])
                    == (cid, stage, file, marker)
                )
                detail = measured["status"] + "・" + measured["measurement"] + "（実行範囲。検査式の結果ではない）"
            else:
                detail = "条件単独の実行結果なし"
            lines.append(f"- 追試観測点：工程 `{stage}`、`{file}`、`{marker}`（{detail}）")
        if row.get("scope"):
            lines.append(
                "- 隔離範囲：" + row["scope"] + f" [専用索引](native-guide-traceability.md#{cid.lower()})"
            )
        for key in ("guide_gap", "screen_gap"):
            if row.get(key):
                indexed = cid in registered or key == "guide_gap" and row.get("public_guide")
                lines.append(("- 補足：" if indexed else "- 未完了：") + row[key])
    lines.extend(["", "## 画像から条件への逆引き", "", "| 画像 | 受入条件 |", "| --- | --- |"])
    for shot in sorted(screens):
        ids = sorted(cid for cid, values in linked.items() if shot in values)
        lines.append(f"| {shot} | " + "、".join(f"[{cid}](#{cid.lower()})" for cid in ids) + " |")
    lines.extend(["", "## 画面操作対象外の条件", "", "| 受入条件 | 対象外の理由 |", "| --- | --- |"])
    for cid, reason in sorted(outside.items()):
        lines.append(f"| {cid}：{active[cid][1]} | {reason} |")
    save(out / "guide-traceability.md", lines)
