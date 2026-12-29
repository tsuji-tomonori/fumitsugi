# 通知画面を開くと未読と要対応が別に見え、取得できない場合は件数を出さず再試行できる。

検査項目 `tests/architecture/test_portal.py::test_notice_feed_is_visible_on_entry`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2102 'next_page["feed"] = await request("messages")' in source → 'next_page["feed"] = await request("messages")' in 'import asyncio\nimport re\nfrom urllib.parse import urlencode\n\nfrom apis.session import ResourceUnavailable, Servic...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L2103 'next_page["feed_load_failed"] = True' in source → 'next_page["feed_load_failed"] = True' in 'import asyncio\nimport re\nfrom urllib.parse import urlencode\n\nfrom apis.session import ResourceUnavailable, Servic...\'number\']}版 · §{hit[\'section\']} {hit[\'heading\']}", classes="muted")\n        t.p(hit["text"], classes="quote")\n'
L2105 'id="notice-count", role="status"' in page → 'id="notice-count", role="status"' in '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n'
L2106 'feed=await request("messages"), feed_load_failed=False' in page → 'feed=await request("messages"), feed_load_failed=False' in '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n'
L2108 script.count("[notice-unavailable-count]") == 1 → 1 == 1
L2109 script.count("[notice-count-status]") == 1 → 1 == 1
```
