# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e1c60cf564824660b31485195fd1a32b' in {'c830cdaeed994f808d4d70599667187d', 'e1c60cf564824660b31485195fd1a32b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ebb4ff0719104021a83f8233704c2ef1' not in {'c830cdaeed994f808d4d70599667187d', 'e1c60cf564824660b31485195fd1a32b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e1c60cf564824660b31485195fd1a32b' not in {'c4b362f7005d41f6ad9c6c4dfa405bf1', 'c830cdaeed994f808d4d70599667187d'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ebb4ff0719104021a83f8233704c2ef1' in {'c4b362f7005d41f6ad9c6c4dfa405bf1', 'c830cdaeed994f808d4d70599667187d', 'e1c60cf564824660b31485195fd1a32b', 'ebb4ff0719104021a83f8233704c2ef1'}
```
