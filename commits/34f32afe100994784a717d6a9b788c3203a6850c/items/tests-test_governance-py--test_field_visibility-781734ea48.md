# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '61176176eb294205a8108122d06f380e' in {'61176176eb294205a8108122d06f380e', '99e1526d51104dcaa68ed17e3f08b3f6'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9859d79155d944b88d6574229ef365d7' not in {'61176176eb294205a8108122d06f380e', '99e1526d51104dcaa68ed17e3f08b3f6'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '61176176eb294205a8108122d06f380e' not in {'9159ebe2584548c0ab46f6109e0e4f99', '99e1526d51104dcaa68ed17e3f08b3f6'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9859d79155d944b88d6574229ef365d7' in {'61176176eb294205a8108122d06f380e', '9159ebe2584548c0ab46f6109e0e4f99', '9859d79155d944b88d6574229ef365d7', '99e1526d51104dcaa68ed17e3f08b3f6'}
```
