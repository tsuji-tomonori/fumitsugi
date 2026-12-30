"""独立した対象行の期待値で通常のHTTP・非同期処理を再生する。"""

import base64
import hashlib
import io
import json

from packages.backend.src.api import app, principal
from packages.database.src import store
from packages.tools.testing.storage_inventory import INVARIANTS
from packages.tools.testing.storage_routes import observed_reads, observed_sites, static_summary
from packages.tools.testing.storage_trace import Observer, object_snapshot, snapshot


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def http_storage(client, monkeypatch, properties, contract):
    import boto3

    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("INVITE_FUNCTION", "fixture-only")
    monkeypatch.delenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", raising=False)
    monkeypatch.delenv("FUMITSUGI_NATIVE_SPREADSHEETS", raising=False)

    contacts = []
    contact_responses = [
        {"subject": "owner", "contact": "verified@example.invalid"},
        {"subject": "unrelated", "contact": "other@example.invalid"},
    ]

    class LocalInvite:
        def invoke(self, **request):
            assert request["FunctionName"] == "fixture-only"
            payload = json.loads(request["Payload"])
            if payload.get("operation") == "verified_contact":
                contacts.append(payload)
                return {"Payload": io.BytesIO(json.dumps(contact_responses.pop(0)).encode())}
            return {"Payload": io.BytesIO(b'{"subject":"invited97"}')}

    sent = []

    class LocalQueue:
        def send_message(self, **request):
            assert request["QueueUrl"] == "fixture-only"
            sent.append(request["MessageBody"])

    def connect(service, **kwargs):
        assert service in ("lambda", "sqs"), "実AWSへ接続しない"
        return LocalInvite() if service == "lambda" else LocalQueue()

    monkeypatch.setattr(boto3, "client", connect)
    with store.transaction(write=True):
        pass
    observer = Observer(monkeypatch, record_sites=True)
    contract.install(monkeypatch, observer)
    receipts, sites, calls = {}, set(), set()
    actor = ["owner", False, True]
    app.dependency_overrides[principal] = lambda: tuple(actor)

    def login(subject, admin=False, auditor=False):
        actor[:] = [subject, auditor, admin]

    def invoke(
        label,
        method,
        path,
        body=None,
        *,
        status=200,
        keys=(),
        generated=(),
        audit=(),
        new_object=None,
        office_objects=None,
        attempted=(),
        renew=False,
        binary=False,
    ):
        assert label not in receipts
        before, objects = snapshot(), object_snapshot()
        with observer.capture():
            response = client.request(method, path, json=body)
        assert response.status_code == status, (label, response.status_code, response.text)
        route = json.loads([value for name, value in properties if name == "http_response"][-1])
        assert route[0] == method and route[2] == status
        result = response.content if binary else response.json()
        after = snapshot()
        expected = set(keys(result) if callable(keys) else keys)
        wanted = audit(result) if callable(audit) else audit
        for document, revision, operation in wanted:
            matched = {
                pair
                for pair, (_, row) in after.items()
                if pair not in before
                and pair[0] == "audit"
                and row["document"] == document
                and row["revision"] == revision
                and row["actor"] == actor[0]
                and row["kind"] == operation
            }
            assert len(matched) == 1, (label, operation)
            expected.update(matched)
            if "audit-trace" in INVARIANTS:
                for pair in matched:
                    row = after[pair][1]
                    index = row["trace"].replace("-", "") + "/" + row["id"].removeprefix("y/")
                    assert after["audit-trace", index][1] == {"id": index, "event": row["id"]}
                    expected.add(("audit-trace", index))
        for kind, predicate, count in generated:
            matched = {
                pair
                for pair, (_, row) in after.items()
                if pair not in before and pair[0] == kind and predicate(row, result)
            }
            assert len(matched) == count, (label, kind)
            expected.update(matched)
        try:
            receipt = observer.receipt(
                before, after, expected, rollback=status >= 400, attempted=attempted, allow_read_renewal=renew
            )
        except ValueError as exc:
            if label == "doc-settings" and str(exc).startswith("許可した更新行"):
                raise AssertionError("[crud-target] 対象の文書だけを更新する") from exc
            raise ValueError(
                f"{label}: {exc} | actual kinds={sorted(set(k for k, _ in before.keys() | after.keys() if before.get((k, _)) != after.get((k, _))))} expected kinds={sorted(k for k, _ in expected)}"
            ) from exc
        # これらの一覧入口では、認可の再照合に伴う読取り再開を実SQLで確認する。
        if (
            status == 200
            and method == "GET"
            and route[1]
            in {
                "/api/profile",
                "/api/access-requests",
                "/api/groups",
                "/api/groups/{key}/members",
                "/api/documents",
                "/api/catalog",
                "/api/shelf",
                "/api/messages",
                "/api/notices",
            }
        ):
            assert renew and not expected and before == after, label
            tx = [verb for verb, _, _ in observer.native if verb in {"BEGIN", "ROLLBACK", "COMMIT"}]
            assert tx == ["BEGIN", "ROLLBACK"] * tx.count("ROLLBACK") + ["BEGIN", "COMMIT"], label
            assert tx.count("ROLLBACK") >= 1 and all(verb == "SELECT" for verb, _, _ in observer.events), label
        current = object_snapshot()
        if office_objects:
            expected_files = office_objects(result)
            assert set(current) == set(objects) | set(expected_files)
            assert all(current[key] == value for key, value in objects.items())
            for ref, values in expected_files.items():
                saved = json.loads(current[ref])
                assert {k: saved[k] for k in values} == values
        elif new_object:
            ref = new_object(result)
            assert set(current) == set(objects) | {ref}
            assert all(current[key] == value for key, value in objects.items())
            assert json.loads(current[ref])["sections"] == body["sections"]
        else:
            assert current == objects, label
        receipts[label] = {"route": route, **receipt}
        contract.verify(label, before, after, result, receipts[label])
        sites.update(observer.sites)
        calls.update(observer.calls)
        return result

    def get(name, path, **kw):
        return invoke(name, "GET", path, **kw)

    def post(name, path, body=None, **kw):
        return invoke(name, "POST", path, body, **kw)

    def put(name, path, body, **kw):
        return invoke(name, "PUT", path, body, **kw)

    # 主要業務の対象と、更新してはいけない別組織・文書を同じDBへ作る。
    group = {"kind": "プロジェクト", "name": "合成CRUD", "leaders": ["owner", "lead"], "members": ["writer"]}
    project = post("project", "/api/groups", group, status=201, keys=lambda r: {("group", r["id"])})
    project_id = project["id"]
    other = post(
        "other-project",
        "/api/groups",
        group | {"name": "対象外CRUD"},
        status=201,
        keys=lambda r: {("group", r["id"])},
    )
    other_id = other["id"]
    common = {("group", project_id), ("policy", "workflow")}

    def doc_fence(key):
        return common | {("doc", key)}

    def create(name, body=None, project=project_id):
        return post(
            name,
            "/api/documents",
            {"project": project} | (body or {}),
            status=201,
            keys=lambda r: {("group", project), ("policy", "workflow"), ("doc", r["id"])},
        )

    other_doc = create("other-doc", project=other_id)
    owner_profile = put(
        "profile",
        "/api/profile",
        {"expected": 0, "name": "合成担当", "display_name": "合成担当"},
        keys={("profile", "owner")},
    )
    assert owner_profile["generation"] == 1
    get("profile-read", "/api/profile", renew=True)
    with monkeypatch.context() as contact_scope:
        contact_scope.setattr(
            "packages.backend.src.apis.profiles.jwt_claims", lambda request: {"username": "fixture-user"}
        )
        result = get("profile-contact", "/api/profile?contact=true", renew=True)
        assert result["verified_contact"] == "verified@example.invalid" and result["contact_status"] == "確認済み"
        result = get("profile-contact-mismatch", "/api/profile?contact=true", status=503)
        assert "other@example.invalid" not in str(result)
        assert contacts == [{"operation": "verified_contact", "username": "fixture-user", "subject": "owner"}] * 2

    invited = post(
        "invite",
        "/api/invitations",
        {"email": "fixture@example.invalid", "name": "招待合成", "display_name": "招待"},
        status=201,
        keys={("profile", "invited97")},
    )
    assert invited["id"] == "invited97"
    put("field", "/api/metadata/topic97", {"label": "合成分類", "visibility": "全員"}, keys={("field", "topic97")})
    get("metadata", "/api/metadata")
    # 他の文書作成時にpolicyが既に物理保存されるが、業務世代はまだ0。
    policy = put("policy", "/api/approval-policy", {"expected": 0}, keys={("policy", "workflow")})
    assert policy["generation"] == 1
    get("policy-read", "/api/approval-policy")
    get("me", "/api/me")
    get("groups", "/api/groups", renew=True)
    put(
        "group-update",
        "/api/groups/" + project_id,
        group | {"expected": project["generation"], "name": "合成CRUD更新"},
        keys={("group", project_id)},
    )
    get("members", "/api/groups/" + project_id + "/members", renew=True)
    doc = create("doc-new")
    key = doc["id"]
    path = "/api/documents/" + key
    doc = put(
        "doc-settings",
        path + "/settings",
        {"project": project_id, "expected": doc["sequence"]},
        keys=doc_fence(key),
    )
    post(
        "preview",
        path + "/approval-preview",
        {"applicant": "owner", "settings": {"project": project_id, "expected": doc["sequence"]}},
    )
    get("document-list", "/api/documents", renew=True)
    data = {
        "title": "運用手順",
        "sections": [{"heading": "復旧", "text": "復旧手順を実施。"}],
        "attachments": [{"name": "fixture.txt", "data": base64.b64encode(b"fixture").decode()}],
    }

    def revision(name, doc, body=None, *, pending=False):
        doc_id = doc["id"]
        ref_name = "draft" if pending else "published"
        return post(
            name,
            "/api/documents/" + doc_id + "/revisions",
            data | {"expected": doc["sequence"]} | (body or {}),
            status=201,
            keys=lambda r: (
                doc_fence(doc_id) | {("rev", r[ref_name])} | (set() if pending else {("outbox", r[ref_name])})
            ),
            audit=lambda r: [(doc_id, r[ref_name], "保存")] + ([] if pending else [(doc_id, r[ref_name], "公開")]),
            new_object=lambda r: r[ref_name],
        )

    doc = revision("publish", doc)
    rev = doc["published"]
    viewed = get("doc-read", path, audit=[(key, rev, "閲覧")], renew=True)
    assert viewed["id"] == rev
    item = get(
        "download", path + "/attachments/fixture.txt", audit=[(key, rev, "添付取得")], renew=True, binary=True
    )
    assert item == b"fixture"
    get("metrics", path + "/metrics")
    get("audit", path + "/audit")
    get("versions", path + "/versions")
    # 検索は読取りの再確認がある。回答は根拠として採用した節だけに監査行を残す。
    assert post("search", "/api/search", {"query": "復旧"}, renew=True)[0]["document"] == key
    response = post(
        "answer", "/api/answers", {"query": "復旧", "document": key}, audit=[(key, rev, "回答参照")], renew=True
    )
    assert response["citations"][0]["document"] == key
    get("usage", "/api/usage")
    if "audit-trace" in INVARIANTS:
        get("audit-records", "/api/audit-records?document=" + key)
    post(
        "audit-export",
        "/api/audit-export?document=" + key,
        generated=[("audit-export", lambda r, result: r["actor"] == "owner" and r["count"] == len(result), 1)],
    )
    history = get("activity", "/api/activity")
    trace = next(row["trace"] for row in history if row["kind"] == "閲覧")
    get("activity-detail", "/api/activity/" + trace)
    if "audit-trace" in INVARIANTS:
        get("activity-organization", "/api/activity?scope=organization")
        get("audit-global", "/api/audit-records")
        get("audit-trace", "/api/audit-records?trace=" + trace)
        get("audit-document-trace", "/api/audit-records?document=" + key + "&trace=" + trace)
        get("document-single-list", "/api/documents?document=" + key, renew=True)
        get("shelf-recent", "/api/shelf?kind=最近", renew=True)
        post(
            "preview-known-group",
            path + "/approval-preview",
            {
                "applicant": "lead",
                "settings": {
                    "project": project_id,
                    "expected": doc["sequence"],
                    "viewers": [other_id],
                    "steps": [project_id],
                },
            },
        )

    ticket = digest("owner\0" + trace)
    post("inquire", "/api/activity/" + trace + "/inquiries", keys={("inquiry", ticket), ("inquiry-audit", ticket)})
    get("inquiry-list", "/api/inquiries")
    get("inquiry-threads", "/api/inquiry-threads")
    login("lead", True)
    post(
        "inquiry-assign",
        "/api/inquiry-threads/" + ticket,
        {"action": "引受", "expected": 0},
        keys={("inquiry", ticket), ("inquiry-audit", ticket + "/1")},
    )
    post(
        "inquiry-answer",
        "/api/inquiry-threads/" + ticket,
        {"action": "回答", "expected": 1, "answer": "合成回答"},
        keys={("inquiry", ticket), ("inquiry-audit", ticket + "/2"), ("inquiry-notice", ticket)},
    )
    login("owner", True)
    post(
        "inquiry-confirm",
        "/api/inquiry-threads/" + ticket,
        {"action": "確認", "expected": 2},
        keys={("inquiry", ticket), ("inquiry-audit", ticket + "/3")},
    )
    # 個人設定・下書きは他人の同じ文書を変更しない。
    draftid = digest("owner\0" + key)
    put(
        "draft-save",
        path + "/personal-draft",
        {
            "expected": doc["sequence"],
            "generation": 0,
            "title": "合成下書き",
            "text": "材料",
            "attachments": [{"name": "draft.txt", "data": "eA=="}],
        },
        keys=doc_fence(key) | {("personal-draft", draftid), ("personal-draft-file", draftid + "/0")},
    )
    get("draft-read", path + "/personal-draft")
    put(
        "draft-remove-file",
        path + "/personal-draft",
        {"expected": doc["sequence"], "generation": 1, "title": "合成下書き", "text": "材料", "attachments": []},
        keys=doc_fence(key) | {("personal-draft", draftid), ("personal-draft-file", draftid + "/0")},
    )
    if "audit-trace" in INVARIANTS:
        from tests.test_api import fixture_png

        put(
            "draft-cover",
            path + "/personal-draft",
            {
                "expected": doc["sequence"],
                "generation": 2,
                "title": "表紙",
                "text": "材料",
                "cover_attachment": "cover.png",
                "attachments": [{"name": "cover.png", "data": base64.b64encode(fixture_png()).decode()}],
            },
            keys=doc_fence(key) | {("personal-draft", draftid), ("personal-draft-file", draftid + "/0")},
        )
        put(
            "draft-cover-retain",
            path + "/personal-draft",
            {"expected": doc["sequence"], "generation": 3, "title": "表紙保持", "text": "材料"},
            keys=doc_fence(key) | {("personal-draft", draftid)},
        )
    login("reader")
    personal = digest("reader\0" + key)
    put(
        "favorite-add",
        "/api/shelf/" + key,
        {"action": "追加", "revision": rev},
        keys=doc_fence(key) | {("favorite", personal)},
    )
    get("shelf", "/api/shelf?kind=お気に入り", renew=True)
    put(
        "favorite-remove",
        "/api/shelf/" + key,
        {"action": "解除", "revision": rev},
        keys=doc_fence(key) | {("favorite", personal)},
    )
    put(
        "hide-history",
        "/api/shelf/" + key,
        {"action": "履歴から削除", "revision": rev},
        keys=doc_fence(key) | {("hidden-view", personal)},
    )
    login("owner", True)
    # 閲覧権の撤回、再申請、拒否、承認と取消をそれぞれ独立に見る。
    restricted = create("restricted-doc", {"request_access": True, "access_steps": ["person/lead"]})
    restricted = revision("restricted-publish", restricted, {"title": "限定文書"})
    rkey, rrev = restricted["id"], restricted["published"]
    access = digest(rkey + "/reader")
    access_path = "/api/access-requests/" + access
    acl = doc_fence(rkey) | {("access", access)}
    login("reader")
    post(
        "access-apply",
        "/api/documents/" + rkey + "/access-requests",
        status=201,
        keys=acl,
        audit=[(rkey, rrev, "閲覧申請")],
    )
    post(
        "access-withdraw",
        access_path + "/withdrawal",
        {"expected": 1},
        keys=acl,
        audit=[(rkey, rrev, "閲覧申請取下げ")],
    )
    post(
        "access-reapply",
        "/api/documents/" + rkey + "/access-requests",
        status=201,
        keys=acl | {("access-history", access + "/2")},
        audit=[(rkey, rrev, "閲覧申請")],
    )
    login("lead", True)
    post(
        "access-reject",
        access_path + "/votes",
        {"expected": 3, "accept": False, "reason": "要確認"},
        keys=acl | {("decision", "access/" + access + "/4")},
        audit=[(rkey, rrev, "閲覧差戻し")],
    )
    login("reader")
    if "audit-trace" in INVARIANTS:
        get("access-list-rejected", "/api/access-requests", renew=True)
    post(
        "access-apply-again",
        "/api/documents/" + rkey + "/access-requests",
        status=201,
        keys=acl | {("access-history", access + "/4")},
        audit=[(rkey, rrev, "閲覧申請")],
    )
    login("lead", True)
    post(
        "access-approve",
        access_path + "/votes",
        {"expected": 5, "accept": True},
        keys=acl,
        audit=[(rkey, rrev, "閲覧承認")],
    )
    post(
        "access-revoke",
        access_path + "/revocation",
        {"expected": 6},
        keys=acl,
        audit=[(rkey, rrev, "閲覧承認取消")],
    )
    get("access-list", "/api/access-requests", renew=True)
    if "audit-trace" in INVARIANTS:
        get("usage-restricted", "/api/usage")
        get("audit-access-rejected", "/api/audit-records?document=" + rkey)
    if "audit-trace" in INVARIANTS:
        listed = get("catalog", "/api/catalog?number=1&references=" + key, renew=True)
        assert any(row["id"] == key for row in listed["rows"])
        searched = get("catalog-filtered", "/api/catalog?number=1&metadata=" + other_id, renew=True)
        assert not searched["rows"]
    login("reader")
    get("revoked-read", "/api/documents/" + rkey, status=404, renew=True)
    assert ("decision", "access/" + access + "/6") not in snapshot()
    requested = post(
        "access-reapply-reason",
        "/api/documents/" + rkey + "/access-requests",
        status=201,
        keys=acl | {("access-history", access + "/7")},
        audit=[(rkey, rrev, "閲覧申請")],
    )
    login("reader")
    post(
        "access-self-denial-reason",
        access_path + "/votes",
        {"expected": requested["generation"], "accept": True, "reason": "無権限"},
        status=403,
    )
    login("lead", True)
    decision_id = "access/" + access + "/" + str(requested["generation"] + 1)
    reasoned = post(
        "access-approve-reason",
        access_path + "/votes",
        {"expected": requested["generation"], "accept": True, "reason": "業務上必要"},
        keys=acl | {("decision", decision_id)},
        audit=[(rkey, rrev, "閲覧承認")],
    )
    assert reasoned["status"] == "承認済み"
    entry = snapshot()["decision", decision_id][1]
    assert (entry["document"], entry["revision"], entry["result"], entry["reason"]) == (
        rkey,
        rrev,
        "閲覧承認",
        "業務上必要",
    )
    assert snapshot()["audit", entry["event"]][1]["decision_key"] == decision_id
    post(
        "access-stale-reason",
        access_path + "/votes",
        {"expected": requested["generation"], "accept": True, "reason": "古い要求"},
        status=409,
    )
    post(
        "access-revoke-reasoned",
        access_path + "/revocation",
        {"expected": reasoned["generation"]},
        keys=acl,
        audit=[(rkey, rrev, "閲覧承認取消")],
    )
    login("owner", True)
    pending = create("approval-doc", {"steps": ["person/lead"]})
    pending = revision("submit", pending, pending=True)
    pkey, pref = pending["id"], pending["draft"]
    post(
        "self-denial",
        "/api/documents/" + pkey + "/votes",
        {"expected": pending["sequence"], "revision": pref, "accept": True},
        status=403,
        attempted=common,
    )
    login("lead", True)
    pending = post(
        "approve",
        "/api/documents/" + pkey + "/votes",
        {"expected": pending["sequence"], "revision": pref, "accept": True},
        keys=doc_fence(pkey) | {("rev", pref), ("outbox", pref)},
        audit=[(pkey, pref, "承認"), (pkey, pref, "公開")],
    )
    login("owner", True)
    pending = revision("resubmit", pending, pending=True)
    pref = pending["draft"]
    if "audit-trace" in INVARIANTS:
        post(
            "preview-draft",
            "/api/documents/" + pkey + "/approval-preview",
            {
                "applicant": "invited97",
                "settings": {"project": project_id, "expected": pending["sequence"], "steps": ["person/lead"]},
            },
        )
        get(
            "compare-workspace",
            "/api/documents/" + pkey + "?workspace=true",
            audit=[(pkey, pref, "作業版閲覧")],
            renew=True,
        )
        login("lead", True)
        pending = post(
            "publication-reject",
            "/api/documents/" + pkey + "/votes",
            {"expected": pending["sequence"], "revision": pref, "accept": False, "reason": "要修正"},
            keys=doc_fence(pkey) | {("rev", pref), ("decision", "publication/" + pref)},
            audit=[(pkey, pref, "差戻し")],
        )
        login("owner", True)
        get(
            "publication-rejected-workspace",
            "/api/documents/" + pkey + "?workspace=true",
            audit=[(pkey, pref, "作業版閲覧")],
            renew=True,
        )
        pending = revision("resubmit-after-rejection", pending, pending=True)
        pref = pending["draft"]
    pending = post(
        "withdraw",
        "/api/documents/" + pkey + "/withdrawal",
        {"expected": pending["sequence"]},
        keys=doc_fence(pkey) | {("rev", pref)},
        audit=[(pkey, pref, "公開取下げ")],
    )
    doc = post(
        "stop",
        path + "/publication",
        {"expected": doc["sequence"], "action": "掲載停止"},
        keys=doc_fence(key),
        audit=[(key, rev, "掲載停止")],
    )
    doc = post(
        "resume",
        path + "/publication",
        {"expected": doc["sequence"], "action": "再公開"},
        keys=doc_fence(key),
        audit=[(key, rev, "再公開")],
    )
    # 通知の試行と確定、許可された受領者だけの既読。
    bulletin = {"target": project_id, "title": "合成周知", "nonce": "issue97"}
    preview = post("bulletin-preview", "/api/bulletins", bulletin)
    post(
        "bulletin-send",
        "/api/bulletins",
        bulletin | {"receipt": preview["receipt"]},
        keys={("bulletin", preview["receipt"])},
    )
    feed = get("messages", "/api/messages", renew=True)
    notice = next(row for row in feed["items"] if row["kind"] == "周知")
    put("message-read", "/api/messages/" + notice["id"] + "/read", None, keys={("read-receipt", notice["id"])})
    get("notices", "/api/notices", renew=True)
    # 規程・評価の実保存先を承認者、参照版と照合。
    login("writer")
    rule = post(
        "rule-new",
        "/api/rules",
        {"project": project_id, "title": "復旧規程", "checks": ["復旧"]},
        status=201,
        keys=lambda r: {("group", project_id), ("rule", r["id"])},
    )
    login("lead", True)
    rule_id = rule["id"]
    post("rule-approve", "/api/rules/" + rule_id + "/approve", keys={("group", project_id), ("rule", rule_id)})
    review = post(
        "rule-review",
        "/api/rules/" + rule_id + "/reviews",
        {
            "facts": [
                {
                    "check": "復旧",
                    "document": key,
                    "revision": rev,
                    "section": 1,
                    "quote": "復旧手順",
                    "holds": True,
                }
            ]
        },
        status=201,
        keys=lambda r: doc_fence(key) | {("review", r["id"])},
    )
    get("review-read", "/api/reviews/" + review["id"])
    get("rules", "/api/rules")
    # 使われていない組織だけを削除し、別文書・関連グループの維持を差分で観測。
    login("owner", True)
    unused = post(
        "unused-group",
        "/api/groups",
        group | {"name": "削除対象"},
        status=201,
        keys=lambda r: {("group", r["id"])},
    )
    cmd = {"action": "削除", "target": unused["id"]}
    impact = post("organization-preview", "/api/organization-changes/preview", cmd)
    org_keys = {("governance", "administrators"), ("group", unused["id"]), ("org-audit", impact["receipt"])}
    post(
        "organization-change",
        "/api/organization-changes",
        {"change": cmd, "receipt": impact["receipt"]},
        keys=org_keys,
    )

    def org(label, command, keys):
        preview = post(label + "-preview", "/api/organization-changes/preview", command)
        expected = keys | {("governance", "administrators"), ("org-audit", preview["receipt"])}
        if "audit-trace" in INVARIANTS and command["action"] in ("付与", "剥奪", "利用停止"):
            expected.add(("policy", "workflow"))
        return post(
            label, "/api/organization-changes", {"change": command, "receipt": preview["receipt"]}, keys=expected
        )

    for action in ("付与", "剥奪", "利用停止"):
        org(
            action,
            {"action": action, "target": "invited97"},
            {("profile", "invited97")} if action == "利用停止" else set(),
        )
    department = post(
        "department",
        "/api/groups",
        group | {"kind": "部署", "name": "移管先"},
        status=201,
        keys=lambda r: {("group", r["id"])},
    )
    parent_id = department["id"]
    derived = post(
        "scoped-project",
        "/api/groups",
        group
        | {
            "name": "所属付プロジェクト",
            "parent": parent_id,
            "viewers": [other_id],
            "steps": [project_id],
            "access_steps": ["delegate/" + parent_id],
            "auto_values": [other_id],
        },
        status=201,
        keys=lambda r: {("group", parent_id), ("group", other_id), ("group", project_id), ("group", r["id"])},
    )
    org(
        "transfer",
        {"action": "移管", "target": project_id, "parent": parent_id},
        {("group", parent_id), ("group", project_id), ("doc", key), ("doc", rkey), ("doc", pkey)},
    )
    assert derived["parent"] == parent_id
    if "audit-trace" in INVARIANTS:
        from packages.backend.src.spreadsheet import Workbook
        from tests.test_native_spreadsheets import managed_workbook, payload

        monkeypatch.delenv("FUMITSUGI_SOURCE_SHA", raising=False)
        monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
        monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
        g = post(
            "graph-project",
            "/api/groups",
            {"kind": "プロジェクト", "name": "並列専用", "leaders": ["owner", "graph-a", "graph-b", "graph-c"]},
            status=201,
            keys=lambda r: {("group", r["id"])},
        )
        gid = g["id"]
        graph_doc = post(
            "graph-doc",
            "/api/documents",
            {"project": gid},
            status=201,
            keys=lambda r: {("group", gid), ("policy", "workflow"), ("doc", r["id"])},
        )
        gkey = graph_doc["id"]
        gurl = "/api/documents/" + gkey
        ordinary = {("group", gid), ("policy", "workflow"), ("doc", gkey)}
        old_book = managed_workbook(gkey, 2000)
        new_book = managed_workbook(gkey, 4000)
        native_data = data | {
            "sections": [
                data["sections"][0]
                | {
                    "text": data["sections"][0]["text"]
                    + "\n"
                    + payload(graph_doc, old_book)["sections"][0]["text"]
                }
            ]
        }
        assert payload(graph_doc, old_book)["sections"] == payload(graph_doc, new_book)["sections"]
        graph_doc = post(
            "native-old",
            gurl + "/revisions",
            native_data | {"expected": graph_doc["sequence"], "spreadsheet": old_book},
            status=201,
            keys=lambda r: ordinary | {("rev", r["published"]), ("outbox", r["published"])},
            audit=lambda r: [(gkey, r["published"], "保存"), (gkey, r["published"], "公開")],
            new_object=lambda r: r["published"],
        )
        old_ref = graph_doc["published"]
        stages = [
            {"id": "a", "assignee": gid, "when_any": [other_id]},
            {"id": "b", "assignee": "project_leader"},
            {"id": "c", "assignee": "person/graph-c"},
        ]
        full = ordinary | {("group", other_id), ("governance", "administrators")}
        graph_doc = put(
            "graph-settings",
            gurl + "/settings",
            {"project": gid, "expected": graph_doc["sequence"], "steps": stages},
            keys=full,
        )
        graph_doc = post(
            "native-graph-new",
            gurl + "/revisions",
            native_data | {"expected": graph_doc["sequence"], "spreadsheet": new_book},
            status=201,
            keys=lambda r: full | {("rev", r["draft"])},
            audit=lambda r: [(gkey, r["draft"], "保存")],
            new_object=lambda r: r["draft"],
        )
        ref = graph_doc["draft"]
        assert graph_doc["published"] == old_ref
        post(
            "graph-preview",
            gurl + "/approval-preview",
            {
                "applicant": "owner",
                "settings": {"project": gid, "expected": graph_doc["sequence"], "steps": stages},
            },
        )
        login("graph-a")
        put(
            "graph-actor-profile",
            "/api/profile",
            {"name": "合成承認者", "display_name": "合成承認者", "expected": 0},
            keys={("profile", "graph-a")},
        )
        login("owner", True)
        post("graph-stop-impact", "/api/organization-changes/preview", {"action": "利用停止", "target": "graph-a"})
        login("reader")
        get("catalog-draft-preview", "/api/catalog?number=1", renew=True)
        login("graph-a")
        get("leader-workspace", gurl + "?workspace=true", audit=[(gkey, ref, "作業版閲覧")], renew=True)
        login("owner", True)
        monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "0")
        monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "0")
        before = object_snapshot()
        login("graph-c")
        pub_decision = "publication/" + ref + "/" + str(graph_doc["sequence"] + 1)
        graph_doc = post(
            "graph-person",
            gurl + "/votes",
            {
                "expected": graph_doc["sequence"],
                "revision": ref,
                "stage_id": gkey + "/c",
                "accept": True,
                "reason": "版の内容を確認",
            },
            keys=full | {("rev", ref), ("decision", pub_decision)},
            audit=[(gkey, ref, "承認")],
        )
        assert graph_doc["published"] == old_ref
        entry = snapshot()["decision", pub_decision][1]
        assert (entry["document"], entry["revision"], entry["result"], entry["reason"]) == (
            gkey,
            ref,
            "承認",
            "版の内容を確認",
        )
        assert snapshot()["audit", entry["event"]][1]["decision_key"] == pub_decision
        login("graph-a")
        graph_doc = post(
            "graph-first",
            gurl + "/votes",
            {"expected": graph_doc["sequence"], "revision": ref, "stage_id": gkey + "/a", "accept": True},
            keys=full | {("rev", ref)},
            audit=[(gkey, ref, "承認")],
        )
        assert graph_doc["published"] == old_ref
        login("owner", True)
        got = get("native-old-read", gurl, audit=[(gkey, old_ref, "閲覧")], renew=True)
        assert got["spreadsheet"] == Workbook.model_validate(old_book).model_dump()
        archive_path = gurl + "/versions/"
        get("archive-unpublished", archive_path + ref, status=404)
        get("archive-other-document", archive_path + rev, status=404)
        login("graph-b")
        graph_doc = post(
            "graph-last",
            gurl + "/votes",
            {"expected": graph_doc["sequence"], "revision": ref, "stage_id": gkey + "/b", "accept": True},
            keys=full | {("rev", ref), ("outbox", ref)},
            audit=[(gkey, ref, "承認"), (gkey, ref, "公開")],
        )
        assert graph_doc["published"] == ref
        login("owner", True)
        got = get("native-new-read", gurl, audit=[(gkey, ref, "閲覧")], renew=True)
        assert got["spreadsheet"] == Workbook.model_validate(new_book).model_dump()
        archived = get("archive-old", archive_path + old_ref, audit=[(gkey, old_ref, "公開履歴閲覧")], renew=True)
        assert archived["id"] == old_ref and archived["document"] == gkey
        assert archived["spreadsheet"] == Workbook.model_validate(old_book).model_dump()
        assert archived["sections"] == native_data["sections"]
        current_archive = get(
            "archive-current", archive_path + ref, audit=[(gkey, ref, "公開履歴閲覧")], renew=True
        )
        assert current_archive["spreadsheet"] == got["spreadsheet"]
        assert current_archive["id"] == ref and current_archive["document"] == gkey
        login("reader")
        get("archive-reader-denied", archive_path + old_ref, status=403)
        get("archive-ordinary-old-denied", gurl + "?revision=" + old_ref, status=404, renew=True)
        get(
            "archive-attachment-old-denied",
            gurl + "/attachments/fixture.txt?revision=" + old_ref,
            status=404,
            renew=True,
        )
        login("owner", True)
        assert before == object_snapshot()
        get("audit-reasoned-publication", "/api/audit-records?document=" + gkey)
        post(
            "native-old-client-denied", gurl + "/revisions", data | {"expected": graph_doc["sequence"]}, status=409
        )

    # 実worker入口: 対象となる公開版だけを索引に書き、再試行では二重書込みをしない。
    from packages.backend.src import worker

    with monkeypatch.context() as local:
        local.setenv("QUEUE_URL", "fixture-only")
        local.setattr("packages.backend.src.outbox.time.time", lambda: 4_000_000_000)
        due = min(
            (row for (kind, _), (_, row) in snapshot().items() if kind == "outbox"),
            key=lambda r: (r.get("retry_at", 0), r["id"]),
        )
        get("recover", "/api/me", keys={("outbox", due["id"])})
        assert sent == [due["id"]]

    def consume(label, ref, keys):
        before, objects = snapshot(), object_snapshot()
        with observer.capture():
            outcome = worker.consume({"Records": [{"body": ref, "messageId": "fixture"}]}, None)
        assert outcome == {"batchItemFailures": []}
        after = snapshot()
        receipts[label] = {"route": ["WORKER", "consume", 200], **observer.receipt(before, after, keys)}
        contract.verify(label, before, after, outcome, receipts[label])
        sites.update(observer.sites)
        calls.update(observer.calls)
        assert objects == object_snapshot()

    consume("worker", rev, {("index", rev), ("notice", rev), ("outbox", rev)})
    consume("worker-duplicate", rev, set())
    indexed_hits = post("indexed-search-source-binding", "/api/search", {"query": "復旧"}, renew=True)
    assert any(hit["revision"] == rev and hit["document"] == key for hit in indexed_hits)
    assert all("_indexed_text" not in hit for hit in indexed_hits)
    if "audit-trace" in INVARIANTS:
        consume("native-worker", ref, {("index", ref), ("notice", ref), ("outbox", ref)})
        indexed = snapshot()["index", ref][1]
        revision = snapshot()["rev", ref][1]
        assert indexed["native_source"] == revision["native_derivation"]
        assert indexed["native_projection"]["count"] > 3
        assert indexed["native_projection"]["version"] == 1
        assert "<!--" not in str(indexed["sections"])
        consume("native-worker-duplicate", ref, set())
        assert snapshot()["index", ref][1] == indexed
        hits = post("native-search", "/api/search", {"query": "旅費明細 B2"}, renew=True)
        native_hits = [
            hit for hit in hits if hit["document"] == gkey and hit.get("native", {}).get("range") == "B2"
        ]
        assert native_hits and all(hit["revision"] == ref for hit in native_hits)
        assert all("4,000" in hit["text"] or "4000" in hit["text"] for hit in native_hits)
        assert not any(hit["revision"] == old_ref for hit in hits)
        get("notices-page", "/api/notices?limit=10", renew=True)
    # 検証実行の合成データだけを削除する入口。通常の文書、同じDBの全版と原本は保持する。
    from packages.backend.src.verification_cleanup import cleanup

    marker = "FT-" + "a" * 32
    cleanup_audit = {"id": "y/cleanup-doc/cleanup-audit", "document": "cleanup-doc", "trace": "a" * 32}
    cleanup_rows = {
        "access": {"id": digest("cleanup-doc/reader")},
        "audit": cleanup_audit,
        "doc": {
            "id": "cleanup-doc",
            "project": "cleanup-project",
            "owner": "owner",
            "viewers": ["cleanup-audience"],
            "published": "cleanup-rev",
        },
        "rev": {"id": "cleanup-rev", "document": "cleanup-doc", "author": "owner", "title": marker},
        "outbox": {"id": "cleanup-rev"},
        "notice": {"id": "cleanup-rev"},
        "index": {"id": "cleanup-rev"},
    }
    native_cleanup = "audit-trace" in INVARIANTS
    rows = list(cleanup_rows.items())
    if native_cleanup:
        cleanup_rows["access"].update(document="cleanup-doc", author="reader", status="取消済み")
        cleanup_rows["doc"]["latest"] = "cleanup-rev"
        cleanup_audit.update(kind="公開", revision="cleanup-rev")
        cleanup_rows["rev"].update(status="公開済み", spreadsheet_digest=digest("7000"))
        old = cleanup_rows["rev"] | {"id": "cleanup-old", "spreadsheet_digest": digest("6500")}
        cleanup_rows["rev"]["comparison_base"] = old["id"]
        prior = cleanup_audit | {"id": "y/cleanup-doc/prior", "revision": old["id"], "trace": "b" * 32}
        rows.extend([("audit", prior), ("rev", old)])
        rows.extend((kind, {"id": old["id"]}) for kind in ("outbox", "notice", "index"))
    removed = []
    with store.transaction(write=True) as db:
        for kind, row in rows:
            if kind == "audit" and native_cleanup:
                db.record_audit(row)
            else:
                db.put(kind, row)
        db.put(
            "group",
            {
                "id": "cleanup-audience",
                "name": marker + "-閲覧",
                "leaders": ["owner"],
                "members": ["lead", "reader"],
            },
        )
        db.put(
            "group",
            {
                "id": "cleanup-project",
                "name": marker + "-執筆",
                "leaders": ["owner", "lead"],
                "members": [],
                "viewers": ["cleanup-audience"],
            },
        )
    before, objects = snapshot(), object_snapshot()
    targets = {(kind, row["id"]) for kind, row in rows} | {
        ("group", "cleanup-audience"),
        ("group", "cleanup-project"),
    }
    if native_cleanup:
        targets.add(("audit-trace", "a" * 32 + "/cleanup-doc/cleanup-audit"))
        targets.add(("audit-trace", "b" * 32 + "/cleanup-doc/prior"))
    with observer.capture():
        with store.transaction(write=True) as db:
            args = (db, marker, ["owner", "lead", "reader"], removed.append)
            if native_cleanup:
                assert cleanup(*args, native=True) == digest(
                    marker
                    + "/owner/lead/reader/cleanup-doc/cleanup-old/cleanup-rev/"
                    + digest("cleanup-doc/reader")
                )
            else:
                cleanup(*args)
    assert removed == (["cleanup-old", "cleanup-rev"] if native_cleanup else ["cleanup-rev"])
    assert objects == object_snapshot()
    receipts["cleanup"] = {"route": ["WORKER", "cleanup", 200], **observer.receipt(before, snapshot(), targets)}
    contract.verify("cleanup", before, snapshot(), None, receipts["cleanup"])
    sites.update(observer.sites)
    calls.update(observer.calls)
    assert ("doc", other_doc["id"]) in snapshot()
    if "office-draft" in INVARIANTS:
        login("owner", True)
        office_steps(post, create("office-document", project=other_id), other_id)
    # 対象外物理行が変わると各工程で既存Observerが拒否する。
    return {
        "routes": receipts,
        "static": static_summary(),
        "observed_sites": sorted(observed_sites(sites)),
        "observed_reads": sorted(observed_reads(sites)),
        "called_reads": sorted(observed_reads(calls, "CALL")),
    }


