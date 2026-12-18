# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '7f2e3654bea542029950f10cf2bc85b1' in {'7f2e3654bea542029950f10cf2bc85b1', 'ff3987d733604d859750c74fe00c14f6'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f01d998be49443f39f7203bd627fc529' not in {'7f2e3654bea542029950f10cf2bc85b1', 'ff3987d733604d859750c74fe00c14f6'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '7f2e3654bea542029950f10cf2bc85b1' not in {'11847d52914746dcacbf5a204d01089c', 'ff3987d733604d859750c74fe00c14f6'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f01d998be49443f39f7203bd627fc529' in {'11847d52914746dcacbf5a204d01089c', '7f2e3654bea542029950f10cf2bc85b1', 'f01d998be49443f39f7203bd627fc529', 'ff3987d733604d859750c74fe00c14f6'}
```
