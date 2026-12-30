"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""

import json
import re
from contextvars import ContextVar
from pathlib import Path
from threading import Lock

from packages.database.src.store import SCHEMA, Store
from packages.frontend.src.web_app.routing.navigation import PATHS
from packages.tools.ci.guide_traceability import load
from packages.tools.design_docs import save
from packages.tools.testing.access_actions99 import ACTIONS as ACCESS_ACTIONS
from packages.tools.testing.access_actions99 import query_shape as access_query
from packages.tools.testing.access_actions99 import report_rows as access_rows
from packages.tools.testing.admin_actions99 import ACTIONS as ADMIN_ACTIONS
from packages.tools.testing.admin_actions99 import query_shape as admin_query
from packages.tools.testing.admin_actions99 import report_rows as admin_rows
from packages.tools.testing.browser_actions import ACTIONS, describe_actions
from packages.tools.testing.dashboard_actions99 import ACTIONS as DASHBOARD_ACTIONS
from packages.tools.testing.dashboard_actions99 import query_shape as dashboard_query
from packages.tools.testing.dashboard_actions99 import report_rows as dashboard_rows
from packages.tools.testing.draft_retry99 import ACTIONS as DRAFT_RETRY_ACTIONS
from packages.tools.testing.draft_retry99 import query_shape as draft_retry_query
from packages.tools.testing.draft_retry99 import report_rows as draft_retry_rows
from packages.tools.testing.inquiry_actions99 import ACTIONS as INQUIRY_ACTIONS
from packages.tools.testing.inquiry_actions99 import query_shape as inquiry_query
from packages.tools.testing.inquiry_actions99 import report_rows as inquiry_rows
from packages.tools.testing.manual_actions import measured_rows
from packages.tools.testing.reader_actions99 import ACTIONS as READER_ACTIONS
from packages.tools.testing.reader_actions99 import query_shape
from packages.tools.testing.reader_actions99 import report_rows as reader_rows
from packages.tools.testing.reader_journey99 import ACTIONS as JOURNEY_ACTIONS
from packages.tools.testing.reader_journey99 import query_shape as journey_query
from packages.tools.testing.reader_journey99 import report_rows as journey_rows
from packages.tools.testing.review_actions99 import ACTIONS as REVIEW_ACTIONS
from packages.tools.testing.review_actions99 import query_shape as review_query
from packages.tools.testing.review_actions99 import report_rows as review_rows
from packages.tools.testing.screen_routes import NON_SCREEN, route_coverage_rows
from packages.tools.testing.screen_routes import report_rows as screen_route_rows
from packages.tools.testing.screen_source import source_rows
from packages.tools.testing.settings_actions99 import ACTIONS as SETTINGS_ACTIONS
from packages.tools.testing.settings_actions99 import query_shape as settings_query
from packages.tools.testing.settings_actions99 import report_rows as settings_rows
from packages.tools.testing.writer_journey99 import ACTIONS as WRITER_JOURNEY_ACTIONS
from packages.tools.testing.writer_journey99 import query_shape as writer_journey_query
from packages.tools.testing.writer_journey99 import report_rows as writer_journey_rows

KINDS = set(
    "bulletin read-receipt audit-export audit-trace personal-draft personal-draft-file office-draft office-operation office-presence audit doc inquiry inquiry-audit inquiry-notice favorite hidden-view notice profile group field policy access access-history rev decision governance rule org-audit review outbox index".split()
)
SQL_KINDS = frozenset(
    f"{operation} {kind}" for operation in ("SELECT", "INSERT", "UPDATE", "DELETE") for kind in KINDS
)
ACTION_IDS = frozenset(
    (
        *ACTIONS,
        *READER_ACTIONS,
        *ADMIN_ACTIONS,
        *JOURNEY_ACTIONS,
        *ACCESS_ACTIONS,
        *WRITER_JOURNEY_ACTIONS,
        *SETTINGS_ACTIONS,
        *REVIEW_ACTIONS,
        *INQUIRY_ACTIONS,
        *DASHBOARD_ACTIONS,
        *DRAFT_RETRY_ACTIONS,
    )
)
current = ContextVar("queries", default=None)
lock = Lock()


