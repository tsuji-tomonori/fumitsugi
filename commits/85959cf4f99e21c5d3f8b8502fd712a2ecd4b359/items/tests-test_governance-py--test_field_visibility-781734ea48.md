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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5bf80c909aca4b4baa2dbe0b0e9aa873' in {'5bf80c909aca4b4baa2dbe0b0e9aa873', 'b44b381677f646da8dad21cce7410a6f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1ab688474cda4908bd0d143fab8b69de' not in {'5bf80c909aca4b4baa2dbe0b0e9aa873', 'b44b381677f646da8dad21cce7410a6f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5bf80c909aca4b4baa2dbe0b0e9aa873' not in {'0b255fa5ab524ff4a3604edc33b42bae', 'b44b381677f646da8dad21cce7410a6f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1ab688474cda4908bd0d143fab8b69de' in {'0b255fa5ab524ff4a3604edc33b42bae', '1ab688474cda4908bd0d143fab8b69de', '5bf80c909aca4b4baa2dbe0b0e9aa873', 'b44b381677f646da8dad21cce7410a6f'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
