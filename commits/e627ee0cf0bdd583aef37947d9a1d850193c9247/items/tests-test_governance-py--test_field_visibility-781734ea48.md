# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '82ae903d37c84cb8b887f8eed211fb86' in {'82ae903d37c84cb8b887f8eed211fb86', '8840dc9c61b449bcbbf8945409e38fca'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ffa969f0326d41aea8b2afc8c592c189' not in {'82ae903d37c84cb8b887f8eed211fb86', '8840dc9c61b449bcbbf8945409e38fca'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '82ae903d37c84cb8b887f8eed211fb86' not in {'0e99e1e7f9ea4ab7ac9142001fa6ee74', '8840dc9c61b449bcbbf8945409e38fca'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ffa969f0326d41aea8b2afc8c592c189' in {'0e99e1e7f9ea4ab7ac9142001fa6ee74', '82ae903d37c84cb8b887f8eed211fb86', '8840dc9c61b449bcbbf8945409e38fca', 'ffa969f0326d41aea8b2afc8c592c189'}
```
