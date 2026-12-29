# 閲覧許可を失った引用が一つあれば回答全体を外し、許可が続く別回答と新しい要求を残す。

検査項目 `packages/frontend/tests/test_reader_state.py::test_reader_state_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L18 reader_state.prune_reader_chat(state, documents) → True
L19 state["reader_turns"] == [
        {"result": {"answer": "開示可", "citations": [allowed]}},
        {"result": None, "unavailable": True},
    ] → [{'result': {...lable': True}] == [{'result': {...lable': True}]
L23 not reader_state.prune_reader_chat(state, documents) → not False
L24 not reader_state.finish_reader_request(state, before) → not False
L25 state["reader_request"] is latest → <object object at 0x7f5985e0cc50> is <object object at 0x7f5985e0cc50>
L26 reader_state.finish_reader_request(state, latest) → True
L27 "reader_request" not in state → 'reader_request' not in {'reader_turns': [{'result': {'answer': '開示可', 'citations': [{'document': 'public', 'revision': 'current'}]}}, {'result': None, 'unavailable': True}]}
```
