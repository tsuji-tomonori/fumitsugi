# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '9ae068821e9c4854886e34494aba4bd2' in {'5fa63443abe044f5a636861c39010094', '9ae068821e9c4854886e34494aba4bd2'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd687aec69dff4ff2807c6c6724558522' not in {'5fa63443abe044f5a636861c39010094', '9ae068821e9c4854886e34494aba4bd2'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '9ae068821e9c4854886e34494aba4bd2' not in {'5fa63443abe044f5a636861c39010094', 'f8e4aab5920d470084671b946643165a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd687aec69dff4ff2807c6c6724558522' in {'5fa63443abe044f5a636861c39010094', '9ae068821e9c4854886e34494aba4bd2', 'd687aec69dff4ff2807c6c6724558522', 'f8e4aab5920d470084671b946643165a'}
```
