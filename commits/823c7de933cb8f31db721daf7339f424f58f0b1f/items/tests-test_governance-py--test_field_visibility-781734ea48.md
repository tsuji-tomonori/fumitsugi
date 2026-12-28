# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 設定が更新されています。
L22 project["id"] in {g["id"] for g in wiki.groups()} → '962eb35bde874018a250a1746d4bc40b' in {'10466feb7ea04bf09dc014c6fca9ae2b', '962eb35bde874018a250a1746d4bc40b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '00ba20e26f3446ada42db480d955ba50' not in {'10466feb7ea04bf09dc014c6fca9ae2b', '962eb35bde874018a250a1746d4bc40b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '962eb35bde874018a250a1746d4bc40b' not in {'10466feb7ea04bf09dc014c6fca9ae2b', '6e12ebba29a24ae5a317ad6e1a70f804'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '00ba20e26f3446ada42db480d955ba50' in {'00ba20e26f3446ada42db480d955ba50', '10466feb7ea04bf09dc014c6fca9ae2b', '6e12ebba29a24ae5a317ad6e1a70f804', '962eb35bde874018a250a1746d4bc40b'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
