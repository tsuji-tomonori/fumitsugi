# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'bf89eabe2e7e447494329fb6f4704ec0' in {'762340131b9044a4b79c1f9460eecf0d', 'bf89eabe2e7e447494329fb6f4704ec0'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '13204928cecb4ca5949c84bc66484f5d' not in {'762340131b9044a4b79c1f9460eecf0d', 'bf89eabe2e7e447494329fb6f4704ec0'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'bf89eabe2e7e447494329fb6f4704ec0' not in {'762340131b9044a4b79c1f9460eecf0d', '950103e0545d4091bc176f598fc4c9fc'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '13204928cecb4ca5949c84bc66484f5d' in {'13204928cecb4ca5949c84bc66484f5d', '762340131b9044a4b79c1f9460eecf0d', '950103e0545d4091bc176f598fc4c9fc', 'bf89eabe2e7e447494329fb6f4704ec0'}
```
