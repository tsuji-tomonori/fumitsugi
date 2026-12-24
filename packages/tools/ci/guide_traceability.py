"""全受入条件と役割・画面・案内・ブラウザー証跡を相互に照合する。"""

import json
import re
from collections import defaultdict
from pathlib import Path

from packages.frontend.src.web_app.guide import GUIDES, PUBLIC_GUIDES
from packages.frontend.src.web_app.navigation import PATHS, address, menu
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


def browser_sources():
    """実際のブラウザー工程が読み込む静的なローカル試験モジュール。"""
    result = {}
    for stage, (entry, *_) in COMMANDS.items():
        files = {}
        pending = [Path(entry)]
        while pending:
            file = pending.pop()
            if file in files:
                continue
            source = file.read_text(encoding="utf-8")
            files[file] = source
            pending.extend(
                file.parent / name for name in re.findall(r"""require\(["'](\./[^"'\n]+\.cjs)["']\)""", source)
            )
        result[stage] = files
    return result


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
        ("リンク", "下書きを保存", "自分の作業を読み込む"),
    ),
    (
        "166-writer-link-reloaded-mobile",
        "UI-053",
        "writer",
        "workspace",
        "editor_external_link166.cjs",
        "[guide-166-writer-link-reloaded-mobile]",
        ("リンク", "下書きを保存", "自分の作業を読み込む"),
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
        portal = "\n".join(stage_sources.values())
        if (
            shot not in screens
            or guides[shot][:2] != (role, page)
            or address(page) != route
            or cid not in user
            or not any(location[:2] == [role_ids[role], PATHS[page]] for location in user[cid]["locations"])
            or not re.search(
                r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"'
                + re.escape(shot)
                + r'"\s*,',
                portal,
            )
        ):
            raise ValueError(f"操作ガイドの画面・役割・条件・実行箇所が一致しません。{shot}")
        for label in re.findall(r"「([^」]+)」", guides[shot][2]):
            if not any(f'"{label}"' in source for source in stage_sources.values()):
                raise ValueError(f"操作案内の操作名をブラウザー試験で確認できません。{shot}: {label}")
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
            or not any("captureOn(" in source and f'"{shot}"' in source for source in sources["portal"].values())
        ):
            raise ValueError(f"公開ログイン手順の画面・条件・実行箇所が一致しません。{shot}")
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
    from packages.tools.testing.evidence import item_name

    report = load(out / "condition-results.json")
    rows = report["conditions"]
    if report["source"] != source or not set(active) <= rows.keys():
        raise ValueError("条件別の受入結果の版または登録が不一致です。")
    result = {}
    for cid, (node, _) in active.items():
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
                or not (out / path).is_file()
            ):
                raise ValueError(f"検査結果への対応が不正です。{cid}")
            seen.add(case["node"])
            paths.append(path)
        result[cid] = paths
    return result


def write(out, requirements, *, verify=False):
    active, manifest, screens, guides, linked, routes = validate(requirements)
    user, outside = manifest["user"], manifest["outside"]
    evidence = {}
    if verify:
        from packages.tools.ci.provenance import identity

        source = identity()
        verify_browser(out, screens, source)
        evidence = condition_items(out, active, source)
        status = f"検証元: `{source['sha']}`／実行ID: `{source['run']}`。全ブラウザー工程成功。"
    else:
        status = "設計の生成のみ。実行結果と画像は未確認。"
    from packages.tools.ci.native_guide_index import write as write_native_guide

    write_native_guide(out, user, source=source if verify else None)
    missing_screens = sum(not row["screens"] for row in user.values())
    missing_guides = sum(not (row["guide"] or row.get("public_guide")) for row in user.values())
    public_guides = sum(bool(row.get("public_guide")) for row in user.values())
    isolated = sum(bool(row.get("scope")) for row in user.values())
    normal = {cid: row for cid, row in user.items() if not row.get("scope")}
    missing_checks = {cid for cid, row in normal.items() if not row.get("followups")}
    # 不足が残る限り、画面や通常案内の完全網羅と表示しない。
    completeness = "未完了" if missing_screens or missing_guides else "登録完了（操作別の意味的な保証は別途確認）"
    lines = [
        "# 受入条件と役割別の操作ガイド・画面追試",
        "",
        f"全{len(active)}条件：利用者向け{len(user)}、画面操作対象外{len(outside)}。",
        f"条件ID付き画面証跡 {len(user) - missing_screens}/{len(user)}、通常ガイド手順 {len(user) - missing_guides - public_guides}/{len(user)}、公開ログイン手順 {public_guides}条件。",
        "条件別の画面対応は全条件の操作・保存・権限境界の合格を意味しません。",
        "画像のない条件を合格扱いせず、実行工程の成功と個別の画面・検査結果を区別します。",
        f"通常利用者向け{len(normal)}条件・隔離案内{isolated}条件。個別ブラウザー観測点：{len(normal) - len(missing_checks)}/{len(normal)}条件。",
        f"個別ブラウザー観測点未登録：{len(missing_checks)}条件。画像・受入試験だけでは条件ごとの表示・保存・権限境界の全実測を保証しません。",
        "[本番OFFのネイティブ表・共同OFFの隔離操作索引](native-guide-traceability.md)（通常案内の件数に含めない）。",
        f"案内・画面の登録網羅：{completeness}。",
        status,
        "",
        "## 役割別の全画面索引",
    ]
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
            lines.append(f"- 追試観測点：工程 `{stage}`、`{file}`、`{marker}`（条件単独の実行結果なし）")
        if row.get("scope"):
            lines.append(
                "- 隔離範囲：" + row["scope"] + f" [専用索引](native-guide-traceability.md#{cid.lower()})"
            )
        for key in ("guide_gap", "screen_gap"):
            if row.get(key):
                lines.append(
                    ("- 補足：" if key == "guide_gap" and row.get("public_guide") else "- 未完了：") + row[key]
                )
    lines.extend(["", "## 画像から条件への逆引き", "", "| 画像 | 受入条件 |", "| --- | --- |"])
    for shot in sorted(screens):
        ids = sorted(cid for cid, values in linked.items() if shot in values)
        lines.append(f"| {shot} | " + "、".join(f"[{cid}](#{cid.lower()})" for cid in ids) + " |")
    lines.extend(["", "## 画面操作対象外の条件", "", "| 受入条件 | 対象外の理由 |", "| --- | --- |"])
    for cid, reason in sorted(outside.items()):
        lines.append(f"| {cid}：{active[cid][1]} | {reason} |")
    save(out / "guide-traceability.md", lines)
