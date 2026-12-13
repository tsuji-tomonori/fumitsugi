# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ef60df4fce4a41049a437e651eb412f7' in {'37478b46934048dc96a855d99e6c5fea', 'ef60df4fce4a41049a437e651eb412f7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9cbdb641a2a7408abd1e4bd8889d6f28' not in {'37478b46934048dc96a855d99e6c5fea', 'ef60df4fce4a41049a437e651eb412f7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ef60df4fce4a41049a437e651eb412f7' not in {'37478b46934048dc96a855d99e6c5fea', 'ad3d6a24c367491c8eac83cd48d24a72'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9cbdb641a2a7408abd1e4bd8889d6f28' in {'37478b46934048dc96a855d99e6c5fea', '9cbdb641a2a7408abd1e4bd8889d6f28', 'ad3d6a24c367491c8eac83cd48d24a72', 'ef60df4fce4a41049a437e651eb412f7'}
```
