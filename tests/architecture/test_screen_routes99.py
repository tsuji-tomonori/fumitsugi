"""画面ソース・API・認可・保存先の対応を欠落させない。"""

import ast
import copy
import shutil

from packages.backend.src.api import app
from packages.tools.testing.screen_routes import (
    DETAIL,
    DETAIL_TRIGGER,
    NON_SCREEN,
    ROOT,
    SourceContracts,
    control_context,
    inventory,
    local_request_bindings,
    report_rows,
)


def test_screen_route_inventory(tmp_path, expected_error, monkeypatch):
    """OpenAPIの経路を画面起点または明示された非画面用途に分類し、実通信未観測を区別する。"""
    spec = app.openapi()
    _assert_reader_ui_actions(tmp_path, spec, expected_error)
    routes = {
        (method.upper(), path)
        for path, methods in spec["paths"].items()
        for method, op in methods.items()
        if "operationId" in op
    }
    rows = inventory(spec)
    assert {(row[4], row[5]) for row in rows} | set(NON_SCREEN) == routes
    assert {(row[4], row[5]) for row in rows}.isdisjoint(NON_SCREEN)
    assert all(row[7] == spec["paths"][row[5]][row[4].lower()]["x-fumitsugi-permission"] for row in rows)
    assert any(row[4:6] == ("GET", "/api/catalog") and row[1] == "画面遷移時の自動読込" for row in rows)
    assert {
        row[5]
        for row in rows
        if row[0] == "文書"
        and "会話の引用版を再認可" in row[1]
        and row[3] == "recheck_reader_citations"
        and row[4] == "GET"
    } == {"/api/catalog", "/api/documents"}
    assert any(row[4:6] == ("GET", "/api/audit-records") and "手動検索" in row[1] for row in rows)
    assert any(
        row[0] == "編集・承認"
        and "固定版" in row[1]
        and row[3] == "show_archived_version"
        and row[4:6] == ("GET", "/api/documents/{key}/versions/{revision}")
        for row in rows
    )
    assert any(
        row[0] == "組織"
        and row[1] == "本人の確認済み連絡先を手動読込"
        and row[3] == "load_profile_contact"
        and row[4:6] == ("GET", "/api/profile")
        for row in rows
    )
    assert any(
        row[0] == "編集・承認" and row[4:6] == ("PUT", "/api/documents/{key}/personal-draft") for row in rows
    )
    assert any(
        row[0] == "文書"
        and "固定版を再認可" in row[1]
        and row[3] == "fresh"
        and row[4:6] == ("GET", "/api/documents/{key}")
        for row in rows
    )
    detail = [row for row in rows if row[3] == "visit.load_detail"]
    assert len(detail) == 2
    assert {row[5] for row in detail} == DETAIL
    assert all(row[0:2] == ("編集・承認", DETAIL_TRIGGER) and row[4] == "GET" for row in detail)
    assert any(row[5] == "/api/documents/{key}/personal-draft" and "personal" in row[8] for row in detail)
    assert any(row[5] == "/api/documents/{key}" and "view" in row[8] for row in detail)
    assert "画面遷移時の自動読込" in DETAIL_TRIGGER and "同じ文書" in DETAIL_TRIGGER
    assert any(
        row[0] == "編集・承認"
        and "確定後は再送しない" in row[1]
        and row[3] == "created_document"
        and row[4:6] == ("POST", "/api/documents")
        for row in rows
    )
    output = "\n".join(report_rows(spec, [["workspace", "PUT", "/api/documents/{key}/personal-draft", 200, []]]))
    assert "workspace:200" in output and "未実行・画面通信記録なし" in output
    assert "従来の運営問い合わせ受信API" in output
    unclassified = "\n".join(
        report_rows(
            spec, [["initial", "POST", "/api/answers", 200, []], ["fixture", "GET", "/api/catalog", 200, []]]
        )
    )
    assert "画面起点が明示された成功通信：0/" in unclassified
    assert "initial:200" not in unclassified and "fixture:200" not in unclassified
    operation = copy.deepcopy(spec["paths"]["/api/me"]["get"])
    altered = copy.deepcopy(spec)
    altered["paths"]["/api/unmapped"] = {"get": operation}
    with expected_error(ValueError):
        inventory(altered)
    altered = copy.deepcopy(spec)
    del altered["paths"]["/api/inquiries"]["get"]["x-fumitsugi-permission"]
    with expected_error(ValueError):
        inventory(altered)

    root = tmp_path / "web_app"
    shutil.copytree(ROOT, root)
    source = root / "attachment_download.py"
    original = source.read_text()
    source.write_text(original.replace("documents/{key}/attachments/", "documents/{key}/wrong/"))
    with expected_error(ValueError):
        inventory(spec, root)
    source.write_text(original)
    source = root / "reader_ai.py"
    original = source.read_text()
    source.write_text(original.replace('request("answers",', 'request("unregistered",'))
    with expected_error(ValueError):
        inventory(spec, root)
    source.write_text(original)
    source = root / "ui.py"
    original = source.read_text()
    source.write_text(original.replace('request("documents/" + key + "/personal-draft")', 'request("groups")'))
    with expected_error(ValueError):
        inventory(spec, root)
    source.write_text(
        original.replace("async def load_detail(destination):", "async def unregistered_detail(destination):")
    )
    with expected_error(ValueError):
        inventory(spec, root)
    source.write_text(original)
    # 直接のAST呼出しでも、正常側・例外側とローカル引数代入を独立した期待値と照合する。
    # 実ソース全体を走査する試験とは別に、collector自身の入力/出力境界を確認する。
    fixture = ast.parse(
        "async def sample():\n"
        '    body = {"kind": "before"}\n'
        '    body["kind"] = "after"\n'
        "    try:\n"
        '        result = await request("profile?contact=true", "PUT", body)\n'
        "    except ValueError as failure:\n"
        '        result = await request("profile?contact=false")\n'
    )
    function = fixture.body[0]
    attempt = function.body[2]
    passed, failed = attempt.body[0], attempt.handlers[0].body[0]
    for statement, branch, expected_guard, expected_bindings, expected_args in (
        (
            passed,
            [attempt],
            [["Try", "body"]],
            ["body = {'kind': 'before'}", "body['kind'] = 'after'"],
            ["'profile?contact=true'", "'PUT'", "body", "False", "None", "False"],
        ),
        (
            failed,
            [attempt, attempt.handlers[0]],
            [["Try", "handlers"], ["except", "ValueError", "failure"]],
            [],
            ["'profile?contact=false'", "'GET'", "None", "False", "None", "False"],
        ),
    ):
        request = statement.value.value
        parents = [fixture, function, *branch, statement, statement.value]
        assert control_context(parents, request) == expected_guard
        assert local_request_bindings(parents, request) == expected_bindings
        collector = SourceContracts("sample.py", "sample", fixture)
        collector.parents = parents
        collector.stack = ["sample"]
        SourceContracts.visit_Call(collector, request)
        assert collector.contracts == [[expected_args, expected_guard, expected_bindings]]
        assert len(collector.raw_requests) == 1
    _check_manual_operation_inventory(spec, rows, root, tmp_path, expected_error, monkeypatch)