def table_function_end(words, start):
    # entries に対する補助JSON展開だけを許可する。別の表を暗黙JOINしない。
    depth = 0
    for index in range(start, len(words)):
        depth += (words[index] == "(") - (words[index] == ")")
        if depth == 0:
            return index + 1
    raise ValueError("SQLの引数が閉じていません。")


def sql_kind(sql, params):
    # SQLの文字列リテラルを一つのトークンとして保持し、値中の ? や kind を
    # SQLの列・bindと誤認しない。未知のSQL形式は観測成功にしない。
    tokens = re.findall(r"'(?:''|[^'])*'|[a-zA-Z_][a-zA-Z_0-9]*|--|/\*|[^\s]", sql)
    words = [part.lower() for part in tokens]
    if (
        not words
        or words[0] not in ("select", "insert", "update", "delete")
        or words.count("entries") != 1
        or words.count("kind") != 1
        or words.count("?") != len(params)
        or any(part in {"--", "/*", ";", '"', "join", "union", "intersect", "except"} for part in words)
    ):
        raise ValueError("未登録または曖昧なSQL操作です。")
    op = words[0].upper()
    if op == "INSERT":
        if words != "insert into entries ( kind , id , version , payload ) values ( ? , ? , 1 , ? )".split():
            raise ValueError("未登録の追加SQLです。")
        kind = params[0]
    else:
        # 別名、複数表・複数種別、条件なしを単一保存先として認定しない。
        where = words.index("kind")
        if words[where - 1 : where + 2] != ["where", "kind", "="] or where + 2 >= len(words):
            raise ValueError("データ種別条件を特定できません。")
        if op in {"SELECT", "DELETE"}:
            if words[where - 3 : where] != ["from", "entries", "where"]:
                raise ValueError("未登録のSQLの表または別名です。")
        elif words[:3] != ["update", "entries", "set"]:
            raise ValueError("未登録の更新SQLです。")
        depth = cases = 0
        for index, word in enumerate(words):
            depth += (word == "(") - (word == ")")
            cases += (word == "case") - (word == "end")
            if (
                depth < 0
                or cases < 0
                or word == "or"
                and not depth
                and not cases
                or word == "from"
                and words[index + 1 : index + 2]
                not in (["entries"], ["json_each"], ["jsonb_array_elements"], ["jsonb_array_elements_text"])
            ):
                raise ValueError("複数保存先または条件の曖昧なSQLです。")
            if word == "from" and words[index + 1] != "entries":
                if words[index + 2 : index + 3] != ["("]:
                    raise ValueError("JSON展開関数が不正です。")
                end = table_function_end(words, index + 2)
                if words[end : end + 1] == ["as"]:
                    if end + 1 >= len(words) or not re.fullmatch(r"[a-z_][a-z_0-9]*", words[end + 1]):
                        raise ValueError("JSON展開の別名が不正です。")
                    end += 2
                    if words[end : end + 1] == ["("]:
                        end = table_function_end(words, end)
                if words[end : end + 1] not in ([], [")"], ["where"]):
                    raise ValueError("JSON展開から別保存先へ接続できません。")
        if depth or cases:
            raise ValueError("SQLの条件構造が不正です。")
        if where + 3 < len(words) and words[where + 3] not in {"and", "order", "group", "limit"}:
            raise ValueError("データ種別条件の演算が未登録です。")
        value = tokens[where + 2]
        if value == "?":
            kind = params[words[: where + 2].count("?")]
        elif re.fullmatch(r"'[a-z-]+'", value):
            kind = value[1:-1]
        else:
            raise ValueError("データ種別条件が未登録です。")
    if not isinstance(kind, str) or kind not in KINDS:
        raise ValueError("未登録のデータ種別です。")
    return op + " " + kind


