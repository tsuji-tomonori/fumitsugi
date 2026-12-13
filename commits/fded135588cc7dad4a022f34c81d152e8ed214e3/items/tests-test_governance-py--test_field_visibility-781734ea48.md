# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '0d80e065b79347e68213bd25582b080a' in {'0d80e065b79347e68213bd25582b080a', 'cd947646fce343c19b6667d91fdd1264'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'fd7ce78f56a3403ea537fc834834d72b' not in {'0d80e065b79347e68213bd25582b080a', 'cd947646fce343c19b6667d91fdd1264'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '0d80e065b79347e68213bd25582b080a' not in {'cd947646fce343c19b6667d91fdd1264', 'ee53c3becd5944f0bc5a6d8e75f597c9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'fd7ce78f56a3403ea537fc834834d72b' in {'0d80e065b79347e68213bd25582b080a', 'cd947646fce343c19b6667d91fdd1264', 'ee53c3becd5944f0bc5a6d8e75f597c9', 'fd7ce78f56a3403ea537fc834834d72b'}
```