def _check_manual_operation_inventory(spec, rows, root, tmp_path, expected_error, monkeypatch):
    from collections import Counter
    from pathlib import Path

    from packages.tools.ci import guide_traceability as guide
    from packages.tools.testing import inquiry_actions99 as inquiry
    from packages.tools.testing import screen_routes as screen

    legacy_rows = rows
    rows = inventory(spec, source_contract=True)
    assert [row[:10] for row in rows] == legacy_rows
    declared = guide.load(screen.MANUAL_MAP)
    checked = screen.validate_manual_operations(rows)
    assert checked == declared
    assert len(rows) == 81 and len(declared) == 71
    assert Counter(entry["status"] for entry in declared.values()) == {
        "dedicated": 11,
        "shared": 3,
        "support": 3,
        "pending": 37,
        "automatic": 17,
    }
    assert sum(len(row["calls"]) for row in declared.values()) == len(rows)
    assert len(screen.MANUAL_BASELINE) == 54
    report = "\n".join(screen.manual_report_rows(rows))
    assert "手動操作に伴う通信起点：54種類" in report
    assert "未確認 37" in report and "無通信操作" in report
    assert "独立手順対象外（補助通信）" in report and "独立手順対象外（自動読込）" in report
    assert "100-inquiry-reader-complete" in report and "（共通元：app.audit_download" in report
    assert "[manual-citation-version-read]" in report and "（共通元：ui.public_document" in report
    assert "[manual-question-fallback-shown]" in report and "[structured-quote-attachment]" in report
    assert "全役割・全分岐・実行合格を意味しない" in report
    assert "全データフロー" in report and "PRベース" in report

    # 行番号に依存しない。同一操作に新たな実API呼出を足すと未登録を拒否する。
    path = root / "app.py"
    original = path.read_text()
    path.write_text("\n" + original)
    assert screen.manual_operations(inventory(spec, root, source_contract=True)) == screen.manual_operations(rows)
    path.write_text(
        original.replace(
            "async def ask():", 'async def ask():\n    await request("answers", "POST", {"query": "合成"})'
        )
    )
    with expected_error(ValueError, match="通信起点・分岐・案内区分"):
        screen.validate_manual_operations(inventory(spec, root, source_contract=True), declared)
    path.write_text(original.replace("async def ask():", 'async def ask():\n    await request("groups")'))
    augmented = inventory(spec, root, source_contract=True)
    with expected_error(ValueError, match="app.ask GET /api/groups"):
        screen.validate_manual_operations(augmented, declared)

    def register(actual):
        # 新起点を明示的に未確認登録することは許可する。合格扱いには昇格しない。
        return {
            key: {"calls": calls, "status": screen.manual_status(key)}
            for key, calls in screen.manual_operations(actual).items()
        }

    augmented_map = register(augmented)
    assert (
        screen.validate_manual_operations(augmented, augmented_map)["app.ask GET /api/groups"]["status"]
        == "pending"
    )
    # 古い起点を消し、同時に台帳も更新し、新起点を登録しても独立保持基準で拒否する。
    workspace = root / "workspace.py"
    old_workspace = workspace.read_text()
    old = 'state["change_preview"] = (command, await request("organization-changes/preview", "POST", command))'
    assert old in old_workspace
    workspace.write_text(old_workspace.replace(old, 'state["change_preview"] = None'))
    replaced = inventory(spec, root, source_contract=True)
    assert len(replaced) == len(rows)
    assert len(register(replaced)) == len(declared)
    with expected_error(ValueError, match="既存の手動通信起点または分岐.*workspace.commit_admin_change"):
        screen.validate_manual_operations(replaced, register(replaced))
    workspace.write_text(old_workspace)
    path.write_text(original)

    # 同一pathのraw query・body・追加引数・実操作guard・例外文脈を固定する。
    def rejects_contract(path, original_text, changed):
        path.write_text(changed)

        def without_line(values):
            return sorted((*r[:2], r[2].rsplit(":", 1)[0], *r[3:]) for r in values)

        assert without_line(inventory(spec, root)) == without_line(legacy_rows)  # 旧API在庫では同じ意味に見える
        enriched = inventory(spec, root, source_contract=True)
        with expected_error(ValueError, match="通信引数・操作起点・制御文脈"):
            screen.validate_manual_operations(enriched, register(enriched))
        path.write_text(original_text)

    contact = 'request("profile?contact=true")'
    assert contact in old_workspace
    for changed in (
        'request("profile?contact=false")',
        'request("profile?contact=true&other=1")',
        'request("profile?contact=true", fresh=True)',
    ):
        rejects_contract(workspace, old_workspace, old_workspace.replace(contact, changed))
    equivalent = 'request(path="profile?contact=true", method="GET", data=None, binary=False, answer_proof=None, fresh=False)'
    workspace.write_text(old_workspace.replace(contact, equivalent))
    assert screen.validate_manual_operations(inventory(spec, root, source_contract=True), declared) == declared
    workspace.write_text(old_workspace)
    button = 'button("確認済みの連絡先を確認", load_profile_contact, element_id="profile-contact")'
    assert button in old_workspace
    workspace.write_text(
        old_workspace.replace(button, button.replace("element_id=", 'style="primary", element_id='))
    )
    assert screen.validate_manual_operations(inventory(spec, root, source_contract=True), declared) == declared
    workspace.write_text(old_workspace)
    rejects_contract(
        workspace,
        old_workspace,
        old_workspace.replace(
            'if profile := state.get("profile"):', 'if (profile := state.get("profile")) and state["me"]["admin"]:'
        ),
    )
    rejects_contract(
        path,
        original,
        original.replace(
            'request("answers", "POST", {"query": query})', 'request("answers", "POST", {"query": "改変"})', 1
        ),
    )
    old = 'state["inquiries"] = await request("inquiry-threads")'
    assert original.count(old) >= 2
    # GETを正常後の同じ分岐に二度置く。旧の同一fingerprint×2を保っても例外側が消えたことを拒否。
    moved = original.replace(old, 'state["inquiries"] = []', 1).replace(
        "        " + old + "\n    except Exception:",
        "        " + old + "\n        " + old + "\n    except Exception:",
        1,
    )
    # 行変更だけを正規化して古い在庫の意味の一致を確かめる。
    path.write_text(moved)
    assert (
        screen.manual_operations(inventory(spec, root, source_contract=True))[
            "app.update_ticket GET /api/inquiry-threads"
        ][0][:6]
        == declared["app.update_ticket GET /api/inquiry-threads"]["calls"][0][:6]
    )
    altered = inventory(spec, root, source_contract=True)
    assert len(altered) == len(rows)
    assert [
        call[:6] for call in screen.manual_operations(altered)["app.update_ticket GET /api/inquiry-threads"]
    ] == [call[:6] for call in declared["app.update_ticket GET /api/inquiry-threads"]["calls"]]
    with expected_error(ValueError, match="制御文脈が変化"):
        screen.validate_manual_operations(altered, register(altered))
    path.write_text(original)
    # 旧routes_forに現れない別名・名前の再束縛を、直接呼出しとは扱わない。
    path.write_text(
        original.replace("async def ask():", 'async def ask():\n    alias=request\n    await alias("groups")')
    )
    assert screen.manual_operations(rows)  # 旧在庫と別の検査
    assert len(inventory(spec, root)) == len(legacy_rows)
    with expected_error(ValueError, match="別名・非呼出し参照"):
        inventory(spec, root, source_contract=True)
    path.write_text(original)

    # raw bodyが変数でも、直接ローカル代入の意味差は静的候補として保持する。
    rejects_contract(
        path,
        original,
        original.replace(
            'command = {"action": action, "expected": row["generation"]}',
            'command = {"action": "確認", "expected": row["generation"]}',
        ),
    )
    session_file = root / "session.py"
    old_session = session_file.read_text()
    session_file.write_text(old_session.replace("fresh=False):", "fresh=True):", 1))
    assert inventory(spec, root) == legacy_rows
    with expected_error(ValueError, match="実シグネチャ"):
        inventory(spec, root, source_contract=True)
    session_file.write_text(old_session)
    # 星・重複・パスなし、別名の明示再束縛はfail closed。
    import ast

    for expression in (
        "request(*args)",
        'request("profile", unknown=True)',
        'request("profile", data=None, data={})',
        "request()",
    ):
        with expected_error(ValueError, match="request の"):
            screen.request_binding(ast.parse(expression, mode="eval").body)
    for extra in (
        "import session as alias",
        "from session import request as alias",
        "def another(request): pass",
        "def request(): pass",
        "class request: pass",
        "request = None",
        "def another():\n    global request",
        "from unrelated.session import request",
        "if True:\n    from session import request",
        "def another():\n    from session import request",
        "from session import request",
        "from session import *",
        "import unrelated as request",
        "try: pass\nexcept Exception as request: pass",
        "match obj:\n    case request:\n        pass",
        "match obj:\n    case [*request]:\n        pass",
        "match obj:\n    case {**request}:\n        pass",
    ):
        path.write_text(original + "\n" + extra + "\n")
        with expected_error(ValueError, match="request"):
            inventory(spec, root, source_contract=True)
    path.write_text(original)

    # 同じ起点の複数箇所も、一方の分岐を台帳ごと消せない。
    old = 'state["inquiries"] = await request("inquiry-threads")'
    assert original.count(old) >= 2
    path.write_text(original.replace(old, 'state["inquiries"] = []', 1))
    reduced = inventory(spec, root, source_contract=True)
    with expected_error(ValueError, match="既存の手動通信起点または分岐.*app.update_ticket"):
        screen.validate_manual_operations(reduced, register(reduced))
    path.write_text(original)

    bad = copy.deepcopy(declared)
    bad.pop("app.ask POST /api/answers")
    bad["unused.fake GET /api/groups"] = declared["app.ask POST /api/answers"]
    with expected_error(ValueError, match="欠落・余剰"):
        screen.validate_manual_operations(rows, bad)
    for status in ("dedicated", "shared", "support", "automatic"):
        bad = copy.deepcopy(declared)
        bad["app.open_messages GET /api/messages"]["status"] = status
        with expected_error(ValueError, match="案内区分"):
            screen.validate_manual_operations(rows, bad)
    bad = copy.deepcopy(declared)
    bad["app.ask POST /api/answers"]["calls"].append(bad["app.ask POST /api/answers"]["calls"][0])
    with expected_error(ValueError, match="案内区分"):
        screen.validate_manual_operations(rows, bad)
    duplicate = tmp_path / "manual-duplicate.json"
    duplicate.write_text('{"same": {}, "same": {}}')
    with monkeypatch.context() as context:
        context.setattr(screen, "MANUAL_MAP", duplicate)
        with expected_error(ValueError, match="重複"):
            screen.validate_manual_operations(rows)

    manifest = guide.load(guide.MAP)
    steps_path = Path("tests/e2e/guide_followups.json")
    steps = guide.load(steps_path)
    sources = guide.browser_sources()
    old_load = guide.load

    def try_maps(bad_manifest, bad_steps, bad_sources):
        with monkeypatch.context() as context:

            def load(path):
                if path == guide.MAP:
                    return bad_manifest
                if path == steps_path:
                    return bad_steps
                return old_load(path)

            context.setattr(guide, "load", load)
            context.setattr(guide, "browser_sources", lambda: bad_sources)
            with expected_error(ValueError, match="操作・役割・案内・実追試"):
                screen.validate_manual_operations(rows, declared)

    # 同じ画面でも実権限・条件・操作が異なる案内、markerだけの付替えを拒否する。
    guide_id = "100-profile-contact-open"
    for value in (
        ["閲覧する人"],
        ["管理者", "組織", "#/organization", "ACCESS-053"],
        ["閲覧する人", "組織", "#/organization", "UI-069"],
        ["閲覧する人", "文書", "#/documents", "ACCESS-053"],
    ):
        broken = copy.deepcopy(steps)
        broken[guide_id] = value
        try_maps(manifest, broken, sources)
    for field in ("guide", "screens", "locations", "followups"):
        broken = copy.deepcopy(manifest)
        broken["user"]["ACCESS-053"][field] = []
        try_maps(broken, steps, sources)
    proof = screen.MANUAL_GUIDE_LINKS["workspace.load_profile_contact GET /api/profile"]
    for text in (proof[3], proof[5]):
        broken = copy.deepcopy(sources)
        source = Path("tests/e2e/flows/profile_conflict111.cjs")
        broken["portal"][source] = broken["portal"][source].replace(text, "代替")
        try_maps(manifest, steps, broken)

    import json

    source = Path("tests/e2e/flows/profile_conflict111.cjs")
    for fake in ("/* " + proof[5] + " */", "const sample = " + json.dumps(proof[5]) + ";"):
        broken = copy.deepcopy(sources)
        original_source = broken["portal"][source]
        broken["portal"][source] = (
            original_source.replace(
                'searchParams.get("contact")==="true"', 'searchParams.get("contact")==="false"'
            )
            + "\n"
            + fake
        )
        try_maps(manifest, steps, broken)
    broken = copy.deepcopy(sources)
    broken["portal"][source] = broken["portal"][source].replace(proof[3], "別の確認") + "\n/* " + proof[3] + " */"
    try_maps(manifest, steps, broken)
    assert screen.js_anchor('read( "value" );', "read('value')")
    assert not screen.js_anchor('/* read("value") */', 'read("value")')
    assert not screen.js_anchor("const text = 'read(\"value\")';", 'read("value")')
    assert not screen.js_assertion_marker('const marker = "[proof]";', "[proof]")
    assert not screen.js_guide_capture('// guideCapture(page,"id", button);', "id")
    assert screen.js_guide_capture('await guideCapture(page,"id", button);', "id")

    for key, replacement in (
        (
            "app.audit_search GET /api/audit-records",
            screen.MANUAL_GUIDE_LINKS["app.audit_download POST /api/audit-export"][5],
        ),
        ("app.read_notice PUT /api/messages/{key}/read", 'wait(reporter,"GET","messages",200)'),
        (
            "ui.public_document GET /api/documents/{key}",
            screen.MANUAL_GUIDE_LINKS["reader_ai.ask_reader POST /api/answers"][5],
        ),
        (
            "attachment_download.fetch_attachment GET /api/documents/{key}/attachments/{name}",
            screen.MANUAL_GUIDE_LINKS["ui.public_document GET /api/documents/{key}"][5],
        ),
        (
            "workspace.settings PUT /api/documents/{key}/settings",
            screen.MANUAL_GUIDE_LINKS["workspace.change_publication POST /api/documents/{key}/publication"][5],
        ),
        (
            "workspace.personal_request PUT /api/documents/{key}/personal-draft",
            screen.MANUAL_GUIDE_LINKS["workspace.settings PUT /api/documents/{key}/settings"][5],
        ),
        (
            "workspace.change_publication POST /api/documents/{key}/publication",
            screen.MANUAL_GUIDE_LINKS["workspace.personal_request PUT /api/documents/{key}/personal-draft"][5],
        ),
    ):
        with monkeypatch.context() as context:
            current = screen.MANUAL_GUIDE_LINKS[key]
            context.setitem(screen.MANUAL_GUIDE_LINKS, key, (*current[:5], replacement, current[-1]))
            with expected_error(ValueError, match="実API操作が不一致"):
                screen.validate_manual_operations(rows, declared)

    shared = "app.audit_search GET /api/audit-records"
    for target in ("missing", "workspace.load_profile_contact GET /api/profile", shared):
        with monkeypatch.context() as context:
            context.setitem(screen.MANUAL_GUIDE_LINKS, shared, (*screen.MANUAL_GUIDE_LINKS[shared][:-1], target))
            with expected_error(ValueError, match="共通案内の元操作"):
                screen.validate_manual_operations(rows, declared)
    with monkeypatch.context() as context:
        context.setitem(screen.SUPPORT_OPERATIONS, "missing GET /api/profile", "不明な操作")
        with expected_error(ValueError, match="既存起点が失われました"):
            screen.validate_manual_operations(rows, declared)
    with monkeypatch.context() as context:
        context.setitem(inquiry.SCREENS, "inquiry-confirm332", "workspace")
        with expected_error(ValueError, match="通信区間が一致しません"):
            screen.validate_manual_operations(rows, declared)
    with monkeypatch.context() as context:
        context.setitem(inquiry.ACTIONS, "inquiry-confirm332", Counter())
        with expected_error(ValueError, match="通信区間が一致しません"):
            screen.validate_manual_operations(rows, declared)


