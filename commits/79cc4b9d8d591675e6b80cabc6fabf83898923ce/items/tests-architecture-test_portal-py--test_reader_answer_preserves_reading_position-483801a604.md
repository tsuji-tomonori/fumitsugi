# 回答待ちに読み進めた原文の位置と次の質問を保ち、PCでは引用した文と回答を並べて読める。

検査項目 `tests/architecture/test_portal.py::test_reader_answer_preserves_reading_position`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L759 state["reader_resume"] == (revision, "reader-question", position[-1]) → ('current-rev..., -50), 1700)) == ('current-rev..., -50), 1700))
L761 "reader_resume" not in state → 'reader_resume' not in {'view': {'id': 'current-revision'}}
L765 "reader_resume" not in changed → 'reader_resume' not in {'view': {'id': 'current-revision'}, 'reader_drawer': {'kind': 'ai'}}
L765 "reader_resume" not in changed → 'reader_resume' not in {'view': {'id': 'other'}}
L765 "reader_resume" not in changed → 'reader_resume' not in {'view': None}
L768 "reader_resume" not in state → 'reader_resume' not in {'view': {'id': 'current-revision'}}
L777 path == "answers" and method == "POST" → ('answers' == 'answers'
L778 data == {"query": "合成の期限", "document": "doc"} → {'query': '合成...ument': 'doc'} == {'query': '合成...ument': 'doc'}
L792 result is None or result["citations"] == [] → ({'answer': '合成の回答', 'citations': []} is None or [] == []
L830 state["reader_question"] == "" → '' == ''
L831 len(state["reader_turns"]) == 1 → 1 == 1
L832 captured == [(revision, "reader-question", position[-1])] → [('current-re...-182), 3700))] == [('current-re...-182), 3700))]
L833 "restore_scroll" not in state  # 絶対Yへ強制的に戻して原文位置を上書きしない。 → 'restore_scroll' not in {'reader_question': '', 'view': {'id': 'current-revision'}, 'reader_turns': [{'question': '合成の期限', 'scope': '合成', 'result': {'answer': '合成の回答', 'citations': []}}], 'reader_latest': True, ...}
L777 path == "answers" and method == "POST" → ('answers' == 'answers'
L778 data == {"query": "合成の期限", "document": "doc"} → {'query': '合成...ument': 'doc'} == {'query': '合成...ument': 'doc'}
L792 result is None or result["citations"] == [] → (None is None)
L823 str(exc) == ("期限切れ" if kind == "timeout" else "一時停止") → '\u671f\u9650\u5207\u308c' == '\u671f\u9650\u5207\u308c'
L826 state["reader_question"] == "合成の期限" → '\u5408\u6210...e\u671f\u9650' == '\u5408\u6210...e\u671f\u9650'
L827 "reader_turns" not in state → 'reader_turns' not in {'reader_question': '合成の期限', 'view': {'id': 'current-revision'}, 'reader_resume': ('current-revision', 'reader-question', (True, (2, -182), 3700))}
L832 captured == [(revision, "reader-question", position[-1])] → [('current-re...-182), 3700))] == [('current-re...-182), 3700))]
L833 "restore_scroll" not in state  # 絶対Yへ強制的に戻して原文位置を上書きしない。 → 'restore_scroll' not in {'reader_question': '合成の期限', 'view': {'id': 'current-revision'}, 'reader_resume': ('current-revision', 'reader-question', (True, (2, -182), 3700))}
L777 path == "answers" and method == "POST" → ('answers' == 'answers'
L778 data == {"query": "合成の期限", "document": "doc"} → {'query': '合成...ument': 'doc'} == {'query': '合成...ument': 'doc'}
L792 result is None or result["citations"] == [] → (None is None)
L823 str(exc) == ("期限切れ" if kind == "timeout" else "一時停止") → '\u4e00\u6642\u505c\u6b62' == '\u4e00\u6642\u505c\u6b62'
L826 state["reader_question"] == "合成の期限" → '\u5408\u6210...e\u671f\u9650' == '\u5408\u6210...e\u671f\u9650'
L827 "reader_turns" not in state → 'reader_turns' not in {'reader_question': '合成の期限', 'view': {'id': 'current-revision'}, 'reader_resume': ('current-revision', 'reader-question', (True, (2, -182), 3700))}
L832 captured == [(revision, "reader-question", position[-1])] → [('current-re...-182), 3700))] == [('current-re...-182), 3700))]
L833 "restore_scroll" not in state  # 絶対Yへ強制的に戻して原文位置を上書きしない。 → 'restore_scroll' not in {'reader_question': '合成の期限', 'view': {'id': 'current-revision'}, 'reader_resume': ('current-revision', 'reader-question', (True, (2, -182), 3700))}
L837 events → [('回答を待っています…', {}), ('', {}), ('回答を待っています…', {}), ('期限切れ', {'error': True}), ('回答を待っています…', {}), ('一時停止', {'error': True})]
L847 anchor.count(f"[{marker}]") == 1 → 1 == 1
L847 anchor.count(f"[{marker}]") == 1 → 1 == 1
L847 anchor.count(f"[{marker}]") == 1 → 1 == 1
L847 anchor.count(f"[{marker}]") == 1 → 1 == 1
L847 anchor.count(f"[{marker}]") == 1 → 1 == 1
L848 revoked.count("[reader-revoked-position]") == 1 → 1 == 1
```
