"""合成ブラウザー試験に限り、画面・操作と実行SQLの種別を照合する。"""

import json
import re
from contextvars import ContextVar
from pathlib import Path
from threading import Lock

from packages.database.src.store import SCHEMA, Store
from packages.frontend.src.web_app.navigation import PATHS
from packages.tools.design_docs import save

KINDS = set(
    "bulletin read-receipt audit-export personal-draft personal-draft-file audit doc inquiry inquiry-audit inquiry-notice favorite hidden-view notice profile group field policy access access-history rev decision governance rule org-audit review outbox index".split()
)
current = ContextVar("queries", default=None)
lock = Lock()


def sql_kind(sql, params):
    op = sql.strip().split()[0].upper()
    if op not in ("SELECT", "INSERT", "UPDATE", "DELETE") or not re.search(r"\bentries\b", sql):
        raise ValueError("未登録のSQL操作です。")
    kind = "audit" if "kind='audit'" in sql else params[1 if op == "UPDATE" else 0]
    if kind not in KINDS:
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
                screen = label if label in PATHS.values() else "initial"
                value = [screen, scope["method"], route.path_format, status, sorted(current.get())]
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
    screens = {slug: page for page, slug in PATHS.items()} | {"initial": "初期表示・再読込"}
    seen = set()
    result = set()
    for screen, method, path, status, queries in events:
        op = routes[method, path]
        if not op.get("x-fumitsugi-permission") or not 200 <= status < 600:
            raise ValueError("認可か応答が未登録です。")
        if any(q.split()[-1] not in KINDS for q in queries):
            raise ValueError("未登録の保存先です。")
        if 200 <= status < 300:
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
    events = [json.loads(row) for row in (out / "browser.jsonl").read_text().splitlines()]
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

    from packages.frontend.src.web_app.guide import GUIDES
    from packages.frontend.src.web_app.navigation import menu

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
    save(out / "browser-contract.md", rows)
