# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'eb1ab5a257894c0482110b1c36c13e33' in {'c62e603f3bce43c68de8052312115433', 'eb1ab5a257894c0482110b1c36c13e33'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '0f1910d2da8d4ee087c869d917c2b6ce' not in {'c62e603f3bce43c68de8052312115433', 'eb1ab5a257894c0482110b1c36c13e33'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'eb1ab5a257894c0482110b1c36c13e33' not in {'c62e603f3bce43c68de8052312115433', 'cd8e0949f65d408b95ee2ebf72f7fad1'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '0f1910d2da8d4ee087c869d917c2b6ce' in {'0f1910d2da8d4ee087c869d917c2b6ce', 'c62e603f3bce43c68de8052312115433', 'cd8e0949f65d408b95ee2ebf72f7fad1', 'eb1ab5a257894c0482110b1c36c13e33'}
```
