# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '25551e5e1b114920adbf9c759a44df60' in {'25551e5e1b114920adbf9c759a44df60', 'b52e7b7772fa41c6a9ff8136a3e8439d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '4123350a9177499ab1396175acf16798' not in {'25551e5e1b114920adbf9c759a44df60', 'b52e7b7772fa41c6a9ff8136a3e8439d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '25551e5e1b114920adbf9c759a44df60' not in {'078392afa1a9489cbea9be3e43175e69', 'b52e7b7772fa41c6a9ff8136a3e8439d'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '4123350a9177499ab1396175acf16798' in {'078392afa1a9489cbea9be3e43175e69', '25551e5e1b114920adbf9c759a44df60', '4123350a9177499ab1396175acf16798', 'b52e7b7772fa41c6a9ff8136a3e8439d'}
```
