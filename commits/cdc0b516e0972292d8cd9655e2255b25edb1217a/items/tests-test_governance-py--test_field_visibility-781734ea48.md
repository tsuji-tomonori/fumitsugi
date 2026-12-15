# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '184ab5a7eff04db1803803c7685386ee' in {'184ab5a7eff04db1803803c7685386ee', 'b9ac00f5577443fbb6d55c0c78f8014a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '924bdf193a08491d982be0b43c08a842' not in {'184ab5a7eff04db1803803c7685386ee', 'b9ac00f5577443fbb6d55c0c78f8014a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '184ab5a7eff04db1803803c7685386ee' not in {'b9ac00f5577443fbb6d55c0c78f8014a', 'd3c0884c163c47e6b5eee9aa4133c211'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '924bdf193a08491d982be0b43c08a842' in {'184ab5a7eff04db1803803c7685386ee', '924bdf193a08491d982be0b43c08a842', 'b9ac00f5577443fbb6d55c0c78f8014a', 'd3c0884c163c47e6b5eee9aa4133c211'}
```
