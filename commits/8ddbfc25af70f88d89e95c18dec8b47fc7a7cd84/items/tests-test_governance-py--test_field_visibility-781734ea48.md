# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3f1dae91821648a6a00f334bcb894f7c' in {'3f1dae91821648a6a00f334bcb894f7c', 'afece092269c4945bfd267b3f871f6fb'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '6db14008b3aa4df2b04b023d575ae5a8' not in {'3f1dae91821648a6a00f334bcb894f7c', 'afece092269c4945bfd267b3f871f6fb'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3f1dae91821648a6a00f334bcb894f7c' not in {'0543923d433c4933821992dc09eeee5b', 'afece092269c4945bfd267b3f871f6fb'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '6db14008b3aa4df2b04b023d575ae5a8' in {'0543923d433c4933821992dc09eeee5b', '3f1dae91821648a6a00f334bcb894f7c', '6db14008b3aa4df2b04b023d575ae5a8', 'afece092269c4945bfd267b3f871f6fb'}
```
