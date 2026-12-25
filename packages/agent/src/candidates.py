"""認可済みの節から候補の識別子だけを返す。"""

from packages.agent.src.embeddings import similar
from packages.agent.src.retrieval import evidence_key


def section_key(section):
    return evidence_key(section)


def rank_keys(query, sections, scores):
    return [section_key(section) for section in similar(query, sections, scores)]
