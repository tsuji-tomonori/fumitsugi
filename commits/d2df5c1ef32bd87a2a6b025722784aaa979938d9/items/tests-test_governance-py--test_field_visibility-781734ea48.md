# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '86e9e308efef49fd80284338f4b5aaa8' in {'1eca446ddc21426bbfa3c46ea41feb47', '86e9e308efef49fd80284338f4b5aaa8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '7f67aa8d0b69419a8b9902f81ea20bac' not in {'1eca446ddc21426bbfa3c46ea41feb47', '86e9e308efef49fd80284338f4b5aaa8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '86e9e308efef49fd80284338f4b5aaa8' not in {'1eca446ddc21426bbfa3c46ea41feb47', '3e3d39b6ed4c48248d66b5dd35d43017'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '7f67aa8d0b69419a8b9902f81ea20bac' in {'1eca446ddc21426bbfa3c46ea41feb47', '3e3d39b6ed4c48248d66b5dd35d43017', '7f67aa8d0b69419a8b9902f81ea20bac', '86e9e308efef49fd80284338f4b5aaa8'}
```
