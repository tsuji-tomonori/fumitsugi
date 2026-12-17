# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'd62c21e596ed4554a4ba41f428aa2a21' in {'102fe91a28db44f2b946718e42b29ed0', 'd62c21e596ed4554a4ba41f428aa2a21'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'af19cc1f56dd4844b5b778eaa14c522d' not in {'102fe91a28db44f2b946718e42b29ed0', 'd62c21e596ed4554a4ba41f428aa2a21'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'd62c21e596ed4554a4ba41f428aa2a21' not in {'102fe91a28db44f2b946718e42b29ed0', '75bc5801d287475d9254b0b31c75ab87'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'af19cc1f56dd4844b5b778eaa14c522d' in {'102fe91a28db44f2b946718e42b29ed0', '75bc5801d287475d9254b0b31c75ab87', 'af19cc1f56dd4844b5b778eaa14c522d', 'd62c21e596ed4554a4ba41f428aa2a21'}
```
