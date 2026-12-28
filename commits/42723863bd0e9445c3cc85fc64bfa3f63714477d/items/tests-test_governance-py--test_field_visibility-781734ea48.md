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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '56d80f0771f24679b0e9a462a44474c9' in {'4644b96630b2479d9fc784f906a035ba', '56d80f0771f24679b0e9a462a44474c9'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '1739f5f9fcee4bb6b5096af0152457a6' not in {'4644b96630b2479d9fc784f906a035ba', '56d80f0771f24679b0e9a462a44474c9'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '56d80f0771f24679b0e9a462a44474c9' not in {'4644b96630b2479d9fc784f906a035ba', 'c91f83d4b3fa4610a4ce40f89cfb9e6b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '1739f5f9fcee4bb6b5096af0152457a6' in {'1739f5f9fcee4bb6b5096af0152457a6', '4644b96630b2479d9fc784f906a035ba', '56d80f0771f24679b0e9a462a44474c9', 'c91f83d4b3fa4610a4ce40f89cfb9e6b'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
