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

    monkeypatch.setattr(boto3, "client", lambda name: Client())
    assert len(embeddings.vectors(["本文"] * 25, "検索文書: ")) == 25
    assert calls == [24, 1]
    monkeypatch.setattr(Client, "invoke", lambda *a, **k: {"FunctionError": "Unhandled", "Payload": io.BytesIO()})
    with expected_error(RuntimeError):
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
