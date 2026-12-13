# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '1dc433d4bd594a03978fb85627eb6529' in {'02b1374731964feabf350cc2cce250cb', '1dc433d4bd594a03978fb85627eb6529'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '5526bc77340e4af7967d6daa7ca82dbe' not in {'02b1374731964feabf350cc2cce250cb', '1dc433d4bd594a03978fb85627eb6529'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '1dc433d4bd594a03978fb85627eb6529' not in {'02b1374731964feabf350cc2cce250cb', '44153cde2eb44c3aa813f15a5b70dc37'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '5526bc77340e4af7967d6daa7ca82dbe' in {'02b1374731964feabf350cc2cce250cb', '1dc433d4bd594a03978fb85627eb6529', '44153cde2eb44c3aa813f15a5b70dc37', '5526bc77340e4af7967d6daa7ca82dbe'}
```
