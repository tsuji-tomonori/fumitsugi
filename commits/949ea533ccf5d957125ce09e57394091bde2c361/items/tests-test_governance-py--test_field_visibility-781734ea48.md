# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'e0d64a9e1f4f47ba849d59e15cd7258a' in {'b48ed58e0d62455ba84afd6769908f8e', 'e0d64a9e1f4f47ba849d59e15cd7258a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9d61d0541f6848998f6bb300c999dfd0' not in {'b48ed58e0d62455ba84afd6769908f8e', 'e0d64a9e1f4f47ba849d59e15cd7258a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'e0d64a9e1f4f47ba849d59e15cd7258a' not in {'b48ed58e0d62455ba84afd6769908f8e', 'e5776e3fae70407a9e1fa0791a948800'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9d61d0541f6848998f6bb300c999dfd0' in {'9d61d0541f6848998f6bb300c999dfd0', 'b48ed58e0d62455ba84afd6769908f8e', 'e0d64a9e1f4f47ba849d59e15cd7258a', 'e5776e3fae70407a9e1fa0791a948800'}
```
