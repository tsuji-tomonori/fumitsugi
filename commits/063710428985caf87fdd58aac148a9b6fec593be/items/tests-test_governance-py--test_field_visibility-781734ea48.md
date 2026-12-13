# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '0d82b2767fc947a4bf12096b6a36ccd8' in {'0d82b2767fc947a4bf12096b6a36ccd8', 'f6aefb395aac4d80bcbf62e7f8d177ba'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '7c623444b92e42df8ac9b084ca03f69a' not in {'0d82b2767fc947a4bf12096b6a36ccd8', 'f6aefb395aac4d80bcbf62e7f8d177ba'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '0d82b2767fc947a4bf12096b6a36ccd8' not in {'f01faa55dfa043eeb51fd33dc8e74051', 'f6aefb395aac4d80bcbf62e7f8d177ba'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '7c623444b92e42df8ac9b084ca03f69a' in {'0d82b2767fc947a4bf12096b6a36ccd8', '7c623444b92e42df8ac9b084ca03f69a', 'f01faa55dfa043eeb51fd33dc8e74051', 'f6aefb395aac4d80bcbf62e7f8d177ba'}
```
