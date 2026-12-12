# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f9cc0ddea874436ebb4818c59cacb337' in {'79f63a54f57649d58f85e1e31dbf46ca', 'f9cc0ddea874436ebb4818c59cacb337'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '89278c6fe75a45ecba379a1a84766120' not in {'79f63a54f57649d58f85e1e31dbf46ca', 'f9cc0ddea874436ebb4818c59cacb337'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f9cc0ddea874436ebb4818c59cacb337' not in {'279a85e0f92f407aa05a91bc09580da3', '79f63a54f57649d58f85e1e31dbf46ca'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '89278c6fe75a45ecba379a1a84766120' in {'279a85e0f92f407aa05a91bc09580da3', '79f63a54f57649d58f85e1e31dbf46ca', '89278c6fe75a45ecba379a1a84766120', 'f9cc0ddea874436ebb4818c59cacb337'}
```
