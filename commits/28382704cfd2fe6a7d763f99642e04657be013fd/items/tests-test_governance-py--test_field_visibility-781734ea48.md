# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'eddd14b60f664ad7bacee5a9161e13ea' in {'642286e19e38480db3b67cee91bb42a0', 'eddd14b60f664ad7bacee5a9161e13ea'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a7cedd0134ac4b41957e6b1f28c016b9' not in {'642286e19e38480db3b67cee91bb42a0', 'eddd14b60f664ad7bacee5a9161e13ea'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'eddd14b60f664ad7bacee5a9161e13ea' not in {'4bc3d1e120fc4488b8fcb6d425bb119b', '642286e19e38480db3b67cee91bb42a0'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a7cedd0134ac4b41957e6b1f28c016b9' in {'4bc3d1e120fc4488b8fcb6d425bb119b', '642286e19e38480db3b67cee91bb42a0', 'a7cedd0134ac4b41957e6b1f28c016b9', 'eddd14b60f664ad7bacee5a9161e13ea'}
```
