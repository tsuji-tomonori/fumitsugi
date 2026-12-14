# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '80f683e91ef84d4a85b434adedd97ab3' in {'020b9be64857454d8200db32e8da17b9', '80f683e91ef84d4a85b434adedd97ab3'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a8fc46d86cef4317b676ac6690ce020f' not in {'020b9be64857454d8200db32e8da17b9', '80f683e91ef84d4a85b434adedd97ab3'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '80f683e91ef84d4a85b434adedd97ab3' not in {'020b9be64857454d8200db32e8da17b9', '889aa29c270a4be481ebe6738e1f2eab'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a8fc46d86cef4317b676ac6690ce020f' in {'020b9be64857454d8200db32e8da17b9', '80f683e91ef84d4a85b434adedd97ab3', '889aa29c270a4be481ebe6738e1f2eab', 'a8fc46d86cef4317b676ac6690ce020f'}
```
