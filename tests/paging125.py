"""同一の合成DBに対するAPI経路のページ計測。"""

from math import ceil
from time import perf_counter

from fastapi.testclient import TestClient

from packages.database.src.objects import Objects as RevisionObjects


class VersionCursor:
    """世代だけの実SQL返却行を、本文decodeとは別に計上する。"""

    def __init__(self, cursor, rows, bytes_, kind):
        self.cursor, self.rows, self.bytes, self.kind = cursor, rows, bytes_, kind

    def fetchall(self):
        found = self.cursor.fetchall()
        self.rows[self.kind] += len(found)
        self.bytes[self.kind] += sum(len(str(v).encode()) for row in found for v in row)
        return found

    def __iter__(self):
        return iter(self.fetchall())


def count_versions(cursor, statement, args, rows, bytes_, query_rows=None, query_bytes=None):
    if statement.startswith("SELECT id,version FROM entries WHERE kind=? AND id IN ("):
        return VersionCursor(cursor, rows, bytes_, args[0])
    if query_rows is not None:
        from packages.database.src import store

        names = {
            store.CATALOG_COUNTS_SQLITE: "aggregate",
            store.CATALOG_KEYS_SQLITE: "page-key",
            store.CATALOG_REVERSE_KEYS_SQLITE: "page-key",
            store.CATALOG_REFERENCE_KEYS_SQLITE: "reference-key",
            store.CATALOG_METADATA_SQLITE: "metadata-key",
            "SELECT id,version FROM entries WHERE kind='group' ORDER BY id": "group-key",
        }
        if statement in names:
            return VersionCursor(cursor, query_rows, query_bytes, names[statement])
    return cursor


