# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '73afa6a529874a7fb4172f95dab08d87' in {'73afa6a529874a7fb4172f95dab08d87', 'd9f9764ae44b43d2ab30e8c3ddfdaa44'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9c64f9dabd0f44bea75b1256dddb9bde' not in {'73afa6a529874a7fb4172f95dab08d87', 'd9f9764ae44b43d2ab30e8c3ddfdaa44'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '73afa6a529874a7fb4172f95dab08d87' not in {'d9f9764ae44b43d2ab30e8c3ddfdaa44', 'e3770c11cacb499f88f4d124280c1094'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9c64f9dabd0f44bea75b1256dddb9bde' in {'73afa6a529874a7fb4172f95dab08d87', '9c64f9dabd0f44bea75b1256dddb9bde', 'd9f9764ae44b43d2ab30e8c3ddfdaa44', 'e3770c11cacb499f88f4d124280c1094'}
```
