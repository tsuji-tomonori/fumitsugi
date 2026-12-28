"""合成推論の範囲を限定し、製品の候補選定と失敗処理を変更しない。"""

from packages.agent.src import embeddings, retrieval
from packages.backend.src import worker
from packages.backend.src.core import citations
from tests.e2e import model_fixture100


def verify_guide_model_fixture_only_changes_named_synthetic_inputs(monkeypatch):
    # restore the exact original functions after the isolated local fixture test.
    for module, name in ((embeddings, "vectors"), (worker, "vectors"), (citations, "rank_keys")):
        monkeypatch.setattr(module, name, getattr(module, name))
    for name in ("DSQL_HOST", "BODY_BUCKET", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    model_fixture100.install()
    source = dict(
        document="doc",
        revision="rev",
        section=1,
        title="切り戻し手順（合成）",
        heading="専用意味試験百 切り戻し",
        text="変更前の構成に戻します。",
    )
    unrelated = source | dict(
        document="other",
        revision="other",
        title="食事手順（合成）",
        heading="専用意味試験百 食事",
        text="弁当を受け取ります。",
    )
    sections = [source, unrelated]
    scores = {
        (section["revision"], 1): {
            "values": worker.vectors([section["heading"] + " " + section["text"]], "検索文書: ")[0],
            "model": embeddings.model_used.get(),
        }
        for section in sections
    }
    assert retrieval.rank(model_fixture100.QUERY_SEMANTIC, sections) == []
    assert citations.rank_keys(model_fixture100.QUERY_SEMANTIC, sections, scores) == [("doc", "rev", 1)]
    mismatched = {key: value | {"model": "different"} for key, value in scores.items()}
    assert citations.rank_keys(model_fixture100.QUERY_SEMANTIC, sections, mismatched) == []
    available = source | dict(title="遷移縮退百", text="遷移縮退百は所定の手順で確認します。")
    assert citations.rank_keys(model_fixture100.QUERY_FAILURE, [available], scores) == [("doc", "rev", 1)]
    assert citations.rank_keys(model_fixture100.QUERY_UNKNOWN, [available], scores) == []
    candidate = source | dict(title="候補境界百", text="候補境界百は許可された版だけ表示します。")
    proposed = citations.rank_keys(model_fixture100.QUERY_BOUNDARY, [candidate], scores)
    assert proposed[-2:] == [("doc", "rev", 1), ("doc", "rev", 1)]
    assert proposed[:2] == [("doc", "別の版の識別子", 1), ("別文書の識別子", "rev", 1)]
    assert embeddings.vectors(["通常の質問"], "検索クエリ: ") == []
