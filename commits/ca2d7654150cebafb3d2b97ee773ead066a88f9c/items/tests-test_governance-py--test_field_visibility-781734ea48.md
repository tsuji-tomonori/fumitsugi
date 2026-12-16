# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'bc289888212b48679b1acfae75e02c06' in {'15a2a8c7105a4405825243cfb669b3eb', 'bc289888212b48679b1acfae75e02c06'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b382a1d8c71443628c6d2837855527dd' not in {'15a2a8c7105a4405825243cfb669b3eb', 'bc289888212b48679b1acfae75e02c06'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'bc289888212b48679b1acfae75e02c06' not in {'15a2a8c7105a4405825243cfb669b3eb', 'f86fec5e0e8e4fe8a4c350e5c1e00008'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b382a1d8c71443628c6d2837855527dd' in {'15a2a8c7105a4405825243cfb669b3eb', 'b382a1d8c71443628c6d2837855527dd', 'bc289888212b48679b1acfae75e02c06', 'f86fec5e0e8e4fe8a4c350e5c1e00008'}
```
