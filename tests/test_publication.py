from packages.agent.src.retrieval import extract, rank
from packages.backend.src.reviews import Reviews
from packages.backend.src.wiki import Problem


def group(w, kind="プロジェクト", **changes):
    return w.group(
        {
            "kind": kind,
            "name": kind,
            "leaders": [w.me],
            "members": [],
            "parent": None,
            "viewers": [],
            "steps": [],
            "expected": 0,
            **changes,
        }
    )


def doc(w, project, **changes):
    return w.document({"project": project["id"], "steps": [], "viewers": [], "expected": 0, **changes})


def update(w, document, text="復旧手順を実行します。"):
    return w.revise(
        document["id"],
        {
            "title": "復旧手順",
            "expected": document["sequence"],
            "sections": [{"heading": "復旧", "text": text}],
            "attachments": [{"name": "手順.txt", "data": "YWJj"}],
        },
    )


def test_publication(wiki, expected_error):
    """自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。"""
    department = group(wiki, "部署", leaders=["owner", "manager"])
    project = group(wiki, parent=department["id"], leaders=["owner", "lead"])
    document = update(wiki, doc(wiki, project))
    old = document["published"]
    wiki.group({**department, "steps": [department["id"]], "expected": 1}, department["id"])
    document = wiki.document(
        {**document, "steps": [project["id"]], "expected": document["sequence"]}, document["id"]
    )
    draft = update(wiki, document, "新しい復旧手順。")
    assert wiki.read(draft["id"])["id"] == old
    with expected_error(Problem, match="権限"):
        wiki.vote(draft["id"], draft["draft"], True)
    wiki.me = "lead"
    with expected_error(Problem, match="権限"):
        wiki.vote(draft["id"], draft["draft"], True)
    wiki.me = "manager"
    wiki.vote(draft["id"], draft["draft"], True)
    wiki.me = "lead"
    assert wiki.read(draft["id"], workspace=True)["id"] == draft["draft"]
    assert wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"]
    assert wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj"


def test_revision_conflict(wiki, expected_error):
    """改訂・差戻し・承認者変更で以前の署名を再利用できない。"""
    project = group(wiki, leaders=["owner", "lead"])
    other = group(wiki, leaders=["owner", "extra"])
    draft = update(wiki, doc(wiki, project, steps=[project["id"], other["id"]]))
    wiki.me = "lead"
    voted = wiki.vote(draft["id"], draft["draft"], True)
    wiki.me = "owner"
    newer = update(wiki, voted)
    with expected_error(Problem, match="更新"):
        wiki.vote(newer["id"], draft["draft"], True)
    with expected_error(Problem, match="再読み込み|読み込み直"):
        update(wiki, draft)
    wiki.me = "lead"
    wiki.vote(newer["id"], newer["draft"], True)
    wiki.me = "owner"
    wiki.group({**project, "leaders": ["owner"], "expected": 1}, project["id"])
    wiki.me = "extra"
    with expected_error(Problem, match="承認者"):
        wiki.vote(newer["id"], newer["draft"], True)
    wiki.me = "owner"
    wiki.group({**project, "leaders": ["owner", "lead"], "expected": 2}, project["id"])
    wiki.me = "extra"
    assert wiki.vote(newer["id"], newer["draft"], False)["draft"] is None


def test_review_comparison(wiki, expected_error, monkeypatch):
    """承認者は申請版と許可された現行版の差分を確認し、未承認の版や閲覧できない比較元を公開しない。"""
    department = group(wiki, "部署", leaders=["owner", "manager"])
    project = group(wiki, parent=department["id"], leaders=["owner", "lead"])
    initial = update(wiki, doc(wiki, project), "帰着後5営業日以内")
    initial_id = initial["published"]
    wiki.group({**department, "steps": [department["id"]], "expected": 1}, department["id"])
    routed = wiki.document({**initial, "steps": [project["id"]], "expected": initial["sequence"]}, initial["id"])
    draft = update(wiki, routed, "帰着後3営業日以内")
    key = draft["id"]
    wiki.me = "manager"
    changed = wiki.read(key, workspace=True)["publication_comparison"]
    assert changed["base"] == initial_id and changed["proposed"] == draft["draft"]
    assert changed["changes"] == [{"removed": ["帰着後5営業日以内"], "added": ["帰着後3営業日以内"]}]
    assert "publication_comparison" not in wiki.read(key)
    with monkeypatch.context() as scoped:
        scoped.setattr(wiki, "refresh", lambda: scoped.setattr(wiki, "visible", lambda _: False))
        assert "publication_comparison" not in wiki.read(key, workspace=True)
    with monkeypatch.context() as scoped:
        scoped.setattr(wiki, "visible", lambda _: False)
        hidden = wiki.read(key, workspace=True)["publication_comparison"]
        assert hidden["base"] is None and not hidden["changes"]
        assert "閲覧できない" in hidden["reason"]
    wiki.vote(key, draft["draft"], True)
    wiki.me = "reader"
    assert wiki.read(key)["id"] == initial_id
    with expected_error(Problem):
        wiki.read(key, workspace=True)
    wiki.me = "lead"
    assert wiki.read(key, workspace=True)["publication_comparison"] == changed
    final = wiki.vote(key, draft["draft"], True)
    assert final["published"] == draft["draft"]
    assert "publication_comparison" not in wiki.read(key, workspace=True)


