# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'bf9834f27abf4043917929ddb5c5c4b2' in {'31e1dee71c9a4453bf05bf67382aa937', 'bf9834f27abf4043917929ddb5c5c4b2'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '55de40684dfa4ce981a7029fb5827cdf' not in {'31e1dee71c9a4453bf05bf67382aa937', 'bf9834f27abf4043917929ddb5c5c4b2'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'bf9834f27abf4043917929ddb5c5c4b2' not in {'31e1dee71c9a4453bf05bf67382aa937', 'f385cb27abbd4e7fbe36525840982b30'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '55de40684dfa4ce981a7029fb5827cdf' in {'31e1dee71c9a4453bf05bf67382aa937', '55de40684dfa4ce981a7029fb5827cdf', 'bf9834f27abf4043917929ddb5c5c4b2', 'f385cb27abbd4e7fbe36525840982b30'}
```
