# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '43dcf86737814ab9bfd82c89113e24dd' in {'43dcf86737814ab9bfd82c89113e24dd', 'e72e84dcedb24d819b039f8d691a92e9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a3ecf3d3dbac493f8fd79c9560929449' not in {'43dcf86737814ab9bfd82c89113e24dd', 'e72e84dcedb24d819b039f8d691a92e9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '43dcf86737814ab9bfd82c89113e24dd' not in {'b00f8d775a5a47dc8a1f94bb40c4b237', 'e72e84dcedb24d819b039f8d691a92e9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a3ecf3d3dbac493f8fd79c9560929449' in {'43dcf86737814ab9bfd82c89113e24dd', 'a3ecf3d3dbac493f8fd79c9560929449', 'b00f8d775a5a47dc8a1f94bb40c4b237', 'e72e84dcedb24d819b039f8d691a92e9'}
```
