# 回答時だけ本文を必須とし、回答の文字数をAPI定義から取り出す。

検査項目 `tests/architecture/test_portal.py::test_inquiry_answer_uses_conditional_api_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L433 len(text_options) == 1 → 1 == 1
L434 entry["maximum"] == text_options[0]["maxLength"] → 200 == 200
L435 entry["required"] == ("answer" in schema["then"]["required"]) → True == ('answer' in ['answer'])
L436 entry["action"] == schema["if"]["properties"]["action"]["const"] == "回答" → '\u56de\u7b54' == '\u56de\u7b54'
L437 entry["default"] is None and schema["else"]["properties"]["answer"]["type"] == "null" → (None is None and 'null' == 'null'
L440 'field("reply-" + row["id"], "回答", count_characters=True)' in app → 'field("reply-" + row["id"], "回答", count_characters=True)' in '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n'
L441 'validate_inline="reply-" + row["id"] if action == "回答" else None' in app → 'validate_inline="reply-" + row["id"] if action == "回答" else None' in '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n'
```