def _assert_reader_ui_actions(tmp_path, spec, expected_error):
    from collections import Counter
    from pathlib import Path

    from packages.tools.ci import guide_traceability as guide
    from packages.tools.testing import reader_ui_inventory100 as ui_actions
    from packages.tools.testing.screen_routes import manual_operations

    ledger = ui_actions.validate()
    assert ledger == ui_actions.declared()
    report = ui_actions.scope_report(ledger)
    assert report["call_sites"] == 265 and report["not_feature_count"] is True
    assert report["execution_verified"] is False
    assert any("外部JS/CSS" in limit and "対象外・未証明" in limit for limit in report["scope"])
    assert any("動的タグ" in limit and "未確認" in limit for limit in report["scope"])
    assert Counter(row["status"] for row in ledger.values()) == {
        "未確認委譲": 114,
        "明示非操作": 74,
        "未確認操作": 73,
        "案内・実結果の静的対応": 2,
        "未確認動的": 2,
    }
    copied = tmp_path / "reader_ui_sources"
    shutil.copytree(ROOT, copied)
    current = manual_operations(inventory(spec, ROOT, source_contract=True))
    manifest_before = guide.MAP.read_bytes()
    steps_path = Path("tests/e2e/guide_followups.json")
    steps_before = steps_path.read_bytes()
    path = copied / "app.py"
    original = path.read_text()
    anchor = 'button("文書名とリンクをコピー", copy_link, view["title"], "文書", view["document"])'
    # 同じ画面・同じHTTP呼出・同じ条件と案内で、無通信業務操作を足す負例。
    for addition in (
        'button("案件番号を共有", copy_link, view["title"], "文書", view["document"])',
        't.button("共有結果を確認", on_click=lambda _: window.navigator.clipboard.writeText("合成"))',
        'getattr(t, "button")("動的な共有操作", **{"on_click": lambda _: copy_link})',
        'document.addEventListener("copy", lambda _: copy_link)',
        anchor,
    ):
        path.write_text(original.replace(anchor, anchor + "\n            " + addition))
        assert manual_operations(inventory(spec, copied, source_contract=True)) == current
        assert guide.MAP.read_bytes() == manifest_before and steps_path.read_bytes() == steps_before
        with expected_error(ValueError, match="UI action 未登録・脱落・文脈差分"):
            ui_actions.validate(copied)
    # 同一のcopy操作でも権限条件の変更や消失を検知する。
    path.write_text(original.replace(anchor, 'if state["me"]["admin"]:\n                ' + anchor))
    assert manual_operations(inventory(spec, copied, source_contract=True)) == current
    with expected_error(ValueError, match="UI action 未登録・脱落・文脈差分"):
        ui_actions.validate(copied)
    path.write_text(original.replace(anchor, "pass"))
    with expected_error(ValueError, match="UI action 未登録・脱落・文脈差分"):
        ui_actions.validate(copied)
    path.write_text(original)
    # clipboard側の実効果を別手続にすり替えたら同じ案内でも拒否する。
    effect = copied / "ui.py"
    old = effect.read_text()
    effect.write_text(old.replace("await window.navigator.clipboard.writeText(text)", "await other_copy(text)"))
    with expected_error(ValueError, match="UI action 未登録・脱落・文脈差分"):
        ui_actions.validate(copied)
    effect.write_text(old)
    source = guide.browser_sources()["portal"][Path(ui_actions.COPY_GUIDE["source"])]
    for expected in (*ui_actions.COPY_GUIDE["result"][2:], ui_actions.COPY_GUIDE["capture"]):
        # 断片をコメントとして残しても意味assertの実コードとは見なさない。
        replacement = "/* " + expected + " */"
        with expected_error(ValueError, match="共有コピーの案内・具体的実結果assert不一致"):
            ui_actions.validate(source=source.replace(expected, replacement))
    steps = guide.load(steps_path)
    steps["100-share-link"][0] = "管理者"
    with expected_error(ValueError, match="共有コピーの案内・具体的実結果assert不一致"):
        ui_actions.validate(steps=steps)
    assert ui_actions.validate(copied) == ledger


def test_reader_action_receipt(expected_error):
    """閲覧操作の許可・失効後の拒否を同一版の取得、実SQL、確定行に結び付け、欠測・誤更新・漏えいを拒否する。"""
    from hashlib import sha256

    from packages.tools.testing.reader_actions99 import (
        ACTIONS,
        QUERY,
        checked_reader_actions,
        query_shape,
        report_rows,
    )

    assert query_shape("workspace=false&revision=" + "a" * 32) == QUERY
    for invalid in (
        "workspace=true&revision=" + "a" * 32,
        "workspace=false",
        "workspace=false&revision=bad",
        "workspace=false&revision=" + "a" * 32 + "&revision=" + "b" * 32,
    ):
        with expected_error(ValueError):
            query_shape(invalid)
    core = ["SELECT access", "SELECT doc", "SELECT governance", "SELECT group", "SELECT policy"]
    old, new = "a" * 32, "b" * 32
    versions = {
        "attachment-allowed": (old, old, b"abc"),
        "attachment-stale-version": (old, new, None),
        "attachment-current-version": (new, new, b"xyz"),
        "attachment-revoked": (new, new, None),
    }
    checks, events = [], []
    for action, rows in ACTIONS.items():
        [request] = list(rows.elements())
        allowed = action in {"attachment-allowed", "attachment-current-version"}
        revision, published, payload = versions[action]
        checks.append(
            {
                "action": action,
                "requests": [list(request)],
                "storage_checked": True,
                "revision_matched": True,
                "download_count": int(allowed),
                "delta": ["C audit", "C audit-trace"] if allowed else [],
                "revision": revision,
                "published_revision": published,
                "attachment_sha256": sha256(payload).hexdigest() if payload is not None else None,
            }
        )
        events.append(
            [
                "documents",
                *request[:3],
                core
                + (["SELECT rev"] if allowed or action == "attachment-stale-version" else [])
                + (["INSERT audit", "INSERT audit-trace"] if allowed else []),
                action,
                request[3],
            ]
        )
    checked_reader_actions(events, checks)
    output = "\n".join(report_rows(events, checks))
    assert "404|0件・本文漏えいなし" in output and "200|1件・内容一致" in output
    for change in (
        lambda value: value.pop(),
        lambda value: value.append(value[0]),
        lambda value: value[0][4].remove("SELECT access"),
        lambda value: value[0][4].remove("INSERT audit-trace"),
        lambda value: value[1][4].append("UPDATE access"),
        lambda value: value[1][4].remove("SELECT rev"),
        lambda value: value[1][4].append("INSERT audit"),
        lambda value: value[0].__setitem__(0, "workspace"),
        lambda value: value[1].__setitem__(3, 200),
    ):
        altered = copy.deepcopy(events)
        change(altered)
        with expected_error(ValueError):
            checked_reader_actions(altered, checks)
    for field, value in (
        ("download_count", 1),
        ("storage_checked", False),
        ("revision_matched", False),
        ("delta", ["U doc"]),
        ("revision", new),
        ("published_revision", old),
        ("attachment_sha256", sha256(b"abc").hexdigest()),
    ):
        altered = copy.deepcopy(checks)
        altered[1][field] = value
        with expected_error(ValueError):
            checked_reader_actions(events, altered)


def test_admin_action_receipt(expected_error):
    """管理・公開・通知の実通信と確定物理行、原本、外部境界を照合し、欠測・余分な更新・取消後の送信を拒否する。"""
    from urllib.parse import urlencode

    from packages.tools.testing.admin_actions99 import (
        ACTIONS,
        DELTA,
        DELTA_FENCE,
        FENCES,
        REQUIRED_READS,
        SCREENS,
        WRITES,
        checked_admin_actions,
        query_shape,
        report_rows,
    )

    assert query_shape("document=" + "a" * 32 + "&page=1&limit=20") == "document=<document>&page=1&limit=20"
    assert (
        query_shape(urlencode(dict(document="a" * 32, as_of="2026-12-25T00:00:00+00:00", snapshot="b" * 64)))
        == "document=<document>&as_of=<time>&snapshot=<snapshot>"
    )
    assert query_shape("workspace=true") == "workspace=true"
    assert query_shape("catalog=true") == "catalog=true"
    with expected_error(ValueError):
        query_shape("document=" + "a" * 32)
    with expected_error(ValueError):
        query_shape("document=incorrect")
    checks, events = [], []
    for action, records in ACTIONS.items():
        requests = list(records.elements())
        expected_delta = DELTA.get(action, set()) | (
            DELTA_FENCE if action in ("publication-stop", "document-settings") else set()
        )
        checks.append(
            {
                "action": action,
                "requests": [list(row) for row in requests],
                "storage_checked": True,
                "objects_unchanged": True,
                "delta": sorted(expected_delta),
                "invocations": 1 if action in ("invitation", "invitation-conflict") else 0,
            }
        )
        for request in requests:
            queries = set(REQUIRED_READS.get(action, set()))
            if request[0] != "GET" or action == "archive-view":
                queries |= WRITES.get(action, set()) | (
                    FENCES if action in ("publication-stop", "document-settings") else set()
                )
            events.append([SCREENS[action], *request[:3], sorted(queries), action, request[3]])
    checked_admin_actions(events, checks)
    output = "\n".join(report_rows(events, checks))
    assert "招待は合成Lambda応答境界だけを置換" in output
    assert "古い組織設定の保存拒否" in output
    for change in (
        lambda rows: rows.pop(),
        lambda rows: rows.append(rows[0]),
        lambda rows: next(r for r in rows if r[5] == "bulletin-preview")[4].append("INSERT bulletin"),
        lambda rows: next(r for r in rows if r[5] == "invitation" and r[1] == "POST")[4].remove("INSERT profile"),
        lambda rows: next(r for r in rows if r[5] == "versions-view")[4].remove("SELECT audit"),
        lambda rows: next(r for r in rows if r[5] == "archive-view")[4].remove("INSERT audit"),
        lambda rows: next(r for r in rows if r[5] == "archive-view")[4].append("UPDATE doc"),
        lambda rows: next(r for r in rows if r[5] == "audit-search")[4].remove("SELECT audit"),
        lambda rows: next(r for r in rows if r[5] == "group-settings" and r[1] == "PUT")[4].append("UPDATE doc"),
        lambda rows: rows[0].__setitem__(0, "notices"),
        lambda rows: rows.append(
            [
                "workspace",
                "POST",
                "/api/documents/{key}/publication",
                200,
                ["UPDATE doc"],
                "publication-cancel",
                "",
            ]
        ),
    ):
        bad = copy.deepcopy(events)
        change(bad)
        with expected_error(ValueError):
            checked_admin_actions(bad, checks)
    for key, value in (
        ("storage_checked", False),
        ("objects_unchanged", False),
        ("invocations", 2),
        ("delta", ["C profile", "C profile"]),
        ("delta", ["U doc"]),
    ):
        bad = copy.deepcopy(checks)
        next(r for r in bad if r["action"] == "invitation")[key] = value
        with expected_error(ValueError):
            checked_admin_actions(events, bad)


