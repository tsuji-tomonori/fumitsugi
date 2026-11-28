import json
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
            rows.extend(json.loads(stream.read()))
    if len(rows) != len(texts):
        raise ValueError("推論の件数が一致しません。")
    return rows


def similar(query, sections, scores):
    from packages.agent.src.retrieval import rank

    lexical = rank(query, sections)
    positions = {(s["revision"], s["section"]): i for i, s in enumerate(lexical)}
    if not scores or not (q := vectors([query], "検索クエリ: ")):
        return lexical
    results = []
    for s in sections:
        key = s["revision"], s["section"]
        cosine = sum(a * b for a, b in zip(q[0], scores.get(key, ()), strict=False))
        if key in positions or cosine >= 0.78:
            results.append((cosine + (0.35 / (1 + positions[key]) if key in positions else 0), s))
    results.sort(key=lambda p: (-p[0], p[1]["document"], p[1]["section"]))
    return [s for _, s in results]
