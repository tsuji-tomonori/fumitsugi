# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '21b16d2e20e84063a0168775c7ae17d7' in {'21b16d2e20e84063a0168775c7ae17d7', 'f32e271abf9a4ba4901610d17f457487'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b4c0c1fc075645a7b7b9211d53fdce0e' not in {'21b16d2e20e84063a0168775c7ae17d7', 'f32e271abf9a4ba4901610d17f457487'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '21b16d2e20e84063a0168775c7ae17d7' not in {'7019b43ad951489ba2a0dc45b818498b', 'f32e271abf9a4ba4901610d17f457487'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b4c0c1fc075645a7b7b9211d53fdce0e' in {'21b16d2e20e84063a0168775c7ae17d7', '7019b43ad951489ba2a0dc45b818498b', 'b4c0c1fc075645a7b7b9211d53fdce0e', 'f32e271abf9a4ba4901610d17f457487'}
```