def test_reader_journey_receipt(expected_error):
    """検索・本文・質問引用・個人棚の全通信と版・確定行を照合し、古い引用の取得や別対象の更新を拒否する。"""
    from packages.tools.testing.reader_journey99 import (
        ACTIONS,
        QUESTION_ACTIONS,
        checked_actions,
        expected_delta,
        expected_writes,
        query_shape,
        report_rows,
        required_reads,
        screen_for,
    )

    assert query_shape("references=" + "a" * 32) == "references=<document>"
    assert query_shape("revision=" + "b" * 32) == "revision=<revision>"
    assert query_shape("source=%E6%A4%9C%E7%B4%A2") == "source=検索"
    assert query_shape("number=1&metadata=&space=" + "a" * 32) == "number=1&metadata=&space=<group>"
    for invalid in (
        "references=x",
        "revision=" + "a" * 32 + "&revision=" + "b" * 32,
        "workspace=true",
        "kind=他人",
        "number=2&metadata=&space=" + "a" * 32,
        "number=1&metadata=x&space=" + "a" * 32,
        "number=1&metadata=&space=x",
        "number=1&metadata=&space=" + "a" * 32 + "&space=" + "b" * 32,
    ):
        with expected_error(ValueError):
            query_shape(invalid)
    checks, events = [], []
    for action, requests in ACTIONS.items():
        checks.append(
            dict(
                action=action,
                requests=[list(row) for row in requests.elements()],
                storage_checked=True,
                objects_unchanged=True,
                delta=expected_delta(action),
                revision_matched=True,
            )
        )
        if action in QUESTION_ACTIONS:
            active, outcome = QUESTION_ACTIONS[action]
            checks[-1]["question_scope"] = dict(
                actor="reader", document="a" * 32, revision="b" * 32, membership_active=active, outcome=outcome
            )
        for row in requests.elements():
            events.append(
                [
                    screen_for(action),
                    *row[:3],
                    sorted(required_reads(row) | expected_writes(action, row)),
                    action,
                    row[3],
                ]
            )
    checked_actions(events, checks)
    output = "\n".join(report_rows(events, checks))
    assert "最終承認後に旧引用を拒否" in output
    assert "質問画面の横断質問：所属喪失後の同じ質問は根拠不足" in output
    for change in (
        lambda rows: rows.pop(),
        lambda rows: rows.append(rows[0]),
        lambda rows: rows[0].__setitem__(0, "workspace"),
        lambda rows: next(row for row in rows if row[5] == "reader-search" and row[1] == "POST")[4].append(
            "UPDATE doc"
        ),
        lambda rows: next(row for row in rows if row[5] == "reader-cite-old" and row[2].endswith("{key}"))[
            4
        ].remove("INSERT audit-trace"),
        lambda rows: next(row for row in rows if row[5] == "reader-cite-stale" and row[3] == 404).__setitem__(
            3, 200
        ),
        lambda rows: next(row for row in rows if row[5] == "reader-open-space" and row[2] == "/api/catalog")[
            4
        ].remove("SELECT group"),
        lambda rows: next(row for row in rows if row[5] == "reader-open-space" and row[2] == "/api/catalog")[
            4
        ].append("UPDATE doc"),
        lambda rows: next(row for row in rows if row[5] == "reader-question-new")[4].remove("SELECT rev"),
        lambda rows: rows.remove(
            next(row for row in rows if row[5] == "reader-question-old" and row[2] == "/api/catalog")
        ),
        lambda rows: next(row for row in rows if row[5] == "reader-question-new" and row[2] == "/api/catalog")[
            4
        ].append("UPDATE doc"),
        lambda rows: next(row for row in rows if row[5] == "reader-favorite-remove" and row[1] == "PUT")[4].append(
            "DELETE doc"
        ),
    ):
        altered = copy.deepcopy(events)
        change(altered)
        with expected_error(ValueError):
            checked_actions(altered, checks)
    for field, value in (
        ("actor", "writer"),
        ("membership_active", True),
        ("outcome", "citation"),
        ("revision", "c" * 32),
        ("document", "bad"),
    ):
        altered = copy.deepcopy(checks)
        next(row for row in altered if row["action"] == "global-question-revoked")["question_scope"][field] = value
        with expected_error(ValueError):
            checked_actions(events, altered)
    for mutate in (
        lambda row: row.__setitem__(0, "documents"),
        lambda row: row[4].extend(("INSERT audit", "INSERT audit-trace")),
    ):
        altered = copy.deepcopy(events)
        mutate(next(row for row in altered if row[5] == "global-question-revoked"))
        with expected_error(ValueError):
            checked_actions(altered, checks)
    for field, value in (
        ("revision_matched", False),
        ("storage_checked", False),
        ("objects_unchanged", False),
        ("delta", ["U doc"]),
    ):
        altered = copy.deepcopy(checks)
        altered[1][field] = value
        with expected_error(ValueError):
            checked_actions(events, altered)


def test_access_action_receipt(expected_error):
    """閲覧申請の実通信と認可担当、確定世代、再申請履歴、理由、監査索引を照合して欠測・誤更新・古い承認を拒否する。"""
    from packages.tools.testing.access_actions99 import (
        ACTIONS,
        RESULTS,
        checked_access_actions,
        query_shape,
        report_rows,
        writes_for,
    )

    assert query_shape("") == ""
    assert query_shape("catalog=true") == "catalog=true"
    with expected_error(ValueError):
        query_shape("catalog=false")
    checks, events = [], []
    for action, routes in ACTIONS.items():
        requests = list(routes.elements())
        generation, status, actor, audit = RESULTS[action]
        writes = writes_for(action)
        checks.append(
            {
                "action": action,
                "requests": [list(r) for r in requests],
                "storage_checked": True,
                "delta": sorted(
                    [("C" if w.startswith("INSERT") else "U") + " " + w.split()[-1] for w in writes]
                    + (["U group"] if writes else [])
                ),
                "reader_status": 200 if status == "承認済み" else 404,
                "state": [generation, status],
                "actor": actor,
                "audit": audit,
            }
        )
        core = ["SELECT doc", "SELECT access", "SELECT group", "SELECT policy", "SELECT governance"]
        events.extend(
            [
                [
                    "documents" if action == "access-apply" else "requests",
                    *r[:3],
                    core + sorted(writes) if r[0] == "POST" else [],
                    action,
                    r[3],
                ]
                for r in requests
            ]
        )
    checked_access_actions(events, checks)
    assert "QA-124" in "\n".join(report_rows(events, checks))
    for change in (
        lambda rows: rows.pop(),
        lambda rows: rows.append(rows[0]),
        lambda rows: rows[0].__setitem__(0, "activity-history"),
        lambda rows: next(r for r in rows if r[5] == "access-reject" and r[1] == "POST")[4].remove(
            "INSERT decision"
        ),
        lambda rows: next(r for r in rows if r[5] == "access-stale-vote" and r[1] == "POST")[4].append(
            "UPDATE access"
        ),
        lambda rows: next(r for r in rows if r[5] == "access-reapply-rejected" and r[1] == "POST")[4].remove(
            "INSERT access-history"
        ),
        lambda rows: next(r for r in rows if r[5] == "access-approve" and r[1] == "POST")[4].remove(
            "SELECT policy"
        ),
        lambda rows: next(r for r in rows if r[5] == "access-revoke" and r[1] == "GET")[4].append("UPDATE doc"),
    ):
        altered = copy.deepcopy(events)
        change(altered)
        with expected_error(ValueError):
            checked_access_actions(altered, checks)
    for field, value in (
        ("actor", "writer"),
        ("storage_checked", False),
        ("delta", []),
        ("state", [2, "承認待ち"]),
        ("audit", "閲覧承認"),
    ):
        altered = copy.deepcopy(checks)
        altered[0][field] = value
        with expected_error(ValueError):
            checked_access_actions(events, altered)


def test_writer_journey_receipt(expected_error):
    """個人下書き復元・属性付き申請・差戻し・取下げ・受付・最終承認の実通信と新版・確定行を照合する。"""
    from packages.tools.testing.writer_journey99 import (
        ACTIONS,
        checked_actions,
        expected_delta,
        expected_writes,
        query_shape,
        report_rows,
        required_reads,
    )

    for query in ("", "catalog=true", "workspace=true"):
        assert query_shape(query) == query
    assert query_shape("", "reviewer", "writer-publication-stale-vote") == ""
    for actor in (None, "writer", "reader", "browser-user"):
        with expected_error(ValueError):
            query_shape("", actor, "writer-publication-stale-vote")
    for invalid in ("workspace=false", "revision=abc", "workspace=true&x=a"):
        with expected_error(ValueError):
            query_shape(invalid)
    checks, events = [], []
    for action, requests in ACTIONS.items():
        checks.append(
            dict(
                action=action,
                requests=[list(row) for row in requests.elements()],
                storage_checked=True,
                publication_unchanged=action != "writer-publication-approve",
                delta=expected_delta(action),
                new_objects=int(action == "writer-metadata-submit"),
            )
        )
        for row in requests.elements():
            events.append(
                ["workspace", *row[:3], sorted(required_reads(row) | expected_writes(action, row)), action, row[3]]
            )
    checked_actions(events, checks)
    assert "最終承認と新版切替" in "\n".join(report_rows(events, checks))
    assert "取下げ後に別版が申請された古い公開承認を拒否" in "\n".join(report_rows(events, checks))
    assert ACTIONS["writer-publication-stale-vote"][("POST", "/api/documents/{key}/votes", 409, "")] == 1
    assert "確認中に執筆所属を失った本人の公開申請を拒否" in "\n".join(report_rows(events, checks))
    assert list(ACTIONS["writer-publication-revoked"].elements()) == [
        ("POST", "/api/documents/{key}/revisions", 403, "")
    ]
    assert "旧版の公開履歴を選択復元するUI/APIは未実装" in "\n".join(report_rows(events, checks))
    for change in (
        lambda rows: rows.pop(),
        lambda rows: rows.append(rows[0]),
        lambda rows: rows[0].__setitem__(0, "documents"),
        lambda rows: next(row for row in rows if row[5] == "writer-metadata-submit" and row[1] == "POST")[
            4
        ].remove("SELECT field"),
        lambda rows: next(row for row in rows if row[5] == "writer-publication-reject" and row[1] == "POST")[
            4
        ].remove("INSERT decision"),
        lambda rows: next(row for row in rows if row[5] == "writer-withdraw-stale" and row[1] == "POST")[4].append(
            "UPDATE doc"
        ),
        lambda rows: next(row for row in rows if row[5] == "writer-republish" and row[1] == "POST")[4].append(
            "UPDATE access"
        ),
        lambda rows: next(row for row in rows if row[5] == "writer-publication-approve" and row[1] == "POST")[
            4
        ].remove("INSERT outbox"),
        lambda rows: next(row for row in rows if row[5] == "writer-publication-revoked")[4].remove("SELECT group"),
        lambda rows: next(row for row in rows if row[5] == "writer-publication-revoked")[4].append(
            "INSERT outbox"
        ),
        lambda rows: next(row for row in rows if row[5] == "writer-publication-revoked").__setitem__(3, 201),
        lambda rows: next(row for row in rows if row[5] == "writer-publication-stale-vote" and row[1] == "POST")[
            4
        ].append("INSERT outbox"),
        lambda rows: next(
            row for row in rows if row[5] == "writer-publication-stale-vote" and row[1] == "POST"
        ).__setitem__(3, 200),
        lambda rows: rows.remove(
            next(row for row in rows if row[5] == "writer-publication-stale-vote" and row[1] == "GET")
        ),
    ):
        altered = copy.deepcopy(events)
        change(altered)
        with expected_error(ValueError):
            checked_actions(altered, checks)
    for action, field, value in (
        ("writer-personal-restore", "new_objects", 1),
        ("writer-publication-approve", "publication_unchanged", True),
        ("writer-intake-reopen", "storage_checked", False),
        ("writer-publication-reject", "delta", ["U doc"]),
        ("writer-publication-revoked", "new_objects", 1),
        ("writer-publication-revoked", "delta", ["C audit"]),
        ("writer-publication-revoked", "publication_unchanged", False),
        ("writer-publication-stale-vote", "new_objects", 1),
        ("writer-publication-stale-vote", "delta", ["U rev"]),
        ("writer-publication-stale-vote", "publication_unchanged", False),
    ):
        altered = copy.deepcopy(checks)
        next(row for row in altered if row["action"] == action)[field] = value
        with expected_error(ValueError):
            checked_actions(events, altered)


