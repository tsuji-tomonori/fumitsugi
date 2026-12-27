import io
import json

import boto3

from packages.agent.src import embeddings


def test_encoder(monkeypatch, expected_error):
    """入力を分割し推論失敗・欠落を検出する。"""
    monkeypatch.setenv("ENCODER", "private")
    calls = []

    class Client:
        def invoke(self, FunctionName, Payload):
            texts = json.loads(Payload)["texts"]
            calls.append(len(texts))
            return {"Payload": io.BytesIO(json.dumps([[1.0, 0.0]] * len(texts)).encode())}

    monkeypatch.setattr(boto3, "client", lambda name, **kwargs: Client())
    assert len(embeddings.vectors(["本文"] * 25, "検索文書: ")) == 25
    assert calls == [24, 1]
    monkeypatch.setattr(Client, "invoke", lambda *a, **k: {"FunctionError": "Unhandled", "Payload": io.BytesIO()})
    with expected_error(RuntimeError):
        embeddings.vectors(["本文"], "")
    for payload in (b"null", b"[[]]", b"[true]"):
        monkeypatch.setattr(Client, "invoke", lambda *a, data=payload, **k: {"Payload": io.BytesIO(data)})
        with expected_error(ValueError, match="形式"):
            embeddings.vectors(["本文"], "")
    monkeypatch.setattr(Client, "invoke", lambda *a, **k: {"Payload": io.BytesIO(b"[]")})
    with expected_error(ValueError):
        embeddings.vectors(["本文"], "")


def test_semantic_retrieval(monkeypatch):
    """語の異なる観点でも意味の近い公開節を提案し無関係な節を除く。"""
    monkeypatch.setattr(embeddings, "vectors", lambda texts, prefix: [[1, 0]])
    sections = [
        {"document": str(i), "revision": str(i), "section": 1, "title": "運営", "heading": "概要", "text": s}
        for i, s in enumerate(["切り戻し", "食事"])
    ]
    scores = {("0", 1): [0.95, 0.3], ("1", 1): [0.02, 0.98]}
    assert embeddings.similar("復旧", sections, scores) == sections[:1]
    assert embeddings.similar("切り戻し", sections, scores) == sections[:1]


def test_model_failure_falls_back(monkeypatch):
    """固定の公開節で推論障害・件数不一致・不正ベクトル時は語彙検索の根拠だけを使う。"""
    from unittest.mock import Mock

    from packages.agent.src.candidates import rank_keys

    sections = [
        {
            "document": "a",
            "revision": "one",
            "section": 1,
            "title": "復旧",
            "heading": "手順",
            "text": "復旧を実行。",
        }
    ]
    scores = {("one", 1): [1, 0]}
    for error in (RuntimeError(), ValueError(), ConnectionError()):
        monkeypatch.setattr(embeddings, "vectors", Mock(side_effect=error))
        assert rank_keys("復旧", sections, scores) == [("a", "one", 1)]
        assert rank_keys("交通費", sections, scores) == []
    for bad in ([], [[]], [[None]], [[float("nan")]], [[1, 0, 0]]):
        monkeypatch.setattr(embeddings, "vectors", lambda *_, value=bad: value)
        assert rank_keys("交通費", sections, scores) == []
    monkeypatch.setattr(embeddings, "vectors", lambda *_: [[1, 0]])
    assert rank_keys("交通費", sections, {("one", 1): ["本文"]}) == []


