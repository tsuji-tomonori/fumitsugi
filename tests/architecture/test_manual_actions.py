"""手動操作の案内と、実行する通信区間の相互照合。"""

from copy import deepcopy
from pathlib import Path

from packages.frontend.src.web_app.routing.navigation import PATHS
from packages.tools.ci import guide_traceability as guide
from packages.tools.testing import browser_contract, manual_actions, screen_routes


def test_operation_guide_source(expected_error):
    """案内の対象とする全操作に正しい画面・役割・操作名・検査区間を結び、別操作へのすり替えを拒む。"""
    rules = guide.load(guide.MAP)
    trials = guide.load(Path("tests/e2e/guide_followups.json"))
    native = guide.load(Path("tests/e2e/native_guide_map.json"))
    files = guide.browser_sources()["portal"]
    inventory = guide.load(screen_routes.MANUAL_MAP)
    calls = {key: row["calls"] for key, row in inventory.items()}
    entries = rules["operations"]
    assert len(entries) == 38 and not any(row["status"] == "pending" for row in inventory.values())
    assert set(manual_actions.BINDINGS) == {key for key, row in inventory.items() if row["status"] == "segment"}
    checked = manual_actions.procedures(entries, trials)
    assert len(checked) == 31 and sum(map(len, checked.values())) == 38
    assert checked["100-bulletin-limit"][0][0] == "対象と内容を確認"
    assert checked["100-bulletin-limit"][1][0] == "この対象へ送信"
    key = "pages.governance_ui.save_field PUT /api/metadata/{key}"
    assert trials[manual_actions.BINDINGS[key][1]][:2] == ["管理者", "メタデータ・承認設定"]
    for patch in (
        {"guide": "100-audit-export"},
        {"control": "この対象へ送信"},
        {"step": "取り消します。"},
        {"result": " "},
        {"spare": "余分"},
    ):
        with expected_error(ValueError, match="案内・操作名・結果"):
            manual_actions.procedures(entries | {"bulletin-preview": entries["bulletin-preview"] | patch}, trials)
    with expected_error(ValueError, match="案内が欠落"):
        manual_actions.procedures({k: v for k, v in entries.items() if k != "bulletin-send"}, trials)
    with expected_error(ValueError, match="案内が欠落"):
        manual_actions.procedures({**entries, "extra": entries["bulletin-send"]}, trials)
    with expected_error(ValueError, match="案内・操作名・結果"):
        manual_actions.procedures(entries, {k: v for k, v in trials.items() if k != "100-notice-retry"})

    def check(*, operations=calls, mapping=rules, source=files, isolated=native):
        manual_actions.sources(operations, mapping, trials, source, isolated, screen_routes.js_tokens)

    check()
    altered = deepcopy(calls)
    altered[key][0][0] = "文書"
    with expected_error(ValueError, match="実操作区間"):
        check(operations=altered)
    for item in ("guide", "screens"):
        wrong = deepcopy(rules)
        wrong["user"]["UI-061"][item].remove("100-notice-retry")
        with expected_error(ValueError, match="実操作区間"):
            check(mapping=wrong)
    path = Path("tests/e2e/flows/dashboard_trace99.cjs")
    with expected_error(ValueError, match="実操作区間"):
        check(
            source=files | {path: files[path].replace("notice-refresh334", "other") + '\n// "notice-refresh334"'}
        )
    graph = Path("tests/e2e/flows/approval_graph105.cjs")
    with expected_error(ValueError, match="保存前確認"):
        check(source=files | {graph: ""})
    damaged = deepcopy(native)
    damaged["UI-259"]["images"].remove("native-export-revoked")
    with expected_error(ValueError, match="隔離した表計算"):
        check(isolated=damaged)


def test_operation_guide_intervals(expected_error):
    """手動更新の実行結果を自動読込や他の同一API、別画面、拒否、確定状態未検査で代用させない。"""
    trials = guide.load(Path("tests/e2e/guide_followups.json"))
    contracts = {}
    for name, actions in vars(browser_contract).items():
        if name.endswith("ACTIONS"):
            contracts.update(actions)
    events, checks = [], []
    for key, (case, shot, _, _) in manual_actions.BINDINGS.items():
        _, verb, route = key.split()
        requests = [list(request) for request in contracts[case].elements()]
        selected = [entry for entry in requests if entry[:2] == [verb, route] and 200 <= entry[2] < 300]
        assert len(selected) == 1
        _, _, status, query = selected[0]
        events.append([PATHS[trials[shot][1]], verb, route, status, [], case, query])
        checks.append({"action": case, "requests": requests, "storage_checked": True})
    rows = manual_actions.measured_rows(events, checks, trials)
    assert len([row for row in rows if row.startswith("|")]) == 40
    assert any("notice-refresh334" in row and "未読と要対応を確認" in row for row in rows)
    target = next(i for i, event in enumerate(events) if event[5] == "notice-refresh334")
    for pos, value in ((0, "initial"), (2, "/api/me"), (3, 403), (5, "notice-list334"), (6, "old=true")):
        wrong = deepcopy(events)
        wrong[target][pos] = value
        with expected_error(ValueError, match="notice-refresh334"):
            manual_actions.measured_rows(wrong, checks, trials)
    for altered in (events[:-1], [*events, events[0]]):
        with expected_error(ValueError, match="成功した通信区間"):
            manual_actions.measured_rows(altered, checks, trials)
    for altered in (checks[1:], [*checks, checks[0]], [checks[0] | {"storage_checked": False}, *checks[1:]]):
        with expected_error(ValueError, match="成功した通信区間"):
            manual_actions.measured_rows(events, altered, trials)