def measure(
    app,
    reads,
    read_bytes,
    statements,
    visible,
    notices,
    group,
    subjects,
    version_reads,
    version_bytes,
    query_rows,
    query_bytes,
    monkeypatch,
):
    samples = 20
    results = {}
    # 受入の通信証跡とは独立に、実FastAPIを同じ認証・DBで繰返す。
    with TestClient(app) as http:

        def sample(label, path, params, pick, expected, compare=False):
            from packages.backend.src import catalog

            elapsed = {"current": [], "before": []}
            counts = {"current": [], "before": []}
            for index in range(samples):
                modes = ("before", "current") if index % 2 == 0 else ("current", "before")
                for mode in modes if compare else ("current",):
                    reads.clear()
                    read_bytes.clear()
                    statements.clear()
                    version_reads.clear()
                    version_bytes.clear()
                    query_rows.clear()
                    query_bytes.clear()
                    with monkeypatch.context() as patch:
                        if mode == "before":
                            patch.setattr(
                                catalog,
                                "page",
                                lambda *args, **kwargs: catalog.window_page(*args, **kwargs, projection=False),
                            )
                        start = perf_counter()
                        response = http.get(path, params=params)
                        elapsed[mode].append((perf_counter() - start) * 1000)
                    assert response.status_code == 200 and pick(response.json()) == expected
                    assert all(statement.startswith("SELECT ") for statement, _ in statements)
                    version_keys = {}
                    for query, args in statements:
                        if query.startswith("SELECT id,version FROM entries WHERE kind=? AND id IN ("):
                            kind = args[0]
                            version_keys[kind] = version_keys.get(kind, 0) + len(args) - 1
                    identity_sql = sum(
                        query == "SELECT id,version,payload FROM entries WHERE kind=? AND id=?"
                        and tuple(args) == ("governance", "administrators")
                        for query, args in statements
                    )
                    counts[mode].append(
                        (
                            len(statements),
                            dict(sorted(reads.items())),
                            dict(sorted(read_bytes.items())),
                            len(response.content),
                            dict(sorted(version_reads.items())),
                            dict(sorted(version_bytes.items())),
                            sum(
                                q.startswith("SELECT id,version FROM entries WHERE kind=? AND id IN (")
                                for q, _ in statements
                            ),
                            version_keys,
                            identity_sql,
                            dict(sorted(query_rows.items())),
                            dict(sorted(query_bytes.items())),
                        )
                    )

            def result(mode):
                assert all(row == counts[mode][0] for row in counts[mode])
                (
                    count,
                    decoded,
                    decoded_bytes,
                    size,
                    checked_rows,
                    checked_bytes,
                    version_sql,
                    version_keys,
                    identity_sql,
                    projected,
                    projected_bytes,
                ) = counts[mode][0]
                assert version_sql == sum(ceil(n / 400) for n in version_keys.values()) and identity_sql == 2
                assert checked_rows.get("doc", 0) == (decoded.get("doc-summary", 0) or decoded.get("doc", 0))
                return dict(
                    samples=samples,
                    sql=count,
                    rows=decoded,
                    decoded_bytes=decoded_bytes,
                    bytes=size,
                    version_sql=version_sql,
                    version_keys=version_keys,
                    identity_sql=identity_sql,
                    version_rows=checked_rows,
                    version_logical_bytes=checked_bytes,
                    query_rows=projected,
                    query_bytes=projected_bytes,
                    elapsed_ms=elapsed[mode],
                    p95_ms=round(sorted(elapsed[mode])[ceil(samples * 0.95) - 1], 3),
                )

            results[label] = result("current")
            if compare:
                results[label + "-before"] = result("before")
            return results[label]

        def docs(rows):
            return [(row["id"], row["revision"]) for row in rows]

        def people(rows):
            return [row["subject"] for row in rows]

        catalog_all = sample("catalog-legacy", "/api/documents", {}, docs, visible)
        notice_all = sample("notice-legacy", "/api/notices", {}, docs, notices)
        roster_path = "/api/groups/" + group + "/members"
        roster_all = sample("roster-legacy", roster_path, {}, people, subjects)
        for position, label in ((0, "first"), (1, "middle"), (2, "last")):
            for kind, rows, full in (
                ("catalog", visible, catalog_all),
                ("notice", notices, notice_all),
                ("roster", subjects, roster_all),
            ):
                offsets = (0, len(rows) // 20 * 10, (len(rows) - 1) // 10 * 10)
                offset = offsets[position]
                expected = rows[offset : offset + 10]
                if kind == "catalog":
                    page = sample(
                        kind + "-" + label,
                        "/api/catalog",
                        {"number": offset // 10 + 1},
                        lambda body: (body["total"], docs(body["rows"])),
                        (len(rows), expected),
                        compare=True,
                    )
                elif kind == "notice":
                    page = sample(
                        kind + "-" + label,
                        "/api/notices",
                        {"limit": 10, "after": rows[offset - 1][0] if offset else ""},
                        docs,
                        expected,
                    )
                    assert page["rows"]["doc"] <= 100
                    assert page["sql"] < full["sql"]
                else:
                    page = sample(
                        kind + "-" + label, roster_path, {"limit": 10, "offset": offset}, people, expected
                    )
                category = "profile" if kind == "roster" else "rev"
                assert page["rows"][category] == len(expected)
                assert page["bytes"] * 5 < full["bytes"]
    return {"measurements": results}


def metadata_pages(
    app,
    reads,
    read_bytes,
    statements,
    version_reads,
    version_bytes,
    query_rows,
    query_bytes,
    tags,
    tag_id,
    project_id,
    monkeypatch,
):
    """既存の805文書の分類付き実HTTPを、原本経路と投影経路で交互に計測する。"""
    import hashlib
    import json
    import os
    import sqlite3
    from contextlib import closing

    from packages.backend.src import catalog
    from packages.database.src import store

    samples = 11
    pages = (1, len(tags) // 20 + 1, ceil(len(tags) / 10))
    measured = {}

    def no_object(*args):
        raise AssertionError("分類一覧は本文を読取りません。")

    def query_plans():
        # EXPLAIN は実HTTPが発行したSQL/bindの複製を別のSQLite接続で評価。
        # 計測したHTTPのSQL発行回数や行数へ混ぜない。
        found = {}
        with closing(sqlite3.connect(os.environ["WIKI_DB"])) as conn:
            for statement, args in statements:
                if statement == store.CATALOG_SQLITE:
                    kind = "window"
                elif statement == store.CATALOG_METADATA_SQLITE:
                    kind = "projection"
                    keys = json.loads(args[1])
                    assert args[0] == tag_id and 0 < len(keys) <= 100 and len(set(keys)) == len(keys)
                elif (
                    args
                    and args[0] == "rev"
                    and statement.startswith("SELECT id,version,payload FROM entries WHERE kind=? AND id IN (")
                ):
                    kind = "revision"
                elif (
                    args
                    and args[0] == "rev"
                    and statement.startswith("SELECT id,version FROM entries WHERE kind=? AND id IN (")
                ):
                    kind = "revision-version"
                else:
                    continue
                lines = [row[-1] for row in conn.execute("EXPLAIN QUERY PLAN " + statement, args)]
                plans = found.setdefault(kind, [])
                if lines not in plans:
                    plans.append(lines)
        return found

    with monkeypatch.context() as guard, TestClient(app) as http:
        guard.setattr(RevisionObjects, "read", no_object)
        for label, page in zip(("first", "middle", "last"), pages, strict=True):
            expected = tags[(page - 1) * 10 : page * 10]
            elapsed = {"before": [], "after": []}
            costs = {"before": [], "after": []}
            bodies = []
            for index in range(samples):
                for mode in ("before", "after") if index % 2 == 0 else ("after", "before"):
                    for counter in (reads, read_bytes, version_reads, version_bytes, query_rows, query_bytes):
                        counter.clear()
                    statements.clear()
                    with monkeypatch.context() as patch:
                        if mode == "before":
                            patch.setattr(
                                catalog,
                                "page",
                                lambda *args, **kwargs: catalog.window_page(*args, **kwargs, projection=False),
                            )
                        start = perf_counter()
                        response = http.get(
                            "/api/catalog", params={"number": page, "metadata": tag_id, "space": project_id}
                        )
                        elapsed[mode].append((perf_counter() - start) * 1000)
                    assert response.status_code == 200
                    body = response.json()
                    assert (body["number"], body["total"]) == (page, len(tags))
                    assert [(row["id"], row["revision"]) for row in body["rows"]] == expected
                    assert body["permitted"] == [] and body["work"] and project_id in body["spaces"]
                    assert all(statement.startswith("SELECT ") for statement, _ in statements)
                    bodies.append(response.content)
                    cost = {
                        "sql": len(statements),
                        "window_sql": sum(statement == store.CATALOG_SQLITE for statement, _ in statements),
                        "projection_sql": sum(
                            statement == store.CATALOG_METADATA_SQLITE for statement, _ in statements
                        ),
                        "rows": dict(reads),
                        "decoded_bytes": dict(read_bytes),
                        "version_rows": dict(version_reads),
                        "version_logical_bytes": dict(version_bytes),
                        "query_rows": dict(query_rows),
                        "query_bytes": dict(query_bytes),
                        "http_bytes": len(response.content),
                        "http_sha256": hashlib.sha256(response.content).hexdigest(),
                        "plans": query_plans(),
                    }
                    costs[mode].append(cost)
            assert all(body == bodies[0] for body in bodies)
            pair = {}
            for mode in costs:
                assert all(cost == costs[mode][0] for cost in costs[mode])
                pair[mode] = costs[mode][0] | {
                    "samples": samples,
                    "elapsed_ms": elapsed[mode],
                    "p95_ms": round(sorted(elapsed[mode])[ceil(samples * 0.95) - 1], 3),
                }
            measured[label] = {
                "page": page,
                "total": len(tags),
                "rows": [list(item) for item in expected],
                "costs": pair,
            }
    return {"dataset_documents": 805, "object_reads": 0, "dsql_execution": False, "pages": measured}


def equivalent(app, principal, monkeypatch, targets, metadata, space, access):
    from packages.backend.src import catalog
    from packages.database.src import store

    optimized = store.Store.window
    queries = [
        {},
        {"number": 1},
        {"number": 21},
        {"number": 99},
        {"number": 2, "metadata": metadata},
        {"number": 1, "space": space},
        {"number": 1, "metadata": metadata, "space": space},
        {"references": targets},
        {"number": 1, "references": targets},
    ]
    count = 0
    with TestClient(app) as http:
        for actor, admin in (("owner", True), ("reader", False), ("outsider", False), ("reviewer", False)):
            app.dependency_overrides[principal] = lambda a=actor, m=admin: (a, False, m)
            for params in queries:
                current = http.get("/api/catalog", params=params)
                with monkeypatch.context() as patch:
                    patch.setattr(
                        catalog,
                        "page",
                        lambda *args, **kwargs: catalog.window_page(*args, **kwargs, projection=False),
                    )
                    patch.setattr(
                        store.Store,
                        "window",
                        lambda db, kind, after, limit, **options: optimized(db, kind, after, limit),
                    )
                    legacy = http.get("/api/catalog", params=params)
                assert current.status_code == legacy.status_code == 200
                assert current.json() == legacy.json(), (actor, params)
                if actor in access and "references" in params:
                    assert {row["id"] for row in current.json()["permitted"]} == access[actor]
                count += 1
    return count


def sql_dialect():
    """DSQLのSQL・パラメータ契約を比較する。実クラスタへの接続はしない。"""
    import json
    from unittest.mock import MagicMock

    from packages.database.src.store import (
        CATALOG_COUNTS_DSQL,
        CATALOG_DSQL,
        CATALOG_KEYS_DSQL,
        CATALOG_METADATA_DSQL,
        CATALOG_REFERENCE_KEYS_DSQL,
        CATALOG_REVERSE_KEYS_DSQL,
        CATALOG_SUMMARY_DSQL,
        Store,
    )

    conn = MagicMock()
    board = Store(conn)
    membership = ["x' OR TRUE --", "y"]
    assert board.window("doc", "old", 100, memberships=membership) == []
    conn.execute.assert_called_once_with(
        CATALOG_DSQL.replace("?", "%s"), ("doc", "old", json.dumps(membership), 100)
    )
    assert "x' OR TRUE" not in conn.execute.call_args.args[0]
    assert "jsonb_array_elements_text" in CATALOG_DSQL
    conn.reset_mock()
    assert board.window("doc", "old", 100, memberships=membership, summary=True) == []
    conn.execute.assert_called_once_with(
        CATALOG_SUMMARY_DSQL.replace("?", "%s"), ("doc", "old", json.dumps(membership), 100)
    )
    assert "x' OR TRUE" not in conn.execute.call_args.args[0]
    assert "jsonb_build_object" in CATALOG_SUMMARY_DSQL
    conn.reset_mock()
    assert board.catalog_counts("doc", "person", membership, membership, record=False) == ()
    conn.execute.assert_called_once_with(
        CATALOG_COUNTS_DSQL.replace("?", "%s"), ("person", json.dumps(membership), json.dumps(membership))
    )
    conn.reset_mock()
    assert board.catalog_keys("doc", membership, "person", membership, membership, 10, 20, record=False) == ()
    conn.execute.assert_called_once_with(
        CATALOG_KEYS_DSQL.replace("?", "%s"),
        (json.dumps(membership), "person", json.dumps(membership), json.dumps(membership), 10, 20),
    )
    conn.reset_mock()
    assert (
        board.catalog_keys("doc", membership, "person", membership, membership, 10, 20, True, record=False) == ()
    )
    conn.execute.assert_called_once_with(
        CATALOG_REVERSE_KEYS_DSQL.replace("?", "%s"),
        (json.dumps(membership), "person", json.dumps(membership), json.dumps(membership), 10, 20),
    )
    conn.reset_mock()
    assert board.catalog_reference_keys("doc", membership, membership, membership, record=False) == ()
    conn.execute.assert_called_once_with(
        CATALOG_REFERENCE_KEYS_DSQL.replace("?", "%s"),
        (json.dumps(membership), json.dumps(membership), json.dumps(membership)),
    )
    assert "x' OR TRUE" not in conn.execute.call_args.args[0]
    conn.reset_mock()
    assert board.catalog_metadata("rev", membership, membership[0]) == {}
    conn.execute.assert_called_once_with(
        CATALOG_METADATA_DSQL.replace("?", "%s"),
        (membership[0], json.dumps(membership)),
    )
    assert "x' OR TRUE" not in conn.execute.call_args.args[0]
    conn.reset_mock()
    conn.execute.return_value = [(membership[0], 4, "doc"), (membership[1], 5, None)]
    assert board.catalog_metadata("rev", membership, membership[0]) == {
        membership[0]: {"id": membership[0], "document": "doc", "status": "公開済み", "candidate": False},
        membership[1]: {"candidate": True},
    }
    return True


def remaining_measurements(client, monkeypatch, actors, groups, visible):
    """実HTTPの候補削減、旧経路と同一応答、権限変更の再評価を記録する。"""
    from collections import Counter

    from packages.backend.src.api import app, principal
    from packages.backend.src.wiki import Wiki
    from packages.database.src import store

    reads, bytes_read, queries = Counter(), Counter(), []
    decode, sql, window, _search_documents = (
        store.Store.decode,
        store.Store.sql,
        store.Store.window,
        Wiki.search_documents,
    )

    def note_decode(db, kind, row):
        reads[kind] += 1
        bytes_read[kind] += len(row[2].encode())
        return decode(db, kind, row)

    def note_sql(db, query, args=()):
        queries.append((query, args))
        return sql(db, query, args)

    monkeypatch.setattr(store.Store, "decode", note_decode)
    monkeypatch.setattr(store.Store, "sql", note_sql)
    report = {}
    samples = 11

    def sample(send, legacy=False):
        elapsed = []
        counts = []
        payloads = []
        with monkeypatch.context() as patch:
            if legacy:
                patch.setattr(
                    store.Store, "window", lambda db, kind, after, limit, **_: window(db, kind, after, limit)
                )
                patch.setattr(Wiki, "search_documents", lambda wiki: wiki.db.rows("doc"))
            for _ in range(samples):
                reads.clear()
                bytes_read.clear()
                queries.clear()
                start = perf_counter()
                response = send()
                elapsed.append((perf_counter() - start) * 1000)
                assert response.status_code == 200
                assert all(query.startswith("SELECT ") for query, _ in queries)
                statements = [query for query, args in queries if args and args[0] == "doc"]
                counts.append((len(queries), dict(reads), dict(bytes_read), len(response.content), statements))
                payloads.append(response.json())
        assert all(row == counts[0] for row in counts)
        assert all(payload == payloads[0] for payload in payloads)
        count, decoded, read_bytes, length, statements = counts[0]
        return payloads[0], dict(
            samples=samples,
            sql=count,
            rows=decoded,
            decoded_bytes=read_bytes,
            bytes=length,
            elapsed_ms=elapsed,
            p95_ms=round(sorted(elapsed)[ceil(samples * 0.95) - 1], 3),
            document_statements=statements,
        )

    def compare(label, send, expected):
        current, after = sample(send)
        former, before = sample(send, legacy=True)
        assert current == former == expected
        assert after["rows"].get("doc", 0) < before["rows"].get("doc", 0)
        assert after["sql"] <= before["sql"]
        assert after["decoded_bytes"].get("doc", 0) < before["decoded_bytes"].get("doc", 0)
        assert after["bytes"] == before["bytes"]
        assert store.CATALOG_SQLITE in after["document_statements"]
        report[label] = dict(before=before, after=after)
        return current

    for actor in actors:
        app.dependency_overrides[principal] = lambda a=actor: (a, False, False)
        keys = visible[actor]
        for offset, name in ((0, "first"), (len(keys) // 20 * 10, "middle"), ((len(keys) - 1) // 10 * 10, "last")):
            after = keys[offset - 1] if offset else ""
            for endpoint in ("documents", "notices"):
                full = client.get("/api/" + endpoint).json()
                assert [row["id"] for row in full] == keys

                def send(e=endpoint):
                    return client.get("/api/" + e, params={"limit": 10, "after": after})

                result = compare(actor + "-" + endpoint + "-" + name, send, full[offset : offset + 10])
                assert [row["id"] for row in result] == keys[offset : offset + 10]

        def search():
            return client.post("/api/search", json={"query": "復旧手順"})

        with monkeypatch.context() as patch:
            patch.setattr(Wiki, "search_documents", lambda wiki: wiki.db.rows("doc"))
            expected = search().json()
        assert len(expected) == 20 and {row["document"] for row in expected} <= set(keys)
        compare(actor + "-search", search, expected)

    # 管理者でなく、全候補の閲覧範囲に所属する執筆者も3つのSQL窓を読み飛ばさない。
    app.dependency_overrides[principal] = lambda: ("owner", False, False)

    def tail_search():
        return client.post("/api/search", json={"query": "末尾専用語"})

    current, after = sample(tail_search)
    former, before = sample(tail_search, legacy=True)
    assert current == former and current[0]["document"] == f"{805:032x}"
    assert before["rows"]["doc"] == after["rows"]["doc"]
    assert after["document_statements"].count(store.CATALOG_SQLITE) == 3
    report["owner-search-tail"] = dict(before=before, after=after)

    app.dependency_overrides[principal] = lambda: ("reader", False, False)
    roster = "/api/groups/" + groups["roster"] + "/members"
    all_people, full = sample(lambda: client.get(roster))
    assert len(all_people) == 807
    assert all(row["name"] and row["group"] == groups["roster"] for row in all_people)
    for offset, name in ((0, "first"), (400, "middle"), (800, "last")):
        subset, page = sample(lambda o=offset: client.get(roster, params={"limit": 10, "offset": o}))
        assert subset == all_people[offset : offset + 10]
        assert page["rows"]["profile"] == len(subset) < full["rows"]["profile"]
        assert page["bytes"] * 5 < full["bytes"]
        report["roster-" + name] = dict(legacy_all=full, after=page)
    assert client.get(roster, params={"limit": 10, "offset": len(all_people)}).json() == []
    app.dependency_overrides[principal] = lambda: ("outsider", False, False)
    assert client.get(roster, params={"limit": 10}).status_code == 404
    app.dependency_overrides[principal] = lambda: ("reader", False, False)
    revoked, paused = visible["reader"][0], visible["reader"][1]
    with store.transaction(True) as db:
        scope = db.get("group", groups["reader"])
        db.put("group", {**scope, "members": []})
        roster_group = db.get("group", groups["roster"])
        db.put("group", {**roster_group, "members": [s for s in roster_group["members"] if s != "reader"]})
        record = db.get("doc", paused)
        db.put("doc", {**record, "paused": True})
    for endpoint in ("documents", "notices"):
        response = client.get("/api/" + endpoint, params={"limit": 10, "after": revoked})
        assert response.status_code == 200 and response.json() == []
    response = client.post("/api/search", json={"query": "復旧手順"})
    assert response.status_code == 200 and response.json() == []
    assert client.get(roster, params={"limit": 10, "offset": 400}).status_code == 404
    response = client.get("/api/catalog", params={"number": 2, "references": [revoked, paused]})
    assert response.status_code == 200
    assert response.json()["total"] == 0 and response.json()["rows"] == response.json()["permitted"] == []
    return report