def test_visibility(wiki, expected_error):
    """閲覧権の取消が一覧・検索・添付・作業版に反映される。"""
    readers = group(wiki, "部署", members=["reader"])
    project = group(wiki, viewers=[readers["id"]])
    document = update(wiki, doc(wiki, project))
    wiki.me = "reader"
    assert wiki.listing()[0]["id"] == document["id"]
    wiki.read(document["id"])
    assert len(list(wiki.evidence_sections())) == 1
    wiki.me = "owner"
    wiki.group({**readers, "members": [], "expected": 1}, readers["id"])
    assert wiki.metrics(document["id"])["readers"] == 1
    wiki.me = "reader"
    assert wiki.listing() == wiki.listing(workspace=True) == []
    assert not list(wiki.evidence_sections())
    with expected_error(Problem):
        wiki.read(document["id"], attachment="手順.txt")
    with expected_error(Problem):
        wiki.metrics(document["id"])
    wiki.auditor = True
    with expected_error(Problem):
        wiki.metrics(document["id"], True)
    wiki.me = "owner"
    assert any(e["kind"] == "閲覧" for e in wiki.metrics(document["id"], True))


def test_grounded_review(wiki, expected_error):
    """承認済み規程と版・節の引用から三値を再現し、失効した閲覧権を確認する。"""
    project = group(wiki, leaders=["owner", "lead"])
    document = update(wiki, doc(wiki, project))
    reviews = Reviews(wiki)
    rule = reviews.rule({"project": project["id"], "title": "本番手順", "checks": ["復旧", "責任者"]})
    with expected_error(Problem):
        reviews.approve(rule["id"])
    wiki.me = "lead"
    reviews.approve(rule["id"])
    assert reviews.rules()[0]["approved_by"] == "lead"
    fact = {
        "check": "復旧",
        "document": document["id"],
        "revision": document["published"],
        "section": 1,
        "quote": "復旧手順",
        "holds": True,
    }
    with expected_error(Problem, match="一致"):
        reviews.evaluate(rule["id"], [{**fact, "quote": "別文書"}])
    with expected_error(Problem, match="重複"):
        reviews.evaluate(rule["id"], [fact, fact])
    with expected_error(Problem, match="存在"):
        reviews.evaluate(rule["id"], [{**fact, "section": 2}])
    partial = reviews.evaluate(rule["id"], [fact])
    assert partial["verdict"] == "根拠不足", "不足時の判定"
    missing = reviews.replay(partial["id"])
    assert missing["verdict"] == "根拠不足"
    assert [(line["check"], line["evidence"] is None) for line in missing["trace"]] == [
        ("復旧", False),
        ("責任者", True),
    ], "再判定でも根拠のない観点を補わない"
    passed = reviews.evaluate(rule["id"], [fact, {**fact, "check": "責任者"}])
    assert passed["verdict"] == reviews.replay(passed["id"])["verdict"] == "OK", "全条件を満たす規程"
    assert reviews.evaluate(rule["id"], [{**fact, "holds": False}])["verdict"] == "NG"
    wiki.me = "owner"
    restricted = group(wiki)
    wiki.document({**document, "viewers": [restricted["id"]], "expected": document["sequence"]}, document["id"])
    wiki.me = "lead"
    with expected_error(Problem):
        reviews.replay(passed["id"])


def test_answer(wiki):
    """本文と質問が対応するときだけ版と節を付けて引用する。"""
    update(wiki, doc(wiki, group(wiki)))
    sections = list(wiki.evidence_sections())
    assert extract("復旧手順", rank("復旧手順", sections))["citations"] == sections
    assert extract("復旧手順", [{**sections[0], "text": "交通費を申請。"}])["citations"] == []
    assert not rank("食堂", sections)
    assert not rank("？", sections)


