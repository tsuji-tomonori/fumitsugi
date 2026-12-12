# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6e2baa26bcf545cd9ff91f4b3d9d7e53' in {'5f4ea48371ba469f95c44e595a5e7c31', '6e2baa26bcf545cd9ff91f4b3d9d7e53'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '75466dfff4644dc283d51547f7e8de1f' not in {'5f4ea48371ba469f95c44e595a5e7c31', '6e2baa26bcf545cd9ff91f4b3d9d7e53'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6e2baa26bcf545cd9ff91f4b3d9d7e53' not in {'407d7ce019cf4906884970c45b9bb948', '5f4ea48371ba469f95c44e595a5e7c31'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '75466dfff4644dc283d51547f7e8de1f' in {'407d7ce019cf4906884970c45b9bb948', '5f4ea48371ba469f95c44e595a5e7c31', '6e2baa26bcf545cd9ff91f4b3d9d7e53', '75466dfff4644dc283d51547f7e8de1f'}
```
