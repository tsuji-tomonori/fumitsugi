# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'a2ec966fa1ea4643bb3650ece9787edd' in {'a2ec966fa1ea4643bb3650ece9787edd', 'ba7fa349f3c9415fac48d9997e8580f0'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '250580ba87bf4eaa9e777f7a7d47d38e' not in {'a2ec966fa1ea4643bb3650ece9787edd', 'ba7fa349f3c9415fac48d9997e8580f0'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'a2ec966fa1ea4643bb3650ece9787edd' not in {'ba7fa349f3c9415fac48d9997e8580f0', 'f3986a5f64494ecea9bb2c78bf281154'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '250580ba87bf4eaa9e777f7a7d47d38e' in {'250580ba87bf4eaa9e777f7a7d47d38e', 'a2ec966fa1ea4643bb3650ece9787edd', 'ba7fa349f3c9415fac48d9997e8580f0', 'f3986a5f64494ecea9bb2c78bf281154'}
```