def test_deadline_evidence(monkeypatch):
    """期限の質問には関連する見出しで一つに定まる原文を示し、候補が複数なら断定しない。"""
    from packages.agent.src.retrieval import extract, rank

    q = "出張の精算はいつまで？"
    source = dict(title="国内出張ガイド", heading="精算期限", text="帰着後5営業日以内", document="wiki", section=1)
    assert extract(q, rank(q, [source])) == {"answer": source["text"], "citations": [source], "status": "引用"}
    assert extract(q, [source | {"text": "精算の期限は個別に確認してください。"}])["answer"] != source["text"]
    assert extract(q, [source | {"text": "仮締めは3営業日以内。確定は5営業日以内。"}])["citations"] == []
    assert extract(q, [source | {"title": "福利厚生", "heading": "会場案内"}])["citations"] == []

    for title, heading, question, period, attachment_question, link in (
        (
            "設備点検ガイド",
            "報告期限",
            "設備点検の報告はいつまで？",
            "点検後7営業日以内。",
            "設備点検票のリンクは？",
            "[設備点検票を添付から確認](./設備点検票.xlsx)",
        ),
        (
            "入館登録の案内",
            "申請期限",
            "入館登録はいつまで？",
            "2027年1月16日まで。",
            "入館登録の申請期限のリンクは？",
            "[入館登録の申請期限へのリンク](./申請手順.pdf)",
        ),
    ):
        mixed = source | {"title": title, "heading": heading, "text": f"{period}\n担当は2人、配布は5件。\n{link}"}
        evidence = rank(question, [mixed])
        assert extract(question, evidence) == {"answer": period, "citations": [mixed], "status": "引用"}
        assert extract(attachment_question, [mixed])["answer"] == link
        no_deadline = mixed | {"text": f"書類は2枚。\n{link}"}
        assert extract(question, [no_deadline])["status"] == "根拠不足"

    mixed = source | {"text": "速報は1営業日以内。確報は7営業日以内。\n[精算書の様式](./精算書.xlsx)"}
    assert extract("速報はいつまで？", [mixed])["answer"] == "速報は1営業日以内。"
    assert extract(q, [mixed])["status"] == "根拠不足"

    link = "[入館登録の手続きを確認する添付のリンク](./申請手順.pdf)"
    period = "公開から7日以内にダウンロードできます。"
    registration = source | {
        "title": "入館登録ガイド",
        "heading": "手続きと期限",
        "text": f"{period}\n{link}",
    }
    for question, expected in (
        ("入館登録がいつまでかを確認する添付のリンクは？", link),
        ("入館登録のリンクはいつまでダウンロードできますか？", period),
    ):
        assert extract(question, rank(question, [registration])) == {
            "answer": expected,
            "citations": [registration],
            "status": "引用",
        }

    # 期限候補が複数でも質問に一致する原文が一つだけなら、その節と期限を対応させる。
    two_deadlines = source | {
        "revision": "approved-travel",
        "text": "出張精算速報は3営業日以内。別の月次報告は7営業日以内。",
    }
    assert extract("出張精算速報はいつまで？", [two_deadlines]) == {
        "answer": "出張精算速報は3営業日以内。",
        "citations": [two_deadlines],
        "status": "引用",
    }
    assert extract("精算期限はいつまで？", [two_deadlines])["citations"] == []

    # 表の期限セルは文を分割せず、表・シート・セルの固定した根拠を返す。
    from packages.agent.src.retrieval import evidence_key

    cell = source | {
        "revision": "approved-travel",
        "title": "出張精算速報",
        "heading": "精算期限",
        "text": "出張精算速報 / 期限 B2: 3営業日以内",
        "native": {"kind": "cell", "table": "travel", "sheet": "guide", "row": 1, "column": 1, "target": None},
    }
    assert extract("出張精算速報はいつまで？", [cell]) == {
        "answer": cell["text"],
        "citations": [cell],
        "status": "引用",
    }
    assert evidence_key(two_deadlines) == ("wiki", "approved-travel", 1)
    assert evidence_key(cell) == ("wiki", "approved-travel", 1, "cell", "travel", "guide", 1, 1, None)
    # 同一根拠が重複した場合は一セルに固定し、同名だが別セル・別版なら断定しない。
    by_cell = "出張精算速報 B2"
    assert extract(by_cell, [cell, dict(cell)])["citations"] == [cell]
    another = cell | {"revision": "another-revision", "text": cell["text"].replace("3営業日", "5営業日")}
    assert extract(by_cell, [cell, another]) == {
        "answer": "閲覧できる公開文書から回答の根拠を確認できませんでした。",
        "citations": [],
        "status": "根拠不足",
    }

    from packages.agent.src.candidates import rank_keys

    query = "設備点検の報告期限は？"
    strong = source | {
        "document": "inspection",
        "revision": "approved-inspection",
        "title": "設備点検ガイド",
        "heading": "報告期限",
        "text": "記入欄を確認してください。",
    }
    weak = source | {
        "document": "portrait",
        "revision": "approved-portrait",
        "title": "顔写真の登録案内",
        "heading": "期限",
        "text": "受付から14日以内。",
    }
    monkeypatch.setattr(embeddings, "vectors", lambda *_: [[1, 0]])
    scores = {(strong["revision"], 1): [0.95, 0], (weak["revision"], 1): [0.84, 0]}
    assert rank(query, [strong, weak]) == [strong]
    assert rank_keys(query, [strong, weak], scores) == [
        ("inspection", "approved-inspection", 1),
        ("portrait", "approved-portrait", 1),
    ]
    # 既存の候補順位を変えず、別文書の期限を回答根拠にしない。
    for alternate_text in ("受付から14日以内。", "登録方法は担当に確認してください。"):
        result = extract(query, [strong, weak | {"text": alternate_text}])
        assert result["status"] == "根拠不足" and result["citations"] == []
    supported = strong | {"text": "点検後7営業日以内。"}
    assert extract(query, [supported, weak]) == {
        "answer": supported["text"],
        "citations": [supported],
        "status": "引用",
    }