def test_policy_changes(wiki, expected_error):
    """上位方針の追加後は旧経路の承認を止め、現在の設定で再提出する。"""
    dep = group(wiki, "部署")
    project = group(wiki, parent=dep["id"], leaders=["owner", "lead"])
    draft = update(wiki, doc(wiki, project, steps=[project["id"]]))
    wiki.group({**dep, "steps": [dep["id"]], "expected": 1}, dep["id"])
    wiki.me = "lead"
    with expected_error(Problem, match="経路"):
        wiki.vote(draft["id"], draft["draft"], True)
    assert wiki.listing(True)[0]["pending"]
    assert wiki.groups()
    with expected_error(Problem):
        wiki.row("doc", "missing")


def test_model_publication_replay(wiki):
    """執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。"""
    from packages.tools.testing.publication_replay import CASES, Step, verify_steps

    cases = CASES
    first = group(wiki, leaders=["owner", "first"])
    second = group(wiki, leaders=["owner", "second"])
    for scenario, steps in cases.items():
        observed = []
        wiki.me = "owner"
        document = doc(wiki, first)
        revisions = [None]
        published_events = []
        for operation, published, draft, votes in steps:
            if operation.startswith("save"):
                wiki.me = "owner"
                route = [first["id"], second["id"]] if operation == "save2" else []
                document = wiki.document(
                    {**document, "steps": route, "expected": document["sequence"]}, document["id"]
                )
                document = update(wiki, document)
                revisions.append(document["latest"])
            else:
                current = wiki.row("rev", document["draft"])
                wiki.me = "second" if current["votes"] else "first"
                document = wiki.vote(document["id"], current["id"], operation == "approve")
            stored = wiki.row("doc", document["id"])
            assert stored["draft"] == revisions[draft], "公開前の草稿保持"
            assert stored["published"] == revisions[published]
            assert (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes
            if published and revisions[published] not in published_events:
                published_events.append(revisions[published])
            assert {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            )
            observed.append(
                Step(
                    operation,
                    revisions.index(stored["published"]),
                    revisions.index(stored["draft"]),
                    len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0,
                )
            )
        verify_steps(scenario, observed)


def test_legacy_vote_replay(wiki, expected_error):
    """世代を省略する旧クライアントの再送で同一担当者の二段目を確定させず、最新世代でだけ続行できる。"""
    project = group(wiki, leaders=["owner", "lead"])
    draft = update(wiki, doc(wiki, project, steps=["project_leader", "person/lead"]))
    wiki.me = "lead"
    first = wiki.vote(draft["id"], draft["draft"], True)
    with expected_error(Problem, match="再読込"):
        wiki.vote(draft["id"], draft["draft"], True)
    assert wiki.row("rev", draft["draft"])["votes"] == ["lead"]
    result = wiki.vote(draft["id"], draft["draft"], True, first["sequence"])
    assert result["published"] == draft["draft"]


def test_editor_old_revision(wiki):
    """添付や分類がなかった既存版を読み、改訂後も旧オブジェクトと版番号の連続性を保持する。"""
    import json
    import os
    from pathlib import Path

    published = update(wiki, doc(wiki, group(wiki)))
    key = published["published"]
    stored = Path(os.environ["WIKI_OBJECTS"]) / key
    legacy = json.dumps({"sections": [{"heading": "旧版", "text": "従来の本文"}]}).encode()
    stored.write_bytes(legacy)
    rev = wiki.row("rev", key)
    rev.pop("metadata", None)
    wiki.db.put("rev", rev)
    read = wiki.read(published["id"])
    assert read["sections"][0]["text"] == "従来の本文" and not read["attachments"] and not read["metadata"]
    newer = update(wiki, published, "新しい本文")
    current = wiki.read(newer["id"])
    assert current["number"] == read["number"] + 1 and current["sections"][0]["text"] == "新しい本文"
    assert stored.read_bytes() == legacy and wiki.row("rev", key)["number"] == read["number"]


def test_rejected_vote_state(wiki):
    """署名できる担当でも自己承認と置き換わった草稿への判断は確定できない。"""
    team = group(wiki, leaders=["owner", "lead"])
    old = update(wiki, doc(wiki, team, steps=["project_leader"]))
    newer = update(wiki, old)
    for actor, revision, expected in [("owner", newer["draft"], 403), ("lead", old["draft"], 409)]:
        wiki.me = actor
        code = 200
        try:
            wiki.vote(newer["id"], revision, True)
        except Problem as exc:
            code = exc.code
        assert code == expected, f"投票拒否-{expected}"
        assert wiki.row("doc", newer["id"])["draft"] == newer["draft"]
