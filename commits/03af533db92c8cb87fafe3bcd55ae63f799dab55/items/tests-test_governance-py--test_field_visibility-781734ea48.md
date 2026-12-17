# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f94f9da0e140429689bc55a9014a2445' in {'0bbd6c19fbac4f5e9dd0fef1405f2f03', 'f94f9da0e140429689bc55a9014a2445'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '5afde673739740fd9db3dc39da4cd618' not in {'0bbd6c19fbac4f5e9dd0fef1405f2f03', 'f94f9da0e140429689bc55a9014a2445'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f94f9da0e140429689bc55a9014a2445' not in {'0bbd6c19fbac4f5e9dd0fef1405f2f03', 'a7f7533f18794f50a0941ffe88224ec9'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '5afde673739740fd9db3dc39da4cd618' in {'0bbd6c19fbac4f5e9dd0fef1405f2f03', '5afde673739740fd9db3dc39da4cd618', 'a7f7533f18794f50a0941ffe88224ec9', 'f94f9da0e140429689bc55a9014a2445'}
```
