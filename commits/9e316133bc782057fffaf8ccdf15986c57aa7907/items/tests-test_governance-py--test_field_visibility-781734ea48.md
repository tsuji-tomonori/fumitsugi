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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '684d829a79b642cf8d8da63903776424' in {'684d829a79b642cf8d8da63903776424', '79ffdaf66ce04ffea99de8c587a1b3a6'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '5e79925b538d4ab298fb5e7bca89035a' not in {'684d829a79b642cf8d8da63903776424', '79ffdaf66ce04ffea99de8c587a1b3a6'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '684d829a79b642cf8d8da63903776424' not in {'79ffdaf66ce04ffea99de8c587a1b3a6', 'c5beec9f4b934829bee31c93ff613cf5'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '5e79925b538d4ab298fb5e7bca89035a' in {'5e79925b538d4ab298fb5e7bca89035a', '684d829a79b642cf8d8da63903776424', '79ffdaf66ce04ffea99de8c587a1b3a6', 'c5beec9f4b934829bee31c93ff613cf5'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
