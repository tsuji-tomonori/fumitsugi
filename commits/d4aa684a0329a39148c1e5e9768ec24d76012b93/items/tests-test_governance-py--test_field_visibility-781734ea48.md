# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'a75f3275e8a24db6a77664c6fdc4d996' in {'a75f3275e8a24db6a77664c6fdc4d996', 'e51f1a3c548f4abc90836fc2acba2897'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'cd7895936f9345328fc6524212be8818' not in {'a75f3275e8a24db6a77664c6fdc4d996', 'e51f1a3c548f4abc90836fc2acba2897'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'a75f3275e8a24db6a77664c6fdc4d996' not in {'a8317296a8d14936b5842b76732d0bd0', 'e51f1a3c548f4abc90836fc2acba2897'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'cd7895936f9345328fc6524212be8818' in {'a75f3275e8a24db6a77664c6fdc4d996', 'a8317296a8d14936b5842b76732d0bd0', 'cd7895936f9345328fc6524212be8818', 'e51f1a3c548f4abc90836fc2acba2897'}
```
