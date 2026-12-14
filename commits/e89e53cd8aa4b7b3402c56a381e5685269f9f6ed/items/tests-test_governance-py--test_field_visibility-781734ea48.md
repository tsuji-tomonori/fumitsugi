# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b6e699a5f4714e32acf9af6d30fc493f' in {'3792b9aa16734ed7a84eb2c10ba293ff', 'b6e699a5f4714e32acf9af6d30fc493f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '385e152f77424c38860bbbb79dc47d08' not in {'3792b9aa16734ed7a84eb2c10ba293ff', 'b6e699a5f4714e32acf9af6d30fc493f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b6e699a5f4714e32acf9af6d30fc493f' not in {'3792b9aa16734ed7a84eb2c10ba293ff', '82ed233327734a52a674ce6a7d15418b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '385e152f77424c38860bbbb79dc47d08' in {'3792b9aa16734ed7a84eb2c10ba293ff', '385e152f77424c38860bbbb79dc47d08', '82ed233327734a52a674ce6a7d15418b', 'b6e699a5f4714e32acf9af6d30fc493f'}
```
