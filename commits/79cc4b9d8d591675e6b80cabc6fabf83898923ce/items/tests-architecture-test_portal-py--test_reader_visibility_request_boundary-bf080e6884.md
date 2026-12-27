# タブを非表示にして消去した会話は遅れて届いた回答で復活せず、表示に戻ると操作終了後に再確認する。

検査項目 `tests/architecture/test_portal.py::test_reader_visibility_request_boundary`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L588 (path, method, data) == ("answers", "POST", {"query": "期限"}) → ('answers', '...query': '期限'}) == ('answers', '...query': '期限'})
L630 state.get("reader_request") is not None → <object object at 0x7f790051bee0> is not None
L604 result is response → {'answer': '合成回答', 'citations': [{'document': 'restricted', 'revision': 'old'}]} is {'answer': '合成回答', 'citations': [{'document': 'restricted', 'revision': 'old'}]}
L641 "reader_request" not in state → 'reader_request' not in {'reader_question': '', 'reader_scope': 'all', 'busy': True, 'url': 'here', ...}
L643 state["reader_turns"][0]["result"] is response → {'answer': '合成回答', 'citations': [{'document': 'restricted', 'revision': 'old'}]} is {'answer': '合成回答', 'citations': [{'document': 'restricted', 'revision': 'old'}]}
L644 state["reader_question"] == "" → '' == ''
L645 messages[-1] == ("", {}) → ('', {}) == ('', {})
L646 positions == ["rev"] → ['rev'] == ['rev']
L588 (path, method, data) == ("answers", "POST", {"query": "期限"}) → ('answers', '...query': '期限'}) == ('answers', '...query': '期限'})
L630 state.get("reader_request") is not None → <object object at 0x7f790051ba10> is not None
L638 state["refresh_results"] == "here" and not current → ('here' == 'here'
L641 "reader_request" not in state → 'reader_request' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'}
L648 not positions → not []
L649 "reader_turns" not in state and "reader_question" not in state → ('reader_turns' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'} and 'reader_question' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'})
L650 messages == [("回答を待っています…", {})] → [('回答を待っています…', {})] == [('回答を待っています…', {})]
L598 not state["busy"] → not False
L653 current == ["here"] and "refresh_results" not in state → (['here'] == ['here']
L588 (path, method, data) == ("answers", "POST", {"query": "期限"}) → ('answers', '...query': '期限'}) == ('answers', '...query': '期限'})
L630 state.get("reader_request") is not None → <object object at 0x7f790051afe0> is not None
L638 state["refresh_results"] == "here" and not current → ('here' == 'here'
L641 "reader_request" not in state → 'reader_request' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'}
L648 not positions → not []
L649 "reader_turns" not in state and "reader_question" not in state → ('reader_turns' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'} and 'reader_question' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'})
L650 messages == [("回答を待っています…", {})] → [('回答を待っています…', {})] == [('回答を待っています…', {})]
L598 not state["busy"] → not False
L653 current == ["here"] and "refresh_results" not in state → (['here'] == ['here']
L588 (path, method, data) == ("answers", "POST", {"query": "期限"}) → ('answers', '...query': '期限'}) == ('answers', '...query': '期限'})
L630 state.get("reader_request") is not None → <object object at 0x7f7900518120> is not None
L638 state["refresh_results"] == "here" and not current → ('here' == 'here'
L641 "reader_request" not in state → 'reader_request' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'}
L648 not positions → not []
L649 "reader_turns" not in state and "reader_question" not in state → ('reader_turns' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'} and 'reader_question' not in {'reader_scope': 'all', 'busy': True, 'url': 'here', 'refresh_results': 'here'})
L650 messages == [("回答を待っています…", {})] → [('回答を待っています…', {})] == [('回答を待っています…', {})]
L598 not state["busy"] → not False
L653 current == ["here"] and "refresh_results" not in state → (['here'] == ['here']
L663 state["refresh_results"] == "here" and not calls → ('here' == 'here'
L665 "refresh_results" not in state and not calls → ('refresh_results' not in {'busy': False, 'url': 'other'} and not [])
L669 not finish_reader_request(state, first) → not False
L670 state["reader_request"] is second → <object object at 0x7f790051b140> is <object object at 0x7f790051b140>
L671 finish_reader_request(state, second) → True
L672 not finish_reader_request(state, second) → not False
L673 "reader_request" not in state → 'reader_request' not in {'busy': False, 'url': 'other'}
L686 not pending.done() and state["refresh_results"] == "here" and not calls → (not False and 'here' == 'here'
L700 not calls and state.get("refresh_results") == expected → (not [] and 'here' == 'here'
L701 state["reader_question"] == "入力を保持" → '\u5165\u529b...2\u4fdd\u6301' == '\u5165\u529b...2\u4fdd\u6301'
L706 state["refresh_results"] == "other" and not calls → ('other' == 'other'
L709 calls == ["other"] and "refresh_results" not in state → (['other'] == ['other']
L686 not pending.done() and state["refresh_results"] == "here" and not calls → (not False and 'here' == 'here'
L700 not calls and state.get("refresh_results") == expected → (not [] and 'other' == 'other'
L701 state["reader_question"] == "入力を保持" → '\u5165\u529b...2\u4fdd\u6301' == '\u5165\u529b...2\u4fdd\u6301'
L706 state["refresh_results"] == "other" and not calls → ('other' == 'other'
L709 calls == ["other"] and "refresh_results" not in state → (['other'] == ['other']
L686 not pending.done() and state["refresh_results"] == "here" and not calls → (not False and 'here' == 'here'
L700 not calls and state.get("refresh_results") == expected → (not [] and None == None)
L701 state["reader_question"] == "入力を保持" → '\u5165\u529b...2\u4fdd\u6301' == '\u5165\u529b...2\u4fdd\u6301'
L706 state["refresh_results"] == "other" and not calls → ('other' == 'other'
L709 calls == ["other"] and "refresh_results" not in state → (['other'] == ['other']
L686 not pending.done() and state["refresh_results"] == "here" and not calls → (not False and 'here' == 'here'
L700 not calls and state.get("refresh_results") == expected → (not [] and None == None)
L701 state["reader_question"] == "入力を保持" → '\u5165\u529b...2\u4fdd\u6301' == '\u5165\u529b...2\u4fdd\u6301'
L706 state["refresh_results"] == "other" and not calls → ('other' == 'other'
L709 calls == ["other"] and "refresh_results" not in state → (['other'] == ['other']
L719 flow.count(f"[{marker}]") == 1 → 1 == 1
L719 flow.count(f"[{marker}]") == 1 → 1 == 1
L719 flow.count(f"[{marker}]") == 1 → 1 == 1
L720 "await readerVisibilityFlow(browser)" in flow → 'await readerVisibilityFlow(browser)' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L722 "refresh_visible_results(" in app_source and "clear_reader_chat(state)" in app_source → ('refresh_visible_results(' in '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom dashboa...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n' and 'clear_reader_chat(state)' in '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport
```
