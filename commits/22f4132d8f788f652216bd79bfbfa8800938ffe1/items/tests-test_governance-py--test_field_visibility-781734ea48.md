# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3887de8904034864a3ac30ef0e6b6731' in {'3887de8904034864a3ac30ef0e6b6731', 'd187fa6ce5ff43b3bac00de2b11bd48a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'df687e213fdd45138dc7d615f5375b31' not in {'3887de8904034864a3ac30ef0e6b6731', 'd187fa6ce5ff43b3bac00de2b11bd48a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3887de8904034864a3ac30ef0e6b6731' not in {'8b0fde3d514644908da044e21b67bb64', 'd187fa6ce5ff43b3bac00de2b11bd48a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'df687e213fdd45138dc7d615f5375b31' in {'3887de8904034864a3ac30ef0e6b6731', '8b0fde3d514644908da044e21b67bb64', 'd187fa6ce5ff43b3bac00de2b11bd48a', 'df687e213fdd45138dc7d615f5375b31'}
```
