# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '758dfc2517e24ebb8bb1fa2dc5d4cb8f' in {'758dfc2517e24ebb8bb1fa2dc5d4cb8f', 'b89026819a784006bc346a1d31ff3843'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'df5bd9948b254b2381c00c506d80aef1' not in {'758dfc2517e24ebb8bb1fa2dc5d4cb8f', 'b89026819a784006bc346a1d31ff3843'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '758dfc2517e24ebb8bb1fa2dc5d4cb8f' not in {'0d26a45bd2004ad889e283ca0311446d', 'b89026819a784006bc346a1d31ff3843'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'df5bd9948b254b2381c00c506d80aef1' in {'0d26a45bd2004ad889e283ca0311446d', '758dfc2517e24ebb8bb1fa2dc5d4cb8f', 'b89026819a784006bc346a1d31ff3843', 'df5bd9948b254b2381c00c506d80aef1'}
```