def office_steps(post, doc, project):
    from packages.model.src.office_create import document

    key = doc["id"]
    path = "/api/documents/" + key
    raw = document([(0, "出張時の手順")])
    encoded = base64.b64encode(raw).decode()
    identifier = hashlib.sha256(raw).hexdigest()

    def fingerprint(values):
        return digest(json.dumps(values, separators=(",", ":")))

    object_id = "office-" + fingerprint([key, identifier])
    source = {"name": "規程.docx", "data": encoded, "fingerprint": identifier}
    endpoint = path + "/office"
    payload = {"action": "import", "source": source, "consent": True, "retry_id": "a" * 32}
    common = {("group", project), ("policy", "workflow"), ("office-draft", key)}
    result = post(
        "office-import",
        endpoint,
        payload,
        keys=common | {("office-operation", fingerprint(["owner", key, payload["retry_id"]]))},
        audit=[(key, None, "Office下書き保存")],
        renew=True,
        office_objects=lambda _r: {object_id: {"document": key, "data": encoded}},
    )
    assert result["generation"] == 1 and result["view"]["rows"][0]["text"] == "出張時の手順"
    sync = {"action": "sync", "generation": 1, "change": {"kind": "paragraph", "target": "1"}}
    assert post("office-location", endpoint, sync, keys={("office-presence", key)}, renew=True)["people"] == []
    binding = post("office-preview", endpoint, {"action": "preview", "area": "1", "generation": 1}, renew=True)[
        "preview"
    ]["binding"]
    body = {
        "expected": doc["sequence"],
        "title": "出張",
        "sections": [{"heading": "規程", "text": "運用基準"}],
        "office": binding | {"consent": True},
    }
    published = post(
        "office-release",
        path + "/revisions",
        body,
        status=201,
        keys=lambda r: common | {("doc", key), ("rev", r["published"]), ("outbox", r["published"])},
        audit=lambda r: [(key, r["published"], "保存"), (key, r["published"], "公開")],
        office_objects=lambda r: {
            r["published"]: {"sections": body["sections"] + [{"heading": "Word 公開範囲", "text": "出張時の手順"}]}
        },
    )
    rev = published["published"]
    for action, label in (("distribution", "配布用"), ("original", "原本")):
        received = post(
            "office-" + action,
            endpoint,
            {"action": action, "revision": rev},
            audit=[(key, rev, "Office" + label + "取得")],
            renew=True,
        )
        assert received["file"]["data"] == encoded
