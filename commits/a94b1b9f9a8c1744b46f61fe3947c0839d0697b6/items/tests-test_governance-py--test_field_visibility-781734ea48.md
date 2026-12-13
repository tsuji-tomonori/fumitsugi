# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'eda97ed394754709b0d1760c15bc35e9' in {'4a49b5f6ac004902bf043e3a30571e59', 'eda97ed394754709b0d1760c15bc35e9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '00c9d346d6724e0da6a7ddedae1cbebc' not in {'4a49b5f6ac004902bf043e3a30571e59', 'eda97ed394754709b0d1760c15bc35e9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'eda97ed394754709b0d1760c15bc35e9' not in {'4a49b5f6ac004902bf043e3a30571e59', 'ccbd97628c4a4b53b2fcf912533f53cc'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '00c9d346d6724e0da6a7ddedae1cbebc' in {'00c9d346d6724e0da6a7ddedae1cbebc', '4a49b5f6ac004902bf043e3a30571e59', 'ccbd97628c4a4b53b2fcf912533f53cc', 'eda97ed394754709b0d1760c15bc35e9'}
```