def test_settings_action_receipt(tmp_path, monkeypatch, expected_error):
    """組織・全体設定の名簿範囲、設定世代と業務確定行、削除確認を実通信と照合し、欠測・誤更新を拒否する。"""
    from packages.tools.testing.settings_actions99 import (
        ACTIONS,
        READS,
        ROLLBACK_WRITES,
        SCREENS,
        WRITES,
        check_browser_file,
        checked_settings_actions,
        delta_for,
        query_shape,
        report_rows,
    )

    assert query_shape("offset=0&limit=21") == "offset=0&limit=21"
    assert query_shape("offset=20&limit=21") == "offset=20&limit=21"
    with expected_error(ValueError):
        query_shape("offset=20&limit=20")
    checks, events = [], []
    for action, routes in ACTIONS.items():
        reqs = list(routes.elements())
        checks.append(
            {
                "action": action,
                "requests": [list(r) for r in reqs],
                "storage_checked": True,
                "readback": True,
                "delta": delta_for(action),
            }
        )
        for method, path, status, query in reqs:
            queries = (
                READS.get(action, set())
                | ROLLBACK_WRITES.get((action, method, path, status), WRITES.get(action, set()))
                if method != "GET" or action.startswith("roster-") or path == "/api/profile"
                else set()
            )
            events.append([SCREENS[action], method, path, status, sorted(queries), action, query])
    checked_settings_actions(events, checks)
    assert "QA-131" in "\n".join(report_rows(events, checks))
    # workflowでサーバーにのみ渡したinline環境がNodeへ継承されない場合を実プロセスで再現する。
    import json
    import os
    import runpy
    import subprocess

    env = {key: value for key, value in os.environ.items() if key != "RECORD_BROWSER"}
    observed = subprocess.check_output(
        [
            "bash",
            "-c",
            'RECORD_BROWSER=1 node -e "console.log(process.env.RECORD_BROWSER)"; '
            'node -e "console.log(process.env.RECORD_BROWSER || 0)"; '
            'RECORD_BROWSER=1 node -e "console.log(process.env.RECORD_BROWSER)"',
        ],
        env=env,
        text=True,
    ).splitlines()
    assert observed == ["1", "0", "1"]
    receipt = tmp_path / "build/evidence/browser.jsonl"
    receipt.parent.mkdir(parents=True)

    def write(rows, observations):
        receipt.write_text("".join(json.dumps(row) + "\n" for row in [*rows, *observations]), encoding="utf-8")

    # 旧CIのようにprofile計測を全て省略しても、設定11区間だけでは封印前の判定を通さない。
    other_events = [row for row in events if not row[5].startswith("profile-")]
    other_checks = [row for row in checks if not row["action"].startswith("profile-")]
    assert len(other_checks) == 11 and len(checks) == 18
    write(other_events, other_checks)
    with expected_error(ValueError, match="欠落.*profile-open-first.*profile-contact"):
        check_browser_file(receipt)
    write(events, [*checks, checks[0]])
    with expected_error(ValueError, match="余剰.*profile-open-first"):
        check_browser_file(receipt)
    for malformed in (None, ["organization", "GET", "/api/profile", 200]):
        write([*events, malformed], checks)
        with expected_error(ValueError, match="画面通信記録の形式"):
            check_browser_file(receipt)
    write(other_events, other_checks)
    monkeypatch.chdir(tmp_path)
    with expected_error(ValueError, match="欠落.*profile-open-first.*profile-contact"):
        runpy.run_module("packages.tools.testing.settings_actions99", run_name="__main__")
    write(events, checks)
    check_browser_file(receipt)
    runpy.run_module("packages.tools.testing.settings_actions99", run_name="__main__")
    for change in (
        lambda rows: rows.pop(),
        lambda rows: rows.append(rows[0]),
        lambda rows: next(row for row in rows if row[5] == "roster-first").__setitem__(6, "offset=20&limit=21"),
        lambda rows: next(row for row in rows if row[5] == "field-stale" and row[1] == "PUT")[4].append(
            "UPDATE field"
        ),
        lambda rows: next(row for row in rows if row[5] == "org-preview" and row[1] == "POST")[4].append(
            "DELETE group"
        ),
        lambda rows: next(row for row in rows if row[5] == "org-confirm" and row[1] == "POST")[4].remove(
            "INSERT org-audit"
        ),
        lambda rows: next(row for row in rows if row[5] == "org-stale-confirm" and row[3] == 409)[4].remove(
            "UPDATE governance"
        ),
        lambda rows: next(row for row in rows if row[5] == "org-stale-confirm" and row[3] == 200)[4].append(
            "UPDATE governance"
        ),
        lambda rows: next(row for row in rows if row[5] == "org-stale-confirm" and row[3] == 200)[4].remove(
            "SELECT governance"
        ),
        lambda rows: next(row for row in rows if row[5] == "org-denied-confirm" and row[1] == "POST")[4].append(
            "DELETE group"
        ),
        lambda rows: next(row for row in rows if row[5] == "org-denied-confirm" and row[1] == "POST").__setitem__(
            3, 200
        ),
        lambda rows: next(row for row in rows if row[5] == "roster-next")[4].remove("SELECT profile"),
        lambda rows: rows[0].__setitem__(0, "initial"),
        lambda rows: next(row for row in rows if row[1] == "GET" and row[2] == "/api/me")[4].append(
            "UPDATE policy"
        ),
    ):
        altered = copy.deepcopy(events)
        change(altered)
        with expected_error(ValueError):
            checked_settings_actions(altered, checks)
    for field, value in (("storage_checked", False), ("readback", False), ("delta", ["D group"])):
        altered = copy.deepcopy(checks)
        next(row for row in altered if row["action"] == "org-cancel")[field] = value
        with expected_error(ValueError):
            checked_settings_actions(events, altered)
    for action in ("org-stale-confirm", "org-denied-confirm"):
        altered = copy.deepcopy(checks)
        next(row for row in altered if row["action"] == action)["delta"] = ["U governance"]
        with expected_error(ValueError, match="確定行"):
            checked_settings_actions(events, altered)


def test_screen_receipt_unit_exclusions(tmp_path, monkeypatch, expected_error):
    """画面操作の独立受領検査が区間の欠落・重複、別画面の照会条件と認可正本の欠損を成功扱いしない。"""
    from urllib.parse import urlencode

    from packages.tools.testing import (
        access_actions99,
        admin_actions99,
        reader_journey99,
        screen_routes,
        settings_actions99,
        writer_journey99,
    )

    for verify in (
        access_actions99.checked_access_actions,
        admin_actions99.checked_admin_actions,
        reader_journey99.checked_actions,
        settings_actions99.checked_settings_actions,
        writer_journey99.checked_actions,
    ):
        with expected_error(ValueError, match="欠落または重複"):
            verify([], [])
    for invalid in (
        urlencode([("document", "a" * 32), ("document", "b" * 32), ("page", "1"), ("limit", "20")]),
        urlencode({"document": "a" * 32, "as_of": "2026-12-25T00:00:00", "snapshot": "a" * 64}),
        urlencode({"document": "a" * 32, "as_of": "invalid", "snapshot": "a" * 64}),
    ):
        with expected_error(ValueError, match="未登録"):
            admin_actions99.query_shape(invalid)
    assert reader_journey99.query_shape("number=1") == "number=1"
    assert reader_journey99.query_shape("kind=お気に入り") == "kind=お気に入り"
    spec = copy.deepcopy(app.openapi())
    del spec["paths"]["/api/me"]["get"]["x-fumitsugi-permission"]
    with expected_error(ValueError, match="権限条件が未登録"):
        screen_routes.inventory(spec)
    _check_draft_retry99_receipts(tmp_path, monkeypatch, expected_error)


