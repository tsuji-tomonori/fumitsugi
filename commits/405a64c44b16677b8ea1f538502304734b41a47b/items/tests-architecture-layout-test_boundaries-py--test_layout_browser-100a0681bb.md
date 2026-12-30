# 実配布先と同じ階層で全画面の読込みを照合し、旧配置・不足・逆依存・循環・非公開名への越境を拒否する。

検査項目 `tests/architecture/layout/test_boundaries.py::test_layout_browser`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L199 {k: source.read_bytes() for k, source in files.items()} == distributed → {'actions/att...ams))\n', ...} == {'native_form...tus")\n', ...}
L200 mapping == {"/" + name: "./" + name for name in files if name != "app.py"} → {'/actions/at...sion.py', ...} == {'/actions/at...sion.py', ...}
L202 set(sources) <= distributed.keys() → {'actions/attachment_download.py', 'actions/markdown_import.py', 'actions/reader_ai.py', 'apis/session.py', 'app.py', 'components/approval_ui.py', ...} <= dict_keys(['native_formula.py', 'native_rule_ui.py', 'spreadsheet_functions.py', 'native_import_ui.py', 'spreadsheet_d...nts/office_view.py', 'components/office_controls.py', 'components/publication_review.py', 'components/office_mail.py'])
L203 {n.split("/")[0] for n in sources if "/" in n} == {
        "actions",
        "apis",
        "pages",
        "components",
        "routing",
        "runtime",
    } → {'actions', '...g', 'runtime'} == {'actions', '...g', 'runtime'}
L211 all(
        "/" in name or name in {"app.py", "editor.py", "rich_editor.py"} or name.startswith("native_")
        for name in sources
    ) → True
L215 "from apis.session import" in sources["app.py"] → 'from apis.session import' in '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n'
L230 stale != web["app.py"] → '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n' != '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", cr
期待した例外 ValueError → 旧配置 app.py reader
期待した例外 ValueError → 配布漏れ app.py pages.reader
L230 stale != web["app.py"] → '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n' != '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", cr
期待した例外 ValueError → 旧配置 app.py session
期待した例外 ValueError → 配布漏れ app.py apis.session
L230 stale != web["app.py"] → '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n' != '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", cr
期待した例外 ValueError → 旧配置 app.py navigation
期待した例外 ValueError → 配布漏れ app.py routing.navigation
L230 stale != web["app.py"] → '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n' != '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", cr
期待した例外 ValueError → 旧配置 app.py reader_state
期待した例外 ValueError → 配布漏れ app.py runtime.reader_state
L230 stale != web["app.py"] → '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n' != '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", cr
期待した例外 ValueError → 旧配置 app.py ui
期待した例外 ValueError → 配布漏れ rich_editor.py components.ui
L230 stale != web["app.py"] → '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom reader_...ndow.addEventListener("storage", create_proxy(session_changed))\nrender()\nasyncio.ensure_future(perform(start, ()))\n' != '"""ポータル画面。\n\n入出力：利用者の入力とAPI応答から文書・承認画面を描画する。\n副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。\n"""\n\nimport asyncio\n\nfrom actions...ndow.addEventListener("storage", cr
期待した例外 ValueError → 旧配置 app.py reader_ai
期待した例外 ValueError → 配布漏れ app.py actions.reader_ai
L241 list(violations(Path("packages") / file, code, set())) → ['packages/frontend/src/web_app/pages/view.py:1 → packages.database.src.store.transaction']
L241 list(violations(Path("packages") / file, code, set())) → ['packages/agent/src/search.py:1 → packages.database.src.store.transaction']
L241 list(violations(Path("packages") / file, code, set())) → ['packages/backend/src/core/rows.py:1 → packages.database.src.store._set']
L241 list(violations(Path("packages") / file, code, set())) → ['packages/backend/src/core/rows.py:1 → packages.database.src._driver']
L246 not any(analyze(graph, {"app"})) → not False
L248 ("pages.view", "app") in analyze(graph, {"app"})[1] → ('pages.view', 'app') in {('app', 'pages.view'), ('pages.view', 'app')}
```
