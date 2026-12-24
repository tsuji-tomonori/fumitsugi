"""検索と根拠抽出。

入出力：質問と閲覧可能な節から、検索順位や回答の根拠を返す。
副作用：受け取った文書を永続化しない。
"""

import math
import re
import unicodedata
from collections import Counter

UNKNOWN = "閲覧できる公開文書から回答の根拠を確認できませんでした。"
DEADLINE_WHEN = re.compile(r"いつまで|何(?:営業)?日")
DEADLINE_TOPIC = re.compile(r"締切|期限")
FILE_QUESTION = re.compile(r"リンク|ダウンロード|(?:ファイル|添付).*(?:入手|取得|どこ)")
FILE_REQUEST_END = re.compile(
    r"(?:どの(?:添付)?ファイル|(?:添付|ファイル|リンク)(?:は(?:どこ(?:ですか)?)?|を(?:教えて(?:ください)?|ください)))"
    r"[?？。\s]*$"
)
MARKDOWN_LINK = re.compile(r"\[[^\]\n]+\]\([^\n]+\)")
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


def evidence_key(hit):
    base = (hit["document"], hit["revision"], hit["section"])
    ref = hit.get("native")
    if not ref:
        return base
    return (*base, ref["kind"], ref["table"], ref["sheet"], ref["row"], ref["column"], ref["target"])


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


def sentence_fragments(hit, *, without_links=False):
    if hit.get("native"):
        return [{**hit, "title": "", "heading": ""}]
    sentences = (sentence.strip() for sentence in re.split(r"(?<=[。！？])|\n", hit["text"]))
    return [
        {**hit, "title": "", "heading": "", "text": sentence}
        for sentence in sentences
        if sentence and not (without_links and MARKDOWN_LINK.fullmatch(sentence))
    ]


def deadline_fragments(query, hits):
    query_terms = terms(query).keys()
    return [
        (fragment, hit)
        for hit in hits
        if query_terms & terms(hit["title"] + " " + hit["heading"]).keys()
        for fragment in sentence_fragments(hit, without_links=True)
        for _ in DEADLINE.finditer(unicodedata.normalize("NFKC", fragment["text"]))
    ]


def citation(fragment, hit):
    return {"answer": fragment["text"], "citations": [hit], "status": "引用"}


def extract(query, hits):
    asks_when = not FILE_REQUEST_END.search(query) and bool(
        DEADLINE_WHEN.search(query) or (DEADLINE_TOPIC.search(query) and not FILE_QUESTION.search(query))
    )
    if asks_when and (topic := terms(DEADLINE_TOPIC.sub(" ", DEADLINE_WHEN.sub(" ", query))).keys()):
        hits = [hit for hit in hits if topic & terms(" ".join((hit["title"], hit["heading"], hit["text"]))).keys()]
    if asks_when and (deadlines := deadline_fragments(query, hits)):
        if len(deadlines) == 1:
            return citation(*deadlines[0])
        matched = rank(query, [fragment for fragment, _ in deadlines])
        if len(matched) == 1:
            return citation(*next(pair for pair in deadlines if pair[0] is matched[0]))
    else:
        for hit in hits:
            matches = rank(query, [hit] if hit.get("native") else sentence_fragments(hit, without_links=asks_when))
            if matches:
                if hit.get("native"):
                    # 値が異なる同名表・同じ見出しの曖昧な質問を、任意の一セルで断定しない。
                    query_words = terms(query).keys()
                    matched = query_words & terms(hit["title"] + " " + hit["heading"] + " " + hit["text"]).keys()
                    alternatives = [
                        other
                        for other in hits
                        if other.get("native")
                        and evidence_key(other) != evidence_key(hit)
                        and (
                            query_words
                            & terms(other["title"] + " " + other["heading"] + " " + other["text"]).keys()
                        )
                        >= matched
                    ]
                    if alternatives:
                        return {"answer": UNKNOWN, "citations": [], "status": "根拠不足"}
                return citation(matches[0], hit)
    return {"answer": UNKNOWN, "citations": [], "status": "根拠不足"}
