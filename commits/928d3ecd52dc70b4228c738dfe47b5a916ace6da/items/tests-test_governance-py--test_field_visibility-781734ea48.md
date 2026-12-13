# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '88f90bbc21684a7298cec0c36f4f15f1' in {'88f90bbc21684a7298cec0c36f4f15f1', 'd43e7927644e4fcd8e17bcaccb4e0561'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f23b66b633fd40598b7265764290c104' not in {'88f90bbc21684a7298cec0c36f4f15f1', 'd43e7927644e4fcd8e17bcaccb4e0561'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '88f90bbc21684a7298cec0c36f4f15f1' not in {'d43e7927644e4fcd8e17bcaccb4e0561', 'f5ce5263be414702a5ff4bfbb5d0951d'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f23b66b633fd40598b7265764290c104' in {'88f90bbc21684a7298cec0c36f4f15f1', 'd43e7927644e4fcd8e17bcaccb4e0561', 'f23b66b633fd40598b7265764290c104', 'f5ce5263be414702a5ff4bfbb5d0951d'}
```
