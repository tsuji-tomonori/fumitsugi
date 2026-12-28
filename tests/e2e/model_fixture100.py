"""合成画面追試のためだけの推論・候補障害。通常の質問・文書は変更しない。"""

import os
from hashlib import sha256

from packages.agent.src import embeddings
from packages.backend.src import worker
from packages.backend.src.core import citations

QUERY_SEMANTIC = "合成ロールバック百"
QUERY_FAILURE = "遷移縮退百"
QUERY_UNKNOWN = "無関係百鼠"
QUERY_BOUNDARY = "候補境界百"
SYNTHETIC_VERSION = sha256(b"Fumitsugi isolated semantic test 100").hexdigest()


def install():
    if any(os.getenv(key) for key in ("DSQL_HOST", "BODY_BUCKET", "ENCODER")):
        raise ValueError("推論の合成試験はローカルの合成データに限定します。")
    vectors = embeddings.vectors
    rank_keys = citations.rank_keys

    def synthetic_vectors(texts, prefix):
        if prefix == "検索クエリ: " and texts == [QUERY_SEMANTIC]:
            embeddings.model_used.set(SYNTHETIC_VERSION)
            return [[1.0, 0.0]]
        if prefix == "検索クエリ: " and texts in ([QUERY_FAILURE], [QUERY_UNKNOWN]):
            embeddings.model_used.set(None)
            raise RuntimeError("合成推論障害")
        if prefix == "検索文書: " and texts and all("専用意味試験百" in item for item in texts):
            embeddings.model_used.set(SYNTHETIC_VERSION)
            return [[1.0, 0.0] if "切り戻し" in item else [0.0, 1.0] for item in texts]
        return vectors(texts, prefix)

    def hostile_candidates(query, sections, scores):
        proposed = rank_keys(query, sections, scores)
        if query == QUERY_BOUNDARY and proposed:
            document, revision, section = proposed[0]
            return [
                (document, "別の版の識別子", section),
                ("別文書の識別子", revision, section),
                *proposed,
                proposed[0],
            ]
        return proposed

    embeddings.vectors = synthetic_vectors
    worker.vectors = synthetic_vectors
    citations.rank_keys = hostile_candidates


def process_fixture(revision):
    """合成画面で確定した専用の公開版を本物の索引ワーカーで処理する。"""
    import re

    from packages.database.src.objects import Objects
    from packages.database.src.store import transaction

    if (
        os.getenv("QUEUE_URL")
        or not os.getenv("FUMITSUGI_TEST_PORT")
        or not re.fullmatch(r"[0-9a-f]{32}", revision)
    ):
        raise ValueError("隔離したブラウザー工程の合成公開版だけを処理します。")
    install()
    with transaction() as db:
        job = db.get("outbox", revision)
        if not job:
            raise ValueError("合成公開版の未処理索引がありません。")
        doc = db.get("doc", job["document"])
        sections = Objects().read(revision)["sections"]
        if (
            not doc
            or doc["owner"] != "writer"
            or doc["published"] != revision
            or not sections
            or not all("専用意味試験百" in section["heading"] for section in sections)
        ):
            raise ValueError("専用の合成公開版ではありません。")
    worker.process(revision)
    with transaction() as db:
        index = db.get("index", revision)
        if not index or index["encoder"] != SYNTHETIC_VERSION or not index["model_embeddings"]:
            raise ValueError("合成モデル索引の実処理を確認できません。")


if __name__ == "__main__":
    import sys

    process_fixture(sys.argv[1])
