# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'd1cd22656c3045c5b6c0259919b83366' in {'3df633087c244c9986d1bc8089c59aa8', 'd1cd22656c3045c5b6c0259919b83366'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '13f47deb496c46629aa6707ab0366735' not in {'3df633087c244c9986d1bc8089c59aa8', 'd1cd22656c3045c5b6c0259919b83366'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'd1cd22656c3045c5b6c0259919b83366' not in {'3df633087c244c9986d1bc8089c59aa8', '56143e1a2786446b864765934e7c08e5'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '13f47deb496c46629aa6707ab0366735' in {'13f47deb496c46629aa6707ab0366735', '3df633087c244c9986d1bc8089c59aa8', '56143e1a2786446b864765934e7c08e5', 'd1cd22656c3045c5b6c0259919b83366'}
```
