"""検索順位に含まれる文書・版・本文を有効な権限で再確認する。"""

from packages.agent.src.candidates import rank_keys, section_key
from packages.backend.src import native_evidence


def matches(w, query, document=None):
    scores: dict[tuple[str, int], dict[str, str | list[float]]] = {}
    sections = list(w.evidence_sections(scores, document))
    permitted = {section_key(section): section for section in sections}
    ranked = rank_keys(query, sections, scores)
    return [permitted[key] for key in dict.fromkeys(ranked) if key in permitted]


def public_hit(hit):
    return {key: value for key, value in hit.items() if key not in ("_native_stamp", "_indexed_text")}


def verified_index_hits(w, hits):
    # 索引は順位の候補にすぎない。引用する版だけの原本を一度読んで表示本文を照合する。
    sources = {}
    for hit in hits:
        if not hit.get("_indexed_text"):
            yield hit
            continue
        key = hit["document"], hit["revision"]
        if key not in sources:
            doc = w.db.get("doc", key[0])
            rev = w.db.get("rev", key[1])
            source = None
            if doc and w.visible(doc) and native_evidence.fixed_publication(doc, rev):
                body, _ = native_evidence.available(w.objects, rev)
                if body is not None:
                    source = native_evidence.public_text(body["sections"])
            sources[key] = source
        sections = sources[key]
        section = hit["section"]
        if sections is not None and 1 <= section <= len(sections):
            original = sections[section - 1]
            if (original["heading"], original["text"]) == (hit["heading"], hit["text"]):
                yield hit


def current_hits(w, hits):
    hits = list(verified_index_hits(w, hits))
    if w.refresh:
        w.refresh()
    permitted = {}
    for key in dict.fromkeys(hit["document"] for hit in hits):
        doc = w.db.get("doc", key)
        if doc and w.visible(doc) and doc["published"]:
            permitted[(key, doc["published"])] = doc
    w.db.prefetch("rev", (revision for _, revision in permitted))
    result = []
    for hit in hits:
        doc = permitted.get((hit["document"], hit["revision"]))
        if doc is None:
            continue
        rev = w.db.get("rev", hit["revision"])
        if not native_evidence.fixed_publication(doc, rev):
            continue
        if "_native_stamp" in hit and (rev.get("spreadsheet_digest"), rev.get("native_derivation")) != hit.get(
            "_native_stamp"
        ):
            continue
        result.append(hit)
    return result
