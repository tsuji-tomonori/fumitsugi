# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 設定が更新されています。
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ba8ca6153c1546a89baba0675176c19c' in {'9789361a35214ac9837649033805312c', 'ba8ca6153c1546a89baba0675176c19c'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '231444836b564406a3a69d233f51f762' not in {'9789361a35214ac9837649033805312c', 'ba8ca6153c1546a89baba0675176c19c'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ba8ca6153c1546a89baba0675176c19c' not in {'414d709757d94974914a3ff2c9938ed5', '9789361a35214ac9837649033805312c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '231444836b564406a3a69d233f51f762' in {'231444836b564406a3a69d233f51f762', '414d709757d94974914a3ff2c9938ed5', '9789361a35214ac9837649033805312c', 'ba8ca6153c1546a89baba0675176c19c'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
