"""認可済みの節から候補の識別子だけを返す。"""

from packages.agent.src.embeddings import similar


def section_key(section):
    return section["document"], section["revision"], section["section"]


def rank_keys(query, sections, scores):
    return [section_key(section) for section in similar(query, sections, scores)]
