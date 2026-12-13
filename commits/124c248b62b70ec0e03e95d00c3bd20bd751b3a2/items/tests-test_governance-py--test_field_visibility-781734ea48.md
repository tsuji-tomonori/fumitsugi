# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '02360e52572b416cbb61c40720025315' in {'02360e52572b416cbb61c40720025315', '88b7cd6988dd4bfa9cd09838201eb575'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'aa95825958bd49088cccfd0d8a4de75c' not in {'02360e52572b416cbb61c40720025315', '88b7cd6988dd4bfa9cd09838201eb575'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '02360e52572b416cbb61c40720025315' not in {'3417590265cd4aacae0f93764c4dfa3a', '88b7cd6988dd4bfa9cd09838201eb575'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'aa95825958bd49088cccfd0d8a4de75c' in {'02360e52572b416cbb61c40720025315', '3417590265cd4aacae0f93764c4dfa3a', '88b7cd6988dd4bfa9cd09838201eb575', 'aa95825958bd49088cccfd0d8a4de75c'}
```
