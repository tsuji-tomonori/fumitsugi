# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '729757d8bbc94111a0604d8e85c9657c' in {'729757d8bbc94111a0604d8e85c9657c', '7ea79df6614f42a388dcf21b4c4f407b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '39085b9aa3b7468a97b478fdd85a356d' not in {'729757d8bbc94111a0604d8e85c9657c', '7ea79df6614f42a388dcf21b4c4f407b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '729757d8bbc94111a0604d8e85c9657c' not in {'0675d22d29834454ba64b440c48b7375', '7ea79df6614f42a388dcf21b4c4f407b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '39085b9aa3b7468a97b478fdd85a356d' in {'0675d22d29834454ba64b440c48b7375', '39085b9aa3b7468a97b478fdd85a356d', '729757d8bbc94111a0604d8e85c9657c', '7ea79df6614f42a388dcf21b4c4f407b'}
```
