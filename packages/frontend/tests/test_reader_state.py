from packages.frontend.src.web_app.runtime import reader_state


def test_reader_state_scope():
    """閲覧許可を失った引用が一つあれば回答全体を外し、許可が続く別回答と新しい要求を残す。"""
    allowed = {"document": "public", "revision": "current"}
    denied = {"document": "restricted", "revision": "former"}
    first = {"answer": "開示可", "citations": [allowed]}
    state = {
        "reader_turns": [{"result": first}, {"result": {"answer": "要再確認", "citations": [allowed, denied]}}]
    }
    before = reader_state.begin_reader_request(state)
    latest = reader_state.begin_reader_request(state)
    documents = [
        {"id": "public", "revision": "current"},
        {"id": "restricted", "revision": "former", "requires_request": True},
    ]
    assert reader_state.prune_reader_chat(state, documents)
    assert state["reader_turns"] == [
        {"result": {"answer": "開示可", "citations": [allowed]}},
        {"result": None, "unavailable": True},
    ]
    assert not reader_state.prune_reader_chat(state, documents)
    assert not reader_state.finish_reader_request(state, before)
    assert state["reader_request"] is latest
    assert reader_state.finish_reader_request(state, latest)
    assert "reader_request" not in state
