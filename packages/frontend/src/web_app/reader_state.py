"""閲覧資格に合わせて会話の本文を保持または消去する。"""


def clear_reader_chat(state):
    for key in ("reader_turns", "reader_question", "reader_excerpt", "reader_native"):
        state.pop(key, None)


def public_revisions(documents):
    return {(row["id"], row["revision"]) for row in documents if not row.get("requires_request")}


def prune_reader_chat(state, documents):
    permitted = public_revisions(documents)
    for turn in state.get("reader_turns", ()):
        result = turn.get("result")
        if result and any((hit["document"], hit["revision"]) not in permitted for hit in result["citations"]):
            turn.update(result=None, unavailable=True)
