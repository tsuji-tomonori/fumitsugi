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
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f798b9f141c243bfbaee4d797705723d' in {'761a25559d27415cba59bc9ea06b3abd', 'f798b9f141c243bfbaee4d797705723d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b79aa953ccfc4bfe97c01e91d32cbc90' not in {'761a25559d27415cba59bc9ea06b3abd', 'f798b9f141c243bfbaee4d797705723d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f798b9f141c243bfbaee4d797705723d' not in {'5dec630237e9486fa26f19e040b03bff', '761a25559d27415cba59bc9ea06b3abd'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b79aa953ccfc4bfe97c01e91d32cbc90' in {'5dec630237e9486fa26f19e040b03bff', '761a25559d27415cba59bc9ea06b3abd', 'b79aa953ccfc4bfe97c01e91d32cbc90', 'f798b9f141c243bfbaee4d797705723d'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
