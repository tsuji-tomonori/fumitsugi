# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '155a1f0ad0494caaa9373ddb3ef5868d' in {'155a1f0ad0494caaa9373ddb3ef5868d', 'b546ca65d26c445dbe8520df92359b30'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '49f59fe8f59d48e8b47f312f134b8029' not in {'155a1f0ad0494caaa9373ddb3ef5868d', 'b546ca65d26c445dbe8520df92359b30'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '155a1f0ad0494caaa9373ddb3ef5868d' not in {'274e2724c8c54887968fb318d2e0ef03', 'b546ca65d26c445dbe8520df92359b30'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '49f59fe8f59d48e8b47f312f134b8029' in {'155a1f0ad0494caaa9373ddb3ef5868d', '274e2724c8c54887968fb318d2e0ef03', '49f59fe8f59d48e8b47f312f134b8029', 'b546ca65d26c445dbe8520df92359b30'}
```
