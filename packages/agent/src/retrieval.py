"""検索と根拠抽出。

入出力：質問と閲覧可能な節から、検索順位や回答の根拠を返す。
副作用：受け取った文書を永続化しない。
"""

import math
import re
import unicodedata
from collections import Counter

UNKNOWN = "閲覧できる公開文書から回答の根拠を確認できませんでした。"
DEADLINE_QUESTION = re.compile(r"いつまで|何(?:営業)?日|締切|期限")
DEADLINE = re.compile(r"[0-9]+(?:営業)?日(?:以内|まで)")


def terms(text):
    text = unicodedata.normalize("NFKC", text).casefold()
    tokens = re.findall(r"[a-z0-9]+|[一-龯々]+|[ァ-ヶー]+|[ぁ-ゖ]+", text)
    words = []
    for token in tokens:
        if re.fullmatch("[ぁ-ゖー]+", token):
            continue
        words.append(token)
        if len(token) > 2 and not token.isascii():
            words.extend(token[i : i + 2] for i in range(len(token) - 1))
    return Counter(words)


def rank(query, sections):
    query_terms = terms(query)
    if not query_terms or not sections:
        return []
    counts = [terms(s["title"] + " " + s["heading"] + " " + s["text"]) for s in sections]
    frequency = Counter(word for row in counts for word in row)
    inverse = {word: math.log1p((len(sections) + 0.5) / (count + 0.5)) for word, count in frequency.items()}
    weights = {word: inverse.get(word, math.log1p(len(sections) + 1)) for word in query_terms}
    total = sum(weights.values())
    from packages.agent.src.semantic import latent_scores

    semantic = latent_scores(query_terms, counts)
    hits = []
    for section, count, similarity in zip(sections, counts, semantic, strict=True):
        overlap = query_terms.keys() & count.keys()
        coverage = sum(weights[w] for w in overlap) / total
        relevance = sum(weights[w] * count[w] / (count[w] + 1.2) for w in sorted(overlap))
        if overlap and coverage >= 0.52:
            hits.append((relevance + 0.3 * max(0.0, similarity), section))
    hits.sort(key=lambda pair: (-pair[0], pair[1]["document"], pair[1]["section"]))
    return [s for _, s in hits]


def extract(query, hits):
    for hit in hits:
        sentences = [s.strip() for s in re.split(r"(?<=[。！？])|\n", hit["text"]) if s.strip()]
        fragments = [{**hit, "title": "", "heading": "", "text": sentence} for sentence in sentences]
        matches = rank(query, fragments)
        if matches:
            return {"answer": matches[0]["text"], "citations": [hit], "status": "引用"}
    if DEADLINE_QUESTION.search(query):
        deadlines = []
        for hit in hits:
            topic = terms(hit["title"] + " " + hit["heading"])
            if set(terms(query)) & topic.keys():
                deadlines.extend(
                    (sentence.strip(), hit)
                    for sentence in re.split(r"(?<=[。！？])|\n", hit["text"])
                    for _ in DEADLINE.finditer(unicodedata.normalize("NFKC", sentence))
                )
        if len(deadlines) == 1:
            answer, hit = deadlines[0]
            return {"answer": answer, "citations": [hit], "status": "引用"}
    return {"answer": UNKNOWN, "citations": [], "status": "根拠不足"}
