# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '182e9b29cbd14fec82283439836af91f' in {'00d9f2a3b066433895d801b828eb555f', '182e9b29cbd14fec82283439836af91f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'e80aeb80b32440128c7be396b1befd59' not in {'00d9f2a3b066433895d801b828eb555f', '182e9b29cbd14fec82283439836af91f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '182e9b29cbd14fec82283439836af91f' not in {'00d9f2a3b066433895d801b828eb555f', '2b8088fdca2a42a5b0b234d2970e24f0'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'e80aeb80b32440128c7be396b1befd59' in {'00d9f2a3b066433895d801b828eb555f', '182e9b29cbd14fec82283439836af91f', '2b8088fdca2a42a5b0b234d2970e24f0', 'e80aeb80b32440128c7be396b1befd59'}
```
