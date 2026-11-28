import math
from collections import Counter


def latent_scores(terms, rows):
    contexts = Counter()
    for row in rows:
        matched = sum(min(count, row[word]) for word, count in terms.items())
        if matched:
            for word, count in row.items():
                contexts[word] += matched * math.log1p(count) / max(1, len(row))
    length = math.sqrt(sum(value * value for value in contexts.values()))
    scores = []
    for row in rows:
        norm = math.sqrt(sum(value * value for value in row.values()))
        dot = sum(count * contexts[word] for word, count in row.items())
        scores.append(dot / (length * norm) if length and norm else 0.0)
    return scores
