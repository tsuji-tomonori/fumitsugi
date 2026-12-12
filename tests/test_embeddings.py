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


def test_deadline_evidence():
    """期限の質問には関連する見出しで一つに定まる原文を示し、候補が複数なら断定しない。"""
    from packages.agent.src.retrieval import extract, rank

    q = "出張の精算はいつまで？"
    source = dict(title="国内出張ガイド", heading="精算期限", text="帰着後5営業日以内", document="wiki", section=1)
    assert extract(q, rank(q, [source])) == {"answer": source["text"], "citations": [source], "status": "引用"}
    assert extract(q, [source | {"text": "精算の期限は個別に確認してください。"}])["answer"] != source["text"]
    assert extract(q, [source | {"text": "仮締めは3営業日以内。確定は5営業日以内。"}])["citations"] == []
    assert extract(q, [source | {"title": "福利厚生", "heading": "会場案内"}])["citations"] == []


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
