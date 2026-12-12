# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '71255bd117fa4e0f892a7c173fc866de' in {'71255bd117fa4e0f892a7c173fc866de', 'e511d8fd818c4201af114d44a840adcf'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'c3ee638445b04ce9892ccf561225fece' not in {'71255bd117fa4e0f892a7c173fc866de', 'e511d8fd818c4201af114d44a840adcf'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '71255bd117fa4e0f892a7c173fc866de' not in {'c296aaafcb1e40719ff786bd7c9e943d', 'e511d8fd818c4201af114d44a840adcf'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'c3ee638445b04ce9892ccf561225fece' in {'71255bd117fa4e0f892a7c173fc866de', 'c296aaafcb1e40719ff786bd7c9e943d', 'c3ee638445b04ce9892ccf561225fece', 'e511d8fd818c4201af114d44a840adcf'}
```
