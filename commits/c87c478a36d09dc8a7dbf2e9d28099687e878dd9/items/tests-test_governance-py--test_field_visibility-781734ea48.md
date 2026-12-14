# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'd896d1ac2697448093cc73922293ab38' in {'4cb1dafbd41c4e299dbef0261136a540', 'd896d1ac2697448093cc73922293ab38'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '85bd37951e3b407eb28189fe1743f2f3' not in {'4cb1dafbd41c4e299dbef0261136a540', 'd896d1ac2697448093cc73922293ab38'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'd896d1ac2697448093cc73922293ab38' not in {'4cb1dafbd41c4e299dbef0261136a540', '4e5250eed6454c16ad3466faf9c97104'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '85bd37951e3b407eb28189fe1743f2f3' in {'4cb1dafbd41c4e299dbef0261136a540', '4e5250eed6454c16ad3466faf9c97104', '85bd37951e3b407eb28189fe1743f2f3', 'd896d1ac2697448093cc73922293ab38'}
```