def test_inference_budget(monkeypatch, expected_error):
    """モデル呼出しを50節・3バッチに制限し、失敗と縮退を区別して送信文字数だけを記録する。"""
    from unittest.mock import Mock

    from packages.backend.src.event_log import Operation, emit, scope

    client = Mock()
    calls = []

    def connect(name, config):
        calls.append(config)
        return client

    monkeypatch.setenv("ENCODER", "private")
    monkeypatch.setattr(boto3, "client", connect)
    client.invoke.side_effect = lambda **kw: {
        "ExecutedVersion": "7",
        "Payload": io.BytesIO(json.dumps([[1.0]] * len(json.loads(kw["Payload"])["texts"])).encode()),
    }
    with scope():
        embeddings.vectors(["内密" * 400] * 50, "前")
        event = emit(Operation.INDEX, 200)
        assert event.inference.characters == 561 * 50 and event.inference.batches == 3
        assert "内密" not in event.model_dump_json() and event.inference.version == "7"
        assert calls[0].read_timeout == 7 and calls[0].retries["total_max_attempts"] == 1
        with expected_error(ValueError):
            embeddings.vectors(["a"] * 51, "")
        assert emit(Operation.INDEX, 500).inference.outcome == "失敗"
        client.invoke.side_effect = TimeoutError()
        assert embeddings.similar("質問", [], {"1": []}) == []
        assert emit(Operation.API, 200).inference.outcome == "縮退"
    assert emit(Operation.API, 200).inference is None


