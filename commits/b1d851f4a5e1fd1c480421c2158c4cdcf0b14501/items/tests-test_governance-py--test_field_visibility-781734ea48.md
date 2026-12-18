# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6a5ee6aeaa06408eba37513e48c55239' in {'6a5ee6aeaa06408eba37513e48c55239', 'a19aa060e48e4ae1a0760c8edb684864'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'cdf3a2769f4b460b9cc01405b61541ac' not in {'6a5ee6aeaa06408eba37513e48c55239', 'a19aa060e48e4ae1a0760c8edb684864'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6a5ee6aeaa06408eba37513e48c55239' not in {'2f443c4204d1404787a3abc701566698', 'a19aa060e48e4ae1a0760c8edb684864'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'cdf3a2769f4b460b9cc01405b61541ac' in {'2f443c4204d1404787a3abc701566698', '6a5ee6aeaa06408eba37513e48c55239', 'a19aa060e48e4ae1a0760c8edb684864', 'cdf3a2769f4b460b9cc01405b61541ac'}
```
