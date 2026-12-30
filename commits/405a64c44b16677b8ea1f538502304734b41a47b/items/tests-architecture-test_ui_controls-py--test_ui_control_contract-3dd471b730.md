# 開発者は目的・名前のないボタン、危険操作の誤分類と、編集専用の例外を汎用画面に追加する変更を検出できる。

検査項目 `tests/architecture/test_ui_controls.py::test_ui_control_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L15 set(names) == {name for _, _, _, name in sites if name not in {*ui.OPERATIONS, "DOM", "link"}} → {'apply', 'ap...ownload', ...} == {'apply', 'ap...ownload', ...}
L16 {path for path in inventory["editors"]} == {
        p
        for p, tree in trees.items()
        if p != ui.FACTORY
        and any(
            isinstance(node, ast.Call)
            and ast.unparse(node.func) in ("t.button", "document.createElement")
            and (ast.unparse(node.func) == "t.button" or ast.unparse(node.args[0]) == "'button'")
            for node in ast.walk(tree)
        )
    } → {'native_char...t_ui.py', ...} == {'native_char...t_ui.py', ...}
L27 sum(inventory["editors"].values()) == 105 → 105 == 105
L28 {name for _, _, intent, name in sites if intent == "danger"} == {
        "revoke",
        "withdraw_access",
        "withdraw_submission",
        "remove_button",
        "DOM",
    } → {'DOM', 'remo...w_submission'} == {'DOM', 'remo...w_submission'}
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:2
期待した例外 ValueError → 汎用ボタンの直接生成です。a.py:1
期待した例外 ValueError → 動的な操作の目的が未登録です。
期待した例外 ValueError → 操作の処理が未登録です。
期待した例外 ValueError → 操作名が空です。
期待した例外 ValueError → 操作名が空です。
期待した例外 ValueError → 操作名が空です。
期待した例外 ValueError → 共通部品の役割や操作目的を上書きしています。
期待した例外 ValueError → 未登録の操作です。unknown
期待した例外 ValueError → 危険操作の意図と表示が一致しません。
期待した例外 ValueError → 危険操作の意図と表示が一致しません。
期待した例外 ValueError → 危険操作の意図と表示が一致しません。
期待した例外 ValueError → 未使用の操作があります。['ask', 'audit_download', 'audit_search', 'authenticate', 'contact_operations', 'example_question', 'filter_documents', 'open_messages', 'preview_message', 'publish_message', 'read_notice'
期待した例外 ValueError → 編集とグリッドに固有の操作の範囲が異なります。
期待した例外 ValueError → 操作区分の不足または重複です。
期待した例外 ValueError → 危険操作の区分が不正です。
期待した例外 ValueError → 操作区分の不足または重複です。
L71 names["shelf_change"] == "conditional" and names["show_archived_version"] == "view" → ('conditional' == 'conditional'
```
