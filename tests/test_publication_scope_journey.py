"""FT-55 (#110) の公開版・閲覧範囲を一つの合成文書で確認する。"""

from base64 import b64encode
from collections import Counter

from fastapi.testclient import TestClient

from packages.backend.src.api import app, principal
from packages.backend.src.worker import process

OWNER = ("owner", False, False)
APPROVER = ("approver", False, False)
ADMIN = ("operations", False, True)
READER = ("continuing-reader", False, False)
FORMER = ("former-reader", False, False)
AUDITOR = ("moving-auditor", True, False)
REMAINING_AUDITOR = ("remaining-auditor", True, False)
OUTSIDE = ("unrelated-auditor", True, False)
MANUAL = "manual.txt"
V1 = ("合成・初版", "sakuraunit", "sakuraunit を台帳で確認する。", b"version-one")
V2 = ("合成・改訂版", "yukitrack", "yukitrack を当番表で確認する。", b"version-two")


def test_publication_scopes_and_versions_across_channels(tmp_path, monkeypatch, request):
    """同じ文書の通常改訂では閲覧権を維持し、範囲変更後は参照・添付・検索・引用・通知・所属監査に新しい権限を反映する。"""
    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "wiki.db"))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "objects"))
    monkeypatch.setenv("ORIGIN_SECRET", "local-only-publication-110")

    actor = ADMIN
    statuses = Counter()

    def authenticate():
        return actor

    monkeypatch.setitem(app.dependency_overrides, principal, authenticate)

    with TestClient(app) as client:

        def http(who, verb, path, status=200, **kwargs):
            nonlocal actor
            actor = who
            result = client.request(verb, "/api" + path, **kwargs)
            assert result.status_code == status, (who[0], verb, path)
            statuses[(verb, status)] += 1
            if status in (403, 404):
                assert set(result.json()) == {"detail"}, (who[0], verb, path)
            return result

        def record(stage):
            request.node.user_properties.append(("observation", "業務の観測：" + stage))

        def group(name, kind, leaders, members, **options):
            data = dict(name=name, kind=kind, leaders=leaders, members=members, **options)
            return http(ADMIN, "POST", "/groups", 201, json=data).json(), data

        owner, reviewer = OWNER[0], APPROVER[0]
        narrow, _ = group("合成・残留先", "部署", [owner], [reviewer, READER[0]])
        broad, _ = group("合成・変更前の閲覧先", "部署", [owner], [reviewer, READER[0], FORMER[0]])
        parent, _ = group("合成・文書の所属部署", "部署", [owner], [REMAINING_AUDITOR[0]])
        project, roster = group(
            "合成・文書の編集班", "プロジェクト", [owner, reviewer], [AUDITOR[0]], parent=parent["id"]
        )
        destination, target = group("合成・異動先", "部署", [owner], [])
        settings = {
            "project": project["id"],
            "viewers": [broad["id"]],
            "steps": ["project_leader"],
            "access_steps": ["project_leader"],
        }
        entry = http(OWNER, "POST", "/documents", 201, json=settings).json()
        key = entry["id"]
        path = "/documents/" + key
        attachment = f"{path}/attachments/{MANUAL}"
        access = "/access-requests/"
        audit = path + "/audit"

        def submit(sequence, version, reason):
            title, _, body, file_data = version
            return http(
                OWNER,
                "POST",
                path + "/revisions",
                201,
                json={
                    "expected": sequence,
                    "title": title,
                    "reason": reason,
                    "sections": [{"heading": "確認手順", "text": body}],
                    "attachments": [{"name": MANUAL, "data": b64encode(file_data).decode("ascii")}],
                },
            ).json()

        def approve_publication(draft):
            published = http(
                APPROVER,
                "POST",
                path + "/votes",
                json={"expected": draft["sequence"], "revision": draft["draft"], "accept": True},
            ).json()
            assert (published["published"], published["draft"]) == (draft["draft"], None)
            process(published["published"])
            return published

        def ask(who):
            pending = http(who, "POST", path + "/access-requests", 201).json()
            assert (pending["document"], pending["author"], pending["status"], pending["votes"]) == (
                key,
                who[0],
                "承認待ち",
                [],
            )
            return pending

        def approve_access(pending):
            grant = http(
                APPROVER,
                "POST",
                access + pending["id"] + "/votes",
                json={"expected": pending["generation"], "accept": True},
            ).json()
            assert (grant["status"], grant["generation"]) == ("承認済み", pending["generation"] + 1)
            return grant

        def feed(who):
            items = http(who, "GET", "/messages").json()["items"]
            return [row for row in items if row["target"] == key and row["kind"] == "公開"]

        def check_query(who, version, revision=None):
            title, query, body, _ = version
            matches = http(who, "POST", "/search", json={"query": query}).json()
            result = http(who, "POST", "/answers", json={"query": query, "document": key}).json()
            if revision is None:
                assert matches == result["citations"] == [] and result["status"] == "根拠不足"
                assert query not in result["answer"]
            else:
                assert len(matches) == 1
                [hit] = matches
                assert (hit["document"], hit["revision"], hit["section"], hit["title"], hit["text"]) == (
                    key,
                    revision,
                    1,
                    title,
                    body,
                )
                assert (result["citations"], result["status"], result["answer"]) == ([hit], "引用", body)
                return result["citations"][0]["revision"]

        def check_link(who, revision, status, file_data=None):
            params = {"revision": revision}
            result = http(who, "GET", path, status, params=params)
            downloaded = http(who, "GET", attachment, status, params=params)
            if status == 200:
                assert result.json()["id"] == revision
                assert (
                    downloaded.content == file_data and downloaded.headers["cache-control"] == "private, no-store"
                )

        def check_visible(who, version, revision):
            title, _, body, file_data = version
            read = http(who, "GET", path, params={"source": "検索"}).json()
            assert (read["id"], read["title"], read["sections"], set(read) & {"reason", "votes", "settings"}) == (
                revision,
                title,
                [{"heading": "確認手順", "text": body}],
                set(),
            )
            cited_revision = check_query(who, version, revision)
            check_link(who, cited_revision, 200, file_data)
            notices = http(who, "GET", "/notices").json()
            assert [(r["id"], r["revision"], r["title"]) for r in notices] == [(key, revision, title)]
            [notice] = feed(who)
            assert (notice["title"], notice["action"]) == (title, False)
            return cited_revision, notice["id"]

        def check_hidden(who, versions):
            http(who, "GET", path, 404)
            http(who, "GET", attachment, 404)
            for version, revision in versions:
                check_link(who, revision, 404)
                check_query(who, version)
            assert http(who, "GET", "/notices").json() == []
            assert feed(who) == []

        def export(who, **filters):
            return http(who, "POST", "/audit-export", params={"document": key, **filters}).json()

        def audit_counts(rows):
            return Counter((row["actor"], row["kind"], row["revision"]) for row in rows)

        initial_draft = submit(entry["sequence"], V1, "合成・初版の理由")
        first = approve_publication(initial_draft)
        rev1 = first["published"]
        first_grant = approve_access(ask(READER))
        approve_access(ask(FORMER))
        old_citation, old_notification = check_visible(READER, V1, rev1)
        check_visible(FORMER, V1, rev1)
        check_hidden(OUTSIDE, [(V1, rev1)])
        record("初版: 2名のみ閲覧・旧リンクと添付・検索と引用・通知。部外者は全経路拒否")

        draft = submit(first["sequence"], V2, "合成・改訂の理由")
        rev2 = draft["draft"]
        assert draft["published"] == rev1 and rev2 != rev1
        assert [r["id"] for r in http(OWNER, "GET", path + "/versions").json()] == [rev1]
        assert check_visible(READER, V1, rev1) == (old_citation, old_notification)
        check_link(READER, rev2, 404)
        check_query(READER, V2)
        record("承認待ち: 旧現行の閲覧と通知が続き、提出版は旧現行に混ざらない")

        published = approve_publication(draft)
        new_citation, new_notification = check_visible(READER, V2, rev2)
        check_visible(FORMER, V2, rev2)
        assert (old_citation, new_citation) == (rev1, rev2) and new_notification != old_notification
        check_link(READER, old_citation, 404)
        check_query(READER, V1)
        http(READER, "PUT", f"/messages/{old_notification}/read", 404)
        history = http(OWNER, "GET", path + "/versions").json()
        assert [(row["id"], row["current"], row["reason"]) for row in history] == [
            (rev2, True, "合成・改訂の理由"),
            (rev1, False, "合成・初版の理由"),
        ]
        http(READER, "GET", path + "/versions", 403)
        record("通常改訂: 承認を取り直さず現行版だけ見える。旧版・添付・索引・通知は利用不可")

        before_scope = export(REMAINING_AUDITOR)
        rows = http(AUDITOR, "GET", audit).json()
        assert {row["id"] for row in rows} == {row["id"] for row in before_scope}
        counts = audit_counts(before_scope)
        for kind, count in (("閲覧", 2), ("添付取得", 1), ("回答参照", 1)):
            assert (counts[(READER[0], kind, rev1)], counts[(READER[0], kind, rev2)]) == (2 * count, count)
            assert (counts[(FORMER[0], kind, rev1)], counts[(FORMER[0], kind, rev2)]) == (count, count)
        assert not any(row["actor"] == OUTSIDE[0] for row in before_scope)
        trace = next(row["trace"] for row in before_scope if row["kind"] == "回答参照")
        filtered = export(AUDITOR, operation="回答参照", trace=trace)
        assert len(filtered) == 1 and all(row["document"] == key for row in filtered)
        assert export(OUTSIDE) == []
        http(OUTSIDE, "GET", audit, 403)

        narrowed = http(
            OWNER,
            "PUT",
            path + "/settings",
            json=settings | {"expected": published["sequence"], "viewers": [narrow["id"]]},
        ).json()
        assert (narrowed["published"], narrowed["viewers"]) == (rev2, [narrow["id"]])
        versions = [(V1, rev1), (V2, rev2)]
        for person in (READER, FORMER, OUTSIDE):
            check_hidden(person, versions)
        http(READER, "PUT", f"/messages/{new_notification}/read", 404)
        assert export(REMAINING_AUDITOR) == before_scope
        http(FORMER, "POST", path + "/access-requests", 404)
        pending = ask(READER)
        assert pending["id"] == first_grant["id"] and pending["generation"] > first_grant["generation"]
        check_hidden(READER, versions)
        record("範囲縮小: 承認の自動継承なし。残る人は再承認待ち、外れた人は申請不可。監査は保持")

        approve_access(pending)
        assert check_visible(READER, V2, rev2) == (new_citation, new_notification)
        check_link(READER, old_citation, 404)
        check_query(READER, V1)
        check_hidden(FORMER, versions)
        check_hidden(OUTSIDE, versions)
        record("再承認: 残る人の現行版のみ復旧。旧版・範囲外の読者には波及しない")

        all_events = export(REMAINING_AUDITOR)
        assert {row["id"] for row in before_scope} < {row["id"] for row in all_events}
        move_source = roster | {"members": [], "expected": project["generation"]}
        move_target = target | {"members": [AUDITOR[0]], "expected": destination["generation"]}
        http(ADMIN, "PUT", "/groups/" + project["id"], json=move_source)
        http(ADMIN, "PUT", "/groups/" + destination["id"], json=move_target)
        http(AUDITOR, "GET", audit, 403)
        assert export(AUDITOR) == []
        http(AUDITOR, "GET", "/activity/" + trace, 404, params={"scope": "organization"})
        http(READER, "POST", "/audit-export", 403, params={"document": key})
        assert export(REMAINING_AUDITOR) == all_events
        assert export(REMAINING_AUDITOR, operation="回答参照", trace=trace) == filtered
        http(REMAINING_AUDITOR, "GET", "/activity/" + trace, params={"scope": "organization"})
        record("所属監査: 異動後は監査担当の権限があっても対象外。残る監査担当には同じ履歴")
        for (verb, status), count in sorted(statuses.items()):
            request.node.user_properties.append(("observation", f"合成API実測：{verb} {status} は {count} 件。"))
        record("対象外：物理削除、一律の有効期限、外部推論サービス。")