def observe(app):
    original = Store.sql

    def record(db, sql, args=()):
        cursor = original(db, sql, args)
        if (queries := current.get()) is not None:
            queries.add(sql_kind(sql, args))
        return cursor

    Store.sql = record

    async def middleware(scope, receive, send):
        token = current.set(set())
        status = None

        async def emit(message):
            nonlocal status
            if message["type"] == "http.response.start":
                status = message["status"]
            await send(message)

        try:
            await app(scope, receive, emit)
            route = scope.get("route")
            if route and status:
                label = dict(scope["headers"]).get(b"x-test-screen", b"").decode("ascii")
                screen = label if label in {*PATHS.values(), "fixture"} else "initial"
                value = [screen, scope["method"], route.path_format, status, sorted(current.get())]
                action = dict(scope["headers"]).get(b"x-test-action", b"").decode("ascii")
                if action:
                    if action not in (
                        *ACTIONS,
                        *READER_ACTIONS,
                        *ADMIN_ACTIONS,
                        *JOURNEY_ACTIONS,
                        *ACCESS_ACTIONS,
                        *WRITER_JOURNEY_ACTIONS,
                        *SETTINGS_ACTIONS,
                        *REVIEW_ACTIONS,
                        *INQUIRY_ACTIONS,
                        *DASHBOARD_ACTIONS,
                        *DRAFT_RETRY_ACTIONS,
                    ):
                        raise ValueError("未登録の画面操作です。")
                    query = scope["query_string"].decode("ascii")
                    if action in READER_ACTIONS:
                        query = query_shape(query)
                    elif action in ACCESS_ACTIONS:
                        query = access_query(query)
                    elif action in ADMIN_ACTIONS:
                        query = admin_query(query)
                    elif action in JOURNEY_ACTIONS:
                        query = journey_query(query)
                    elif action in WRITER_JOURNEY_ACTIONS:
                        query = writer_journey_query(query, scope.get("fumitsugi.test.actor"), action)
                    elif action in SETTINGS_ACTIONS:
                        query = settings_query(query)
                    elif action in REVIEW_ACTIONS:
                        query = review_query(query)
                    elif action in INQUIRY_ACTIONS:
                        query = inquiry_query(query)
                    elif action in DRAFT_RETRY_ACTIONS:
                        query = draft_retry_query(query, scope.get("fumitsugi.test.actor"))
                    elif action in DASHBOARD_ACTIONS:
                        query = dashboard_query(query)
                    elif (
                        re.fullmatch(r"workspace=true&document=[0-9a-f]{32}", query)
                        and route.path_format == "/api/documents"
                    ):
                        query = "workspace=true&document={key}"
                    elif query not in ("", "workspace=true") and not (
                        query == "catalog=true"
                        and route.path_format == "/api/me"
                        or query == "view=workspace&number=1"
                        and route.path_format == "/api/catalog"
                    ):
                        raise ValueError("未登録の画面操作の照会条件です。")
                    value.extend([action, query])
                with lock, Path("build/evidence/browser.jsonl").open("a", encoding="utf-8") as output:
                    output.write(json.dumps(value) + "\n")
        finally:
            current.reset(token)

    return middleware


