"""画面ソース・API・認可・保存先の対応を欠落させない。"""

import copy
import shutil

from packages.backend.src.api import app
from packages.tools.testing.screen_routes import DETAIL, DETAIL_TRIGGER, NON_SCREEN, ROOT, inventory, report_rows


def test_screen_route_inventory(tmp_path, expected_error):
    """OpenAPIの経路を画面起点または明示された非画面用途に分類し、実通信未観測を区別する。"""
    spec = app.openapi()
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


def test_reader_action_receipt(expected_error):
    """閲覧操作の許可・失効後の拒否を同一版の取得、実SQL、確定行に結び付け、欠測・誤更新・漏えいを拒否する。"""
    from packages.tools.testing.reader_actions99 import ACTIONS, QUERY, checked_reader_actions, query_shape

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
    checks, events = [], []
    for action, rows in ACTIONS.items():
        [request] = list(rows.elements())
        allowed = action == "attachment-allowed"
        checks.append(
            {
                "action": action,
                "requests": [list(request)],
                "storage_checked": True,
                "revision_matched": True,
                "download_count": int(allowed),
            }
        )
        events.append(
            [
                "documents",
                *request[:3],
                core + (["SELECT rev", "INSERT audit", "INSERT audit-trace"] if allowed else []),
                action,
                request[3],
            ]
        )
    checked_reader_actions(events, checks)
    for change in (
        lambda value: value.pop(),
        lambda value: value.append(value[0]),
        lambda value: value[0][4].remove("SELECT access"),
        lambda value: value[0][4].remove("INSERT audit-trace"),
        lambda value: value[1][4].append("UPDATE access"),
        lambda value: value[1][4].append("INSERT audit"),
        lambda value: value[0].__setitem__(0, "workspace"),
        lambda value: value[1].__setitem__(3, 200),
    ):
        altered = copy.deepcopy(events)
        change(altered)
        with expected_error(ValueError):
            checked_reader_actions(altered, checks)
    for field, value in (("download_count", 1), ("storage_checked", False), ("revision_matched", False)):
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
        checked_actions,
        expected_delta,
        expected_writes,
        query_shape,
        report_rows,
        required_reads,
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
        for row in requests.elements():
            events.append(
                ["documents", *row[:3], sorted(required_reads(row) | expected_writes(action, row)), action, row[3]]
            )
    checked_actions(events, checks)
    assert "最終承認後に旧引用を拒否" in "\n".join(report_rows(events, checks))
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
                READS.get(action, set()) | WRITES.get(action, set())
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

    # 旧CIのようにprofile計測を全て省略しても、設定9区間だけでは封印前の判定を通さない。
    other_events = [row for row in events if not row[5].startswith("profile-")]
    other_checks = [row for row in checks if not row["action"].startswith("profile-")]
    assert len(other_checks) == 9 and len(checks) == 16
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
        lambda rows: next(row for row in rows if row[5] == "roster-next")[4].remove("SELECT profile"),
        lambda rows: rows[0].__setitem__(0, "initial"),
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
