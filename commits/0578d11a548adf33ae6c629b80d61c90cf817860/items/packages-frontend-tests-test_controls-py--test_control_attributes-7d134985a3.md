# 閲覧・実行・危険な変更は名前と役割を失わず、許可された選択肢だけを本来のボタンとして描画する。

検査項目 `packages/frontend/tests/test_controls.py::test_control_attributes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('検索条件を解除',) == ('検索条件を解除',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('view' == 'view'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in []) == ('view' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('取り込んで編集',) == ('取り込んで編集',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('execute' == 'execute'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in ['primary']) == ('execute' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('取消を確定',) == ('取消を確定',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('danger' == 'danger'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in ['danger']) == ('danger' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('取り下げる',) == ('取り下げる',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('danger' == 'danger'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in ['danger']) == ('danger' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('掲載停止',) == ('掲載停止',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('danger' == 'danger'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in ['danger']) == ('danger' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('再公開',) == ('再公開',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('execute' == 'execute'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in []) == ('execute' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('変更を確定',) == ('変更を確定',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('danger' == 'danger'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in ['danger']) == ('danger' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('変更を確定',) == ('変更を確定',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('execute' == 'execute'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in []) == ('execute' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('履歴から削除',) == ('履歴から削除',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('danger' == 'danger'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in ['danger']) == ('danger' == 'danger'
L36 args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw → (('お気に入りに追加',) == ('お気に入りに追加',)
L37 attrs["data_intent"] == expected and attrs["id"] == "id" → ('execute' == 'execute'
L38 ("danger" in attrs["classes"].split()) == (expected == "danger") → ('danger' in []) == ('execute' == 'danger'
L43 results == ["添付"] and observed[-1][0] == () → (['添付'] == ['添付']
L44 [attrs["data_intent"] for _, attrs in observed] == ["view", "danger", "execute"] → ['view', 'danger', 'execute'] == ['view', 'danger', 'execute']
L45 observed[1][1]["disabled"] is True → True is True
L48 node.tag == node.type == "button" and node.dataset.intent == mode → ('button' == 'button'
L49 getattr(node, "className", "") == ("danger" if mode == "danger" else "") → '' == ''
L48 node.tag == node.type == "button" and node.dataset.intent == mode → ('button' == 'button'
L49 getattr(node, "className", "") == ("danger" if mode == "danger" else "") → 'danger' == 'danger'
期待した例外 ValueError → 操作名がありません。
期待した例外 ValueError → 操作が未登録です。new
期待した例外 ValueError → 操作の名前と目的が必要です。
期待した例外 ValueError → 動的な選択と除去だけが対象です。
```