def test_browser_matrix_receipt_contract(tmp_path, monkeypatch, expected_error):
    """実API・SQL・物理行から画面通信を区別し、異型・非正規・偽造した証跡を集約時に拒否する。"""
    import json
    from pathlib import Path

    from fastapi.testclient import TestClient

    from packages.backend.src.api import principal
    from packages.database.src import store
    from packages.database.src.store import Store, transaction
    from packages.tools.testing.browser_contract import matrix, observe, sql_kind

    # Catalogue count/key queries use actor and JSON binds before or after a
    # literal kind. Their bind order is not a storage kind.
    for name in (
        "CATALOG_COUNTS_SQLITE",
        "CATALOG_COUNTS_DSQL",
        "CATALOG_KEYS_SQLITE",
        "CATALOG_KEYS_DSQL",
        "CATALOG_REVERSE_KEYS_SQLITE",
        "CATALOG_REVERSE_KEYS_DSQL",
        "CATALOG_REFERENCE_KEYS_SQLITE",
        "CATALOG_REFERENCE_KEYS_DSQL",
    ):
        sql = getattr(store, name)
        assert sql_kind(sql, ("writer",) * sql.count("?")) == "SELECT doc"
    assert sql_kind("SELECT id,version FROM entries WHERE kind='group' ORDER BY id", ()) == "SELECT group"
    assert sql_kind("SELECT id FROM entries WHERE kind=? AND id=?", ("doc", "reader")) == "SELECT doc"
    assert sql_kind("UPDATE entries SET payload=? WHERE kind=?", ("doc", "group")) == "UPDATE group"
    for sql, args in (
        ("SELECT 'kind=''doc'' ?' FROM entries WHERE kind=?", ("group",)),
        ("SELECT '?' FROM entries WHERE kind='doc'", ()),
    ):
        assert sql_kind(sql, args) == ("SELECT group" if args else "SELECT doc")
    for sql, args in (
        ("SELECT * FROM entries WHERE kind='unknown'", ()),
        ("SELECT * FROM entries WHERE kind='doc' OR id=?", ("x",)),
        ("SELECT * FROM entries WHERE kind=? OR kind=?", ("doc", "group")),
        ("SELECT * FROM entries e WHERE e.kind='doc'", ()),
        ("SELECT * FROM entries e WHERE kind='doc'", ()),
        ("SELECT * FROM entries WHERE kind=(SELECT kind FROM entries)", ()),
        ("SELECT * FROM entries WHERE kind='doc' AND id IN (SELECT id FROM other)", ()),
        ("SELECT * FROM entries WHERE kind='doc' AND id IN (SELECT value FROM json_each(?),other)", ("[]",)),
        ("SELECT * FROM entries WHERE kind='doc' AND id IN (SELECT value FROM json_each AS viewer)", ()),
        ("SELECT * FROM entries WHERE kind='doc' AND id IN (SELECT value FROM json_each(?) AS 1)", ("[]",)),
        ("SELECT * FROM entries WHERE kind='doc' AND id IN (SELECT value FROM json_each(?", ("[]",)),
        ("SELECT * FROM entries WHERE kind IN ('doc','group')", ()),
        ("SELECT * FROM entries WHERE kind=?1", ("doc",)),
        ("SELECT * FROM entries WHERE kind=?", ()),
        ("SELECT * FROM entries WHERE kind=?", (["doc"],)),
        ("SELECT * FROM entries WHERE kind='doc';", ()),
        ("SELECT * FROM entries WHERE kind='doc' -- kind='group'", ()),
    ):
        with expected_error(ValueError):
            sql_kind(sql, args)

    spec = app.openapi()
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-matrix-origin")
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "objects"))
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.chdir(tmp_path)
    Path("build/evidence").mkdir(parents=True)
    original_sql = Store.sql
    monkeypatch.setattr(Store, "sql", original_sql)
    monkeypatch.setitem(app.dependency_overrides, principal, lambda: ("writer", True))

    def snapshot():
        with transaction() as db:
            return tuple(db.conn.execute("SELECT kind,id,version,payload FROM entries ORDER BY kind,id"))

    with TestClient(observe(app)) as client:
        fixture = {"x-test-screen": "fixture"}
        group = client.post(
            "/api/groups", json={"name": "検証", "kind": "プロジェクト", "leaders": ["writer"]}, headers=fixture
        )
        assert group.status_code == 201
        doc = client.post(
            "/api/documents",
            json={"project": group.json()["id"], "viewers": [group.json()["id"]]},
            headers=fixture,
        )
        assert doc.status_code == 201
        path = "/api/documents/" + doc.json()["id"]
        revision = client.post(
            path + "/revisions",
            json={"title": "検証", "expected": 1, "sections": [{"heading": "節", "text": "実測本文"}]},
            headers={"x-test-screen": "workspace"},
        )
        assert revision.status_code == 201 and revision.json()["published"]
        body = client.get(path, headers={"x-test-screen": "documents"})
        assert body.status_code == 200 and body.json()["id"] == revision.json()["published"]
        answer = client.post(
            "/api/answers",
            json={"query": "実測本文", "document": doc.json()["id"]},
            headers={"x-test-screen": "questions"},
        )
        assert answer.status_code == 200 and answer.json()["citations"][0]["revision"] == body.json()["id"]
        # 同じ一覧要求の反復は正当な通信。SQL種別集合内の重複とは別。
        list_before = snapshot()
        for _ in range(2):
            listed = client.get("/api/catalog?number=1", headers={"x-test-screen": "documents"})
            assert listed.status_code == 200
            assert listed.json()["total"] == 1
            assert listed.json()["rows"][0]["id"] == doc.json()["id"]
            assert snapshot() == list_before
        monkeypatch.setitem(app.dependency_overrides, principal, lambda: ("writer", False, True))
        legacy = client.get("/api/inquiries", headers=fixture)
        assert legacy.status_code == 200
        before = snapshot()
        monkeypatch.setitem(app.dependency_overrides, principal, lambda: ("outsider", False))
        denied = client.get(path, headers={"x-test-screen": "documents"})
        assert denied.status_code == 404 and snapshot() == before
    events = [json.loads(line) for line in Path("build/evidence/browser.jsonl").read_text().splitlines()]
    revision_event = next(row for row in events if row[1:4] == ["POST", "/api/documents/{key}/revisions", 201])
    assert revision_event[0] == "workspace" and {"INSERT rev", "UPDATE doc"} <= set(revision_event[4])
    denied_event = events[-1]
    assert denied_event[:4] == ["documents", "GET", "/api/documents/{key}", 404]
    assert all(q.startswith("SELECT ") for q in denied_event[4])
    rows = matrix(spec, events)
    assert ("画面での成功未観測", "GET", "/api/inquiries", 0, "HTTP受入を参照") in rows
    assert ("画面での成功未観測", "POST", "/api/groups", 0, "HTTP受入を参照") in rows
    assert ("画面での成功未観測", "GET", "/api/documents/{key}", 0, "HTTP受入を参照") not in rows
    list_events = [row for row in events if row[1:4] == ["GET", "/api/catalog", 200]]
    assert len(list_events) == 2
    assert all({"SELECT doc", "SELECT group"} <= set(row[4]) for row in list_events)
    assert all(all(q.startswith("SELECT ") for q in row[4]) for row in list_events)
    # 製品の実APIは観測器を使用しない。同じDB・本人の結果が一致し、
    # 検証側のSQL記録を外しても保存先に変化がないことを確認する。
    monkeypatch.setattr(Store, "sql", original_sql)
    monkeypatch.setitem(app.dependency_overrides, principal, lambda: ("writer", True))
    with TestClient(app) as direct:
        before_direct = snapshot()
        direct_list = direct.get("/api/catalog?number=1")
        assert direct_list.status_code == 200 and direct_list.json() == listed.json()
        assert snapshot() == before_direct
    for queries in (
        ["DROP audit"],
        ["INSERT doc extra"],
        ["select doc"],
        ["SELECT  doc"],
        ["SELECT doc", "SELECT doc"],
        ["SELECT rev", "SELECT doc"],
        ["SELECT unknown"],
        [1],
        [["SELECT doc"]],
        "SELECT doc",
        None,
        {},
    ):
        altered = copy.deepcopy(events)
        next(row for row in altered if row == revision_event)[4] = queries
        with expected_error(ValueError):
            matrix(spec, altered)
    for index, value in (
        (0, "unregistered"),
        (0, []),
        (1, "post"),
        (1, {}),
        (2, "/api/foreign"),
        (2, []),
        (3, 200.0),
        (3, True),
        (3, "201"),
        (3, 299),
    ):
        altered = copy.deepcopy(events)
        next(row for row in altered if row == revision_event)[index] = value
        with expected_error(ValueError):
            matrix(spec, altered)
    for event in (
        ["short"],
        {},
        revision_event + ["unknown", ""],
        revision_event + [[], ""],
        revision_event + ["submit", []],
    ):
        with expected_error(ValueError):
            matrix(spec, [*events, event])
    forged = copy.deepcopy(events)
    next(row for row in forged if row[1:3] == ["GET", "/api/inquiries"])[0] = "documents"
    with expected_error(ValueError):
        matrix(spec, forged)
    bad_spec = copy.deepcopy(spec)
    bad_spec["paths"]["/api/inquiries"]["get"]["x-fumitsugi-permission"] = ""
    with expected_error(ValueError):
        matrix(bad_spec, [row for row in events if row[2] != "/api/inquiries"])


def test_screen_source_input_controls(expected_error):
    """全入力台帳の実ソース箇所を部品・入力・イベントの抽出表と照合し、欠落した補助入力を拒否する。"""
    import ast
    import json
    from collections import Counter

    from packages.tools.testing.screen_source import Calls, source_rows
    from tests.architecture.test_input_inventory import INVENTORY, inputs, require_inventory

    declared = Counter(site for entry in json.loads(INVENTORY.read_text())["entries"] for site in entry["sites"])
    actual, locations = Counter(), Counter()
    controls = []
    for path in sorted(ROOT.rglob("*.py")):
        module = ".".join(path.relative_to(ROOT).with_suffix("").parts)
        source = path.read_text()
        actual.update(inputs(module, source, locations))
        calls = Calls(path.relative_to(ROOT).as_posix())
        calls.visit(ast.parse(source))
        controls.extend(zip(calls.controls, calls.control_locations, strict=True))
    require_inventory(actual, declared)
    assert sum(locations.values()) == sum(declared.values())
    assert all(count == 1 for count in declared.values())

    def is_input(row):
        kind, label = row[2:4]
        return (
            kind
            in {
                "t.input",
                "t.select",
                "t.textarea",
                "field",
                "choices",
                "route_input",
                "select（補助選択）",
                "self.select（規則入力）",
                "self.input（規則入力）",
                "DataControls（表の操作群）",
                "window.prompt（入力ダイアログ）",
                "node.setAttribute（編集可能領域）",
                *(f"{helper}({tag})" for helper in ("add", "append") for tag in ("input", "select", "textarea")),
            }
            or kind == "document.createElement"
            and label in {"'input'", "'select'", "'textarea'"}
        )

    def compare(extracted):
        counts = Counter(location for row, location in extracted if is_input(row))
        require_inventory(counts, locations)

    compare(controls)
    for label in (
        "select（補助選択）",
        "self.select（規則入力）",
        "self.input（規則入力）",
        "DataControls（表の操作群）",
        "window.prompt（入力ダイアログ）",
        "node.setAttribute（編集可能領域）",
        "document.createElement",
    ):
        rows = [(row, location) for row, location in controls if row[2] == label and location in locations]
        assert rows, label
        # 抽出表の実際の行を消した負例。既存台帳の分母を変えない。
        with expected_error(ValueError, match="余分な登録"):
            compare([row for row in controls if row != rows[0]])
        with expected_error(ValueError, match="未登録入力"):
            compare([*controls, rows[0]])
    output = "\n".join(source_rows())
    assert "native-import-column-{i + 1}" in output and "enumerate(rows[0])" in output
    assert "data-import-column" in output and "id=key" in output
    assert "select（補助選択）|f'series-{i}'" in output and "i in range(6)" in output
    assert "self.input（規則入力）|'choices'" in output
    assert "DataControls（表の操作群）|identifier + '-view'" in output and "temporary=True" in output
    assert "node.setAttribute（編集可能領域）|'contenteditable'|'true'" in output
    assert "window.prompt（入力ダイアログ）" in output and "t.figcaption（表示部品）" in output
    assert "getattr(t, tag)（表示部品）" in output
    # 要素を変数に入れ直した後の属性を前の要素に帰属させない。
    source = """
def render():
    for i in range(2):
        key = f"first-{i}"
        elem = document.createElement("select")
        elem.id = key
        elem.setAttribute("data-filter-choice", "choice")
        elem = document.createElement("input")
        elem.id = "second"
    document.createElement("a")
    state.item = document.createElement("span")
"""
    calls = Calls("sample.py")
    calls.visit(ast.parse(source))
    select, second, third, fourth = calls.controls
    assert "first-{i}" in select[4] and "data-filter-choice" in select[4] and "second" not in select[4]
    assert "second" in second[4] and third[4] == "結果=式／戻り値不使用"
    assert fourth[4] == "結果=state.item"
    assert "i in range(2)" in select[-1]
    unusual = Calls("other.py")
    unusual.visit(
        ast.parse("""def show():
    elem: object = document.createElement("span")
    try:
        inner = document.createElement("div")
    except Exception:
        extra = document.createElement("p")
""")
    )
    assert [row[4] for row in unusual.controls] == ["結果=elem", "結果=inner", "結果=extra"]
    # 抽出側だけに増えた入力位置も、旧台帳を変えずに拒否する。
    addition = Calls("new.py")
    addition.visit(ast.parse('t.input(id="not-registered")'))
    with expected_error(ValueError, match="未登録入力"):
        compare([*controls, *zip(addition.controls, addition.control_locations, strict=True)])


