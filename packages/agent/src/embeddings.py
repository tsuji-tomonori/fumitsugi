import json
import math
import os


def vectors(texts, prefix):
    name = os.environ.get("ENCODER")
    if not name or not texts:
        return []
    import boto3

    client = boto3.client("lambda")
    rows = []
    for i in range(0, len(texts), 24):
        payload = {"texts": [prefix + text[:560] for text in texts[i : i + 24]]}
        result = client.invoke(FunctionName=name, Payload=json.dumps(payload).encode())
        with result["Payload"] as stream:
            if result.get("FunctionError"):
                raise RuntimeError("埋め込みモデルの推論に失敗しました。")
            batch = json.loads(stream.read())
            if not isinstance(batch, list) or not all(valid_vector(row) for row in batch):
                raise ValueError("推論の形式が一致しません。")
            rows.extend(batch)
    if len(rows) != len(texts):
        raise ValueError("推論の件数が一致しません。")
    return rows


def similar(query, sections, scores):
    from packages.agent.src.retrieval import rank

    lexical = rank(query, sections)
    positions = {(s["revision"], s["section"]): i for i, s in enumerate(lexical)}
    if not scores:
        return lexical
    from botocore.exceptions import BotoCoreError, ClientError

    try:
        q = vectors([query], "検索クエリ: ")
        if not q or not valid_vector(q[0]):
            return lexical
    except RuntimeError, ValueError, BotoCoreError, ClientError, OSError:
        return lexical
    results = []
    for s in sections:
        key = s["revision"], s["section"]
        candidate = scores.get(key)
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
