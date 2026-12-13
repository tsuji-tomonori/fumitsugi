# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b777f66d814e4cbabeee34bed87b7628' in {'6c81d477494a4602b151eb41da0468d4', 'b777f66d814e4cbabeee34bed87b7628'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ec867b285120439ba43f375ce42fcf05' not in {'6c81d477494a4602b151eb41da0468d4', 'b777f66d814e4cbabeee34bed87b7628'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b777f66d814e4cbabeee34bed87b7628' not in {'6c81d477494a4602b151eb41da0468d4', 'edd7353aa15341eea4ba85c4beea609f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ec867b285120439ba43f375ce42fcf05' in {'6c81d477494a4602b151eb41da0468d4', 'b777f66d814e4cbabeee34bed87b7628', 'ec867b285120439ba43f375ce42fcf05', 'edd7353aa15341eea4ba85c4beea609f'}
```
