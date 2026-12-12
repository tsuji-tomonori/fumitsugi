# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '868bc142360f449a90eea090772b0aa9' in {'1c7614ca98f240dfbbaf06b83f054da8', '868bc142360f449a90eea090772b0aa9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '44c723e1f25848f1bf4479350cc3a6e3' not in {'1c7614ca98f240dfbbaf06b83f054da8', '868bc142360f449a90eea090772b0aa9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '868bc142360f449a90eea090772b0aa9' not in {'1c7614ca98f240dfbbaf06b83f054da8', 'b7d95fa9da9048738791ee995c3b245e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '44c723e1f25848f1bf4479350cc3a6e3' in {'1c7614ca98f240dfbbaf06b83f054da8', '44c723e1f25848f1bf4479350cc3a6e3', '868bc142360f449a90eea090772b0aa9', 'b7d95fa9da9048738791ee995c3b245e'}
```
