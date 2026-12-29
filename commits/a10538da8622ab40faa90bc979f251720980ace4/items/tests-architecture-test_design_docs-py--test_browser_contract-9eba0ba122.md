# 合成画面とSQLの対応では未登録の更新先、認可の欠落と主要な成功通信の欠測を拒否する。

検査項目 `tests/architecture/test_design_docs.py::test_browser_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L319 sql_kind("UPDATE entries SET payload=? WHERE kind=?", ("body", "doc")) == "UPDATE doc" → 'UPDATE doc' == 'UPDATE doc'
期待した例外 ValueError → 未登録または曖昧なSQL操作です。
期待した例外 ValueError → 未登録または曖昧なSQL操作です。
L330 len(rows) == sum(len(item) for item in spec["paths"].values()) → 58 == 58
期待した例外 ValueError → 主要操作の実通信が不足しています。('POST', '/api/documents/{key}/revisions')
期待した例外 ValueError → 主要操作の実通信が不足しています。('POST', '/api/documents/{key}/revisions')
期待した例外 ValueError → 認可が未登録です。
L356 checked_actions(observed, checks) == ACTIONS → {'create': Co...ounter(), ...} == {'create': Co...ounter(), ...}
L358 "|編集・承認|workspace|bool(projects or work)|" in source → '|編集・承認|workspace|bool(projects or work)|' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L359 "|personal_request|'PUT'|" in source → "|personal_request|'PUT'|" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L360 "|fresh|'GET'|" in source → "|fresh|'GET'|" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L361 "|personal_finished|更新|'personal'|" in source → "|personal_finished|更新|'personal'|" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L362 "|keep_personal|更新|'personal'|" in source → "|keep_personal|更新|'personal'|" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L363 "|button|'下書きを保存'|arguments=keep_personal|" in source → "|button|'下書きを保存'|arguments=keep_personal|" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L364 "|button|'執筆を始める'|arguments=create_doc" in source → "|button|'執筆を始める'|arguments=create_doc" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
期待した例外 ValueError → 画面操作の通信が不一致です。submit
期待した例外 ValueError → 画面読込の更新先が不一致です。open
期待した例外 ValueError → 画面読込の更新先が不一致です。create
期待した例外 ValueError → 画面操作の通信が不一致です。open
期待した例外 ValueError → 画面操作の通信が不一致です。preview
期待した例外 ValueError → 画面操作の更新先が不一致です。draft
期待した例外 ValueError → 画面操作が別画面に付け替えられています。
期待した例外 ValueError → 画面操作の検査が欠落または重複しています。
期待した例外 ValueError → 画面操作の保存先検査が不正です。
期待した例外 ValueError → 画面操作の保存先検査が不正です。
```
