"""名簿・公開通知・通知受信箱の旧互換と読み取りの独立照合。"""

import hashlib
import sqlite3
from collections import Counter
from math import ceil
from statistics import median
from time import perf_counter

from fastapi.testclient import TestClient

from packages.backend.src.api import app, principal
from packages.backend.src.wiki import Wiki
from packages.database.src import store
from packages.database.src.objects import Objects as RevisionObjects
from tests.test_publication import group


def verify_notice_pages(monkeypatch, tmp_path):
    """Synthetic original rows, real HTTP, SQLite only; no production credentials."""
    path = tmp_path / "notice125.db"
    monkeypatch.setenv("WIKI_DB", str(path))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "notice125-objects"))
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    read_keys = []
    review_target = {}
    request_documents = set()
    subjects = [f"person-{i:04d}" for i in range(805)]
    with store.transaction(True) as db:
        w = Wiki(db, RevisionObjects(), "owner", admin=True)
        root = group(w, "部署", name="名簿", members=["reader", *subjects])
        child = group(w, "部署", name="支部", parent=root["id"], members=["reader", "child"])
        hidden = group(w, "部署", name="範囲外")
        project = group(w, leaders=["owner", "reviewer"], members=[])
        for subject in [*subjects, "owner", "reader", "child"]:
            db.put("profile", dict(id=subject, name="合成 " + subject, display_name=subject))
        for i in range(805):
            key, revision = f"{i + 1:032x}", f"{i + 1000:032x}"
            access = i % 19 == 0
            paused = i in (9, 400)
            inaccessible = i % 7 == 0
            doc = dict(
                id=key,
                project=project["id"],
                owner="owner",
                sequence=1,
                viewers=[hidden["id"]] if inaccessible else [],
                published=revision,
                draft=None,
                steps=[],
                request_access=access,
                access_steps=["project_leader"] if access else [],
            )
            # 旧形式はpausedを持たない。既存読取契約で扱う。
            if paused:
                doc["paused"] = True
            db.put("doc", doc)
            db.put(
                "rev",
                dict(
                    id=revision,
                    document=key,
                    title=f"合成 {i}",
                    number=1,
                    author="owner",
                    status="公開済み",
                    votes=[],
                    steps=[],
                    created="2026-01-01T00:00:00+00:00",
                ),
            )
            if i % 9 == 0:
                db.put("notice", dict(id=revision, document=key))
                if not (access or paused or inaccessible):
                    read_keys.append((key, revision))
            if access:
                request_documents.add(key)
                for j in range(11):
                    actor = f"requester-{j:02}"
                    rid = hashlib.sha256((key + "/" + actor).encode()).hexdigest()
                    db.put(
                        "access",
                        dict(
                            id=rid,
                            document=key,
                            author=actor,
                            steps=["project_leader"],
                            votes=[],
                            status="承認待ち",
                            epoch=0,
                            generation=1,
                            time="2026-01-01T00:00:00+00:00",
                        ),
                    )
                    if not (paused or inaccessible):
                        review_target.setdefault(key, []).append(rid)
    assert len(read_keys) > 60 and len(review_target) > 30
    with sqlite3.connect(path) as conn:
        assert conn.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",)

    statements, decoded, decoded_bytes, returned, returned_bytes = [], Counter(), Counter(), Counter(), Counter()
    original_sql, original_decode = store.Store.sql, store.Store.decode

    class Cursor:
        def __init__(self, inner, category):
            self.inner, self.category = inner, category

        def record(self, row):
            if row is not None:
                returned[self.category] += 1
                returned_bytes[self.category] += sum(len(str(field).encode()) for field in row)
            return row

        def __iter__(self):
            return (self.record(row) for row in self.inner)

        def fetchone(self):
            return self.record(self.inner.fetchone())

        def fetchall(self):
            return list(self)

    def sql(db, query, args=()):
        result = original_sql(db, query, args)
        statements.append((query, args))
        if query.startswith("SELECT "):
            category = ("stamp/" if query.startswith("SELECT id,version FROM") else "data/") + str(args[0])
            return Cursor(result, category)
        return result

    def decode(db, kind, row):
        decoded[kind] += 1
        decoded_bytes[kind] += len(row[2].encode())
        return original_decode(db, kind, row)

    def point(query, args):
        return query == "SELECT id,version,payload FROM entries WHERE kind=? AND id=?" and args[0] == "doc"

    def batch(query, args):
        return (
            query.startswith("SELECT id,version,payload FROM entries WHERE kind=? AND id IN (")
            and args[0] == "doc"
        )

    def measurement(http, url, params, *, samples=11):
        times, metrics, bodies = [], [], []
        with monkeypatch.context() as patch:
            patch.setattr(store.Store, "sql", sql)
            patch.setattr(store.Store, "decode", decode)
            for _ in range(samples):
                statements.clear()
                for ledger in (decoded, decoded_bytes, returned, returned_bytes):
                    ledger.clear()
                start = perf_counter()
                response = http.get(url, params=params)
                times.append(round((perf_counter() - start) * 1000, 3))
                assert response.status_code == 200, response.text[:300]
                assert all(query.startswith("SELECT ") for query, _ in statements)
                metrics.append(
                    dict(
                        sql=len(statements),
                        decoded=dict(decoded),
                        decoded_bytes=dict(decoded_bytes),
                        returned=dict(returned),
                        returned_bytes=dict(returned_bytes),
                        response_bytes=len(response.content),
                        doc_points=sum(point(q, a) for q, a in statements),
                        doc_batches=sum(batch(q, a) for q, a in statements),
                        doc_batch_keys=sorted(key for q, a in statements if batch(q, a) for key in a[1:]),
                        doc_point_keys=sorted(a[1] for q, a in statements if point(q, a)),
                    )
                )
                bodies.append(response.json())
        assert all(row == metrics[0] for row in metrics)
        assert all(body == bodies[0] for body in bodies)
        plans = {}
        with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as conn:
            for query, args in statements:
                if query not in plans:
                    plans[query] = [r[-1] for r in conn.execute("EXPLAIN QUERY PLAN " + query, args)]
        return bodies[0], {
            **metrics[0],
            "samples": samples,
            "elapsed_ms": times,
            "p95_ms": sorted(times)[ceil(samples * 0.95) - 1],
            "median_ms": median(times),
            "plans": plans,
        }

    def during_refresh(http, url, params, change):
        original = store.Store.read_stamp
        changed = False

        def stamp(db):
            nonlocal changed
            observed = original(db)
            if not changed:
                changed = True
                with store.transaction(True) as writer:
                    change(writer)
            return observed

        with monkeypatch.context() as patch:
            patch.setattr(store.Store, "read_stamp", stamp)
            response = http.get(url, params=params)
        assert changed
        return response

    results = {}

    def login(actor):
        monkeypatch.setitem(app.dependency_overrides, principal, lambda: (actor, False, False))

    with TestClient(app) as http:
        login("reader")
        all_notice, full_notice = measurement(http, "/api/notices", {})
        assert [(x["id"], x["revision"]) for x in all_notice] == read_keys
        notice_pages = []
        for start, label in (
            (0, "first"),
            (len(read_keys) // 20 * 10, "middle"),
            ((len(read_keys) - 1) // 10 * 10, "last"),
        ):
            after = read_keys[start - 1][0] if start else ""
            page, measured = measurement(http, "/api/notices", {"limit": 10, "after": after})
            assert page == all_notice[start : start + 10]
            assert measured["decoded"]["rev"] == len(page)
            assert measured["doc_points"] == 0
            plan = measured["plans"][store.CATALOG_SQLITE]
            assert any("SEARCH entries USING INDEX" in line and "kind=? AND id>?" in line for line in plan)
            assert not any("TEMP B-TREE FOR ORDER BY" in line for line in plan)
            assert measured["response_bytes"] < full_notice["response_bytes"]
            notice_pages.append((start, page))
            results["notice-" + label] = {"legacy": full_notice, "page": measured}
        assert len({row["id"] for _, page in notice_pages for row in page}) == sum(len(p) for _, p in notice_pages)
        walked = []
        while True:
            page = http.get(
                "/api/notices", params={"limit": 10, "after": walked[-1]["id"] if walked else ""}
            ).json()
            if not page:
                break
            walked.extend(page)
        assert walked == all_notice
        roster = "/api/groups/" + root["id"] + "/members"
        all_members, full_members = measurement(http, roster, {})
        expected = [(root["id"], s) for s in sorted(["owner", "reader", *subjects])]
        expected += [(child["id"], s) for s in ["child", "owner", "reader"]]
        assert [(x["group"], x["subject"]) for x in all_members] == expected
        for start, label in ((0, "first"), (400, "middle"), (800, "last")):
            page, measured = measurement(http, roster, {"limit": 10, "offset": start})
            assert page == all_members[start : start + 10]
            assert measured["decoded"]["profile"] == len({x["subject"] for x in page})
            assert measured["response_bytes"] < full_members["response_bytes"]
            assert any(
                "SEARCH entries USING INDEX" in line and "kind=? AND id=?" in line
                for query, plan in measured["plans"].items()
                if query.startswith("SELECT id,version,payload") and " IN (" in query
                for line in plan
            )
            results["roster-" + label] = {"legacy": full_members, "page": measured}
        assert http.get(roster, params={"limit": 10, "offset": len(expected)}).json() == []
        login("outside")
        assert http.get(roster, params={"limit": 10}).status_code == 404
        assert http.get("/api/documents/" + f"{1:032x}").status_code == 404

        login("reviewer")
        for url in ("/api/messages", "/api/access-requests"):
            # 実装の現状を測る。点照会件数・所要時間を性能改善済みの条件にはしない。
            for _ in range(2):
                measurement(http, url, {}, samples=1)
            current, measured = measurement(http, url, {}, samples=21)
            assert set(measured["doc_batch_keys"]) <= request_documents
            assert set(measured["doc_point_keys"]) <= request_documents
            measured["warmup"] = 2
            if url.endswith("messages"):
                action = [row for row in current["items"] if row["kind"] == "閲覧承認依頼"]
                assert Counter(row["target"] for row in action) == {
                    rid: 1 for values in review_target.values() for rid in values
                }
                assert current["pending"] == len(action)
                assert current["unread"] == len(current["items"])
                assert current["items"] == sorted(
                    current["items"], key=lambda row: (not row["action"], row["read"], row["id"])
                )
            else:
                assert [r["id"] for r in current] == sorted(
                    rid for values in review_target.values() for rid in values
                )
            results[url] = {"current": measured}
        login("outsider")
        assert http.get("/api/access-requests").json() == []
        assert all(row["kind"] != "閲覧承認依頼" for row in http.get("/api/messages").json()["items"])
        # 物理世代再確認の直前に別取引で変更。旧ページ・旧審査権限は戻さない。
        login("reader")

        def revoke_roster(db):
            record = db.get("group", root["id"])
            db.put("group", {**record, "members": subjects})

        response = during_refresh(http, roster, {"limit": 10, "offset": 400}, revoke_roster)
        assert response.status_code == 404
        assert http.get(roster, params={"limit": 10, "offset": 400}).status_code == 404
        paused = read_keys[len(read_keys) // 2][0]

        def stop_notice(db):
            record = db.get("doc", paused)
            db.put("doc", {**record, "paused": True})

        # 変更対象が明示的に選択頁に含まれる位置から実際に照合。
        offset = read_keys.index(next(row for row in read_keys if row[0] == paused))
        response = during_refresh(
            http, "/api/notices", {"limit": 10, "after": read_keys[offset - 1][0]}, stop_notice
        )
        assert response.status_code == 200
        assert paused not in {row["id"] for row in response.json()}
        assert paused not in {row["id"] for row in http.get("/api/notices").json()}
        login("reviewer")

        def revoke_review(db):
            record = db.get("group", project["id"])
            db.put("group", {**record, "leaders": ["owner"]})

        response = during_refresh(http, "/api/messages", {}, revoke_review)
        assert response.status_code == 200 and response.json()["pending"] == 0
        assert http.get("/api/access-requests").json() == []
        assert not any(row["action"] for row in http.get("/api/messages").json()["items"])
        results["refusals"] = {
            "roster_during_refresh": 404,
            "notice_paused_omitted": True,
            "reviewer_revoked_pending": 0,
        }
        # 欠落した参照は旧来通り404。先読みで黙って除外しない。
        with store.transaction(True) as db:
            db.remove("doc", next(iter(review_target)))
        for url in ("/api/messages", "/api/access-requests"):
            assert http.get(url).status_code == 404
        results["refusals"]["missing_document"] = 404
    return results
