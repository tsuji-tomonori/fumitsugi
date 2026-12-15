# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c10b742fda6e4210b37d30f79cad7f76' in {'0529d10c2fc444ecbad572103feb2dab', 'c10b742fda6e4210b37d30f79cad7f76'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '318c8e0e4a464c218c3783f15cc24b28' not in {'0529d10c2fc444ecbad572103feb2dab', 'c10b742fda6e4210b37d30f79cad7f76'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c10b742fda6e4210b37d30f79cad7f76' not in {'0529d10c2fc444ecbad572103feb2dab', '0694b353c9d247cb9d3cf7cae11c2710'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '318c8e0e4a464c218c3783f15cc24b28' in {'0529d10c2fc444ecbad572103feb2dab', '0694b353c9d247cb9d3cf7cae11c2710', '318c8e0e4a464c218c3783f15cc24b28', 'c10b742fda6e4210b37d30f79cad7f76'}
```
