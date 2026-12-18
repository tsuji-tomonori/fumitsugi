# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7e7a7e200d4448388f851f9e2501ce7c' in {'5f287fd4cac442c0b951ac5e75688194', '7e7a7e200d4448388f851f9e2501ce7c'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '5e1173a012374fbf8623b40bf838384d' not in {'5f287fd4cac442c0b951ac5e75688194', '7e7a7e200d4448388f851f9e2501ce7c'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7e7a7e200d4448388f851f9e2501ce7c' not in {'5f287fd4cac442c0b951ac5e75688194', 'bace2a924790492d8d7c897588d1ddf4'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '5e1173a012374fbf8623b40bf838384d' in {'5e1173a012374fbf8623b40bf838384d', '5f287fd4cac442c0b951ac5e75688194', '7e7a7e200d4448388f851f9e2501ce7c', 'bace2a924790492d8d7c897588d1ddf4'}
```