def test_screen_route_complete_index(expected_error, tmp_path):
    """全画面APIを応答項目・区間実通信・別保存先契約に結び付け、未実測を合格へ流用しない。"""
    import json

    from packages.tools.testing import browser_contract as browser
    from packages.tools.testing.screen_routes import (
        STORAGE_CASES,
        aws_boundary_inventory,
        response_items,
        route_coverage_rows,
    )

    families = [
        ("執筆", browser.ACTIONS),
        ("添付取得", browser.READER_ACTIONS),
        ("管理", browser.ADMIN_ACTIONS),
        ("読者", browser.JOURNEY_ACTIONS),
        ("閲覧申請", browser.ACCESS_ACTIONS),
        ("執筆審査", browser.WRITER_JOURNEY_ACTIONS),
        ("構成管理", browser.SETTINGS_ACTIONS),
        ("レビュー", browser.REVIEW_ACTIONS),
        ("履歴・問い合わせ", browser.INQUIRY_ACTIONS),
        ("組織・集計・通知", browser.DASHBOARD_ACTIONS),
        ("個人下書き再送", browser.DRAFT_RETRY_ACTIONS),
    ]
    checks = []
    events = []
    for _, actions in families:
        for name, cases in actions.items():
            checks.append({"action": name})
            events.extend(
                ["workspace", m, p, status, ["SELECT doc"], name, q] for m, p, status, q in cases.elements()
            )
    spec = app.openapi()
    wanted = {(row[4], row[5]) for row in inventory(spec)}
    covered = {(r[1], r[2]) for r in events if 200 <= r[3] < 300}
    assert covered == wanted, f"未登録成功区間：{wanted - covered}"
    events.append(["fixture", "GET", "/api/inquiries", 200, ["SELECT inquiry"]])
    before = copy.deepcopy((checks, events))
    lines = route_coverage_rows(spec, events, checks, families)
    output = "\n".join(lines)
    assert f"{len(wanted)}/{len(wanted)}" in output and "残り0経路" in output
    assert "非画面" in next(row for row in lines if row.startswith("|[GET /api/inquiries]"))
    assert "画面非経由 WORKER consume" in output and "画面非経由 WORKER cleanup" in output
    assert "[入出力スキーマ](schemas.md)" in output
    aws = aws_boundary_inventory()
    assert {"dsql", "s3", "lambda", "cognito-idp", "sqs", "stepfunctions"} <= {row[3] for row in aws}
    assert any(row[3] == "s3" and "put_object" in row[4] and "get_object" in row[4] for row in aws)
    assert "製品コード内のAWS呼出し箇所" in output
    local = tmp_path / "sdk"
    local.mkdir()
    (local / "unknown.py").write_text("def f(service):\n    return boto3.client(service).invoke()\n")
    with expected_error(ValueError, match="種別が動的"):
        aws_boundary_inventory((local,))
    (local / "unknown.py").write_text("def f():\n    return boto3.client('s3')\n")
    with expected_error(ValueError, match="呼出し先が未分類"):
        aws_boundary_inventory((local,))

    assert (checks, events) == before
    for changed in (events[1:], events + [events[0]]):
        with expected_error(ValueError, match="全通信"):
            route_coverage_rows(spec, changed, checks, families)
    for changed in (checks[1:], checks + [checks[0]]):
        with expected_error(ValueError, match="受入証跡"):
            route_coverage_rows(spec, events, changed, families)
    with expected_error(ValueError, match="IDが重複"):
        route_coverage_rows(spec, events, checks, families + [families[0]])
    changed = copy.deepcopy(events)
    changed[0][1:3] = ["GET", "/api/inquiries"]
    with expected_error(ValueError, match="全通信"):
        route_coverage_rows(spec, changed, checks, families)
    # QA-114は全HTTPの別契約。欠落や架空の同期経路を登録できない。
    # 新しい画面モジュールが既存APIだけを呼んでも経路数を増やさないため検出が必要。
    copied = tmp_path / "nested-sources"
    shutil.copytree(ROOT, copied)
    sub = copied / "nested"
    sub.mkdir()
    (sub / "extra.py").write_text("async def extra():\n    return await request('me')\n")
    with expected_error(ValueError, match="画面と起点が未登録"):
        inventory(spec, copied)
    (sub / "extra.py").write_text(
        "from session import request as fetch\nasync def extra():\n    return await fetch('me')\n"
    )
    with expected_error(ValueError, match="別名・間接呼出し"):
        inventory(spec, copied)
    storage = json.loads(STORAGE_CASES.read_text())
    path = tmp_path / "storage.json"
    altered = copy.deepcopy(storage)
    altered["audit-trace"] = {
        key: value
        for key, value in altered["audit-trace"].items()
        if value["route"][:2] != ["GET", "/api/inquiries"]
    }
    path.write_text(json.dumps(altered))
    with expected_error(ValueError, match="保存先契約が欠落"):
        route_coverage_rows(spec, events, checks, families, path)
    altered = copy.deepcopy(storage)
    next(iter(altered["audit-trace"].values()))["route"] = ["GET", "/api/not-a-route", 200]
    path.write_text(json.dumps(altered))
    with expected_error(ValueError, match="保存先の契約"):
        route_coverage_rows(spec, events, checks, families, path)
    schemas = {
        "Item": {"properties": {"name": {"type": "string"}, "nested": {"$ref": "#/components/schemas/Item"}}}
    }
    assert response_items({"type": "array", "items": {"$ref": "#/components/schemas/Item"}}, schemas) == {
        "[].【Item】",
        "[].name",
        "[].nested",
        "[].nested.【Item】",
    }
    with expected_error(ValueError, match="応答スキーマ"):
        response_items({"$ref": "#/components/schemas/unknown"}, schemas)


def test_review_action_receipt(expected_error):
    """レビュー規程の承認・引用拒否/確定・同版判定再現・資格拒否の区間と確定行を欠測や誤更新から守る。"""
    from packages.tools.testing.review_actions99 import (
        ACTIONS,
        READS,
        SCREENS,
        WRITES,
        checked_review_actions,
        delta_for,
        query_shape,
        report_rows,
    )

    assert query_shape("") == "" and query_shape("catalog=true") == "catalog=true"
    with expected_error(ValueError, match="未登録"):
        query_shape("revision=unknown")
    checks = []
    events = []
    for action, requests in ACTIONS.items():
        checks.append(
            {
                "action": action,
                "requests": [list(v) for v in requests.elements()],
                "storage_checked": True,
                "readback": True,
                "delta": delta_for(action),
            }
        )
        for method, route, status, query in requests.elements():
            measured = READS[action] | (WRITES.get(action, set()) if method != "GET" else set())
            events.append([SCREENS[action], method, route, status, sorted(measured), action, query])
    checked_review_actions(events, checks)
    report = "\n".join(report_rows(events, checks))
    assert "QA-318" in report and "誤引用のUPDATE group" in report
    assert "review-replay-denied318" in report and "403" in report
    assert "review-rejected318" in report and delta_for("review-rejected318") == []
    for altered in (checks[:-1], checks + [checks[-1]]):
        with expected_error(ValueError, match="欠落または重複"):
            checked_review_actions(events, altered)
    for key, value in (("storage_checked", False), ("readback", False), ("delta", ["U doc"]), ("extra", True)):
        damaged = copy.deepcopy(checks)
        damaged[0][key] = value
        with expected_error(ValueError, match="確定行"):
            checked_review_actions(events, damaged)
    damaged = copy.deepcopy(checks)
    damaged[0]["requests"].append(damaged[0]["requests"][0])
    with expected_error(ValueError, match="全通信"):
        checked_review_actions(events, damaged)
    for change, reason in (
        (lambda rows: rows.pop(), "全通信"),
        (lambda rows: rows.append(rows[0]), "全通信"),
        (lambda rows: rows[0].__setitem__(0, "documents"), "起点"),
        (lambda rows: rows[0][4].append("UPDATE doc"), "読込に更新"),
        (
            lambda rows: next(x for x in rows if x[1] == "POST" and x[5] == "review-propose318")[4].append(
                "UPDATE doc"
            ),
            "実行SQL更新",
        ),
        (lambda rows: next(x for x in rows if x[5] == "review-replay318")[4].remove("SELECT review"), "読取り"),
        (
            lambda rows: next(x for x in rows if x[5] == "review-rejected318")[4].append("INSERT review"),
            "実行SQL更新",
        ),
    ):
        damaged = copy.deepcopy(events)
        change(damaged)
        with expected_error(ValueError, match=reason):
            checked_review_actions(damaged, checks)


def test_inquiry_action_receipt(expected_error):
    """本人履歴から受付・再送・競合拒否・引継・回答・本人確認の区間と確定物理行を欠測や誤更新から守る。"""
    from packages.tools.testing.inquiry_actions99 import (
        ACTIONS,
        READS,
        SCREENS,
        WRITES,
        checked_inquiry_actions,
        delta_for,
        query_shape,
        report_rows,
    )

    assert all(query_shape(q) == q for q in ("", "catalog=true", "scope=self", "workspace=true"))
    with expected_error(ValueError, match="未登録"):
        query_shape("revision=unknown")
    checks = []
    events = []
    for action, requests in ACTIONS.items():
        checks.append(
            {
                "action": action,
                "requests": [list(v) for v in requests.elements()],
                "storage_checked": True,
                "readback": True,
                "delta": delta_for(action),
            }
        )
        for method, route, status, query in requests.elements():
            measured = READS[action] | (WRITES.get(action, set()) if method != "GET" else set())
            events.append([SCREENS[action], method, route, status, sorted(measured), action, query])
    checked_inquiry_actions(events, checks)
    report = "\n".join(report_rows(events, checks))
    assert "QA-332" in report and "再送・旧世代の拒否" in report
    assert "inquiry-stale332" in report and "409" in report
    assert SCREENS["inquiry-reader-board332"] == "notices"
    assert "|inquiry-reader-board332|notices|" in report
    assert "inquiry-stale332" in report and delta_for("inquiry-stale332") == []
    for altered in (checks[:-1], checks + [checks[-1]]):
        with expected_error(ValueError, match="欠落または重複"):
            checked_inquiry_actions(events, altered)
    for key, value in (("storage_checked", False), ("readback", False), ("delta", ["U doc"]), ("extra", True)):
        damaged = copy.deepcopy(checks)
        damaged[0][key] = value
        with expected_error(ValueError, match="確定行"):
            checked_inquiry_actions(events, damaged)
    damaged = copy.deepcopy(checks)
    damaged[0]["requests"].append(damaged[0]["requests"][0])
    with expected_error(ValueError, match="全通信"):
        checked_inquiry_actions(events, damaged)
    for change, reason in (
        (lambda rows: rows.pop(), "全通信"),
        (lambda rows: rows.append(rows[0]), "全通信"),
        (lambda rows: rows[0].__setitem__(0, "documents"), "起点"),
        (
            lambda rows: next(x for x in rows if x[5] == "inquiry-reader-board332").__setitem__(
                0, "activity-history"
            ),
            "起点",
        ),
        (lambda rows: rows[0][4].append("UPDATE doc"), "読込に更新"),
        (
            lambda rows: next(x for x in rows if x[1] == "POST" and x[5] == "inquiry-create332")[4].append(
                "UPDATE doc"
            ),
            "実行SQL更新",
        ),
        (
            lambda rows: next(x for x in rows if x[5] == "history-detail332")[4].remove("SELECT audit-trace"),
            "読取り",
        ),
        (
            lambda rows: next(x for x in rows if x[5] == "inquiry-stale332")[4].append("INSERT inquiry-notice"),
            "実行SQL更新",
        ),
    ):
        damaged = copy.deepcopy(events)
        change(damaged)
        with expected_error(ValueError, match=reason):
            checked_inquiry_actions(damaged, checks)


