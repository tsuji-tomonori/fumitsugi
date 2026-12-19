# 分類値の別名・判定語・除外語を表示範囲内で使い、同名の別分類や権限に影響させない。

検査項目 `tests/test_governance.py::test_dictionary_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1184 set(suggestions("ｐｌａｎ", wiki.groups())) == {first["id"], other["id"]} → {'481b53af8a4...31d9c958b5a8'} == {'481b53af8a4...31d9c958b5a8'}
L1185 suggestions("中止 立案", wiki.groups()) == {} → {} == {}
L1188 suggestions("立案", wiki.groups()) == {first["id"]: "立案"} → {'84b79412a2a...58b5a8': '立案'} == {'84b79412a2a...58b5a8': '立案'}
L1189 suggestions("企画", wiki.groups()) == {first["id"]: "企画"} → {'84b79412a2a...58b5a8': '企画'} == {'84b79412a2a...58b5a8': '企画'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 辞書は分類値にだけ設定できます。
L1197 not suggestions("立案", wiki.groups()) → not {}
```
