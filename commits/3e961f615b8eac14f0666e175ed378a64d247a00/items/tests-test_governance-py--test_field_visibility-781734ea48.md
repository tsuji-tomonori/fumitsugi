# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c06ea0b98a514aba851973a0de179a53' in {'750aeb04c9fa4f2888f7859ab8cd3c44', 'c06ea0b98a514aba851973a0de179a53'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '13eb60382fbc49f390474f762188232a' not in {'750aeb04c9fa4f2888f7859ab8cd3c44', 'c06ea0b98a514aba851973a0de179a53'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c06ea0b98a514aba851973a0de179a53' not in {'750aeb04c9fa4f2888f7859ab8cd3c44', '8e855a86e4344cc380abb9860450c38e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '13eb60382fbc49f390474f762188232a' in {'13eb60382fbc49f390474f762188232a', '750aeb04c9fa4f2888f7859ab8cd3c44', '8e855a86e4344cc380abb9860450c38e', 'c06ea0b98a514aba851973a0de179a53'}
```
