# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '96e4c5fa39d445dd817b156c7e86dccf' in {'4f47f632d0ac4709bf88474a1ef603f5', '96e4c5fa39d445dd817b156c7e86dccf'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f11803434c7a44a38d76d3830a5ff064' not in {'4f47f632d0ac4709bf88474a1ef603f5', '96e4c5fa39d445dd817b156c7e86dccf'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '96e4c5fa39d445dd817b156c7e86dccf' not in {'2ba9e250c380478085b7f9c7b0431838', '4f47f632d0ac4709bf88474a1ef603f5'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f11803434c7a44a38d76d3830a5ff064' in {'2ba9e250c380478085b7f9c7b0431838', '4f47f632d0ac4709bf88474a1ef603f5', '96e4c5fa39d445dd817b156c7e86dccf', 'f11803434c7a44a38d76d3830a5ff064'}
```
