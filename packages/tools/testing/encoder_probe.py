"""配布対象だけで日本語の検索順位を観測する。"""

import hashlib
import json
import sys
from pathlib import Path


def main():
    root = Path("build/encoder").resolve()
    sys.path.insert(0, str(root))
    import handler
    import numpy as np
    import onnxruntime
    import tokenizers

    for package in (handler, np, onnxruntime, tokenizers):
        assert Path(package.__file__).resolve().is_relative_to(root)
    files = ["handler.py", "model.onnx", "tokenizer.json"]
    hashes = {f: hashlib.sha256((root / f).read_bytes()).hexdigest() for f in files}
    hashes["lock"] = hashlib.sha256(Path("packages/model/encoder/uv.lock").read_bytes()).hexdigest()
    corpus = [
        "営業日は平日の月曜日から金曜日です。",
        "営業所は名古屋駅の東側です。",
        "交通費は精算書を提出します。",
    ]
    cases = [("営業日はいつですか", 1), ("営業所の場所", 2), ("電車代を請求する方法", 3), ("月面基地の気温", None)]
    texts = ["検索文書: " + s for s in corpus] + ["検索クエリ: " + q for q, _ in cases]
    vectors = np.array(handler.handler({"texts": texts}, None))
    assert len(vectors) == len(texts) and np.allclose(np.linalg.norm(vectors, axis=1), 1, atol=1e-4)
    sys.path.append(str(Path.cwd()))
    from packages.agent.src.retrieval import extract, rank

    documents = [
        dict(document=str(i), revision="r" + str(i), section=1, title="", heading="", text=s)
        for i, s in enumerate(corpus, 1)
    ]
    results = []
    for (query, expected), vec in zip(cases, vectors[len(corpus) :], strict=True):
        scores = vectors[: len(corpus)] @ vec
        order = [int(i) + 1 for i in (-scores).argsort()]
        result = order[0] if scores.max() >= 0.78 else None
        lexical = rank(query, documents)
        citations = extract(query, lexical)["citations"]
        for hit in citations:
            assert hit in documents and hit["revision"] == "r" + hit["document"] and hit["section"] == 1
            assert hit["text"] == corpus[int(hit["document"]) - 1]
        if expected is None:
            assert not citations
        results.append(
            dict(
                query=query,
                fallback=[hit["revision"] for hit in citations],
                expected=expected,
                rank=order.index(expected) + 1 if expected else None,
                observed=result,
                wrong=result is not None and result != expected,
            )
        )
    print(json.dumps(hashes))
    report = dict(
        hashes=hashes,
        versions=[p.__version__ for p in (np, onnxruntime, tokenizers)],
        cases=results,
        wrong_rate=sum(r["wrong"] for r in results) / len(results),
        mode="配布版の密検索のみ",
        baseline={
            "model.onnx": "bd07545fa4eb8e7765939536944da1138a7e61441d81633adfa1faf218df6bb1",
            "tokenizer.json": "0a94ac9a0a02c067bdef25b72ae9f4ee33f48f552e55988d444f6d25eeb1d062",
            "rank": [1, 1],
        },
    )
    Path("build/evidence").mkdir(exist_ok=True, parents=True)
    Path("build/evidence/encoder.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    assert [row["rank"] for row in results[:2]] == report["baseline"]["rank"]


def serve(root):
    """同じ配布物だけを使用し、合成HTTP再生から実推論を呼び出す。"""
    sys.path.insert(0, str(root))
    import handler
    import numpy
    import onnxruntime
    import tokenizers

    assert all(
        Path(module.__file__).resolve().is_relative_to(root)
        for module in (handler, numpy, onnxruntime, tokenizers)
    )
    for line in sys.stdin:
        result = handler.handler(json.loads(line), None)
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--serve":
        serve(Path(sys.argv[2]).resolve())
    else:
        main()
