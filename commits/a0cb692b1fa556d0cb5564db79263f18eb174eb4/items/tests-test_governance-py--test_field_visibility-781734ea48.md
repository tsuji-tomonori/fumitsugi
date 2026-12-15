# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '0bb8e6624a7d4ca39dd62b04eacf14a0' in {'0bb8e6624a7d4ca39dd62b04eacf14a0', 'e6478e2156f04b25ba3a5ed46a26450e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '48a7ff5509df4b859c2137c7a60b2668' not in {'0bb8e6624a7d4ca39dd62b04eacf14a0', 'e6478e2156f04b25ba3a5ed46a26450e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '0bb8e6624a7d4ca39dd62b04eacf14a0' not in {'3255b50e44f84cd69b6e51ba9844652e', 'e6478e2156f04b25ba3a5ed46a26450e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '48a7ff5509df4b859c2137c7a60b2668' in {'0bb8e6624a7d4ca39dd62b04eacf14a0', '3255b50e44f84cd69b6e51ba9844652e', '48a7ff5509df4b859c2137c7a60b2668', 'e6478e2156f04b25ba3a5ed46a26450e'}
```
