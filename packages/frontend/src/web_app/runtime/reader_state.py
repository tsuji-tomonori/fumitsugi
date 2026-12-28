"""閲覧資格に合わせて会話の本文を保持または消去する。"""

import asyncio


def clear_reader_chat(state):
    for key in (
        "reader_turns",
        "reader_question",
        "reader_excerpt",
        "reader_native",
        "reader_request",
        "reader_resume",
        "reader_selected_turn",
        "reader_latest",
    ):
        state.pop(key, None)


def public_revisions(documents):
    return {(row["id"], row["revision"]) for row in documents if not row.get("requires_request")}


def prune_reader_chat(state, documents):
    permitted = public_revisions(documents)
    changed = False
    for turn in state.get("reader_turns", ()):
        result = turn.get("result")
        if result and any((hit["document"], hit["revision"]) not in permitted for hit in result["citations"]):
            turn.update(result=None, unavailable=True)
            changed = True
    return changed


def hide_unconfirmed_reader_chat(state):
    """現在の認可を取得できない回答は、未確認として本文・引用を再表示しない。"""
    changed = False
    for turn in state.get("reader_turns", ()):
        result = turn.get("result")
        if result and result["citations"]:
            turn.update(result=None, unavailable=True, unverified=True)
            changed = True
    for key in ("reader_excerpt", "reader_native"):
        if key in state:
            state.pop(key)
            changed = True
    return changed


def begin_reader_request(state):
    token = object()
    state["reader_request"] = token
    return token


def finish_reader_request(state, token):
    if state.get("reader_request") is not token:
        return False
    state.pop("reader_request")
    return True


async def refresh_visible_results(state, href, hidden, refresh):
    # 非表示中に結果を消去した後、操作中でも再確認を取りこぼさない。
    while state.get("refresh_results") == href and not hidden() and state["busy"]:
        await asyncio.sleep(0.05)
    if not hidden() and state.get("refresh_results") == href:
        state.pop("refresh_results")
        if state.get("url") == href:
            await refresh(href)
