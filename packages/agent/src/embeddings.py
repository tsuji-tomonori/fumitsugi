import hashlib
import json
import math
import os
from contextvars import ContextVar
from time import monotonic

usage = ContextVar("inference_usage", default=None)
model_used = ContextVar("encoder_model_used", default=None)


def vectors(texts, prefix):
    model_used.set(None)
    data = usage.get()
    stats = dict(outcome="失敗", batches=0, characters=0, elapsed_ms=0, version=None)
    started = monotonic()
    try:
        if len(texts) > 50:
            raise ValueError("1回の推論は50節以内です。")
        result = encode(texts, prefix, stats)
        stats["outcome"] = "成功" if result else "未設定"
        if result and stats["version"]:
            model_used.set(hashlib.sha256((os.environ["ENCODER"] + ":" + stats["version"]).encode()).hexdigest())
        return result
    finally:
        stats["elapsed_ms"] = round((monotonic() - started) * 1000)
        if data is not None:
            data.update(stats)


def encode(texts, prefix, stats):
    name = os.environ.get("ENCODER")
    if not name or not texts:
        return []
    import boto3
    from botocore.config import Config

    client = boto3.client(
        "lambda", config=Config(connect_timeout=2, read_timeout=7, retries={"total_max_attempts": 1})
    )
    rows = []
    for i in range(0, len(texts), 24):
        payload = {"texts": [prefix + text[:560] for text in texts[i : i + 24]]}
        stats["batches"] += 1
        stats["characters"] += sum(map(len, payload["texts"]))
        result = client.invoke(FunctionName=name, Payload=json.dumps(payload).encode())
        version = result.get("ExecutedVersion", "")
        version = version if isinstance(version, str) and version.isdecimal() and len(version) <= 18 else None
        with result["Payload"] as stream:
            if i and stats["version"] != version:
                raise ValueError("推論の実行版が分割中に変更されました。")
            stats["version"] = version
            if result.get("FunctionError"):
                raise RuntimeError("埋め込みモデルの推論に失敗しました。")
            batch = json.loads(stream.read())
            if not isinstance(batch, list) or not all(valid_vector(row) for row in batch):
                raise ValueError("推論の形式が一致しません。")
            if len(batch) != len(payload["texts"]):
                raise ValueError("推論の件数が一致しません。")
            if any(len(row) != len(rows[0] if rows else batch[0]) for row in batch):
                raise ValueError("推論の次元が一致しません。")
            rows.extend(batch)
    return rows


def similar(query, sections, scores):
    from packages.agent.src.retrieval import evidence_key, rank

    lexical = rank(query, sections)
    positions = {evidence_key(s): i for i, s in enumerate(lexical)}
    if not scores:
        return lexical
    from botocore.exceptions import BotoCoreError, ClientError

    try:
        q = vectors([query], "検索クエリ: ")
        if not q or not valid_vector(q[0]):
            return lexical
    except RuntimeError, ValueError, BotoCoreError, ClientError, OSError:
        if (stats := usage.get()) is not None:
            stats["outcome"] = "縮退"
        return lexical
    results = []
    for s in sections:
        key = evidence_key(s)
        candidate = None if s.get("native") else scores.get((s["revision"], s["section"]))
        if isinstance(candidate, dict):
            candidate = (
                candidate["values"] if model_used.get() and candidate["model"] == model_used.get() else None
            )
        cosine = 0
        if valid_vector(candidate) and len(candidate) == len(q[0]):
            cosine = sum(a * b for a, b in zip(q[0], candidate, strict=True))
        if key in positions or cosine >= 0.78:
            results.append((cosine + (0.35 / (1 + positions[key]) if key in positions else 0), s))
    results.sort(key=lambda p: (-p[0], p[1]["document"], p[1]["section"]))
    return [s for _, s in results]


def valid_vector(values):
    return (
        isinstance(values, list)
        and bool(values)
        and all(type(value) in (int, float) and math.isfinite(value) for value in values)
    )
