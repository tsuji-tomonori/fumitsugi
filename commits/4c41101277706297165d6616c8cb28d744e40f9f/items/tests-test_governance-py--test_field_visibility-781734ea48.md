# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'af7e1ce60c08445dbad26df7965b32d7' in {'af7e1ce60c08445dbad26df7965b32d7', 'feaad70bcdd946379d6bae6618fdab98'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ec8688028e1746b79621745efd561977' not in {'af7e1ce60c08445dbad26df7965b32d7', 'feaad70bcdd946379d6bae6618fdab98'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'af7e1ce60c08445dbad26df7965b32d7' not in {'b5fa1162fe264f0d92084d0eee1d8ee5', 'feaad70bcdd946379d6bae6618fdab98'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ec8688028e1746b79621745efd561977' in {'af7e1ce60c08445dbad26df7965b32d7', 'b5fa1162fe264f0d92084d0eee1d8ee5', 'ec8688028e1746b79621745efd561977', 'feaad70bcdd946379d6bae6618fdab98'}
```
