"""画面ソース・API・認可・保存先の対応を欠落させない。"""

import copy
import shutil

from packages.backend.src.api import app
from packages.tools.testing.screen_routes import NON_SCREEN, ROOT, inventory, report_rows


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
    assert any(row[4:6] == ("GET", "/api/audit-records") and "手動検索" in row[1] for row in rows)
    assert any(
        row[0] == "編集・承認" and row[4:6] == ("PUT", "/api/documents/{key}/personal-draft") for row in rows
    )
    assert any(
        row[1] == "画面遷移時の自動読込" and row[4:6] == ("GET", "/api/documents/{key}/personal-draft")
        for row in rows
    )
    output = "\n".join(report_rows(spec, [["workspace", "PUT", "/api/documents/{key}/personal-draft", 200, []]]))
    assert "workspace:200" in output and "未実行・画面通信記録なし" in output
    assert "従来の運営問い合わせ受信API" in output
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
            if request[0] != "GET":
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
