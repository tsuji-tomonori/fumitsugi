"""閲覧資格に合わせて会話の本文を保持または消去する。"""


def clear_reader_chat(state):
    for key in ("reader_turns", "reader_question", "reader_excerpt"):
        state.pop(key, None)


def prune_reader_chat(state, documents):
    permitted = {(row["id"], row["revision"]) for row in documents if not row.get("requires_request")}
    for turn in state.get("reader_turns", ()):
        result = turn.get("result")
        if result and any((hit["document"], hit["revision"]) not in permitted for hit in result["citations"]):
            turn.update(result=None, unavailable=True)
