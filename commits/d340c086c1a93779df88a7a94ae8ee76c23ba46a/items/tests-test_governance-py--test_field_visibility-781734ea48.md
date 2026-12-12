# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '128c4f53d5e243bfaf22885f44fa9241' in {'128c4f53d5e243bfaf22885f44fa9241', '81e81998ac844c35a9b22aebc7849f6c'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f1a6c07502bb4c6b9bc3957956c4051b' not in {'128c4f53d5e243bfaf22885f44fa9241', '81e81998ac844c35a9b22aebc7849f6c'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '128c4f53d5e243bfaf22885f44fa9241' not in {'81e81998ac844c35a9b22aebc7849f6c', '8b12024df3df4a7bb0ba091cc835356d'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f1a6c07502bb4c6b9bc3957956c4051b' in {'128c4f53d5e243bfaf22885f44fa9241', '81e81998ac844c35a9b22aebc7849f6c', '8b12024df3df4a7bb0ba091cc835356d', 'f1a6c07502bb4c6b9bc3957956c4051b'}
```
