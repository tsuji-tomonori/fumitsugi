# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '77f436a8b22d47d0925393d65adf084c' in {'77f436a8b22d47d0925393d65adf084c', '8a94659b1afc48abb1e4265985ae3fc7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '10af51267f84420090a9e193a46632ae' not in {'77f436a8b22d47d0925393d65adf084c', '8a94659b1afc48abb1e4265985ae3fc7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '77f436a8b22d47d0925393d65adf084c' not in {'6255f4afe30644eeaa979deec49a7c16', '8a94659b1afc48abb1e4265985ae3fc7'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '10af51267f84420090a9e193a46632ae' in {'10af51267f84420090a9e193a46632ae', '6255f4afe30644eeaa979deec49a7c16', '77f436a8b22d47d0925393d65adf084c', '8a94659b1afc48abb1e4265985ae3fc7'}
```
