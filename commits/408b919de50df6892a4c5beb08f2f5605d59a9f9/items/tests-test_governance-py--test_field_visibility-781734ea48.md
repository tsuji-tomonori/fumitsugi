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
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'a550b01aa7a940b2bf9030fe36d93d0f' in {'a550b01aa7a940b2bf9030fe36d93d0f', 'd349da6ddec745b9ad68d0ee108caf74'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '7f866651cc7845138742d1801a7d7fc1' not in {'a550b01aa7a940b2bf9030fe36d93d0f', 'd349da6ddec745b9ad68d0ee108caf74'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'a550b01aa7a940b2bf9030fe36d93d0f' not in {'37b9fa0f950040b2b6d33ee3e201a31a', 'd349da6ddec745b9ad68d0ee108caf74'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '7f866651cc7845138742d1801a7d7fc1' in {'37b9fa0f950040b2b6d33ee3e201a31a', '7f866651cc7845138742d1801a7d7fc1', 'a550b01aa7a940b2bf9030fe36d93d0f', 'd349da6ddec745b9ad68d0ee108caf74'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