def test_dashboard_action_receipt(expected_error):
    """組織作成と入力拒否、閲覧集計・所属失効拒否、監査・公開通知を確定行と全通信の欠測から守る。"""
    from packages.tools.testing.dashboard_actions99 import (
        ACTIONS,
        READS,
        SCREENS,
        WRITES,
        checked_dashboard_actions,
        delta_for,
        query_shape,
        report_rows,
    )

    assert all(query_shape(q) == q for q in ("", "catalog=true", "by_group=true", "after=&limit=11"))
    with expected_error(ValueError, match="未登録"):
        query_shape("revision=unknown")
    checks = []
    events = []
    for action, requests in ACTIONS.items():
        checks.append(
            {
                "action": action,
                "requests": [list(v) for v in requests.elements()],
                "storage_checked": True,
                "readback": True,
                "delta": delta_for(action),
            }
        )
        for method, route, status, query in requests.elements():
            measured = READS[action] | (WRITES.get(action, set()) if method != "GET" else set())
            events.append([SCREENS[action], method, route, status, sorted(measured), action, query])
    checked_dashboard_actions(events, checks)
    report = "\n".join(report_rows(events, checks))
    assert "QA-334" in report and "入力拒否・認可拒否" in report
    assert "metrics-denied334" in report and "403" in report
    assert "metrics-denied334" in report and delta_for("metrics-denied334") == []
    for altered in (checks[:-1], checks + [checks[-1]]):
        with expected_error(ValueError, match="欠落または重複"):
            checked_dashboard_actions(events, altered)
    for key, value in (("storage_checked", False), ("readback", False), ("delta", ["U doc"]), ("extra", True)):
        damaged = copy.deepcopy(checks)
        damaged[0][key] = value
        with expected_error(ValueError, match="確定行"):
            checked_dashboard_actions(events, damaged)
    damaged = copy.deepcopy(checks)
    damaged[1]["requests"].append(damaged[1]["requests"][0])
    with expected_error(ValueError, match="全通信"):
        checked_dashboard_actions(events, damaged)
    for change, reason in (
        (lambda rows: rows.pop(), "全通信"),
        (lambda rows: rows.append(rows[0]), "全通信"),
        (lambda rows: rows[0].__setitem__(0, "documents"), "起点"),
        (lambda rows: rows[0][4].append("UPDATE doc"), "読込に更新"),
        (
            lambda rows: next(x for x in rows if x[1] == "POST" and x[5] == "group-create334")[4].append(
                "UPDATE doc"
            ),
            "実行SQL更新",
        ),
        (
            lambda rows: next(x for x in rows if x[5] == "audit-view334")[4].remove("SELECT audit"),
            "読取り",
        ),
        (
            lambda rows: next(x for x in rows if x[5] == "metrics-denied334")[4].append("INSERT notice"),
            "読込に更新",
        ),
    ):
        damaged = copy.deepcopy(events)
        change(damaged)
        with expected_error(ValueError, match=reason):
            checked_dashboard_actions(damaged, checks)


def test_screen_complete_gate(expected_error):
    """全画面APIの成功区間を正式集約で必須とし、契約と証跡の同時欠落・未タグの成功を拒否する。"""
    from packages.tools.testing import browser_contract as browser
    from packages.tools.testing.screen_routes import route_coverage_rows

    families = [
        ("執筆", browser.ACTIONS),
        ("添付取得", browser.READER_ACTIONS),
        ("管理", browser.ADMIN_ACTIONS),
        ("読者", browser.JOURNEY_ACTIONS),
        ("閲覧申請", browser.ACCESS_ACTIONS),
        ("執筆審査", browser.WRITER_JOURNEY_ACTIONS),
        ("構成管理", browser.SETTINGS_ACTIONS),
        ("レビュー", browser.REVIEW_ACTIONS),
        ("履歴・問い合わせ", browser.INQUIRY_ACTIONS),
        ("組織・集計・通知", browser.DASHBOARD_ACTIONS),
        ("個人下書き再送", browser.DRAFT_RETRY_ACTIONS),
    ]
    checks = []
    events = []
    for _, actions in families:
        for name, cases in actions.items():
            checks.append({"action": name})
            events.extend(
                ["workspace", m, p, status, ["SELECT doc"], name, q] for m, p, status, q in cases.elements()
            )
    spec = app.openapi()
    wanted = {(row[4], row[5]) for row in inventory(spec)}
    assert {(r[1], r[2]) for r in events if 200 <= r[3] < 300} == wanted
    assert f"{len(wanted)}/{len(wanted)}" in "\n".join(route_coverage_rows(spec, events, checks, families))
    # 正式集約は、区間契約そのものとその証跡を一緒に削除しても未到達を合格にしない。
    removed = "usage-view334"
    omitted = ("GET", "/api/usage")
    reduced = [(label, {k: v for k, v in actions.items() if k != removed}) for label, actions in families]
    assert any(removed in actions for _, actions in families)
    reduced_checks = [r for r in checks if r["action"] != removed]
    reduced_events = [r for r in events if len(r) != 7 or r[5] != removed]
    # 通常の画面通信200だけを残しても、厳密区間の検査が欠落している。
    reduced_events.append(["activity", *omitted, 200, ["SELECT audit"]])
    with expected_error(ValueError, match="画面APIの成功区間未確認：GET /api/usage"):
        route_coverage_rows(spec, reduced_events, reduced_checks, reduced)
    diagnostic = route_coverage_rows(spec, reduced_events, reduced_checks, reduced, require_complete=False)
    assert f"{len(wanted) - 1}/{len(wanted)}" in "\n".join(diagnostic) and "残り1経路" in "\n".join(diagnostic)
    missing_row = next(row for row in diagnostic if row.startswith("|[GET /api/usage]"))
    assert "activity:200" in missing_row and "未区間化・完全な成功区間なし" in missing_row
    assert "確定差分" in missing_row
    # 登録済み契約と全HTTPの成功が揃っても、画面ラベルがないものは区間成功へ加えない。
    relabeled = copy.deepcopy(events)
    for event in relabeled:
        if event[1:3] == list(omitted):
            event[0] = "fixture"
    with expected_error(ValueError, match="画面APIの成功区間未確認：GET /api/usage"):
        route_coverage_rows(spec, relabeled, checks, families)


def _check_draft_retry99_receipts(tmp_path, monkeypatch, expected_error):
    """確定済み応答消失の再送区間はHTTP成功とブラウザー失敗を別々に受領し、欠測と別主体を拒否する。"""
    import json
    from hashlib import sha256

    from fastapi import Request
    from fastapi.testclient import TestClient

    from packages.backend.src.api import principal
    from packages.database.src.store import Store
    from packages.tools.testing import browser_contract
    from packages.tools.testing import draft_retry99 as retry
    from tests.e2e.trace99_snapshot import snapshot

    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "objects"))
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-retry-origin")
    monkeypatch.chdir(tmp_path)
    (tmp_path / "build/evidence").mkdir(parents=True)
    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(Store, "sql", Store.sql)

    def identity(request: Request):
        actor = request.headers.get("x-synthetic-actor", "writer")
        request.scope["fumitsugi.test.actor"] = actor
        return actor, False, False

    monkeypatch.setitem(app.dependency_overrides, principal, identity)
    checks = []
    phases = []
    with TestClient(browser_contract.observe(app)) as client:
        project = client.post(
            "/api/groups",
            json={"name": "再送照合", "kind": "プロジェクト", "leaders": ["writer"], "members": ["reviewer"]},
        )
        assert project.status_code == 201
        doc = client.post("/api/documents", json={"project": project.json()["id"]})
        assert doc.status_code == 201
        resource = "/api/documents/" + doc.json()["id"]
        revision = client.post(
            resource + "/revisions",
            json={"title": "旧公開版", "expected": 1, "sections": [{"heading": "節", "text": "原本"}]},
        )
        assert revision.status_code == 201 and revision.json()["published"]
        sequence = revision.json()["sequence"]
        endpoint = resource + "/personal-draft"
        first = {
            "expected": sequence,
            "generation": 0,
            "retry_id": "a" * 32,
            "title": "再送照合",
            "text": "初回",
            "attachments": [{"name": "a.txt", "data": "YQ=="}],
        }
        next_body = {**first, "generation": 1, "retry_id": "b" * 32, "text": "変更"}
        before = snapshot()
        for action, body, delivery in (
            (retry.LOST, first, "failed"),
            (retry.REPLAY, first, 200),
            (retry.REPLAY, next_body, 200),
        ):
            response = client.put(
                endpoint, json=body, headers={"x-test-screen": "workspace", "x-test-action": action}
            )
            assert response.status_code == 200
            after = snapshot()
            rows, now = before["rows"], after["rows"]
            delta = sorted(
                ("U " if key in rows else "C ") + key.split("/")[0]
                for key in rows.keys() | now.keys()
                if rows.get(key) != now.get(key)
            )
            assert before["objects"] == after["objects"]
            phases.append(
                {
                    "actor": "writer",
                    "retry": body["retry_id"],
                    "request": sha256(response.request.content).hexdigest(),
                    "response": sha256(response.content).hexdigest(),
                    "generation": body["generation"],
                    "saved": response.json()["generation"],
                    "delta": delta,
                    "sequence": sequence,
                }
            )
            before = after
        # The server guard uses the fixture principal's actual resolved identity, not a receipt-supplied label.
        with expected_error(ValueError, match="認可主体"):
            client.put(
                endpoint,
                json=next_body,
                headers={
                    "x-test-screen": "workspace",
                    "x-test-action": retry.REPLAY,
                    "x-synthetic-actor": "reviewer",
                },
            )
    events = [json.loads(line) for line in (tmp_path / "build/evidence/browser.jsonl").read_text().splitlines()]
    checks = [
        {
            "action": retry.LOST,
            "requests": [["PUT", retry.DRAFT, "failed", ""]],
            "phases": phases[:1],
            "dom": "failure-new-input-retained",
        },
        {
            "action": retry.REPLAY,
            "requests": [["PUT", retry.DRAFT, 200, ""]] * 2,
            "phases": phases[1:],
            "dom": "saved-new-input-retained",
        },
    ]
    retry.checked_actions(events, checks)
    assert "ブラウザー到達" in "\n".join(retry.report_rows(events, checks))
    assert retry.query_shape("", "writer") == ""
    for query, actor in (("x=1", "writer"), ("", "reviewer"), ("", None)):
        with expected_error(ValueError, match="認可主体"):
            retry.query_shape(query, actor)
    for altered in (checks[:-1], checks + [checks[0]]):
        with expected_error(ValueError, match="欠落または重複"):
            retry.checked_actions(events, altered)
    for key, value in (
        ("actor", "reviewer"),
        ("retry", None),
        ("retry", "bad"),
        ("request", None),
        ("request", "bad"),
        ("response", "bad"),
        ("generation", True),
        ("generation", 9),
        ("saved", True),
        ("saved", 9),
        ("sequence", True),
        ("sequence", 0),
        ("delta", ["U doc"]),
    ):
        damaged = copy.deepcopy(checks)
        damaged[0]["phases"][0][key] = value
        with expected_error(ValueError, match="確定行"):
            retry.checked_actions(events, damaged)
    for key, value in (
        ("retry", "c" * 32),
        ("request", "c" * 64),
        ("response", "c" * 64),
        ("sequence", sequence + 1),
    ):
        damaged = copy.deepcopy(checks)
        damaged[1]["phases"][0][key] = value
        with expected_error(ValueError, match="同一要求"):
            retry.checked_actions(events, damaged)
    for key in ("retry", "request", "response"):
        damaged = copy.deepcopy(checks)
        damaged[1]["phases"][1][key] = damaged[0]["phases"][0][key]
        with expected_error(ValueError, match="同一要求"):
            retry.checked_actions(events, damaged)
    for key, value in (("requests", []), ("dom", "saved"), ("phases", None), ("phases", []), ("extra", True)):
        damaged = copy.deepcopy(checks)
        damaged[0][key] = value
        with expected_error(ValueError, match="ブラウザー応答"):
            retry.checked_actions(events, damaged)
    selected = [e for e in events if len(e) == 7]
    for changed in (selected[:-1], selected + [selected[0]], selected[::-1]):
        with expected_error(ValueError, match="サーバー実通信"):
            retry.checked_actions(changed, checks)
    for change in (
        lambda row: row.__setitem__(0, "fixture"),
        lambda row: row[4].append("UPDATE rev"),
        lambda row: row[4].remove("SELECT doc"),
    ):
        damaged = copy.deepcopy(selected)
        change(damaged[0])
        with expected_error(ValueError, match="実行SQL"):
            retry.checked_actions(damaged, checks)
    for value in (None, {}):
        damaged = copy.deepcopy(checks)
        damaged[0]["phases"][0] = value
        with expected_error(ValueError, match="確定行"):
            retry.checked_actions(events, damaged)