def matrix(spec, events):
    routes = {
        (method.upper(), path): op
        for path, methods in spec["paths"].items()
        for method, op in methods.items()
        if "operationId" in op
    }
    screens = {slug: page for page, slug in PATHS.items()} | {
        "initial": "初期表示・再読込・未分類",
        "fixture": "合成準備（画面なし）",
    }
    seen = set()
    result = set()
    # 受領時に全経路の認可を再照合する。未観測の経路も正本から除外しない。
    if any(not isinstance(p := op.get("x-fumitsugi-permission"), str) or not p.strip() for op in routes.values()):
        raise ValueError("認可が未登録です。")
    for event in events:
        if not isinstance(event, list) or len(event) not in (5, 7):
            raise ValueError("画面通信記録の形式が不正です。")
        screen, method, path, status, queries, *action = event
        if (
            not all(isinstance(v, str) for v in (screen, method, path))
            or screen not in screens
            or (method, path) not in routes
            or type(status) is not int
            or not 200 <= status < 600
            or str(status) not in routes[method, path]["responses"]
        ):
            raise ValueError("画面・経路・応答が未登録です。")
        if (method, path) in NON_SCREEN and screen in PATHS.values():
            raise ValueError("非画面経路を画面の成功に付け替えられません。")
        if (
            not isinstance(queries, list)
            or any(not isinstance(q, str) or q not in SQL_KINDS for q in queries)
            or queries != sorted(set(queries))
        ):
            raise ValueError("未登録または非正規の保存先です。")
        if action and (
            not isinstance(action[0], str) or action[0] not in ACTION_IDS or not isinstance(action[1], str)
        ):
            raise ValueError("未登録の画面操作の証跡です。")
        if 200 <= status < 300 and screen in PATHS.values():
            seen.add((method, path))
        result.add((screens[screen], method, path, status, "、".join(queries) or "SQLなし"))
    for key in (
        ("POST", "/api/documents/{key}/revisions"),
        ("POST", "/api/answers"),
        ("GET", "/api/documents/{key}"),
    ):
        if key not in seen:
            raise ValueError(f"主要操作の実通信が不足しています。{key}")
    for method, path in sorted(routes.keys() - seen):
        result.add(("画面での成功未観測", method, path, 0, "HTTP受入を参照"))
    return sorted(result)


