# 分類値の別名・判定語・除外語を表示範囲内で使い、同名の別分類や権限に影響させない。

検査項目 `tests/test_governance.py::test_dictionary_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1258 set(suggestions("ｐｌａｎ", wiki.groups())) == {first["id"], other["id"]} → {'2cca850de67...44b6fe0b779b'} == {'2cca850de67...44b6fe0b779b'}
L1259 suggestions("中止 立案", wiki.groups()) == {} → {} == {}
L1262 suggestions("立案", wiki.groups()) == {first["id"]: "立案"} → {'2cca850de67...5decb7': '立案'} == {'2cca850de67...5decb7': '立案'}
L1263 suggestions("企画", wiki.groups()) == {first["id"]: "企画"} → {'2cca850de67...5decb7': '企画'} == {'2cca850de67...5decb7': '企画'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 辞書は分類値にだけ設定できます。
L1271 not suggestions("立案", wiki.groups()) → not {}
```