def test_versioned_search_indexes(client, monkeypatch, expected_error):
    """実行版を持つ索引だけを同じ関数版の質問と比較し、旧索引・版変更・分割中の切替・障害で語彙検索を保つ。"""
    from packages.backend.src import worker
    from packages.backend.src.api import app, principal
    from packages.database.src import store

    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.setenv("ENCODER", "synthetic-live")
    active = "11"
    calls = []
    fail = False

    class Client:
        def invoke(self, FunctionName, Payload):
            assert FunctionName == "synthetic-live"
            texts = json.loads(Payload)["texts"]
            calls.append(texts)
            if fail:
                raise TimeoutError()
            return {
                "ExecutedVersion": active,
                "Payload": io.BytesIO(json.dumps([[1.0, 0.0]] * len(texts)).encode()),
            }

    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: Client())
    app.dependency_overrides[principal] = lambda: ("owner", False, False)
    project = client.post(
        "/api/groups", json={"kind": "プロジェクト", "name": "運営", "leaders": ["owner"]}
    ).json()
    doc = client.post("/api/documents", json={"project": project["id"]}).json()
    revision = client.post(
        f"/api/documents/{doc['id']}/revisions",
        json={"expected": doc["sequence"], "title": "手順", "sections": [{"heading": "復旧", "text": "切り戻し"}]},
    )
    assert revision.status_code == 201
    ref = revision.json()["published"]
    worker.process(ref)
    with store.transaction() as db:
        index = db.get("index", ref)
        assert index["model_embeddings"] == [[1.0, 0.0]] and "embeddings" not in index
        assert index["encoder"] == embeddings.model_used.get()
    # 語彙のない質問も同一モデルでだけ検索候補となる。
    app.dependency_overrides[principal] = lambda: ("reader", False, False)
    search = "/api/search"
    assert [row["revision"] for row in client.post(search, json={"query": "再稼働"}).json()] == [ref]
    active = "12"
    assert client.post(search, json={"query": "再稼働"}).json() == [], (
        "[encoder-stale-index] 異なる版の密検索を拒む"
    )
    assert [row["revision"] for row in client.post(search, json={"query": "切り戻し"}).json()] == [ref]
    active = "11"
    fail = True
    assert [row["revision"] for row in client.post(search, json={"query": "切り戻し"}).json()] == [ref]
    assert client.post(search, json={"query": "再稼働"}).json() == []
    fail = False
    # 旧workerが保存した版識別子なしの索引は、原本を保持した語彙検索のみ。
    with store.transaction(write=True) as db:
        db.get("index", ref)
        db.put("index", {"id": ref, "sections": index["sections"], "embeddings": [[1.0, 0.0]]})
    previous_calls = len(calls)
    assert client.post(search, json={"query": "再稼働"}).json() == []
    assert [row["revision"] for row in client.post(search, json={"query": "切り戻し"}).json()] == [ref]
    assert len(calls) == previous_calls
    with store.transaction(write=True) as db:
        db.get("index", ref)
        db.put("index", index)
    assert [row["revision"] for row in client.post(search, json={"query": "再稼働"}).json()] == [ref]
    monkeypatch.setenv("ENCODER", "other-function")
    # 同じ数値版であっても他関数のモデルを同一とみなさない。
    original = Client.invoke

    def other(self, FunctionName, Payload):
        return original(self, "synthetic-live", Payload)

    monkeypatch.setattr(Client, "invoke", other)
    assert client.post(search, json={"query": "再稼働"}).json() == []

    def unknown(*a, **k):
        return {"Payload": io.BytesIO(b"[[1.0,0.0]]")}

    monkeypatch.setattr(Client, "invoke", unknown)
    assert embeddings.vectors(["本文"], "") == [[1.0, 0.0]] and embeddings.model_used.get() is None
    versions = iter(("11", "12"))

    def rotating(self, FunctionName, Payload):
        texts = json.loads(Payload)["texts"]
        return {
            "ExecutedVersion": next(versions),
            "Payload": io.BytesIO(json.dumps([[1.0]] * len(texts)).encode()),
        }

    monkeypatch.setattr(Client, "invoke", rotating)
    with expected_error(ValueError, match="実行版"):
        embeddings.vectors(["本文"] * 25, "")
    assert embeddings.model_used.get() is None