def report(out, spec):
    records = [json.loads(row) for row in (out / "browser.jsonl").read_text().splitlines()]
    events = [row for row in records if isinstance(row, list)]
    checks = [row for row in records if isinstance(row, dict)]
    if len(events) + len(checks) != len(records) or any(
        not isinstance(row.get("action"), str) or row["action"] not in ACTION_IDS for row in checks
    ):
        raise ValueError("画面通信記録の形式が不正です。")
    [table] = re.findall(r"CREATE TABLE IF NOT EXISTS (\w+)", SCHEMA)
    [keys] = re.findall(r"PRIMARY KEY \(([^)]+)\)", SCHEMA)
    rows = [
        "# 画面とAPIの実通信",
        "",
        f"物理表 `{table}`　主キー `{keys}`。SQLは同じ要求内で実行した操作で、拒否時に巻き戻した更新も含む。",
        "",
        "|画面|操作|権限|応答|SQLと種別|",
        "|---|---|---|---|---|",
    ]
    from collections import defaultdict

    from packages.frontend.src.web_app.routing.navigation import menu
    from packages.frontend.src.web_app.runtime.guide import GUIDES

    screens = defaultdict(list)
    for steps in GUIDES.values():
        for name, image, _ in steps:
            screens[name].append(f"[{name}](screenshots/{image}.png)")
    reverse = defaultdict(set)
    permissions = defaultdict(set)
    for page, method, path, status, targets in matrix(spec, events):
        op = spec["paths"][path][method.lower()]
        reverse[(method, path)].add(page)
        permissions[op["x-fumitsugi-permission"]].add(page)
        screen = screens[page][0] if screens[page] else page
        rows.append(
            f"|{screen}|[`{method} {path}`](apis/{op['operationId']}.md)|{op['x-fumitsugi-permission']}|{status or '未観測'}|{targets}|"
        )
    rows.extend(["", "## APIから画面を探す", ""])
    for (method, path), pages in sorted(reverse.items()):
        rows.append(f"- `{method} {path}`　{'、'.join(sorted(pages))}")
    rows.extend(["", "## 権限条件から画面を探す", ""])
    for condition, pages in sorted(permissions.items()):
        rows.append(f"- {condition}　{'、'.join(sorted(pages))}")
    rows.extend(["", "## 役割ごとの入口", ""])
    for role, admin, auditor, projects, work in [
        ("一般", False, False, [], []),
        ("執筆者", False, False, [{}], [{}]),
        ("監査", False, True, [], []),
        ("管理者", True, False, [], []),
    ]:
        visible = menu(dict(admin=admin, auditor=auditor), projects, work, [])
        rows.append(f"- {role}　{'、'.join(page for pages in visible.values() for page in pages)}")
    writer_checks = [row for row in checks if row.get("action") in ACTIONS]
    reader_checks = [row for row in checks if row.get("action") in READER_ACTIONS]
    admin_checks = [row for row in checks if row.get("action") in ADMIN_ACTIONS]
    journey_checks = [row for row in checks if row.get("action") in JOURNEY_ACTIONS]
    access_checks = [row for row in checks if row.get("action") in ACCESS_ACTIONS]
    writer_journey_checks = [row for row in checks if row.get("action") in WRITER_JOURNEY_ACTIONS]
    settings_checks = [row for row in checks if row.get("action") in SETTINGS_ACTIONS]
    review_checks = [row for row in checks if row.get("action") in REVIEW_ACTIONS]
    inquiry_checks = [row for row in checks if row.get("action") in INQUIRY_ACTIONS]
    dashboard_checks = [row for row in checks if row.get("action") in DASHBOARD_ACTIONS]
    draft_retry_checks = [row for row in checks if row.get("action") in DRAFT_RETRY_ACTIONS]
    if len(writer_checks) + len(reader_checks) + len(admin_checks) + len(journey_checks) + len(
        access_checks
    ) + len(writer_journey_checks) + len(settings_checks) + len(review_checks) + len(inquiry_checks) + len(
        dashboard_checks
    ) + len(draft_retry_checks) != len(checks) or any(
        len(row) == 7
        and row[5]
        not in (
            *ACTIONS,
            *READER_ACTIONS,
            *ADMIN_ACTIONS,
            *JOURNEY_ACTIONS,
            *ACCESS_ACTIONS,
            *WRITER_JOURNEY_ACTIONS,
            *SETTINGS_ACTIONS,
            *REVIEW_ACTIONS,
            *INQUIRY_ACTIONS,
            *DASHBOARD_ACTIONS,
            *DRAFT_RETRY_ACTIONS,
        )
        for row in events
    ):
        raise ValueError("未登録の画面操作の証跡です。")
    rows.extend(
        describe_actions(spec, [row for row in events if len(row) != 7 or row[5] in ACTIONS], writer_checks)
    )
    rows.extend(reader_rows(events, reader_checks))
    rows.extend(admin_rows(events, admin_checks))
    rows.extend(journey_rows(events, journey_checks))
    rows.extend(access_rows(events, access_checks))
    rows.extend(writer_journey_rows(events, writer_journey_checks))
    rows.extend(settings_rows(events, settings_checks))
    rows.extend(review_rows(events, review_checks))
    rows.extend(inquiry_rows(events, inquiry_checks))
    rows.extend(dashboard_rows(events, dashboard_checks))
    rows.extend(draft_retry_rows(events, draft_retry_checks))
    rows.extend(screen_route_rows(spec, events))
    rows.extend(
        route_coverage_rows(
            spec,
            events,
            checks,
            (
                ("執筆基礎（QA-046）", ACTIONS),
                ("添付取得（QA-111）", READER_ACTIONS),
                ("管理・通知（QA-112）", ADMIN_ACTIONS),
                ("読者（QA-125）", JOURNEY_ACTIONS),
                ("閲覧申請（QA-124）", ACCESS_ACTIONS),
                ("執筆審査（QA-129）", WRITER_JOURNEY_ACTIONS),
                ("構成管理・本人（QA-131）", SETTINGS_ACTIONS),
                ("レビュー（QA-318）", REVIEW_ACTIONS),
                ("履歴・問い合わせ（QA-332）", INQUIRY_ACTIONS),
                ("組織・集計・通知（QA-334）", DASHBOARD_ACTIONS),
                ("個人下書き再送（QA-176・QA-232）", DRAFT_RETRY_ACTIONS),
            ),
        )
    )
    rows.extend(measured_rows(events, checks, load(Path("tests/e2e/guide_followups.json"))))
    rows.extend(source_rows())
    save(out / "browser-contract.md", rows)
