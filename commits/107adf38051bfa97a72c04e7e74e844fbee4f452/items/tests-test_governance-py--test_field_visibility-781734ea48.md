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
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3ed1cc5b22ad4e28a5fa81430ac168e9' in {'3ed1cc5b22ad4e28a5fa81430ac168e9', 'a83c9be64de64babaf3fa253f6b203dc'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'dd23ab1c40104a1080a9e544d2fbf713' not in {'3ed1cc5b22ad4e28a5fa81430ac168e9', 'a83c9be64de64babaf3fa253f6b203dc'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3ed1cc5b22ad4e28a5fa81430ac168e9' not in {'92f105fe9b8d4180976daff4cffc6cf9', 'a83c9be64de64babaf3fa253f6b203dc'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'dd23ab1c40104a1080a9e544d2fbf713' in {'3ed1cc5b22ad4e28a5fa81430ac168e9', '92f105fe9b8d4180976daff4cffc6cf9', 'a83c9be64de64babaf3fa253f6b203dc', 'dd23ab1c40104a1080a9e544d2fbf713'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
