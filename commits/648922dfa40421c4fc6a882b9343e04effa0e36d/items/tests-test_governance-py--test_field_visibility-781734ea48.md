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
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'a14ed788ad5448a69903903048288d07' in {'0a28a9a40f904befb81b7bdf4d5d8514', 'a14ed788ad5448a69903903048288d07'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1876929ece7b439d8576eac13f4ee288' not in {'0a28a9a40f904befb81b7bdf4d5d8514', 'a14ed788ad5448a69903903048288d07'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'a14ed788ad5448a69903903048288d07' not in {'0a28a9a40f904befb81b7bdf4d5d8514', 'fa5dd30828fe4f4bae84f0e206af0f43'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1876929ece7b439d8576eac13f4ee288' in {'0a28a9a40f904befb81b7bdf4d5d8514', '1876929ece7b439d8576eac13f4ee288', 'a14ed788ad5448a69903903048288d07', 'fa5dd30828fe4f4bae84f0e206af0f43'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