def test_encoder_batch_alignment(client, monkeypatch, expected_error):
    """推論の分割ごとの件数と次元を照合し、壊れた対応の索引を根拠に使わない。"""
    from packages.backend.src import worker
    from packages.backend.src.api import app, principal
    from packages.database.src.store import transaction

    monkeypatch.delenv("QUEUE_URL", raising=False)
    monkeypatch.setenv("ENCODER", "alignment-test")
    responses = iter(())
    called = []

    class Client:
        def invoke(self, FunctionName, Payload):
            assert FunctionName == "alignment-test"
            texts = json.loads(Payload)["texts"]
            called.append(texts)
            return {"ExecutedVersion": "11", "Payload": io.BytesIO(json.dumps(next(responses)).encode())}

    monkeypatch.setattr(boto3, "client", lambda *args, **kwargs: Client())
    app.dependency_overrides[principal] = lambda: ("owner", False, False)
    group = client.post("/api/groups", json={"kind": "プロジェクト", "name": "合成索引", "leaders": ["owner"]})
    assert group.status_code == 201
    created = client.post("/api/documents", json={"project": group.json()["id"]})
    assert created.status_code == 201
    doc = created.json()
    sections = [{"heading": "手順", "text": f"切り戻しの手順{i}"} for i in range(25)]
    publication = client.post(
        f"/api/documents/{doc['id']}/revisions",
        json={"expected": doc["sequence"], "title": "合成操作", "sections": sections},
    )
    assert publication.status_code == 201
    ref = publication.json()["published"]

    good = [0.0, 1.0]
    other = [1.0, 0.0]
    for payloads, batches, reason in (
        (([good] * 23, [other] * 2), [24], "件数"),
        (([good] * 25, []), [24], "件数"),
        (([good] * 23 + [[1.0]], [other]), [24], "次元"),
        (([good] * 24, [[1.0, 0.0, 0.0]]), [24, 1], "次元"),
    ):
        responses = iter(payloads)
        called.clear()
        with expected_error(ValueError, match=reason):
            worker.process(ref)
        assert [len(batch) for batch in called] == batches
        assert embeddings.model_used.get() is None
        with transaction() as db:
            assert db.get("outbox", ref)
            assert db.get("index", ref) is None and db.get("notice", ref) is None

    # 同じ分割・順番を保った再送を実際のworkerで確定する。
    responses = iter(([good] * 24, [other]))
    called.clear()
    worker.process(ref)
    assert called == [
        ["検索文書: " + row["heading"] + " " + row["text"] for row in sections[:24]],
        ["検索文書: " + sections[24]["heading"] + " " + sections[24]["text"]],
    ]
    with transaction() as db:
        index = db.get("index", ref)
        assert index["sections"] == sections and index["model_embeddings"] == [good] * 24 + [other]
        assert index["encoder"] == embeddings.model_used.get()
        assert db.get("outbox", ref) is None and db.get("notice", ref)

    app.dependency_overrides[principal] = lambda: ("reader", False, False)
    responses = iter(([other],))
    response = client.post("/api/search", json={"query": "再稼働"})
    assert response.status_code == 200
    assert [(hit["revision"], hit["section"], hit["text"]) for hit in response.json()] == [
        (ref, 25, sections[24]["text"])
    ]
    for corrupt in ([other], [other] * 26, None, {}):
        with transaction(write=True) as db:
            assert db.get("index", ref)
            db.put("index", index | {"model_embeddings": corrupt})
        called.clear()
        responses = iter(([other],) * 3)
        assert client.post("/api/search", json={"query": "再稼働"}).json() == []
        lexical = client.post("/api/search", json={"query": "切り戻し"})
        assert lexical.status_code == 200 and lexical.json()[0]["section"] == 1
        answer = client.post("/api/answers", json={"query": "切り戻し"})
        assert answer.status_code == 200
        assert answer.json()["citations"][0]["revision"] == ref
        assert answer.json()["citations"][0]["section"] == 1
        original = client.get(f"/api/documents/{doc['id']}")
        assert original.status_code == 200 and original.json()["sections"] == sections
        assert not called
