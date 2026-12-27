# 再質問で閲覧できなくなった引用を消し、表示中の文書への質問に別の版で回答しない。

検査項目 `tests/architecture/test_portal.py::test_reader_citation_reauthorization`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L909 urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            } → ('catalog' == 'catalog'
L967 len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET" → (2 == 2 and 'POST' == 'POST'
L968 "reader_request" not in state → 'reader_request' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}, 'reader_turns': [{'question': ...'citations': [{'document': 'a', 'revision': 'r1'}]}}], 'reader_excerpt': '古い強調', 'reader_native': {'range': 'A1'}, ...}
L974 turns[0]["result"] is None and turns[0]["unavailable"] → (None is None and True)
L989 turns[1]["result"] == turns[2]["result"] == good → {'answer': '正...sion': 'r1'}]} == {'answer': '正...sion': 'r1'}]}
L990 state["reader_question"] == "" → '' == ''
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L907 path == "documents" → 'documents' == 'documents'
L967 len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET" → (2 == 2 and 'POST' == 'POST'
L968 "reader_request" not in state → 'reader_request' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False}, 'reader_turns': [{'question': '以前の質問', 'result': None,...'citations': [{'document': 'a', 'revision': 'r1'}]}}], 'reader_excerpt': '古い強調', 'reader_native': {'range': 'A1'}, ...}
L974 turns[0]["result"] is None and turns[0]["unavailable"] → (None is None and True)
L989 turns[1]["result"] == turns[2]["result"] == good → {'answer': '正...sion': 'r1'}]} == {'answer': '正...sion': 'r1'}]}
L990 state["reader_question"] == "" → '' == ''
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L909 urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            } → ('catalog' == 'catalog'
期待した例外 ValueError → 再認可できません
L967 len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET" → (2 == 2 and 'POST' == 'POST'
L968 "reader_request" not in state → 'reader_request' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}, 'reader_turns': [{'question': ...d': True}, {'question': '正当な質問', 'result': None, 'unavailable': True, 'unverified': True}], 'reader_question': '新しい質問'}
L974 turns[0]["result"] is None and turns[0]["unavailable"] → (None is None and True)
L976 all(turn["result"] is None and turn["unverified"] for turn in turns) → True
L977 state["reader_question"] == "新しい質問" → '\u65b0\u3057...4\u8cea\u554f' == '\u65b0\u3057...4\u8cea\u554f'
L978 not state.get("reader_excerpt") and not state.get("reader_native") → (not None and not None)
L979 renders == [[None, None]] → [[None, None]] == [[None, None]]
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L909 urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            } → ('catalog' == 'catalog'
期待した例外 ValueError → 回答の参照元が表示中の版と異なります。文書を開き直してから質問してください。
L956 renders == [[None, None]] → [[None, None]] == [[None, None]]
L957 state["reader_question"] == "新しい質問" → '\u65b0\u3057...4\u8cea\u554f' == '\u65b0\u3057...4\u8cea\u554f'
L958 "新版の回答" not in str(state) → '新版の回答' not in "{'me': {'su...n': '新しい質問'}"
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L909 urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            } → ('catalog' == 'catalog'
期待した例外 ValueError → 再認可できません
L967 len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET" → (2 == 2 and 'POST' == 'POST'
L968 "reader_request" not in state → 'reader_request' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}, 'reader_turns': [{'question': ...d': True}, {'question': '正当な質問', 'result': None, 'unavailable': True, 'unverified': True}], 'reader_question': '新しい質問'}
L974 turns[0]["result"] is None and turns[0]["unavailable"] → (None is None and True)
L976 all(turn["result"] is None and turn["unverified"] for turn in turns) → True
L977 state["reader_question"] == "新しい質問" → '\u65b0\u3057...4\u8cea\u554f' == '\u65b0\u3057...4\u8cea\u554f'
L978 not state.get("reader_excerpt") and not state.get("reader_native") → (not None and not None)
L979 renders == [[None, None]] → [[None, None]] == [[None, None]]
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L909 urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            } → ('catalog' == 'catalog'
期待した例外 ValueError → 再認可できません
L967 len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET" → (2 == 2 and 'POST' == 'POST'
L968 "reader_request" not in state → 'reader_request' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}, 'reader_turns': [{'question': ...d': True}, {'question': '正当な質問', 'result': None, 'unavailable': True, 'unverified': True}], 'reader_question': '新しい質問'}
L974 turns[0]["result"] is None and turns[0]["unavailable"] → (None is None and True)
L976 all(turn["result"] is None and turn["unverified"] for turn in turns) → True
L977 state["reader_question"] == "新しい質問" → '\u65b0\u3057...4\u8cea\u554f' == '\u65b0\u3057...4\u8cea\u554f'
L978 not state.get("reader_excerpt") and not state.get("reader_native") → (not None and not None)
L979 renders == [[None, None]] → [[None, None]] == [[None, None]]
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L909 urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            } → ('catalog' == 'catalog'
期待した例外 ValueError → 回答一時停止
L967 len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET" → (2 == 2 and 'POST' == 'POST'
L968 "reader_request" not in state → 'reader_request' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}, 'reader_turns': [{'question': ...'citations': [{'document': 'a', 'revision': 'r1'}]}}], 'reader_excerpt': '古い強調', 'reader_native': {'range': 'A1'}, ...}
L974 turns[0]["result"] is None and turns[0]["unavailable"] → (None is None and True)
L985 turns[1]["result"] == good and len(turns) == 2 → ({'answer': '正...sion': 'r1'}]} == {'answer': '正...sion': 'r1'}]}
L986 state["reader_question"] == "新しい質問" → '\u65b0\u3057...4\u8cea\u554f' == '\u65b0\u3057...4\u8cea\u554f'
L987 renders == [[None, good]] → [[None, {'ans...on': 'r1'}]}]] == [[None, {'ans...on': 'r1'}]}]]
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L909 urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            } → ('catalog' == 'catalog'
L967 len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET" → (2 == 2 and 'POST' == 'POST'
L968 "reader_request" not in state → 'reader_request' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}, 'reader_turns': [{'question': ...question': '新しい質問', 'scope': '合成', 'result': None, 'unavailable': True}], 'reader_question': '', 'reader_latest': True}
L974 turns[0]["result"] is None and turns[0]["unavailable"] → (None is None and True)
L981 len(turns) == 3 → 3 == 3
L982 all(turn["result"] is None for turn in turns) → True
L983 "reader_excerpt" not in state and "reader_native" not in state → ('reader_excerpt' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}, 'reader_turns': [{'question': ...question': '新しい質問', 'scope': '合成', 'result': None, 'unavailable': True}], 'reader_question': '', 'reader_latest': True} and 'reader_native' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}, 'reader_turns': [{'
L898 path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh → ('answers' == 'answers'
L905 fresh → True
L909 urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            } → ('catalog' == 'catalog'
L967 len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET" → (2 == 2 and 'POST' == 'POST'
L968 "reader_request" not in state → 'reader_request' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}}
L970 "reader_turns" not in state and "reader_question" not in state → ('reader_turns' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}} and 'reader_question' not in {'me': {'subject': 'reader', 'admin': False, 'auditor': False, 'catalog_paging': True}})
L971 not renders → not []
L1019 await recheck(None) == ([], []) → ([], []) == ([], [])
期待した例外 ValueError → 再認可できません
L1025 "[reader-no-silent-upgrade]" in Path("tests/e2e/flows/reader_panel.cjs").read_text() → '[reader-no-silent-upgrade]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L1034 flow.count(f"[{marker}]") == 1 → 1 == 1
L1034 flow.count(f"[{marker}]") == 1 → 1 == 1
L1034 flow.count(f"[{marker}]") == 1 → 1 == 1
L1034 flow.count(f"[{marker}]") == 1 → 1 == 1
L1034 flow.count(f"[{marker}]") == 1 → 1 == 1
L1035 Path("tests/e2e/portal.cjs").read_text().count('require("./flows/reader_reauth356.cjs")') == 1 → 1 == 1
L1036 "[reader-revoked-old-answer-hidden]" in Path("tests/e2e/flows/revocation145.cjs").read_text() → '[reader-revoked-old-answer-hidden]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...rts = {\n  revisionData,ungrounded,observeReader,approvePublication,requestReading,approveReading,revokeReading,\n};\n'
```
