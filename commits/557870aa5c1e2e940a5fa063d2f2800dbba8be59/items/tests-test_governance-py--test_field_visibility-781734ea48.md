# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e33c00a54282411f98938a805807224d' in {'0b5597ff8ac74fbd8c4901bcab01a218', 'e33c00a54282411f98938a805807224d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c08aecce8c3b4cac8ceae32202ee67d0' not in {'0b5597ff8ac74fbd8c4901bcab01a218', 'e33c00a54282411f98938a805807224d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e33c00a54282411f98938a805807224d' not in {'0b5597ff8ac74fbd8c4901bcab01a218', 'a89b3e84a5ba4d948a383225105874a1'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c08aecce8c3b4cac8ceae32202ee67d0' in {'0b5597ff8ac74fbd8c4901bcab01a218', 'a89b3e84a5ba4d948a383225105874a1', 'c08aecce8c3b4cac8ceae32202ee67d0', 'e33c00a54282411f98938a805807224d'}
```
