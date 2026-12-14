# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c0de726356d041e48e55175710db1c78' in {'044fb4bb350440d6b971c1ecbf278e51', 'c0de726356d041e48e55175710db1c78'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9d65264b6cfc421eb99a6820b59e4ac6' not in {'044fb4bb350440d6b971c1ecbf278e51', 'c0de726356d041e48e55175710db1c78'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c0de726356d041e48e55175710db1c78' not in {'044fb4bb350440d6b971c1ecbf278e51', '779a4dea45b84b67b1f91f88296821ee'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9d65264b6cfc421eb99a6820b59e4ac6' in {'044fb4bb350440d6b971c1ecbf278e51', '779a4dea45b84b67b1f91f88296821ee', '9d65264b6cfc421eb99a6820b59e4ac6', 'c0de726356d041e48e55175710db1c78'}
```
