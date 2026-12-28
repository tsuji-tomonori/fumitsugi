# 回答待ちに読み進めた原文の位置と次の質問を保ち、PCでは引用した文と回答を並べて読める。

検査項目 `tests/architecture/test_portal.py::test_reader_answer_preserves_reading_position`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L757 state["reader_resume"] == (revision, "reader-question", position[-1]) → ('current-rev..., -50), 1700)) == ('current-rev..., -50), 1700))
L759 "reader_resume" not in state → 'reader_resume' not in {'view': {'id': 'current-revision'}}
L763 "reader_resume" not in changed → 'reader_resume' not in {'view': {'id': 'current-revision'}, 'reader_drawer': {'kind': 'ai'}}
L763 "reader_resume" not in changed → 'reader_resume' not in {'view': {'id': 'other'}}
L763 "reader_resume" not in changed → 'reader_resume' not in {'view': None}
L766 "reader_resume" not in state → 'reader_resume' not in {'view': {'id': 'current-revision'}}
L775 path == "answers" and method == "POST" → ('answers' == 'answers'
L776 data == {"query": "合成の期限", "document": "doc"} → {'query': '合成...ument': 'doc'} == {'query': '合成...ument': 'doc'}
L790 result is None or result["citations"] == [] → ({'answer': '合成の回答', 'citations': []} is None or [] == []
L828 state["reader_question"] == "" → '' == ''
L829 len(state["reader_turns"]) == 1 → 1 == 1
L830 captured == [(revision, "reader-question", position[-1])] → [('current-re...-182), 3700))] == [('current-re...-182), 3700))]
L831 "restore_scroll" not in state  # 絶対Yへ強制的に戻して原文位置を上書きしない。 → 'restore_scroll' not in {'reader_question': '', 'view': {'id': 'current-revision'}, 'reader_turns': [{'question': '合成の期限', 'scope': '合成', 'result': {'answer': '合成の回答', 'citations': []}}], 'reader_latest': True, ...}
L775 path == "answers" and method == "POST" → ('answers' == 'answers'
L776 data == {"query": "合成の期限", "document": "doc"} → {'query': '合成...ument': 'doc'} == {'query': '合成...ument': 'doc'}
L790 result is None or result["citations"] == [] → (None is None)
L821 str(exc) == ("期限切れ" if kind == "timeout" else "一時停止") → '\u671f\u9650\u5207\u308c' == '\u671f\u9650\u5207\u308c'
L824 state["reader_question"] == "合成の期限" → '\u5408\u6210...e\u671f\u9650' == '\u5408\u6210...e\u671f\u9650'
L825 "reader_turns" not in state → 'reader_turns' not in {'reader_question': '合成の期限', 'view': {'id': 'current-revision'}, 'reader_resume': ('current-revision', 'reader-question', (True, (2, -182), 3700))}
L830 captured == [(revision, "reader-question", position[-1])] → [('current-re...-182), 3700))] == [('current-re...-182), 3700))]
L831 "restore_scroll" not in state  # 絶対Yへ強制的に戻して原文位置を上書きしない。 → 'restore_scroll' not in {'reader_question': '合成の期限', 'view': {'id': 'current-revision'}, 'reader_resume': ('current-revision', 'reader-question', (True, (2, -182), 3700))}
L775 path == "answers" and method == "POST" → ('answers' == 'answers'
L776 data == {"query": "合成の期限", "document": "doc"} → {'query': '合成...ument': 'doc'} == {'query': '合成...ument': 'doc'}
L790 result is None or result["citations"] == [] → (None is None)
L821 str(exc) == ("期限切れ" if kind == "timeout" else "一時停止") → '\u4e00\u6642\u505c\u6b62' == '\u4e00\u6642\u505c\u6b62'
L824 state["reader_question"] == "合成の期限" → '\u5408\u6210...e\u671f\u9650' == '\u5408\u6210...e\u671f\u9650'
L825 "reader_turns" not in state → 'reader_turns' not in {'reader_question': '合成の期限', 'view': {'id': 'current-revision'}, 'reader_resume': ('current-revision', 'reader-question', (True, (2, -182), 3700))}
L830 captured == [(revision, "reader-question", position[-1])] → [('current-re...-182), 3700))] == [('current-re...-182), 3700))]
L831 "restore_scroll" not in state  # 絶対Yへ強制的に戻して原文位置を上書きしない。 → 'restore_scroll' not in {'reader_question': '合成の期限', 'view': {'id': 'current-revision'}, 'reader_resume': ('current-revision', 'reader-question', (True, (2, -182), 3700))}
L835 events → [('回答を待っています…', {}), ('', {}), ('回答を待っています…', {}), ('期限切れ', {'error': True}), ('回答を待っています…', {}), ('一時停止', {'error': True})]
L845 anchor.count(f"[{marker}]") == 1 → 1 == 1
L845 anchor.count(f"[{marker}]") == 1 → 1 == 1
L845 anchor.count(f"[{marker}]") == 1 → 1 == 1
L845 anchor.count(f"[{marker}]") == 1 → 1 == 1
L845 anchor.count(f"[{marker}]") == 1 → 1 == 1
L846 revoked.count("[reader-revoked-position]") == 1 → 1 == 1
```
